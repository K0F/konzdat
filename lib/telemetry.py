#!/usr/bin/env python3
"""
SAMIZDAT TELEMETRY & OBSERVATOR HARVESTER
Scrapes git commits, code diffs, sensor telemetry (50Hz grid micro-deviations),
and fleet journal entries over the enclosed 7-day publication window.
"""

import os
import sys
import json
import subprocess
from datetime import datetime, timedelta

def get_git_log_7days(repo_path):
    if not os.path.exists(repo_path):
        return []
    
    since_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    cmd = [
        "git", "-C", repo_path, "log",
        f"--since={since_date}",
        "--pretty=format:%h|%an|%ad|%s",
        "--date=short"
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        lines = res.stdout.strip().split('\n')
        commits = []
        for line in lines:
            if not line:
                continue
            parts = line.split('|', 3)
            if len(parts) == 4:
                commits.append({
                    "hash": parts[0],
                    "author": parts[1],
                    "date": parts[2],
                    "subject": parts[3]
                })
        return commits
    except Exception as e:
        return []

def harvest_observator_telemetry(observator_path):
    telemetry = {
        "status": {},
        "sensor_log": {},
        "active_synths": []
    }
    
    status_file = os.path.join(observator_path, "status.json")
    if os.path.exists(status_file):
        try:
            with open(status_file, "r") as f:
                telemetry["status"] = json.load(f)
        except Exception:
            pass

    emos_file = os.path.join(observator_path, "emos_log.json")
    if os.path.exists(emos_file):
        try:
            with open(emos_file, "r") as f:
                lines = [line.strip() for line in f if line.strip()]
                if lines:
                    last_entry = json.loads(lines[-1])
                    telemetry["sensor_log"] = last_entry
        except Exception:
            pass

    return telemetry

def harvest_dnes_journal(dnes_dir):
    journal_path = os.path.join(dnes_dir, "journal.md")
    if not os.path.exists(journal_path):
        return []
    
    milestones = []
    try:
        with open(journal_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("- ["):
                    milestones.append(line)
                elif line.startswith("## 2026-"):
                    milestones.append(line)
        return milestones
    except Exception:
        return []

def harvest_all_context():
    home = os.path.expanduser("~")
    observator_dir = os.path.join(home, "src", "observator")
    pj_dir = os.path.join(home, "src", "pijockey-sound")
    dnes_dir = os.path.join(home, "src", "dnes")
    
    # Harvest exact moonphase metrics for this exact release moment
    lunar_metrics = {}
    try:
        sys.path.insert(0, os.path.join(home, "bin"))
        import moonphase
        if hasattr(moonphase, 'get_moon_metrics'):
            lunar_metrics = moonphase.get_moon_metrics()
        else:
            pos = float(moonphase.position())
            lunar_metrics = {
                "position": pos,
                "phase_en": moonphase.phase(pos),
                "summary": f"Phase: {pos}"
            }
    except Exception as e:
        lunar_metrics = {"error": str(e), "position": 0.595, "phase_en": "Waning Gibbous"}
    
    data = {
        "timestamp": datetime.now().isoformat(),
        "week": "W44",
        "year": datetime.now().year,
        "lunar_metrics": lunar_metrics,
        "observator_commits": get_git_log_7days(observator_dir),
        "pijockey_commits": get_git_log_7days(pj_dir),
        "dnes_commits": get_git_log_7days(dnes_dir),
        "dnes_milestones": harvest_dnes_journal(dnes_dir),
        "telemetry": harvest_observator_telemetry(observator_dir)
    }
    return data

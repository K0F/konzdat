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

def synodic_lunation_number(now=None):
    """Synodické číslo lunace dle Meeuse: k = 0 → novoluní 6. 1. 2000."""
    if now is None:
        now = datetime.now()
    jd = now.timestamp() / 86400.0 + 2440587.5
    k = (jd - 2451550.09766) / 29.530588861
    return int(k // 1)

def _compute_moon_metrics(now=None):
    import math, decimal
    dec = decimal.Decimal
    if now is None:
        now = datetime.now()
    diff = now - datetime(2001, 1, 1)
    days = dec(diff.days) + (dec(diff.seconds) / dec(86400))
    lunations = dec("0.20439731") + (days * dec("0.03386319269"))
    pos = lunations % dec(1)
    idx = int(math.floor((pos * dec(8)) + dec("0.5"))) & 7
    p_en = {
        0: "New Moon", 1: "Waxing Crescent", 2: "First Quarter", 3: "Waxing Gibbous",
        4: "Full Moon", 5: "Waning Gibbous", 6: "Last Quarter", 7: "Waning Crescent"
    }[idx]
    p_cz = {
        0: "Nov (New Moon)", 1: "Dorůstající srpek (Waxing Crescent)",
        2: "První čtvrť (First Quarter)", 3: "Dorůstající Měsíc (Waxing Gibbous)",
        4: "Úplněk (Full Moon)", 5: "Ubývající Měsíc (Waning Gibbous)",
        6: "Poslední čtvrť (Last Quarter)", 7: "Ubývající srpek (Waning Crescent)"
    }[idx]
    icons = ["🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"]
    icon = icons[idx]
    p_float = float(pos)
    illum = round((1.0 - math.cos(p_float * 2.0 * math.pi)) / 2.0 * 100.0, 1)
    roundedpos = round(p_float, 4)
    lun = synodic_lunation_number(now)
    return {
        "datetime": now.isoformat(),
        "position": roundedpos,
        "phase_en": p_en,
        "phase_cz": p_cz,
        "illumination_pct": illum,
        "icon": icon,
        "lunation_est": lun,
        "lunar_cycle": lun,
        "summary": f"{lun}. SYNODICKÁ LUNACE | {icon} {p_cz} | Phase: {roundedpos} | Illumination: {illum}%"
    }

def harvest_all_context():
    home = "/home/kof" if os.path.exists("/home/kof/src") else os.path.expanduser("~")
    observator_dir = os.path.join(home, "src", "observator")
    pj_dir = os.path.join(home, "src", "pijockey-sound")
    dnes_dir = os.path.join(home, "src", "dnes")
    
    # Directly call moonphase script
    lunar_metrics = {}
    moonphase_candidates = [
        "/home/kof/bin/moonphase",
        "/usr/local/bin/moonphase",
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bin", "moonphase"),
    ]
    for mp_bin in moonphase_candidates:
        if os.path.exists(mp_bin) and os.access(mp_bin, os.X_OK):
            try:
                out = subprocess.check_output([mp_bin, "--json"], text=True, stderr=subprocess.DEVNULL).strip()
                lunar_metrics = json.loads(out)
                break
            except Exception:
                pass
    if not lunar_metrics:
        lunar_metrics = _compute_moon_metrics()
    else:
        # Externí /home/kof/bin/moonphase drží historické číslo cyklu (2); přepočítej
        # skutečnou synodickou lunaci, aby hlavička čísla nelhala.
        lun = synodic_lunation_number()
        lunar_metrics["lunation_est"] = lun
        lunar_metrics["lunar_cycle"] = lun
        lunar_metrics["summary"] = (
            f"{lun}. SYNODICKÁ LUNACE | {lunar_metrics.get('icon', '')} "
            f"{lunar_metrics.get('phase_cz', '')} | Phase: {lunar_metrics.get('position', '')} "
            f"| Illumination: {lunar_metrics.get('illumination_pct', '')}%"
        )
    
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

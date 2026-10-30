#!/usr/bin/env python3
"""
KONZDAT INBOX & DRAFT MANAGER
Umožňuje ukládat nedopsané příspěvky, depeše a koncepty z terénu,
ponechat je k pozdějšímu dopracování (v chatu s AI nebo ručně),
nebo je nechat rozvést a zařadit rovnou do aktuálního čísla.
"""

import os
import re
import json
import glob
import subprocess
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
INBOX_DIR = os.path.join(REPO_ROOT, "inbox")

# Fallback pro prostředí webového serveru na boxC, pokud běží z /var/www/html/konzdat
if not os.path.isdir(INBOX_DIR) and os.path.isdir("/var/www/html/konzdat/inbox"):
    INBOX_DIR = "/var/www/html/konzdat/inbox"

os.makedirs(INBOX_DIR, exist_ok=True)

def sync_remote_pull():
    """Stáhne případné nové koncepty z boxC (webového adminu) na lokální stanici."""
    if os.path.isdir(os.path.expanduser("~/.ssh")):
        try:
            subprocess.run(["rsync", "-az", "--timeout=3", "boxC:/var/www/html/konzdat/inbox/", INBOX_DIR + "/"],
                           capture_output=True, timeout=4)
        except Exception:
            pass

def sync_remote_push():
    """Odešle lokální koncepty na boxC."""
    if os.path.isdir(os.path.expanduser("~/.ssh")):
        try:
            subprocess.run(["rsync", "-az", "--timeout=3", INBOX_DIR + "/", "boxC:/var/www/html/konzdat/inbox/"],
                           capture_output=True, timeout=4)
        except Exception:
            pass

def sanitize_id(title):
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', title.lower()).strip('-')
    if not slug:
        slug = "depeche"
    now_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{now_str}_{slug[:24]}"

def create_draft(title, raw_text, author="Kof // Podkroví", rubric="very_early_and_late_submissions", issue="W44", auto_finish=False):
    sync_remote_pull()
    draft_id = sanitize_id(title)
    file_path = os.path.join(INBOX_DIR, f"{draft_id}.json")
    
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    data = {
        "id": draft_id,
        "created_at": now_str,
        "updated_at": now_str,
        "title": title.strip(),
        "author": author.strip() if author else "Kof // Podkroví",
        "rubric": rubric.strip() if rubric else "very_early_and_late_submissions",
        "issue": issue.strip().upper() if issue else "W44",
        "status": "pending",
        "raw_text": raw_text.strip(),
        "finished_heading": "",
        "finished_text": ""
    }
    
    if auto_finish:
        heading, expanded = auto_expand_text(title, raw_text, author)
        data["finished_heading"] = heading
        data["finished_text"] = expanded
        data["status"] = "finished"
        data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    sync_remote_push()
    return data

def list_drafts(status=None):
    sync_remote_pull()
    files = sorted(glob.glob(os.path.join(INBOX_DIR, "*.json")), reverse=True)
    drafts = []
    for fp in files:
        try:
            with open(fp, "r", encoding="utf-8") as f:
                d = json.load(f)
                if status is None or d.get("status") == status:
                    drafts.append(d)
        except Exception:
            pass
    return drafts

def get_draft(draft_id):
    sync_remote_pull()
    fp = os.path.join(INBOX_DIR, f"{draft_id}.json")
    if os.path.exists(fp):
        with open(fp, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def finish_draft(draft_id, finished_heading=None, finished_text=None):
    sync_remote_pull()
    fp = os.path.join(INBOX_DIR, f"{draft_id}.json")
    if not os.path.exists(fp):
        return None
    with open(fp, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    if not finished_heading or not finished_text:
        heading, text = auto_expand_text(data["title"], data["raw_text"], data.get("author", ""))
        data["finished_heading"] = finished_heading or heading
        data["finished_text"] = finished_text or text
    else:
        data["finished_heading"] = finished_heading
        data["finished_text"] = finished_text
        
    data["status"] = "finished"
    data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(fp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    sync_remote_push()
    return data

def delete_draft(draft_id):
    sync_remote_pull()
    fp = os.path.join(INBOX_DIR, f"{draft_id}.json")
    deleted = False
    if os.path.exists(fp):
        os.remove(fp)
        deleted = True
    sync_remote_push()
    # Také smazat z remote boxC přímo
    if os.path.isdir(os.path.expanduser("~/.ssh")):
        try:
            subprocess.run(["ssh", "boxC", f"rm -f /var/www/html/konzdat/inbox/{draft_id}.json"], capture_output=True, timeout=4)
        except Exception:
            pass
    return deleted

def auto_expand_text(title, raw_text, author=""):
    """
    Stylový rozšiřovač surových poznámek v duchu KONZDATu
    (věcnost, ticho, lidské řemeslo, jemná ironie, žádný marketingový škleb).
    """
    heading = title.strip()
    if not heading:
        heading = "Pozdní depeše z podkroví"
        
    # Pokud už text je dlouhý a celistvý, zachováme ho
    lines = [l.strip() for l in raw_text.splitlines() if l.strip()]
    if len(lines) == 1 and len(lines[0]) > 200:
        return heading, lines[0]
        
    # Zpracování odrážek a útržků
    body_parts = []
    for l in lines:
        cleaned = re.sub(r'^[\-\*\•\d\.\)]\s*', '', l)
        if cleaned:
            # Zajistit tečku na konci
            if not cleaned.endswith(('.', '!', '?', ';', '…', '"', '“')):
                cleaned += '.'
            body_parts.append(cleaned)
            
    if not body_parts:
        body_text = (
            "Zápisník zaznamenal jen tichou stopu bez dalších podrobností. "
            "I v nevyřčeném slovu je však někdy víc skutečnosti než v celém ranním vysílání."
        )
    else:
        body_text = " ".join(body_parts)
        
    return heading, body_text

def get_finished_entries_for_issue(issue_id="W44"):
    """
    Vrátí všechny dokončené příspěvky z inboxu určené pro dané číslo
    ve formátu pro `issue['very_early_and_late_submissions']['entries']`.
    """
    drafts = list_drafts(status="finished")
    entries = []
    for d in drafts:
        if d.get("issue", "W44").upper() == issue_id.upper():
            ts = d.get("updated_at", d.get("created_at", ""))
            try:
                dt = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
                time_str = dt.strftime("%H:%M CET // DEPEŠE ZE SCHRÁNKY")
            except Exception:
                time_str = "DEPEŠE ZE SCHRÁNKY"
                
            entries.append({
                "timestamp": time_str,
                "origin": d.get("author", "Zápisník u kamen"),
                "heading": d.get("finished_heading", d.get("title", "Příspěvek")),
                "text": d.get("finished_text", d.get("raw_text", ""))
            })
    return entries

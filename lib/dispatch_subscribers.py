#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dispatch_subscribers.py — Prepare & dispatch approved PDF issue to Konzdat / Samizdat subscribers
Observatoř Cybernetics // Techné (τέχνη) & Kof
CC0 1.0 Universal // Public Domain // Anti-Copyright

Usage:
    python3 lib/dispatch_subscribers.py [--issue WXX] [--approve] [--dry-run]
"""

import os
import sys
import json
import time
import argparse
import subprocess
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
SUBSCRIBERS_FILE = os.path.join(REPO_ROOT, "subscribers.json")

def resolve_active_issue(issue_arg=None):
    if issue_arg:
        if not issue_arg.startswith("W") and not issue_arg.startswith("Log_"):
            issue_arg = f"W{issue_arg}"
        return issue_arg
    
    # Try current symlink
    current_link = os.path.join(REPO_ROOT, "current")
    if os.path.islink(current_link):
        target = os.path.basename(os.readlink(current_link))
        if target:
            return target
    
    # Fallback to current week
    week = time.strftime("%W")
    return f"W{week}"

def find_issue_pdf(issue_code):
    candidates = [
        os.path.join(REPO_ROOT, issue_code, "issue.pdf"),
        os.path.join(REPO_ROOT, f"Log_26_{issue_code}", "issue.pdf"),
        os.path.join(REPO_ROOT, "issues", issue_code, "issue.pdf"),
        os.path.join(REPO_ROOT, "issues", f"Log_26_{issue_code}", "issue.pdf"),
        os.path.join(REPO_ROOT, "issue.pdf"),
        os.path.join(REPO_ROOT, "latest.pdf")
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None

def load_subscribers():
    if not os.path.exists(SUBSCRIBERS_FILE):
        return []
    try:
        with open(SUBSCRIBERS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [s for s in data if s.get("active", False)]
    except Exception as e:
        sys.stderr.write(f"[-] Error loading subscribers: {e}\n")
        return []

def get_dispatches_log_path(pdf_path):
    issue_dir = os.path.dirname(os.path.abspath(pdf_path))
    return os.path.join(issue_dir, "subscriber_dispatches.json")

def generate_200dpi_pdf(src_pdf):
    out_pdf = src_pdf.replace(".pdf", "_200dpi.pdf")
    if os.path.exists(out_pdf) and os.path.getmtime(out_pdf) >= os.path.getmtime(src_pdf):
        return out_pdf
    cmd = [
        "gs", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.4", "-dPDFSETTINGS=/ebook",
        "-dColorImageResolution=200", "-dGrayImageResolution=200", "-dMonoImageResolution=200",
        "-dNOPAUSE", "-dQUIET", "-dBATCH",
        f"-sOutputFile={out_pdf}", src_pdf
    ]
    try:
        res = subprocess.run(cmd, capture_output=True)
        if res.returncode == 0 and os.path.exists(out_pdf):
            return out_pdf
    except Exception as e:
        sys.stderr.write(f"[-] Warning: Ghostscript 200 DPI downsample failed: {e}\n")
    return src_pdf

def load_dispatches_log(log_path):
    paths_to_check = [log_path]
    fallback = os.path.join(REPO_ROOT, "subscriber_dispatches.json")
    if fallback not in paths_to_check:
        paths_to_check.append(fallback)
    for p in paths_to_check:
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, list) and data:
                        return data
            except Exception:
                pass
    return []

def save_dispatches_log(log_path, log_entries):
    try:
        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(log_entries, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        sys.stderr.write(f"[-] Warning: Failed to save dispatches log to {log_path}: {e}\n")
        # Try fallback to REPO_ROOT
        try:
            fallback = os.path.join(REPO_ROOT, "subscriber_dispatches.json")
            if fallback != log_path:
                with open(fallback, "w", encoding="utf-8") as f:
                    json.dump(log_entries, f, indent=2, ensure_ascii=False)
                sys.stderr.write(f"[+] Saved fallback dispatches log to {fallback}\n")
                return True
        except Exception:
            pass
        return False

def main():
    parser = argparse.ArgumentParser(description="Konzdat Samizdat Subscriber PDF Dispatcher")
    parser.add_argument("--issue", default=None, help="Issue code (e.g. W47, Log_26_W47)")
    parser.add_argument("--approve", action="store_true", help="Explicit manual approval by Kof to dispatch emails")
    parser.add_argument("--dry-run", action="store_true", help="Simulate dispatch without sending emails")
    parser.add_argument("--force", action="store_true", help="Send even if recipient already in dispatch log")
    args = parser.parse_args()

    issue_code = resolve_active_issue(args.issue)
    pdf_path = find_issue_pdf(issue_code)
    subscribers = load_subscribers()

    print("╔════════════════════════════════════════════════════════════════════════╗")
    print("║ THE OBSERVATOŘ SAMIZDAT // SUBSCRIBER PDF DISPATCHER                   ║")
    print("║ Observatoř Cybernetics // Techné & Kof                                ║")
    print("╚════════════════════════════════════════════════════════════════════════╝")
    print(f"[*] Cílové číslo vydání : {issue_code}")

    if not pdf_path:
        print(f"[-] CHYBA: Tiskové PDF pro číslo {issue_code} nebylo nalezeno!")
        print(f"    Nejprve sestavte číslo pomocí 'samizdat build {issue_code}'.")
        sys.exit(1)

    pdf_size_mb = os.path.getsize(pdf_path) / (1024.0 * 1024.0)
    pdf_mtime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(os.path.getmtime(pdf_path)))
    print(f"[✓] Tiskové PDF nalezeno: {pdf_path}")
    print(f"    Velikost: {pdf_size_mb:.2f} MB | Sestaveno: {pdf_mtime}")

    print(f"[*] Počet aktivních předplatitelů: {len(subscribers)}")
    if not subscribers:
        print("[-] V databázi subscribers.json nejsou žádní aktivní odběratelé.")
        sys.exit(0)

    log_path = get_dispatches_log_path(pdf_path)
    existing_log = load_dispatches_log(log_path)
    dispatched_emails = {entry["email"].lower() for entry in existing_log if entry.get("status") == "ok"}

    pending_recipients = []
    for s in subscribers:
        em = s["email"].strip()
        if em.lower() in dispatched_emails and not args.force:
            continue
        pending_recipients.append(em)

    print(f"[*] Příjemci čekající na odeslání ({len(pending_recipients)}):")
    for em in pending_recipients:
        print(f"    • {em}")

    if not pending_recipients:
        print(f"[✓] Všichni aktivní odběratelé již toto vydání ({issue_code}) obdrželi. (Použijte --force pro opakované odeslání).")
        sys.exit(0)

    # Manual Approval Gate
    if not args.approve and not args.dry_run:
        print("\n" + "!" * 72)
        print(" [!] VYŽADOVÁNO RUČNÍ SCHVÁLENÍ OD KOFA (MANUAL APPROVAL REQUIRED)")
        print("     Podle redakční doktríny nesmí být PDF odesláno předplatitelům")
        print("     bez explicitního potvrzení.")
        print(f"     Pro schválení a okamžité odeslání spusťte:")
        print(f"     python3 lib/dispatch_subscribers.py --issue {issue_code} --approve")
        print("!" * 72 + "\n")
        sys.exit(2)

    if args.dry_run:
        print("\n[*] REŽIM DRY-RUN: E-maily nebyly odeslány. Všechny kontroly prošly v pořádku.")
        sys.exit(0)

    # Check msmtp availability
    msmtp_bin = "/usr/bin/msmtp"
    if not os.path.exists(msmtp_bin):
        msmtp_bin = subprocess.run(["which", "msmtp"], capture_output=True, text=True).stdout.strip()
    if not msmtp_bin:
        print("[-] CHYBA: Příkaz 'msmtp' nebyl v systému nalezen. Zkontrolujte instalaci msmtp.")
        sys.exit(1)

    print(f"\n[*] Zahajuji distribuci přes {msmtp_bin}...")
    target_pdf = generate_200dpi_pdf(pdf_path)
    sub_size_mb = os.path.getsize(target_pdf) / (1024.0 * 1024.0)
    print(f"[✓] Připravena 200 DPI verze pro e-mail: {os.path.basename(target_pdf)} ({sub_size_mb:.2f} MB)")

    success_count = 0
    fail_count = 0

    with open(target_pdf, "rb") as f:
        pdf_bytes = f.read()

    for em in pending_recipients:
        msg = MIMEMultipart()
        msg['From'] = "krystof.pesek@gmail.com"
        msg['To'] = em
        msg['Subject'] = f"THE OBSERVATOŘ SAMIZDAT {issue_code} // Tiskové vydání (PDF 600 DPI)"

        body_text = (
            f"Vážený čtenáři / vážená čtenářko,\n\n"
            f"zasíláme Vám čerstvé, redakcí ručně schválené vydání kroniky The Observatoř ({issue_code} / 2026).\n\n"
            f"V příloze naleznete plný tiskový arch sestavený pomocí XeLaTeXu v 600 DPI monochrome sazbě\n"
            f"s typografií IBM Plex Mono a 1-bitovými Floyd-Steinbergovými Xerox deskami.\n\n"
            f"• Webové rozhraní a archiv: https://pešek.com/konzdat/\n"
            f"• Licence: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 Universal) // ANTI-COPYRIGHT.\n"
            f"• Odhlášení odběru: odpovězte na tento e-mail s předmětem 'ODHLÁSIT'.\n\n"
            f"--τέχνη & kof\n"
            f"Redakční rada Observatoře, Praha\n"
        )
        msg.attach(MIMEText(body_text, 'plain', 'utf-8'))

        part = MIMEBase('application', 'pdf')
        part.set_payload(pdf_bytes)
        encoders.encode_base64(part)
        filename = f"Observator_{issue_code}.pdf"
        part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
        msg.attach(part)

        try:
            proc = subprocess.Popen([msmtp_bin, "-t"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            stdout, stderr = proc.communicate(input=msg.as_bytes())
            if proc.returncode == 0:
                print(f"  [✓] Odesláno: {em}")
                existing_log.append({
                    "email": em,
                    "issue": issue_code,
                    "dispatched_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "status": "ok",
                    "pdf": os.path.basename(pdf_path)
                })
                success_count += 1
            else:
                err_msg = stderr.decode('utf-8', errors='ignore').strip()
                print(f"  [-] Chyba při odesílání na {em}: {err_msg}")
                existing_log.append({
                    "email": em,
                    "issue": issue_code,
                    "dispatched_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "status": "error",
                    "error": err_msg
                })
                fail_count += 1
        except Exception as e:
            print(f"  [-] Výjimka při volání msmtp pro {em}: {e}")
            fail_count += 1

    save_dispatches_log(log_path, existing_log)
    print(f"\n[✓] Distribuce dokončena. Úspěšně: {success_count}, Selhalo: {fail_count}.")

if __name__ == "__main__":
    main()

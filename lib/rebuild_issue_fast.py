#!/usr/bin/env python3
"""
Fast pure-Python rebuild of current issue HTML/MD/TXT (usable directly on boxC by approve.php).
"""
import os
import sys
import shutil

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

os.environ["KONZDAT_NO_PULL_APPROVED"] = "1"

from lib.generator import build_issue, parse_log_identity
from lib.renderer import render_markdown, render_html, render_ascii, render_latex
from datetime import datetime

def main():
    now_week = f"W{datetime.now().isocalendar()[1]}"
    issue_input = sys.argv[1] if len(sys.argv) > 1 else now_week
    log_code, legacy_code, year_code, year, week_num = parse_log_identity(issue_input)
    issue = build_issue(log_code)

    # Support both workstation layout (issues/Log_26_W48) and boxC web root layout (Log_26_W48)
    targets = []
    web_dir = os.path.join(REPO_ROOT, log_code)
    issues_sub = os.path.join(REPO_ROOT, "issues", log_code)
    if os.path.isdir(web_dir):
        targets.append(web_dir)
    if os.path.isdir(issues_sub) or not targets:
        os.makedirs(issues_sub, exist_ok=True)
        targets.append(issues_sub)

    # Maintain symlinks inside issues/
    for alias in [year_code, legacy_code, "current"]:
        alias_path = os.path.join(REPO_ROOT, "issues", alias)
        if os.path.islink(alias_path):
            try:
                os.unlink(alias_path)
            except Exception:
                pass
        if not os.path.exists(alias_path):
            try:
                os.symlink(log_code, alias_path)
            except Exception:
                pass

    # Maintain root symlink current
    root_current = os.path.join(REPO_ROOT, "current")
    if os.path.islink(root_current):
        try:
            os.unlink(root_current)
        except Exception:
            pass
    if not os.path.exists(root_current):
        try:
            os.symlink(f"issues/{log_code}", root_current)
        except Exception:
            pass

    for tdir in targets:
        md_path = os.path.join(tdir, "issue.md")
        html_path = os.path.join(tdir, "issue.html")
        idx_path = os.path.join(tdir, "index.html")
        txt_path = os.path.join(tdir, "issue.txt")
        tex_path = os.path.join(tdir, "issue.tex")
        render_markdown(issue, md_path)
        render_html(issue, html_path)
        shutil.copyfile(html_path, idx_path)
        render_ascii(issue, txt_path)
        render_latex(issue, tex_path)

        # Update root index.html / issue.html if this is the active issue
        shutil.copyfile(html_path, os.path.join(REPO_ROOT, "index.html"))
        shutil.copyfile(html_path, os.path.join(REPO_ROOT, "issue.html"))

    # If running in /home/kof/src/konzdat, sync to /var/www/html/konzdat
    var_www = "/var/www/html/konzdat"
    if REPO_ROOT != var_www and os.path.isdir(var_www):
        try:
            # Sync issue directory
            dest_issue = os.path.join(var_www, "issues", log_code)
            os.makedirs(dest_issue, exist_ok=True)
            for fname in ["index.html", "issue.html", "issue.md", "issue.txt", "issue.tex"]:
                src_f = os.path.join(issues_sub, fname)
                if os.path.exists(src_f):
                    shutil.copyfile(src_f, os.path.join(dest_issue, fname))
            shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(var_www, "index.html"))
            shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(var_www, "issue.html"))
        except Exception:
            pass

if __name__ == "__main__":
    main()

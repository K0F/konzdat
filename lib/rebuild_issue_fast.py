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

    # Support both workstation layout (issues/Log_26_W47) and boxC web root layout (Log_26_W47)
    targets = []
    web_dir = os.path.join(REPO_ROOT, log_code)
    issues_sub = os.path.join(REPO_ROOT, "issues", log_code)
    if os.path.isdir(web_dir):
        targets.append(web_dir)
    if os.path.isdir(issues_sub) or not targets:
        os.makedirs(issues_sub, exist_ok=True)
        targets.append(issues_sub)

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

if __name__ == "__main__":
    main()

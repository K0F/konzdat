#!/usr/bin/env python3
"""
Fast pure-Python rebuild of issue HTML/MD/TXT/TEX (usable on boxC by approve.php and samizdat CLI).

INVARIANTA HLAVNÍ STRANY:
Hlavní strana (index.html a odkaz current) VŽDY ukazuje MINULÉ (již vydané) číslo (např. Log_26_W47).
Články schválené do nadcházejícího čísla (např. Log_26_W48) se tisknou POUZE do draftu tohoto nadcházejícího čísla
(issues/Log_26_W48/) a na clanky/cislo.php, NIKDY na hlavní stranu, dokud nenastane oficiální uzávěrka/release!
"""
import os
import sys
import shutil
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

os.environ["KONZDAT_NO_PULL_APPROVED"] = "1"

from lib.generator import build_issue, parse_log_identity
from lib.renderer import render_markdown, render_html, render_ascii, render_latex


def get_published_issue_info():
    """
    Vrátí identitu naposledy vydaného čísla.
    Uzávěrka čísla je každý pátek v 16:00 CET.
    Před pátkem 16:00 CET je vydaným číslem PŘEDCHOZÍ týden (např. W47).
    Aktuální kalendářní týden (W48) je rozpracované/nadcházející číslo.
    """
    tz = ZoneInfo("Europe/Prague")
    now = datetime.now(tz)
    wday = now.isoweekday()  # 1 (Mon) - 7 (Sun)
    hour = now.hour

    if wday < 5 or (wday == 5 and hour < 16):
        pub_dt = now - timedelta(days=7)
    else:
        pub_dt = now

    week = pub_dt.isocalendar()[1]
    year = pub_dt.year % 100
    return {
        "week": week,
        "year": year,
        "tag": f"W{week}",
        "legacy_code": f"W{week}",
        "year_code": f"{pub_dt.year}_W{week}",
        "log_code": f"Log_{year:02d}_W{week:02d}"
    }


def main():
    force_publish = False
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    if "--publish" in flags or "--force-current" in flags:
        force_publish = True

    pub_info = get_published_issue_info()
    issue_input = args[0] if len(args) > 0 else pub_info["tag"]

    log_code, legacy_code, year_code, year, week_num = parse_log_identity(issue_input)
    is_published = (log_code == pub_info["log_code"]) or force_publish

    print(f"[*] Rebuilding issue: {log_code} (Target is published on main: {is_published})")
    issue = build_issue(log_code)

    # Support both workstation layout (issues/Log_26_WXX) and boxC web root layout (Log_26_WXX)
    targets = []
    web_dir = os.path.join(REPO_ROOT, log_code)
    issues_sub = os.path.join(REPO_ROOT, "issues", log_code)
    if os.path.isdir(web_dir):
        targets.append(web_dir)
    if os.path.isdir(issues_sub) or not targets:
        os.makedirs(issues_sub, exist_ok=True)
        targets.append(issues_sub)

    # Maintain aliases inside issues/
    for alias in [year_code, legacy_code]:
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

    # Pouze pokud se jedná o naposledy vydané číslo (nebo byl předán příznak --publish),
    # aktualizujeme hlavní stránku index.html a odkaz current!
    if is_published:
        # Maintain symlink issues/current
        issues_curr = os.path.join(REPO_ROOT, "issues", "current")
        if os.path.islink(issues_curr):
            try:
                os.unlink(issues_curr)
            except Exception:
                pass
        try:
            os.symlink(log_code, issues_curr)
        except Exception:
            pass

        # Maintain root symlink current
        root_current = os.path.join(REPO_ROOT, "current")
        if os.path.islink(root_current):
            try:
                os.unlink(root_current)
            except Exception:
                pass
        try:
            os.symlink(f"issues/{log_code}", root_current)
        except Exception:
            pass

        # Update root index.html / issue.html
        shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(REPO_ROOT, "index.html"))
        shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(REPO_ROOT, "issue.html"))

    # If running in /home/kof/src/konzdat, sync to /var/www/html/konzdat
    var_www = "/var/www/html/konzdat"
    if REPO_ROOT != var_www and os.path.isdir(var_www):
        try:
            dest_issue = os.path.join(var_www, "issues", log_code)
            os.makedirs(dest_issue, exist_ok=True)
            for fname in ["index.html", "issue.html", "issue.md", "issue.txt", "issue.tex"]:
                src_f = os.path.join(issues_sub, fname)
                if os.path.exists(src_f):
                    shutil.copyfile(src_f, os.path.join(dest_issue, fname))

            # Maintain alias symlinks on var_www
            for alias in [year_code, legacy_code]:
                v_alias = os.path.join(var_www, "issues", alias)
                if os.path.islink(v_alias):
                    try:
                        os.unlink(v_alias)
                    except Exception:
                        pass
                if not os.path.exists(v_alias):
                    try:
                        os.symlink(log_code, v_alias)
                    except Exception:
                        pass

            if is_published:
                v_curr = os.path.join(var_www, "issues", "current")
                if os.path.islink(v_curr):
                    try:
                        os.unlink(v_curr)
                    except Exception:
                        pass
                try:
                    os.symlink(log_code, v_curr)
                except Exception:
                    pass

                v_root_curr = os.path.join(var_www, "current")
                if os.path.islink(v_root_curr):
                    try:
                        os.unlink(v_root_curr)
                    except Exception:
                        pass
                try:
                    os.symlink(f"issues/{log_code}", v_root_curr)
                except Exception:
                    pass

                shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(var_www, "index.html"))
                shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(var_www, "issue.html"))
        except Exception:
            pass


if __name__ == "__main__":
    main()

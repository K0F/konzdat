#!/usr/bin/env python3
"""
Fast pure-Python rebuild of issue HTML/MD/TXT/TEX (usable on boxC by approve.php and samizdat CLI).

INVARIANTA HLAVNÍ STRANY & KALENDÁŘE:
- Jednotný kalendář napříč celou flotilou: POSIX %W (pondělí–neděle, první pondělí roku = W01).
- Uzávěrka čísla: každou neděli ve 20:00 CET (nové číslo se přirozeně otevírá v pondělí 00:00).
- Hlavní strana (index.html, current, latest.pdf) VŽDY ukazuje SOUČASNÉ (aktuální) číslo!
"""
import os
import sys
import shutil
import re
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
    Vrátí identitu SOUČASNÉHO čísla podle jednotného POSIX %W kalendáře (pondělí–neděle).
    Uzávěrka čísla je každou neděli ve 20:00 CET; hlavní strana vždy zobrazuje současné číslo.
    """
    tz = ZoneInfo("Europe/Prague")
    now = datetime.now(tz)
    pub_dt = now

    # POSIX %W, not ISO 8601 %V/isocalendar(): first Monday starts week 01.
    week = int(pub_dt.strftime("%W"))
    year = pub_dt.year % 100
    return {
        "week": week,
        "year": year,
        "tag": f"W{week}",
        "legacy_code": f"W{week}",
        "year_code": f"{pub_dt.year}_W{week}",
        "log_code": f"Log_{year:02d}_W{week:02d}"
    }


def maintain_root_issue_links(base_dir):
    """
    Zajišťuje, aby pro každé číslo v issues/ existoval platný symbolický odkaz
    v kořenovém adresáři i uvnitř issues/ (např. Log_26_W46, W46 -> issues/Log_26_W46).
    Tím se zabrání chybám 404 při proklikávání starších i současných čísel.
    """
    issues_d = os.path.join(base_dir, "issues")
    if not os.path.isdir(issues_d):
        return
    for item in os.listdir(issues_d):
        item_path = os.path.join(issues_d, item)
        if os.path.isdir(item_path) and re.match(r"^Log_\d{2}_W\d{2}$", item):
            log_code = item
            m = re.match(r"^Log_(\d{2})_W(\d{2})$", log_code)
            aliases = [log_code]
            if m:
                y = m.group(1)
                w = int(m.group(2))
                aliases.extend([f"W{w}", f"20{y}_W{w:02d}"])
            for al in aliases:
                # Link in base_dir -> issues/Log_26_WXX
                sym_path = os.path.join(base_dir, al)
                if os.path.islink(sym_path):
                    try:
                        os.unlink(sym_path)
                    except Exception:
                        pass
                if not os.path.exists(sym_path):
                    try:
                        os.symlink(f"issues/{log_code}", sym_path)
                    except Exception:
                        pass

                # Link inside issues/ -> Log_26_WXX
                if al != log_code:
                    i_sym = os.path.join(issues_d, al)
                    if os.path.islink(i_sym):
                        try:
                            os.unlink(i_sym)
                        except Exception:
                            pass
                    if not os.path.exists(i_sym):
                        try:
                            os.symlink(log_code, i_sym)
                        except Exception:
                            pass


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

    # Maintain root symlinks for all issues
    maintain_root_issue_links(REPO_ROOT)

    # Pouze pokud se jedná o naposledy vydané číslo (nebo byl předán příznak --publish),
    # aktualizujeme hlavní stránku index.html a odkaz current!
    if is_published:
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

        shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(REPO_ROOT, "index.html"))
        shutil.copyfile(os.path.join(issues_sub, "issue.html"), os.path.join(REPO_ROOT, "issue.html"))
        for root_link, target_name in [
            ("latest.pdf", f"issues/{log_code}/issue.pdf"),
            ("issue.pdf", f"issues/{log_code}/issue.pdf"),
            ("issue.md", f"issues/{log_code}/issue.md"),
            ("issue.txt", f"issues/{log_code}/issue.txt"),
        ]:
            lp = os.path.join(REPO_ROOT, root_link)
            if os.path.islink(lp):
                try:
                    os.unlink(lp)
                except Exception:
                    pass
            if not os.path.exists(lp):
                try:
                    os.symlink(target_name, lp)
                except Exception:
                    pass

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

            maintain_root_issue_links(var_www)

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
                for root_link, target_name in [
                    ("latest.pdf", f"issues/{log_code}/issue.pdf"),
                    ("issue.pdf", f"issues/{log_code}/issue.pdf"),
                    ("issue.md", f"issues/{log_code}/issue.md"),
                    ("issue.txt", f"issues/{log_code}/issue.txt"),
                ]:
                    lp = os.path.join(var_www, root_link)
                    if os.path.islink(lp):
                        try:
                            os.unlink(lp)
                        except Exception:
                            pass
                    if not os.path.exists(lp):
                        try:
                            os.symlink(target_name, lp)
                        except Exception:
                            pass
        except Exception:
            pass


if __name__ == "__main__":
    main()

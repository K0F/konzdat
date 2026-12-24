#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate Konzdat perex (clanky/00_*) from the local `dnes` journal.

Called before `lib/rebuild_all_clanky.py`. The `dnes` repository is the source
of truth; no old generated perex text is retained.
"""
from __future__ import annotations

import os
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lib.generator import parse_log_identity  # noqa: E402
from lib.renderer import latex_escape  # noqa: E402

SLUG = "00_sedmidenni_kronika_flotily_a_metabolismus_casu"
ART_DIR = REPO_ROOT / "clanky" / SLUG
DNES_DIR = Path(os.environ.get("DNES_DIR", Path.home() / "src" / "dnes"))
JOURNAL_PATH = DNES_DIR / "journal.md"

TITLE = "KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM"
SUBTITLE = "Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny"
ILLUSTRATION = "assets/plate_07_fleet_blueprint.png"
ILL_CAPTION = "Obr. 0: Topologie a metabolická matice flotily."

DAY_RE = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})\s*$")
ENTRY_RE = re.compile(r"^-\s+\[(\d{2}:\d{2})\]\s*(.+?)\s*$")

SIGNATURE = "--τέχνη & kof"


def cycle_bounds(issue_code: str | None) -> tuple[date, date, str]:
    default_code = f"W{int(datetime.now().strftime('%W'))}"
    log_code, _legacy, _year_code, year, week_num = parse_log_identity(issue_code or default_code)
    # Jednotný POSIX %W cyklus (pondělí -> neděle, uzávěrka každou neděli ve 20:00 CET).
    jan1 = date(year, 1, 1)
    # První pondělí roku začíná POSIX týden 01
    days_to_first_mon = (7 - jan1.weekday()) % 7
    first_mon = jan1 + timedelta(days=days_to_first_mon)
    if week_num <= 0:
        start = jan1
        end = first_mon - timedelta(days=1) if days_to_first_mon > 0 else jan1 + timedelta(days=6)
    else:
        start = first_mon + timedelta(days=(week_num - 1) * 7)
        end = start + timedelta(days=6)
    return start, end, log_code


def harvest_dnes(start: date, end: date, journal_path: Path = JOURNAL_PATH) -> list[dict[str, str]]:
    if not journal_path.exists():
        return []

    entries: list[dict[str, str]] = []
    current_day: date | None = None

    with journal_path.open("r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            day_match = DAY_RE.match(line)
            if day_match:
                try:
                    current_day = datetime.strptime(day_match.group(1), "%Y-%m-%d").date()
                except ValueError:
                    current_day = None
                continue

            if current_day is None or not (start <= current_day <= end):
                continue

            entry_match = ENTRY_RE.match(line)
            if entry_match:
                entries.append(
                    {
                        "day": current_day.isoformat(),
                        "time": entry_match.group(1),
                        "text": entry_match.group(2).strip(),
                    }
                )

    return entries


def grouped_by_day(entries: list[dict[str, str]]) -> list[tuple[str, list[dict[str, str]]]]:
    groups: dict[str, list[dict[str, str]]] = {}
    for entry in entries:
        groups.setdefault(entry["day"], []).append(entry)
    return sorted(groups.items())


def markdown_body(entries: list[dict[str, str]], start: date, end: date, log_code: str) -> str:
    lines: list[str] = []
    lines.append(f"Období: **{start.isoformat()}–{end.isoformat()}** | číslo **{log_code}**.")
    lines.append("")
    lines.append("Zdrojem perexu je `~/src/dnes/journal.md`; stará generated perex verze se nepřepisuje shora zpaměti.")
    lines.append("")

    if not entries:
        lines.append("V repozitáři `dnes` nejsou pro toto období žádné záznamy.")
    else:
        for day, day_entries in grouped_by_day(entries):
            lines.append(f"### {day}")
            lines.append("")
            for entry in day_entries:
                lines.append(f"- **[{entry['time']}]** {entry['text']}")
            lines.append("")

    lines.append(SIGNATURE)
    return "\n".join(lines).strip() + "\n"


def latex_body(entries: list[dict[str, str]], start: date, end: date, log_code: str) -> str:
    out: list[str] = []
    intro = (
        f"Období: {start.isoformat()}--{end.isoformat()} | číslo {log_code}. "
        "Zdrojem perexu je repozitář dnes, zejména soubor journal.md."
    )
    out.append(latex_escape(intro))
    out.append(r"\vspace{4pt}")

    if not entries:
        out.append(r"\textit{" + latex_escape("V repozitáři dnes nejsou pro toto období žádné záznamy.") + r"}")
    else:
        for day, day_entries in grouped_by_day(entries):
            out.append(r"\section*{" + latex_escape(day) + r"}")
            for entry in day_entries:
                label = f"[{entry['time']}]"
                out.append(
                    r"\textbf{" + latex_escape(label) + r"} "
                    + latex_escape(entry["text"])
                    + r"\par\vspace{3pt}"
                )

    return "\n".join(out)


def render_tex(entries: list[dict[str, str]], start: date, end: date, log_code: str) -> str:
    title_tex = latex_escape(TITLE)
    subtitle_tex = latex_escape(SUBTITLE)
    log_code_tex = latex_escape(log_code)
    signature_tex = SIGNATURE.replace("&", r"\&")
    body = latex_body(entries, start, end, log_code)

    return rf"""\documentclass[a4paper,9pt]{{article}}
\usepackage[a4paper,top=14mm,bottom=15mm,left=12mm,right=12mm,headheight=12pt,headsep=4mm,footskip=7mm]{{geometry}}
\usepackage{{fontspec}}
\defaultfontfeatures{{Kerning=On,Ligatures=TeX}}
\setmainfont{{IBM Plex Serif}}[Scale=0.92]
\setsansfont{{IBM Plex Sans}}[Scale=0.90]
\setmonofont{{IBM Plex Mono}}[Scale=0.82]
\newfontfamily\headfont[Path=../../assets/fonts/,BoldFont={{UniversLTStd-Bold.otf}},ItalicFont={{UniversLTStd-Obl.otf}},Scale=0.95]{{UniversLTStd.otf}}
\usepackage{{multicol}}
\setlength{{\columnsep}}{{18pt}}
\usepackage{{microtype}}
\usepackage{{xcolor}}
\definecolor{{cerstvy}}{{RGB}}{{0,77,64}}
\definecolor{{tretinas}}{{RGB}}{{90,90,90}}
\usepackage{{graphicx}}
\usepackage{{fancyhdr}}
\usepackage{{titlesec}}
\titleformat{{\section}}{{\large\headfont\bfseries}}{{}}{{0pt}}{{}}
\titlespacing*{{\section}}{{0pt}}{{8pt}}{{3pt}}
\providecommand{{\foliofont}}{{\ttfamily}}
\pagestyle{{fancy}}
\fancyhf{{}}
\fancyhead[L]{{\footnotesize\sffamily\textbf{{THE OBSERVATOŘ KONZDAT}} $\cdot$ {log_code_tex}}}
\fancyhead[R]{{\footnotesize\sffamily\textit{{Perex \& Sedmidenní kronika flotily}}}}
\fancyfoot[C]{{\footnotesize\sffamily\thepage}}
\renewcommand{{\headrulewidth}}{{0.4pt}}
\begin{{document}}
\noindent{{\LARGE\headfont\bfseries {title_tex}}}\\[3pt]
\noindent{{\small\textit{{{subtitle_tex}}}}}\\[6pt]
\noindent\rule{{\linewidth}}{{1pt}}\\[6pt]
\begin{{multicols}}{{2}}
{body}
\vspace{{6pt}}
\hfill{{\footnotesize\textbf{{{signature_tex}}}}}
\end{{multicols}}
\end{{document}}
"""


def render_markdown(entries: list[dict[str, str]], start: date, end: date, log_code: str) -> str:
    header = (
        f"# PEREX. {TITLE}\n"
        f"> *{SUBTITLE}*  \n"
        f"> **The Observatoř Konzdat** | Perex z repozitáře dnes | {end.isoformat()} ({log_code})\n\n"
        f"![{ILL_CAPTION}](../../{ILLUSTRATION})\n\n"
        "---\n\n"
    )
    return header + markdown_body(entries, start, end, log_code)


def refresh_perex(issue_code: str | None = None) -> list[dict[str, str]]:
    start, end, log_code = cycle_bounds(issue_code)
    entries = harvest_dnes(start, end)

    ART_DIR.mkdir(parents=True, exist_ok=True)
    (ART_DIR / "clanek.md").write_text(render_markdown(entries, start, end, log_code), encoding="utf-8")
    (ART_DIR / "clanek.tex").write_text(render_tex(entries, start, end, log_code), encoding="utf-8")
    return entries


def main() -> int:
    issue = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ISSUE", "W49")
    entries = refresh_perex(issue)
    print(f"[+] Perex obnoven z {JOURNAL_PATH}: {len(entries)} záznamů z dnes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

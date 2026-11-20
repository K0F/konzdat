#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds complete standalone formats (.tex, .pdf, .html, .txt) for Tract XXIII:
"ZÁZRAK V MLÝNSKÉ KAVÁRNĚ: ČLOVĚK, KTERÝ ZACHRÁNIL VÍRU V LIDSTVÍ, KDYŽ OTEC UMÍRAL POD TÍHOU SOUDU A ZPACKANÉHO PROJEKTU"
Follows the exact typography and brutalist style of The Observatoř Konzdat.
"""

import os
import re
import subprocess
import shutil

KONZDAT_ROOT = "/home/kof/src/konzdat"
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")

def run_vlna_tex(text):
    try:
        cmd = ["vlna", "-s", "-f", "-l", "-m", "-n", "-v", "KkSsVvZzOoUuAaIi"]
        res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
        return res.stdout.decode("utf-8")
    except Exception:
        return text

def run_vlna_html(text):
    try:
        cmd = ["vlna", "-s", "-f", "-w", "-v", "KkSsVvZzOoUuAaIi"]
        res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
        out = res.stdout.decode("utf-8")
        return out.replace("~", "&nbsp;")
    except Exception:
        return text

ARTICLE = {
    "slug": "23_zazrak_v_mlynske_kavarne_advokat_a_otcuv_soud",
    "num": "XXIII",
    "title": "ZÁZRAK V MLÝNSKÉ KAVÁRNĚ: ČLOVĚK, KTERÝ ZACHRÁNIL VÍRU V LIDSTVÍ, KDYŽ OTEC UMÍRAL POD TÍHOU SOUDU A ZPACKANÉHO PROJEKTU",
    "subtitle": "O náhodném setkání na Kampě u piva, aroganci autorizovaného architekta s razítkem ČKA, soukolí justice, které drtí nevinné, těle zhrouceném na jednotce intenzivní péče a nezištném advokátovi, který z vlastní kapsy hradí spravedlnost, na niž už nezbyly peníze",
    "rubric": "SOCIÁLNÍ REALITA, SOLIDARITA, PRÁVNÍ OČISTEC & DŮVĚRA V ČLOVĚKA",
    "ill": "assets/plate_w45_06_malostranske_noc.png",
    "caption": "Obr. 23: Noční Malá Strana, Kampa a šero Mlýnské kavárny u Čertovky. Místo, kde se uprostřed chladné pražské noci protnuly dvě zdánlivě nesouvisející lidské trajektorie."
}

def escape_tex(text):
    t = text.replace("\\", "\\textbackslash{}")
    t = t.replace("&", "\\&")
    t = t.replace("%", "\\%")
    t = t.replace("$", "\\$")
    t = t.replace("#", "\\#")
    t = t.replace("_", "\\_")
    t = t.replace("{", "\\{")
    t = t.replace("}", "\\}")
    t = t.replace("~", "\\textasciitilde{}")
    t = t.replace("^", "\\textasciicircum{}")
    return t

def generate_latex(art, md_content):
    lines = md_content.splitlines()
    body_lines = []
    skip_header = True

    for line in lines:
        if skip_header:
            if line.startswith("!["):
                skip_header = False
            continue

        if line.startswith("### "):
            sec_title = line[4:].strip()
            body_lines.append(f"\n\\vspace{{4pt}}\\noindent\\textbf{{{sec_title}}}\\\\[2pt]")
        elif line.startswith("## "):
            sec_title = line[3:].strip()
            body_lines.append(f"\n\\vspace{{5pt}}\\noindent\\textbf{{\\large {sec_title}}}\\\\[3pt]")
        elif line.startswith("---"):
            body_lines.append("\\par\\vspace{3pt}\\hrule height 0.4pt\\vspace{3pt}\\par")
        elif line.strip() == "":
            body_lines.append("\\par")
        elif line.startswith(">"):
            quote_text = line.lstrip("> *").rstrip("* ")
            body_lines.append(f"\\begin{{quote}}\\small\\itshape {quote_text}\\end{{quote}}")
        else:
            txt = line
            # Italic and bold markdown
            txt = re.sub(r"\*\*(.*?)\*\*", r"\\textbf{\1}", txt)
            txt = re.sub(r"\*(.*?)\*", r"\\textit{\1}", txt)
            body_lines.append(txt)

    body_raw = "\n".join(body_lines)
    body = run_vlna_tex(body_raw)

    ill_path = os.path.join(KONZDAT_ROOT, art["ill"])
    ill_rel = os.path.relpath(ill_path, os.path.join(CLANKY_ROOT, art["slug"])).replace("\\", "/")
    cap_escaped = run_vlna_tex(art["caption"])

    tex = f"""\\documentclass[a4paper,8pt]{{extarticle}}
\\usepackage[a4paper,top=11mm,bottom=11mm,left=11mm,right=11mm,headheight=11pt,headsep=3mm,footskip=6mm]{{geometry}}
\\usepackage{{fontspec}}
\\defaultfontfeatures{{Kerning=On,Ligatures=TeX}}

\\setmainfont{{Linux Libertine O}}[
  Path=/usr/share/texmf-dist/fonts/opentype/public/libertine/,
  Extension=.otf,
  UprightFont=LinLibertine_R,
  BoldFont=LinLibertine_RB,
  ItalicFont=LinLibertine_RI,
  BoldItalicFont=LinLibertine_RBI,
  Ligatures={{Common,Discretionary,Historic}},
  RawFeature={{+hlig,+dlig}}
]
\\setmonofont{{IBM Plex Mono}}[Scale=0.80]
\\newfontfamily\\headfont{{IBM Plex Mono}}[BoldFont={{IBM Plex Mono Bold}}]
\\newfontfamily\\foliofont{{IBM Plex Mono}}

\\usepackage{{amsmath}}
\\usepackage{{amssymb}}
\\usepackage{{multicol}}
\\usepackage{{graphicx}}
\\usepackage{{xcolor}}
\\definecolor{{tretinas}}{{gray}}{{0.20}}
\\definecolor{{devitinab}}{{gray}}{{0.93}}
\\usepackage{{fancyhdr}}
\\usepackage{{microtype}}

\\sloppy
\\emergencystretch=3.5em
\\tolerance=3000
\\hbadness=3000
\\setlength{{\\columnsep}}{{14pt}}
\\setlength{{\\columnseprule}}{{0.8pt}}
\\setlength{{\\parindent}}{{0pt}}
\\setlength{{\\parskip}}{{2.5pt}}

\\pagestyle{{fancy}}
\\fancyhf{{}}
\\renewcommand{{\\headrulewidth}}{{1.0pt}}
\\renewcommand{{\\footrulewidth}}{{1.0pt}}
\\fancyhead[L]{{\\scriptsize\\foliofont\\textbf{{THE OBSERVATOŘ KONZDAT // TRAKTÁT {art['num']}}}}}
\\fancyhead[R]{{\\scriptsize\\foliofont\\textbf{{BRUTALIST ARCHIVE | PRAHA — MALÁ STRANA 2026}}}}
\\fancyfoot[L]{{\\scriptsize\\foliofont\\textbf{{COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT}}}}
\\fancyfoot[R]{{\\scriptsize\\foliofont\\textbf{{BROTHER DCP-J4120DW 600DPI | STRANA \\thepage}}}}

\\begin{{document}}
\\pagecolor{{devitinab}}
\\color{{tretinas}}

\\begin{{center}}
{{\\color{{tretinas}}\\hrule height 1.5pt}}\\vspace{{3pt}}\\par
{{\\normalsize \\headfont \\textbf{{THE OBSERVATOŘ KONZDAT // ČLÁNEK {art['num']}}}}}\\par\\vspace{{1pt}}
{{\\Large \\headfont \\textbf{{{art['title']}}}}}\\par\\vspace{{2pt}}
{{\\scriptsize\\foliofont \\textbf{{{art['subtitle']}}}}}\\par\\vspace{{2pt}}
{{\\color{{tretinas}}\\hrule height 0.8pt}}\\vspace{{2pt}}\\par
{{\\scriptsize\\foliofont \\textbf{{DATUM: 20. LISTOPADU 2026 | {art['rubric']} | AUTOR: KOF \\& TÉCHNÉ}}}}\\par\\vspace{{2pt}}
{{\\color{{tretinas}}\\hrule height 1.5pt}}
\\end{{center}}

\\vspace{{2pt}}

\\begin{{multicols}}{{2}}
\\begin{{center}}
\\includegraphics[width=0.94\\linewidth]{{{ill_rel}}}\\\\[2pt]
{{\\scriptsize\\foliofont {cap_escaped}}}
\\end{{center}}\\vspace{{4pt}}

{body}

\\end{{multicols}}

\\end{{document}}
"""
    return tex

def markdown_to_html(art, md_content):
    lines = md_content.splitlines()
    body_html = []
    skip = True

    for line in lines:
        if skip:
            if line.startswith("!["):
                skip = False
            continue

        if line.startswith("### "):
            body_html.append(f'<h3>{run_vlna_html(line[4:].strip())}</h3>')
        elif line.startswith("## "):
            body_html.append(f'<h2>{run_vlna_html(line[3:].strip())}</h2>')
        elif line.startswith("---"):
            body_html.append('<hr style="border: none; border-top: 1px solid #777; margin: 12px 0;">')
        elif line.startswith(">"):
            body_html.append(f'<blockquote style="border-left: 2px solid #333; margin: 8px 0; padding-left: 10px; font-style: italic;">{run_vlna_html(line.lstrip("> *").rstrip("* "))}</blockquote>')
        elif line.strip() == "":
            continue
        else:
            txt = line
            txt = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", txt)
            txt = re.sub(r"\*(.*?)\*", r"<em>\1</em>", txt)
            body_html.append(f'<p>{run_vlna_html(txt)}</p>')

    body_joined = "\n".join(body_html)

    html = f"""<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>THE OBSERVATOŘ KONZDAT // {art['num']}. {art['title']}</title>
    <style>
        body {{
            background: #ededed;
            color: #333333;
            font-family: "Linux Libertine O", "Times New Roman", serif;
            font-size: 9.5pt;
            line-height: 1.35;
            margin: 0;
            padding: 18px 24px;
        }}
        .top-nav {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            border-bottom: 1.5px solid #333;
            padding-bottom: 4px;
            margin-bottom: 12px;
            display: flex;
            justify-content: space-between;
        }}
        .top-nav a {{ color: #333; text-decoration: none; font-weight: bold; }}
        header {{
            text-align: center;
            border-bottom: 1.5px solid #333;
            padding-bottom: 8px;
            margin-bottom: 14px;
        }}
        h1 {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 13pt;
            margin: 4px 0 2px 0;
            letter-spacing: -0.3px;
        }}
        .subtitle {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            font-weight: bold;
            margin: 4px auto;
            max-width: 850px;
        }}
        .meta-line {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 7.5pt;
            border-top: 1px solid #666;
            padding-top: 4px;
            margin-top: 6px;
        }}
        .content-cols {{
            column-count: 2;
            column-gap: 20px;
            column-rule: 0.8pt solid #333;
            text-align: justify;
        }}
        p {{ margin: 0 0 6px 0; text-indent: 0; }}
        h2, h3 {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 9.5pt;
            margin: 10px 0 4px 0;
            border-bottom: 0.5px solid #999;
            break-after: avoid;
        }}
        .ill-box {{
            text-align: center;
            margin-bottom: 10px;
            break-inside: avoid;
        }}
        .ill-box img {{
            width: 100%;
            border: 0.8pt solid #333;
        }}
        .caption {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 7pt;
            color: #555;
            margin-top: 3px;
            text-align: justify;
        }}
        footer {{
            border-top: 1.5px solid #333;
            margin-top: 16px;
            padding-top: 6px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 7.5pt;
            display: flex;
            justify-content: space-between;
        }}
    </style>
</head>
<body>
    <div class="top-nav">
        <span>THE OBSERVATOŘ KONZDAT // TÝDENÍK Z PERIFERIE VINOHRAD</span>
        <span><a href="../index.html">← ZPĚT DO KANONICKÉHO ARCHIVU</a></span>
    </div>

    <header>
        <div style="font-family: 'IBM Plex Mono', monospace; font-size: 8pt; font-weight: bold; margin-bottom: 2px;">
            THE OBSERVATOŘ KONZDAT // ČLÁNEK {art['num']}
        </div>
        <h1>{art['title']}</h1>
        <div class="subtitle">{art['subtitle']}</div>
        <div class="meta-line">DATUM: 20. LISTOPADU 2026 | {art['rubric']} | AUTOR: KOF &amp; TÉCHNÉ</div>
    </header>

    <div class="content-cols">
        <div class="ill-box">
            <img src="../../{art['ill']}" alt="Ilustrace">
            <div class="caption">{art['caption']}</div>
        </div>
        {body_joined}
    </div>

    <footer>
        COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT // --τέχνη &amp; kof
    </footer>
</body>
</html>
"""
    return html

def markdown_to_txt(art, md_content):
    lines = md_content.splitlines()
    txt_lines = []
    sep = "=" * 76
    subsep = "-" * 76
    txt_lines.append(sep)
    txt_lines.append(f"THE OBSERVATOŘ KONZDAT // ČLÁNEK {art['num']}")
    txt_lines.append(art['title'])
    txt_lines.append(subsep)
    txt_lines.append(art['subtitle'])
    txt_lines.append(f"DATUM: 20. LISTOPADU 2026 | {art['rubric']} | AUTOR: KOF & TÉCHNÉ")
    txt_lines.append(sep)
    txt_lines.append("")

    skip = True
    for line in lines:
        if skip:
            if line.startswith("!["):
                skip = False
            continue
        txt_lines.append(line)

    return "\n".join(txt_lines)

def build():
    art = ARTICLE
    art_dir = os.path.join(CLANKY_ROOT, art["slug"])
    os.makedirs(art_dir, exist_ok=True)
    md_path = os.path.join(art_dir, "clanek.md")

    with open(md_path, "r", encoding="utf-8") as f:
        md_content = f.read()

    # 1. Write clanek.tex
    tex_path = os.path.join(art_dir, "clanek.tex")
    tex_content = generate_latex(art, md_content)
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"[OK] Wrote {tex_path}")

    # 2. Write clanek.html & index.html
    html_content = markdown_to_html(art, md_content)
    html_path = os.path.join(art_dir, "clanek.html")
    idx_path = os.path.join(art_dir, "index.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Wrote {html_path} and index.html")

    # 3. Write clanek.txt
    txt_content = markdown_to_txt(art, md_content)
    txt_path = os.path.join(art_dir, "clanek.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(txt_content)
    print(f"[OK] Wrote {txt_path}")

    # 4. Compile XeLaTeX -> PDF
    cmd = ["xelatex", "-interaction=nonstopmode", "clanek.tex"]
    res = subprocess.run(cmd, cwd=art_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    pdf_path = os.path.join(art_dir, "clanek.pdf")
    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
        print(f"[OK] Compiled PDF: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
    else:
        print(f"[ERR] XeLaTeX failed for {art['slug']}: rc={res.returncode}")
        log_path = os.path.join(art_dir, "clanek.log")
        if os.path.exists(log_path):
            with open(log_path, "r", errors="ignore") as lf:
                lines = lf.readlines()[-30:]
                print("".join(lines))

if __name__ == "__main__":
    build()

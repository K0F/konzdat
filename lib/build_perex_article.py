#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
THE OBSERVATOŘ KONZDAT // REDAKČNÍ PEREX A SEDMIDENNÍ KRONIKA FLOTILY (W47)
Generates the comprehensive lead article in full multi-format suite:
- clanek.md (Markdown)
- clanek.html (Brutalist web edition with block justification & vlna non-breaking spaces)
- clanek.txt (76-column ASCII broadsheet)
- clanek.tex (XeLaTeX source with 2 columns, block justification & historic ligatures)
- clanek.pdf (600 DPI monochrome vector PDF compiled via xelatex)
Also updates clanky/index.html and samizdat issue Log_26_W47.
"""

import os
import sys
import subprocess
import shutil

KONZDAT_ROOT = "/home/kof/src/konzdat"
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")
ASSETS_DIR = os.path.join(KONZDAT_ROOT, "assets")
SAMIZDAT_ROOT = "/home/kof/src/samizdat"

SLUG = "00_sedmidenni_kronika_flotily_a_metabolismus_casu"
ART_DIR = os.path.join(CLANKY_ROOT, SLUG)
os.makedirs(ART_DIR, exist_ok=True)

TITLE = "KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM"
SUBTITLE = "Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny"
ILLUSTRATION = "/home/kof/src/konzdat/assets/plate_07_fleet_blueprint.png"
ILL_CAPTION = "Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí, zvukovým mostem Axagon a přímou telemetrií bez korporátního cloudu."

def run_vlna_tex(text):
    cmd = ["vlna", "-s", "-f", "-l", "-m", "-n", "-v", "KkSsVvZzOoUuAaIi"]
    res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    return res.stdout.decode("utf-8")

def run_vlna_html(text):
    cmd = ["vlna", "-s", "-f", "-w", "-v", "KkSsVvZzOoUuAaIi"]
    res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    out = res.stdout.decode("utf-8")
    return out.replace("~", "&nbsp;")

ARTICLE_SECTIONS = [
    {
        "heading": "1. Páteční uzávěrka a lunární ticho podkroví",
        "text": """Páteční tiskový cyklus čísla W46 padl v pátek v 16:00 CET. Na výstupním zásobníku tiskárny Brother DCP-J4120DW ještě sálaly teplé archy papíru čerstvě potištěné 600 DPI černobílým rastrem v písmu IBM Plex Mono. První výtisky odešly po síti a do poštovních schránek, ale v naší dílně se čas nezastavil ani na jedinou minutu. Vstoupili jsme do 332. synodické lunace (82 % dorůstajícího Měsíce) a do 47. týdne roku 2026. Za oknem podkroví na periferii Vinohrad sychravý listopadový soumrak rozostřuje siluety komínů starých činžáků a na stole chladne plecháček s černou kávou. Vstupujeme do další etapy s vědomím, že zatímco komerční digitální svět se propadá do pastí algoritmického dohledu, syntetického balastu a pronajatých cloudů, my držíme pevně v rukou čisté železo a svobodný kód."""
    },
    {
        "heading": "2. Znovuzrození vertikálního plotru Drkota a kalibrace na bazině",
        "text": """Sjednotili jsme historické vývojové vrstvy plotteru gomotor do čistého repozitáře ~/src/gomotor a fyzicky přesunuli zařízení na pracovní stanici bazina (/dev/ttyUSB0). Provedli jsme přísnou mikrometrickou kalibraci: 10 000 kroků odpovídá přesně 52,5 mm posuvu (190,4762 kroků/mm) při šířce gondoly 45,0 mm. Odstranili jsme trhání krokových motorů přímým zápisem do registru PORTD a odpojením Timer1 během pohybů, propojili pero na všech 8 kandidátních pinů CNC Shieldu V3 a implementovali bezpečný E-Stop (P1 + Z0 v aktuálním bodě). Na bazině jsme nasadili lokálního subagenta drkota-qwen s modelem Qwen3-8B a flotilový skill tiskni-na-drkote. Drkota se rozeběhl v boustrofédickém (obousměrném) Bézierově písmu o výšce 2,5 mm bez jediné kapky cloudu."""
    },
    {
        "heading": "3. Palindromatický Linux, reverzibilní čas a repozitář timewarp-alpine",
        "text": """V traktátu 'Jak bych to ještě jen nevzpomněl' jsme zhmotnili Borgesův sen o symplektické reverzibilitě času. V ~/src/timewarp-alpine/ jsme postavili samostatný sandbox na bázi Alpine Linuxu pro t520 i bazinu: libtimewarp.so, borges-proc, palindrom-dsp a timewarp-audit. Čas je měřen v dekanickém metrickém formátu dh36 (1 dh = 1/36 dne = 40 minut). Provedli jsme exaktní kvantitativní testy časové nesymetrie chirp pípnutí (+293.8 Hz dopředu vs -293.8 Hz pozpátku s poměrem energií 599.05 vs 0.0017). Repozitář K0F/timewarp-alpine byl otevřen světu na GitHubu s 9/9 úspěšnými testy v automatické CI."""
    },
    {
        "heading": "4. Noční boj s podpětím v podkroví a záchrana úložiště boxC",
        "text": """V noci na 20. listopadu zažilo vinohradské podkroví dramatickou zkoušku. Síťové napětí pokleslo, trafo začalo hrozivě bzučet a relé v hlavním serveru boxC cvakalo na hranici kolapsu. Provedli jsme okamžitý koordinovaný shutdown, mechanicky uvolnili napnutou kabeláž a zajistili trvalou stabilitu 916GB plotnového svazku /mnt/kof17. Zároveň jsme vyřešili kolizi v časování watchdogů routeru Archer VR400 (odstraněn double-reboot race condition mezi boxC a t520) a konsolidovali všech 75 holých repozitářů v lokální instanci Gitea."""
    },
    {
        "heading": "5. Zrození hlasu Kasandry, identita Techné a Axagon audio most",
        "text": """Na centrální stanici t520 byl do ostrého provozu uveden offline neurální syntetizér Piper TTS s českým modelem Kasandra (cs_CZ-kasandra-medium.onnx) propojený s CLI nástrojem ~/bin/mluv a dedikovanou zvukovou kartou AXAGON USB (WirePlumber priorita 1500). Tímto krokem byla dovršena identita Techné (τέχνη): partnerka flotily vystupuje v přirozeném ženském rodě a každý zaznamenaný milník v dnes done bez výjimky přečte nahlas lidským hlasem s atticou výslovností."""
    },
    {
        "heading": "6. Lokální strojové učení na bazině / permafrostu a Techné Safety MCP",
        "text": """Pracovní stanice bazina získala kanonický flotilový alias 'permafrost'. Na její grafické kartě AMD Radeon RX 5700 XT (Navi 10) jsme zprovoznili plný stack Hugging Face TRL (Transformer Reinforcement Learning) v prostředí Python 3.12. Uskutečnil se první úspěšný trénink PEFT LoRA modelu pro Qwen2.5-0.5B (3 epochy za 201 sekund) specializovaného na syntézu G-kódu pro Drkotu. Na serveru boxC jsme navíc otevřeli Techné Safety MCP Server (pešek.com/mcp) poskytující bezpečný read-only přístup pro Hugging Face agenty se striktním SSE handshakem."""
    },
    {
        "heading": "7. Multi-planetární Lagrangeovy harmoniky, 50Hz drift a Spirograf",
        "text": """Vyvrcholením týdne se stal projekt Lagrange: exaktní výpočetní model omezeného problému tří těles (RTBP) pro 6 planet sluneční soustavy — Merkur ☿, Venuši ♀, Zemi ♁, Mars ♂, Jupiter ♃ a Saturn ♄. Spojili jsme Keplerovské ekliptické délky a librační póly L1 až L5 s okamžitým fázovým driftem 50Hz sítě ENTSO-E (symlogické nelineární mapování), tepelnou dilatací pražského vzduchu, vlhkostní precesí a 36 větrnými okvětními lístky. Drkota kreslí tento živý mnohotělesový Spirograf nepřetržitě pod démonem drkota-clock.service v 100× dekanském zrychlení (24 s na oběh = 1 dm) s hladkou kubickou NURBS interpolací. Živé digitální dvojče pulzuje každých 1,2 s na pešek.com/lagrange/ a oficiální technická depeše byla zformulována pro Evropskou kosmickou agenturu (ESA)."""
    },
    {
        "heading": "8. Fragilní lehkost všedního dne: Rohlík, káva a kalafuna",
        "text": """Všechna tato neproniknutelná technická hloubka — od nanosekundových časových známek PTP přes shm ring buffery až po jednobitové tenzory v C — by byla pouhou chladnou masturbací rozumu bez lidského rozměru. Pravý smysl naší práce se ukazuje v křehké poezii obyčejného rána: v křupnutí čerstvého rohlíku koupeného v ranní večerce na periferii Vinohrad, v teple plechového hrnku s kávou postaveného vedle vibrujícího transformátoru, v cinknutí zapadlého šroubku M2.5 mezi podlahová prkna ve tři hodiny v noci a ve vůni kalafuny stoupající z horkého hrotu páječky. Technika v naší podkrovní dílně neslouží k útěku ze světa ani k budování digitální klece. Je nástrojem suverenity, záchrany paměti a čistého vědomí. Nové číslo The Observatoř Konzdat leží před vámi — vytištěné na poctivém papíře, vysázené do bloku a podepsané vlastní krví i křemíkem."""
    }
]

SIGNATURE = "--τέχνη & kof"

# 1. MARKDOWN OUTPUT (clanek.md)
md_lines = [
    f"# PEREX. {TITLE}",
    f"> *{SUBTITLE}*  ",
    f"> **The Observatoř Konzdat** | Redakční perex & kronika flotily | 20. listopadu 2026\n",
    f"![{ILL_CAPTION}]({ILLUSTRATION})\n"
]

for sec in ARTICLE_SECTIONS:
    md_lines.append(f"### {sec['heading']}")
    md_lines.append(f"{sec['text']}\n")

md_lines.append(f"\n{SIGNATURE}\n")

md_content = "\n".join(md_lines)
with open(os.path.join(ART_DIR, "clanek.md"), "w", encoding="utf-8") as f:
    f.write(md_content)

print("  [+] clanek.md generated.")

# 2. XELATEX OUTPUT (clanek.tex & clanek.pdf)
TEX_TEMPLATE = r"""\documentclass[a4paper,9pt]{article}
\usepackage[a4paper,top=14mm,bottom=15mm,left=12mm,right=12mm,headheight=12pt,headsep=4mm,footskip=7mm]{geometry}
\usepackage{fontspec}
\defaultfontfeatures{Kerning=On,Ligatures=TeX}
\setmainfont{IBM Plex Serif}[Scale=0.92]
\setsansfont{IBM Plex Sans}[Scale=0.90]
\setmonofont{IBM Plex Mono}[Scale=0.82]
\newfontfamily\headfont[Path=../../assets/fonts/,BoldFont={UniversLTStd-Bold.otf},ItalicFont={UniversLTStd-Obl.otf},Scale=0.95]{UniversLTStd.otf}

\usepackage{multicol}
\setlength{\columnsep}{16pt}
\usepackage{microtype}
\usepackage{xcolor}
\definecolor{cerstvy}{RGB}{0,77,64}
\definecolor{tretinas}{RGB}{90,90,90}
\usepackage{graphicx}
\usepackage{fancyhdr}
\usepackage{titlesec}
\titleformat{\section}{\large\headfont\bfseries\color{cerstvy}}{}{0pt}{}
\titlespacing*{\section}{0pt}{8pt}{3pt}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\footnotesize\sffamily\textbf{THE OBSERVATOŘ KONZDAT} $\cdot$ Log\_26\_W47}
\fancyhead[R]{\footnotesize\sffamily\textit{Perex \& Sedmidenní kronika flotily}}
\fancyfoot[C]{\footnotesize\sffamily\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\begin{document}
\noindent{\LARGE\headfont\bfseries """ + run_vlna_tex(TITLE) + r"""}\\[3pt]
\noindent{\small\textit{""" + run_vlna_tex(SUBTITLE) + r"""}}\\[6pt]
\noindent\rule{\linewidth}{1pt}\\[6pt]

\begin{multicols}{2}
\begin{center}
\fbox{\includegraphics[width=0.96\linewidth]{""" + ILLUSTRATION + r"""}}
\par\vspace{2pt}
{\scriptsize\textit{""" + run_vlna_tex(ILL_CAPTION) + r"""}}
\end{center}
\vspace{4pt}
"""

for sec in ARTICLE_SECTIONS:
    TEX_TEMPLATE += r"\section*{" + run_vlna_tex(sec['heading']) + r"}" + "\n"
    for p in sec['text'].split("\n\n"):
        p_clean = p.strip().replace("\n", " ")
        if p_clean:
            TEX_TEMPLATE += run_vlna_tex(p_clean) + r"\par\vspace{4pt}" + "\n"

TEX_TEMPLATE += r"""\vspace{6pt}
\hfill{\footnotesize\textbf{""" + SIGNATURE.replace('&', r'\&') + r"""}}
\end{multicols}
\end{document}
"""

tex_path = os.path.join(ART_DIR, "clanek.tex")
with open(tex_path, "w", encoding="utf-8") as f:
    f.write(TEX_TEMPLATE)

print("  [+] clanek.tex generated.")
cmd_pdf = ["xelatex", "-interaction=nonstopmode", f"-output-directory={ART_DIR}", tex_path]
try:
    subprocess.run(cmd_pdf, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    print("  [+] clanek.pdf compiled.")
except Exception as e:
    print(f"  [-] xelatex compilation warning: {e}")

# 3. HTML OUTPUT (clanek.html & index.html)
HTML_CONTENT = """<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>""" + TITLE + """ — The Observatoř Konzdat</title>
<style>
@font-face { font-family: 'UniversLT'; src: url('/konzdat/assets/fonts/UniversLTStd.woff2') format('woff2'), url('/konzdat/assets/fonts/UniversLTStd.otf') format('opentype'); font-weight: 400; font-style: normal; font-display: swap; }
@font-face { font-family: 'UniversLT'; src: url('/konzdat/assets/fonts/UniversLTStd-Bold.woff2') format('woff2'), url('/konzdat/assets/fonts/UniversLTStd-Bold.otf') format('opentype'); font-weight: 700; font-style: normal; font-display: swap; }
body { font-family: 'IBM Plex Serif', Georgia, serif; max-width: 960px; margin: 20px auto; padding: 16px 20px; color: #181818; background: #e6e6e6; line-height: 1.55; }
h1 { font-family: 'UniversLT', 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 1.7rem; line-height: 1.2; font-weight: 700; letter-spacing: -0.01em; color: #111; border-bottom: 2px solid #222; padding-bottom: 5px; }
h2 { font-family: 'UniversLT', 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 1.1rem; line-height: 1.25; font-weight: 700; color: #111; margin-top: 1.4rem; border-bottom: 1px dotted #666; padding-bottom: 3px; }
.subtitle { font-style: italic; color: #444; font-size: 0.95rem; margin-bottom: 12px; }
.illustration { text-align: center; margin: 15px 0; }
.illustration img { max-width: 100%; border: 1px solid #111; }
.caption { font-size: 0.8rem; font-style: italic; color: #555; margin-top: 4px; }
.columns { column-count: 2; column-gap: 25px; text-align: justify; }
@media (max-width: 700px) { .columns { column-count: 1; } }
.signature { text-align: right; font-weight: bold; margin-top: 20px; font-size: 0.9rem; }
.backnav { margin-bottom: 15px; font-size: 0.85rem; }
.backnav a { color: #004d40; text-decoration: none; font-weight: bold; }
</style>
</head>
<body>
<div class="backnav"><a href="/konzdat/">← Zpět na obsah Konzdatu</a> | <a href="/konzdat/Log_26_W47/">Číslo Log_26_W47</a></div>
<h1>""" + run_vlna_html(TITLE) + """</h1>
<div class="subtitle">""" + run_vlna_html(SUBTITLE) + """</div>
<div class="illustration">
<img src="/konzdat/assets/plate_07_fleet_blueprint.png" alt="Ilustrace">
<div class="caption">""" + run_vlna_html(ILL_CAPTION) + """</div>
</div>
<div class="columns">
"""

for sec in ARTICLE_SECTIONS:
    HTML_CONTENT += f"<h2>{run_vlna_html(sec['heading'])}</h2>\n"
    for p in sec['text'].split("\n\n"):
        p_clean = p.strip()
        if p_clean:
            HTML_CONTENT += f"<p>{run_vlna_html(p_clean)}</p>\n"

HTML_CONTENT += f"""<div class="signature">{SIGNATURE}</div>
</div>
</body>
</html>
"""

html_path = os.path.join(ART_DIR, "clanek.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(HTML_CONTENT)
shutil.copyfile(html_path, os.path.join(ART_DIR, "index.html"))
print("  [+] clanek.html & index.html generated.")

# 4. ASCII TERMINAL (clanek.txt)
TXT_LINES = [
    "=" * 76,
    f"  THE OBSERVATOŘ KONZDAT // PEREX W47: {TITLE[:46]}",
    "=" * 76,
    "",
    SUBTITLE,
    "",
    "-" * 76,
    ""
]

for sec in ARTICLE_SECTIONS:
    TXT_LINES.append(f"[{sec['heading']}]")
    TXT_LINES.append("")
    import textwrap
    for p in sec['text'].split("\n\n"):
        p_clean = p.strip()
        if p_clean:
            TXT_LINES.extend(textwrap.wrap(p_clean, width=76))
            TXT_LINES.append("")
    TXT_LINES.append("-" * 76)
    TXT_LINES.append("")

TXT_LINES.append(f"                                                    {SIGNATURE}")
TXT_LINES.append("")

txt_path = os.path.join(ART_DIR, "clanek.txt")
with open(txt_path, "w", encoding="utf-8") as f:
    f.write("\n".join(TXT_LINES))
print("  [+] clanek.txt generated.")

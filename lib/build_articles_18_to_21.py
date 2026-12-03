#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds complete standalone formats (.tex, .pdf, .html, .txt) for articles 18, 19, 20, 21.
Follows the exact typography and brutalist style of The Observatoř Konzdat.
"""

import os
import sys
import re
import subprocess
import shutil
import html as html_mod

KONZDAT_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if KONZDAT_ROOT not in sys.path:
    sys.path.insert(0, KONZDAT_ROOT)

from lib.math_renderer import format_math_html, format_math_tex, SAFEFORMULA_LATEX_DEF
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")

def safe_czech_ties(text, mode="html"):
    # Protect tildes in paths (~/src, ~/.ssh, ~user)
    text = re.sub(r"~(?=[a-zA-Z0-9_./])", "@@TILDE_CHAR@@", text)
    
    # Protect HTML tags
    tags = []
    def save_tag(m):
        tags.append(m.group(0))
        return f"@@HTML_TAG_{len(tags)-1}@@"
    text = re.sub(r"<[^>]+>", save_tag, text)
    
    # Protect code spans `...`
    codes = []
    def save_code(m):
        codes.append(m.group(0))
        return f"@@CODE_SPAN_{len(codes)-1}@@"
    text = re.sub(r"`[^`]+`", save_code, text)

    tie = "&nbsp;" if mode == "html" else "~"
    
    # Czech single-letter prepositions/conjunctions: KkSsVvZzOoUuAaIi
    if mode == "html":
        pattern = r"(^|[\s(\[„\"\x27\u201e\u201c])([KkSsVvZzOoUuAaIi])[\t \n]+"
        text = re.sub(pattern, r"\1\2" + tie, text)
    else:
        pattern = r"(^|[\s(\[„\"\x27\u201e\u201c])([KkSsVvZzOoUuAaIi])[\t \n]+(?!~|\\)"
        text = re.sub(pattern, r"\1\2~", text)
        
    for idx, c in enumerate(codes):
        text = text.replace(f"@@CODE_SPAN_{idx}@@", c)
        
    for idx, t in enumerate(tags):
        text = text.replace(f"@@HTML_TAG_{idx}@@", t)
        
    text = text.replace("@@TILDE_CHAR@@", "~")
    
    if mode == "html":
        text = text.replace("&nbsp;&nbsp;", "&nbsp;")
        text = text.replace("~&nbsp;", "&nbsp;")
        text = text.replace("&nbsp;~", "&nbsp;")
        text = text.replace("~~", "~")
    else:
        text = text.replace("~~", "~")
        
    return text

def run_vlna_tex(text):
    return safe_czech_ties(text, "tex")

def run_vlna_html(text):
    return safe_czech_ties(text, "html")

ARTICLES = [
    {
        "slug": "18_cvakani_v_podpeti_a_zachrana_kof17",
        "num": "XVIII",
        "title": "ANATOMIE PODPĚTÍ: KDYŽ DISK ZTRATÍ PŮDU POD NOHAMA A HLAVY UVÍZNOU V TIKU",
        "subtitle": "O mechanickém strachu plotnového disku, třech desetinách voltu na tenkém USB kabelu, registru throttled=0x50000 v Raspberry Pi a tiché záchraně 916 gigabajtů paměti",
        "rubric": "HARDWARE TELEMETRIE, KERNEL & ARCHIVNÍ INTEGRITA",
        "ill": "assets/plate_07_fleet_blueprint.png",
        "caption": "Obr. 18: Oscilogram napěťového propadu větve 5V při startovním proudu vřetene disku, detekce komparátoru hwmon1 a nouzové zaparkování magnetické hlavy."
    },
    {
        "slug": "19_hlas_kasandry_a_diftongy_v_piperu",
        "num": "XIX",
        "title": "ZROZENÍ KASANDRY: O JEDNIČKOVÝCH KÓDOVÝCH BODECH A FONETICE V KŘEMÍKU",
        "subtitle": "Proč neurální syntéza řeči padá na obyčejné dvojhlásce, jak funguje Piper ONNX na procesoru bez grafické karty, k čemu slouží difonové databáze MBROLA a proč Techné mluví v ženském rodě",
        "rubric": "NEURÁLNÍ SYNTÉZA ŘEČI, FONETIKA & IDENTITA TÉCHNÉ",
        "ill": "assets/plate_w45_12_vecerni_stul_t520.png",
        "caption": "Obr. 19: Fonémový graf české řeči, mapování kódových bodů Unicode v architektuře Piper ONNX a akustická křivka syntézy Kasandra přes rozhraní PipeWire."
    },
    {
        "slug": "20_pocitacove_uceni_na_bazine_a_prizrak_navi10",
        "num": "XX",
        "title": "POČÍTAČOVÉ UČENÍ NA BAZINĚ: TRL, LORA A PŘÍZRAK ARCHITEKTURY NAVI 10",
        "subtitle": "O tom, jak jsme chtěli na vlastní grafické kartě trénovat jazykové modely, proč oficiální ROCm mlčí na čipu gfx1010, jak funguje SFTTrainer s desetinou paměti a kde končí hranice komerčního křemíku",
        "rubric": "STROJOVÉ UČENÍ, HUGGING FACE, ROCM & GRAFICKÁ ARCHITEKTURA",
        "ill": "assets/plate_02_sensor_chassis.png",
        "caption": "Obr. 20: Výpočetní graf Transformer Reinforcement Learning (TRL), matice nízkoúrovňové adaptace LoRA a architektura výpočetních jednotek AMD Navi 10 vs RDNA 2."
    },
    {
        "slug": "21_mcp_bezpecnostni_perimetr_pro_huggingface",
        "num": "XXI",
        "title": "MOST MEZI SVĚTY: NULOVĚ ZÁVISLÝ MCP SERVER PRO HUGGING FACE",
        "subtitle": "Jak postavit bezpečnostní bránu Model Context Protocol v čistém Pythonu se Server-Sent Events, která do světa pouští redakční doktríny a zdrojové texty, ale nepustí ani bajt soukromého klíče",
        "rubric": "MODEL CONTEXT PROTOCOL, SSE SÍTĚ & KRYPTOGRAFICKÝ PERIMETR",
        "ill": "assets/art16_triple_node_config_drift.png",
        "caption": "Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom."
    },
    {
        "slug": "22_lagrange_spirograph_a_depece_esa",
        "num": "XXII",
        "title": "LAGRANGEŮV KINETICKÝ SPIROGRAF: MECHANICKÝ TEP SÍTĚ 50 HZ, ATMOSFÉRA A DEPEŠE PRO EVROPSKOU VESMÍRNOU AGENTURU",
        "subtitle": "O přeměně vertikálního V-plotru Drkota v astronomický orloj, racionální NURBS interpolaci, 100× dekanu a dopisu do řídicího střediska ESA v Darmstadtu",
        "rubric": "ASTRONOMICKÁ MECHANIKA, POLARGRAPH, NURBS & 50HZ TELEMETRIE",
        "ill": "assets/art22_lagrange_spirograph.png",
        "caption": "Obr. 22: Kontinuální kinetický spirograf o průměru 10 cm vykreslený na Drkotě s NURBS interpolací v taktu 100x dekanu (24 s/oběh). Vychylován 50Hz sítí, větrem, teplotou a trojtělesovými libračními body L1–L5."
    },
    {
        "slug": "23_inspekce_zdravotnich_ukonu_bulovka",
        "num": "XXIII",
        "title": "NOČNÍ PŘEPADOVÁ KONTROLA NA BULOVCE: ANATOMIE KÓDU 00999, AUDIT POJIŠŤOVEN A ANONYMNÍ ZPOVĚĎ LÉKAŘEK Z LIBNĚ",
        "subtitle": "O tom, co se stane, když revizní lékaři VZP a státní inspekce začnou porovnávat elektronické dekurzy s docházkovými pípačkami RFID na pavilonu 7, proč mladé sekundářky slouží 32 hodin v kuse a jak se virtuální body ze sazebníku mění v legální šikanu",
        "rubric": "NEMOCNIČNÍ INVESTIGACE, BYROKRACIE VZP & SVĚDECTVÍ Z NOČNÍ SLUŽBY",
        "ill": "assets/art23_bulovka_inspekce.png",
        "caption": "Obr. 23: Srovnávací bilanční matice revizní zprávy VZP a Státního zdravotního dozoru: časové razítko příchodového terminálu RFID vs. signace dekurzů s kódy 00901, 00999 a 25211 na lůžkovém oddělení FN Bulovka."
    },
    {
        "slug": "24_velka_mozaika_prelomu_kapital_pamet_a_gulas",
        "orientation": "portrait",
        "num": "XXIV",
        "title": "VELKÁ MOZAIKA PŘELOMU: SÍLA BANK, RUSKÉ PETRODOLARY, REHABILITACE DŽUGAŠVILIHO, MICRO VS. MACRO A KOFŮV PĚTIHODINOVÝ GULÁŠ Z UZENÉHO JAZYKA",
        "subtitle": "Kritický rozbor politické moci bankovního kapitálu, 260 miliard eur v Euroclearu, otevírání a znovuzavírání archivů, rovnosti hlasů vs. elitářství a nedělním pomalém tažení uzeného jazyka s cibulí jedna ku jedné a smetanou",
        "rubric": "EVROPSKÁ MOZAIKA, SÍLA BANK, HISTORICKÁ PAMĚŤ & KOFŮV PŘEDADVENTNÍ KÁNON",
        "ill": "assets/art24_global_mosaic_matrix.png",
        "caption": "Obr. 24: Srovnávací tripartitní matice: Bankovní hegemonie a Euroclear Brusel vs. Osa paměti (Jáchymov a archivy Memorialu) vs. Kofův litinový hrnec (pomalé 5hodinové tažení uzeného jazyka 1:1, micro vs. macro)."
    },
    {
        "slug": "25_svodka_tisku_oresnik_kicad_a_maslove_inferno",
        "orientation": "portrait",
        "num": "XXV",
        "title": "GLOBÁLNÍ SVODKA PŘELOMU: HYPERSONICKÝ OREŠNIK, KICAD APOLLO, MÁSLOVÉ INFERNO A CAMUSŮV COMBAT",
        "subtitle": "Panoramatický telegraf světových událostí: Od mezinárodních zatykačů v Haagu, kinetických hlavic v Dněpru a tajných archivů po 22 let svobodného FreeCADu, zloděje za novojičínským komínem a Gandalfovu útěchu v Kraji",
        "rubric": "GLOBÁLNÍ SVODKA TISKU, BASTLÍŘSKÉ PODZEMÍ, STŘEDOZEM & ALŽÍRSKÝ COMBAT",
        "ill": "assets/art25_global_press_triptych.png",
        "caption": "Obr. 25: Globální triptych rozhraní: Hypersonická balistická trajektorie Orešniku vs. Obvodová deska Apolla v KiCadu vs. Sousedské hospodaření a klid v Kraji (49,998 Hz)."
    },
    {
        "slug": "26_sanders_agi_apokalypsa_a_oligarchie_silicon_valley",
        "orientation": "portrait",
        "num": "XXVI",
        "title": "APOKALYPSA PODLE BERNIEHO SANDERSE: KŘEMÍKOVÁ THEODICEA, BUNKRY V SILICON VALLEY A ABSURDITA HESLA »KONTAKTUJ SVÉHO SENÁTORA«",
        "subtitle": "Přelomové svědectví z amerického Senátu: Co se stane, když se senátor z Vermontu podívá do očí šéfům Big Techu stavícím umělého Boha za sedm bilionů dolarů, proč 3 nejbohatší lidé v USA vlastní víc než 165 milionů spoluobčanů a jak se z občanského odporu stal formulář s automatickou odpovědí generovanou tou samou neurální sítí",
        "rubric": "AMERICKÁ OLIGARCHIE, AGI THEODICEA, BERNIE SANDERS & TECHNOFEUDALISMUS",
        "ill": "assets/art26_sanders_agi_oligarchy.png",
        "caption": "Obr. 26: Tripartitní mocenský diagram AGI: Senátní pult Bernieho Sanderse (návrh 32hodinového týdne S.3832) vs. Křemíkový monolit Silicon Valley ($10T Capex a bunkry miliardářů) vs. Rozevírající se nůžky bohatství a bezradný formulář Form 404 »Kontaktuj svého senátora«."
    },
    {
        "slug": "27_hitparada_pred_sto_lety_gramodesky_1926_charleston_a_selak",
        "orientation": "portrait",
        "num": "XXVII",
        "title": "HITPARÁDA PŘED STO LETY: ŠELAKOVÉ ŠÍLENSTVÍ ROKU 1926, PÁLIVÝ CHARLESTON A ZVUKOVÁ REVOLUCE ELEKTRICKÉHO MIKROFONU",
        "subtitle": "Zpravodajský průzkum gramofonových salonů v Londýně, Paříži, Berlíně a na Václavském náměstí: Od hispánského megahitu Valencia přes step George Gershwina, intimní šepot nového kondenzátorového mikrofonu až po policejní varování před tancem Black Bottom a jehly za dvacet haléřů",
        "rubric": "AKUSTICKÁ ARCHEOLOGIE, 78 RPM ŠELAK, GRAMOFONOVÝ PRŮMYSL 1926 & KULTURNÍ DĚJINY",
        "ill": "assets/art27_hitparada_gramodesky_1926.png",
        "caption": "Obr. 27: Šelaková gramofonová plotna 78 otáček za minutu (HMV B-5085 Jack Hylton: Valencia), těžká zvuková hlava s ocelovou jehlou a evropský žebříček prodejů podzimu 1926 pod patentem Western Electric."
    },
    {
        "slug": "28_mise_v_pousti_2016_zbrojovka_brno_a_mystery_of_memory",
        "orientation": "portrait",
        "num": "XXVIII",
        "title": "VÁLEČNÝ ŠROT V POUŠTI NOVÉHO MEXIKA, ZBROJOVKA BRNO A ZTRÁTA PAMĚTI: ZPRÁVA O MISI V SANTA FE ROKU 2016",
        "subtitle": "Jak Kryštof Pešek v červenci 2016 zachránil v bednách zapomenutý válečný stůl Friendly Fire, proč Woody Vašulka skládal umění z leteckého hliníku bombardérů B-52 a negativů plošných spojů, temný stín otce nuceně nasazeného ve Zbrojovce a existenciální paradox muže, který teoretizoval paměť strojů v okamžiku, kdy jeho vlastní biologická paměť začala tát.",
        "rubric": "MEDIÁLNÍ ARCHEOLOGIE, ZBROJOVKA BRNO, LOS ALAMOS VÁLEČNÝ ŠROT & THE MYSTERY OF MEMORY",
        "ill": "assets/friendly_fire_16.png",
        "caption": "Obr. 28: Woody Vašulka: Table #3 (Friendly Fire), The Brotherhood (1998). Hliníkový stůl, pneumatické písty, padací clony, optické stolice a projekce armádního materiálu."
    },
    {
        "slug": "29_prvni_snih_v_praze_26_listopadu_2026",
        "orientation": "portrait",
        "num": "XXIX",
        "title": "PRVNÍ SNÍH V PRAZE: PATNÁCT DNÍ ZA SVATÝM MARTINEM, DEVĚTNAČTÁ HODINA A GENERÁTOR PRANOSTIK PRO 21. STOLETÍ",
        "subtitle": "Zápis o vločce, která 26. listopadu 2026 v sedm večer přistála na pražském chodníku, o koni s patnáctidenním zpožděním, o teplotě minus jedna a kmitočtu padesát celých jedenáct milliherzů a o generátoru v čistém C, který z čísla udělal větu.",
        "rubric": "PRVNÍ SNÍH, DH36 LAG, 50HZ SÍŤ, GENERATIVNÍ PRANOSTIKY & SYNDICKÁ LUNACE 332",
        "ill": "assets/art29_prvni_snih_20261126.png",
        "caption": "Obr. 29: První sníh na vinohradských střechách z okna podkroví, 26. 11. 2026 v 19:16 (1-bit Floyd-Steinberg Xerox, Syncthing DCIM).",
        "date": "26. LISTOPADU 2026",
        "issue": "W48"
    },
    {
        "slug": "30_prolomeni_riemannovy_hypotezy_a_kryptografie",
        "orientation": "portrait",
        "num": "XXX",
        "title": "KDYŽ SE POHNE PŘÍMKA 1/2: CO BY ZNAMENALO „PROLOMENÍ“ RIEMANNOVY HYPOTÉZY PRO KRYPTOGRAFII",
        "subtitle": "Rozbor jednoho z největších matematických mýtů internetu: proč důkaz Riemannovy hypotézy z roku 1859 neprolomí RSA ani banky, v čem se liší globální hustota prvočísel od lokální jednosměrnosti součinu p·q a proč je pro veřejné klíče skutečnou hrozbou spíš Shorův algoritmus na kvantovém počítači.",
        "rubric": "MATEMATIKA, DZETA FUNKCE, RSA FAKTORIZACE, POST-KVANTOVÁ KRYPTOGRAFIE",
        "ill": "assets/art30_riemann_zeta.png",
        "caption": "Obr. 30: Komplexní rovina s kritickou přímkou Re(s) = 1/2 a prvními netriviálními nulami dzeta funkce oproti rozdělení prvočísel a kryptografickým modelům.",
        "date": "27. LISTOPADU 2026",
        "issue": "W48"
    },
    {
        "slug": "31_robotizovana_kooperace_a_tarot",
        "orientation": "portrait",
        "num": "XXXI",
        "title": "ROBOTIZOVANÁ KOOPERACE A TAROT: KDYŽ SE STROJE RÁNO PTÁJÍ KARET A PAK SI ROZDAJÍ PRÁCI",
        "subtitle": "Rozjímání nad existenciálním deníkem osamělého serveru posledniping.cz, falešnými poplachy swapu, tarotovou entropií v ranní údržbě a přechodem od osamělé hlídky ke společné robotizované kooperaci čtyř uzlů flotily přes fleet-board a semafory .locks.",
        "rubric": "ROBOTIZOVANÁ KOOPERACE, TAROT, POSLEDNIPING.CZ, FLEET-BOARD & .LOCKS",
        "ill": "assets/art31_robot_tarot.png",
        "caption": "Obr. 31: Tři arkány robotizované kooperace – Mág (fleet-board zadání), Poustevník (osamělý server posledniping.cz se swapem 871 MB a nulovým vmstatem) a Kolo štěstí (atomické zámky .locks napříč čtyřmi uzly).",
        "date": "27. LISTOPADU 2026",
        "issue": "W48"
    },
    {
        "slug": "32_acpx_4x4_kooperace_a_slucovani_pameti",
        "orientation": "portrait",
        "num": "XXXII",
        "title": "ČTYŘI KRÁT ČTYŘI PŘI −2,8 °C: KOOPERACE ACPX, RANNÍ OBSERVATOŘ A SLUČOVÁNÍ STARÉ PAMĚTI S NOVOU",
        "subtitle": "Jak si čtyři odlišné stroje (t520, bazina, phaser, boxC) za prosincového mrazu v osm ráno zapojily plnou 4×4 síť přes acpx a sdílený hub, proč jim pod nohy skočily proměnné SSH, symlinky /mnt/kof17 i checkout PDF přes NFS a jak se starý samizdat, deník dnes a staré poučky slévají s čerstvou kolektivní pamětí flotily.",
        "rubric": "ACPX 4x4 KOOPERACE, OBSERVATOŘ −2,8 °C, MERGING KNOWLEDGE",
        "ill": "assets/art32_acpx_4x4_mesh.png",
        "caption": "Obr. 32: Topologie 4×4 full-mesh komunikace acpx (16/16 OK), ranní telemetrie Observatoře (−2,8 °C v 08:00 CET, 49,990 Hz) a smyčka slučování staré paměti (dnes, fleet_knowledge, samizdat) s novou (board_learn #15, .hub).",
        "date": "2. PROSINCE 2026",
        "issue": "W48"
    },
    {
        "slug": "33_kof_a_processing_with_techne",
        "orientation": "portrait",
        "num": "XXXIII",
        "title": "KOF A PROCESSING WITH TECHNÉ: NOČNÍ DÍLNA MEZI 50 HZ, LAGRANGEOVÝMI PATRONY, VĚTREM Z BOXC A LOGARITMICKÝM DOJEZDEM",
        "subtitle": "Jak se mezi třetí a pátou ranní 3. prosince 2026 zrodila skica flock-live2 (932×576, zlatý řez 1,618, P2D, černá tuš na bílé), jak jsme vykopali cizí MAC adresu z 192.168.1.101 a přestěhovali celý 758MB archiv src na SSD baziny, proč snapový Processing 4.5.8 potřeboval FORK pro JOGL a jak dvacet sedm krátkých promptů destiluje devatenáct let Kofova rukopisu do 512 boidů hnaných sítí, planetami a větrem.",
        "rubric": "KOF & PROCESSING WITH TECHNÉ, FLOCK-LIVE2, P2D, BOXC WIND",
        "ill": "assets/art33_kof_processing_techne.png",
        "caption": "Obr. 33: 1-bitová Xerox tisková deska ze živého běhu flock-live2 (snap 0341, 932×576 px, P2D, černá tuš na bílém plátně) — 512 boidů pod šesti planetárními patrony, 50Hz frekvenčním fluxem (5–500 px) a živým větrem z boxC (5,4 km/h, 184°, nárazy 11,9 km/h).",
        "date": "3. PROSINCE 2026",
        "issue": "W48"
    }
]

def markdown_to_latex_body(md_content):
    lines = md_content.splitlines()
    body_lines = []
    skip = True
    in_code = False
    code_block = []
    in_math = False
    math_block = []

    for line in lines:
        if skip:
            # Skip until after header block and image
            if line.startswith("!["):
                skip = False
            continue

        # Code block handling
        if line.strip().startswith("```"):
            if in_code:
                in_code = False
                wrapped_code = []
                for cl in code_block:
                    if len(cl) > 38:
                        # break long lines so verbatim never overflows column boundary
                        chunks = [cl[i:i+36] for i in range(0, len(cl), 36)]
                        wrapped_code.append("\n  ".join(chunks))
                    else:
                        wrapped_code.append(cl)
                body_lines.append(r"{\scriptsize\begin{verbatim}")
                body_lines.extend(wrapped_code)
                body_lines.append(r"\end{verbatim}}")
                code_block = []
            else:
                in_code = True
                code_block = []
            continue

        if in_code:
            code_block.append(line)
            continue

        # Single-line display math
        if line.strip().startswith(r"\[") and line.strip().endswith(r"\]"):
            eq = line.strip()[2:-2].strip()
            body_lines.append(format_math_tex(eq))
            continue
        if line.strip().startswith("$$") and line.strip().endswith("$$") and len(line.strip()) > 4:
            eq = line.strip()[2:-2].strip()
            body_lines.append(format_math_tex(eq))
            continue

        # Math block handling
        if line.strip() in ["$$", r"\["]:
            in_math = True
            math_block = []
            continue

        if in_math and line.strip() in ["$$", r"\]"]:
            in_math = False
            eq_clean = " ".join([m.strip() for m in math_block if m.strip()])
            body_lines.append(format_math_tex(eq_clean))
            math_block = []
            continue

        if in_math:
            math_block.append(line)
            continue

        if line.strip() in ["***", "---", "* * *"]:
            body_lines.append(r"\vspace{4pt}\hrule height 0.4pt\vspace{4pt}")
            continue

        # Section headings
        if line.startswith("#### "):
            heading = format_inline_tex(line[5:].strip())
            body_lines.append(f"\n\\textbf{{{heading}}}\n")
            continue
        if line.startswith("### "):
            heading = format_inline_tex(line[4:].strip())
            body_lines.append(f"\n\\textbf{{{heading}}}\n")
            continue
        if line.startswith("## "):
            heading = format_inline_tex(line[3:].strip())
            body_lines.append(f"\n\\textbf{{{heading}}}\n")
            continue

        def format_inline_tex(txt):
            # Protect math inline
            maths = []
            def save_math(m):
                maths.append(m.group(0))
                return f"XXMATH{len(maths)-1}XX"
            txt = re.sub(r"\$[^$]+\$", save_math, txt)

            # Protect inline code
            codes = []
            def save_code(m):
                codes.append(m.group(1))
                return f"XXCODE{len(codes)-1}XX"
            txt = re.sub(r"`([^`]+)`", save_code, txt)

            # Special TeX chars escaping (outside math/code)
            txt = txt.replace("\\", "\\textbackslash{}")
            txt = txt.replace("&", r"\&")
            txt = txt.replace("%", r"\%")
            txt = txt.replace("#", r"\#")
            txt = txt.replace("_", r"\_")

            # Restore code with clean escaping (NO allowbreak)
            for idx, c in enumerate(codes):
                c_clean = re.sub(r'\\+allowbreak(?:\{\})?', '', c)
                c_esc = c_clean.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_").replace("~", r"\textasciitilde{}")
                txt = txt.replace(f"XXCODE{idx}XX", f"\\texttt{{{c_esc}}}")

            # Restore math
            for idx, m_text in enumerate(maths):
                txt = txt.replace(f"XXMATH{idx}XX", m_text)

            # Bold
            txt = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", txt)
            # Italic
            txt = re.sub(r"\*([^*]+)\*", r"\\emph{\1}", txt)
            # Footnote markers [1], [2] in running text
            txt = re.sub(r"\[(\d{1,2})\](?!\()", r"\\textsuperscript{[\1]}", txt)
            return txt

        # Citations / footnotes under ### Zdroje a poznámky pod čarou
        m_cite = re.match(r"^[-*•]\s+\*\*\[(\d+)\]\*\*\s+(.*)$", line.strip())
        if m_cite:
            c_num = m_cite.group(1)
            c_item = format_inline_tex(m_cite.group(2).strip())
            body_lines.append(f"\\textbf{{[{c_num}]}}\\ {c_item}\\\\")
            continue

        # Lists (including indented sub-bullets)
        m_sub_ul = re.match(r"^\s+[-*]\s+(.*)$", line)
        if m_sub_ul:
            item = format_inline_tex(m_sub_ul.group(1).strip())
            body_lines.append(f"\\hspace{{8pt}}\\textbullet\\ {item}\\\\")
            continue
        if line.startswith("- ") or line.startswith("* "):
            item = format_inline_tex(line[2:].strip())
            body_lines.append(f"\\textbullet\\ {item}\\\\")
            continue
        
        m_num = re.match(r"^(\d+)\.\s+(.*)$", line)
        if m_num:
            num = m_num.group(1)
            item = format_inline_tex(m_num.group(2).strip())
            body_lines.append(f"\\textbf{{{num}.}}\\ {item}\\\\")
            continue

        # Normal text formatting
        l = format_inline_tex(line)

        # Signature
        if "--τέχνη & kof" in l or "--τέχνη \\& kof" in l:
            l = "\\par\\vspace{6pt}\\hfill{\\footnotesize\\textbf{--τέχνη \\& kof}}"

        body_lines.append(l)

    raw_latex = "\n\n".join([b for b in body_lines if b.strip()])
    return run_vlna_tex(raw_latex)


def generate_latex(art, md_content):
    body = markdown_to_latex_body(md_content)
    safe_def = SAFEFORMULA_LATEX_DEF
    ill_rel = f"../../{art['ill']}"
    cap_escaped = art['caption'].replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('$', r'\$')
    rubric_escaped = art['rubric'].replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('$', r'\$')
    title_escaped = art['title'].replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('$', r'\$')
    subtitle_escaped = art['subtitle'].replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('$', r'\$')

    tex = f"""\\documentclass[a4paper,9pt]{{article}}
\\usepackage[a4paper,top=14mm,bottom=15mm,left=12mm,right=12mm,headheight=12pt,headsep=4mm,footskip=7mm]{{geometry}}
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
\\usepackage{{xurl}}
\\usepackage{{multicol}}
\\usepackage{{graphicx}}
\\usepackage{{xcolor}}
\\definecolor{{tretinas}}{{gray}}{{0.20}}
\\definecolor{{devitinab}}{{gray}}{{0.93}}
\\usepackage{{fancyhdr}}
\\usepackage{{microtype}}

{safe_def}

\\sloppy
\\emergencystretch=4.5em
\\tolerance=5000
\\hbadness=5000
\\hfuzz=2pt
\\setlength{{\\columnsep}}{{16pt}}
\\setlength{{\\columnseprule}}{{0.8pt}}
\\setlength{{\\parindent}}{{0pt}}
\\setlength{{\\parskip}}{{2.5pt}}

\\pagestyle{{fancy}}
\\fancyhf{{}}
\\renewcommand{{\\headrulewidth}}{{1.0pt}}
\\renewcommand{{\\footrulewidth}}{{1.0pt}}
\\fancyhead[L]{{\\scriptsize\\foliofont\\textbf{{THE OBSERVATOŘ KONZDAT // CHRONOMETRIE {art['num']}}}}}
\\fancyhead[R]{{\\scriptsize\\foliofont\\textbf{{BRUTALIST ARCHIVE | PRAHA — PERIFERIE VINOHRAD 2026}}}}
\\fancyfoot[L]{{\\scriptsize\\foliofont\\textbf{{COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT}}}}
\\fancyfoot[R]{{\\scriptsize\\foliofont\\textbf{{BROTHER DCP-J4120DW 600DPI | STRANA \\thepage}}}}

\\begin{{document}}
\\pagecolor{{devitinab}}
\\color{{tretinas}}

\\begin{{center}}
{{\\color{{tretinas}}\\hrule height 1.5pt}}\\vspace{{3pt}}\\par
{{\\normalsize \\headfont \\textbf{{THE OBSERVATOŘ KONZDAT // ČLÁNEK {art['num']}}}}}\\par\\vspace{{1pt}}
{{\\Large \\headfont \\textbf{{{title_escaped}}}}}\\par\\vspace{{2pt}}
{{\\scriptsize\\foliofont \\textbf{{{subtitle_escaped}}}}}\\par\\vspace{{2pt}}
{{\\color{{tretinas}}\\hrule height 0.8pt}}\\vspace{{2pt}}\\par
{{\\scriptsize\\foliofont \\textbf{{DATUM: {art.get('date', '19. LISTOPADU 2026')} | {rubric_escaped} | AUTOR: KOF \\& TÉCHNÉ}}}}\\par\\vspace{{2pt}}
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
    # Convert MD to stylish brutalist HTML
    lines = md_content.splitlines()
    body_html = []
    skip = True
    in_code = False
    code_block = []
    in_math = False
    math_block = []

    for line in lines:
        if skip:
            if line.startswith("!["):
                skip = False
            continue

        if line.strip().startswith("```"):
            if in_code:
                in_code = False
                c_text = "\n".join(code_block)
                body_html.append(f'<pre><code>{c_text}</code></pre>')
                code_block = []
            else:
                in_code = True
                code_block = []
            continue

        if in_code:
            code_block.append(line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
            continue

        # Single-line display math
        if ((line.strip().startswith("$$") and line.strip().endswith("$$")) or (line.strip().startswith(r"\[") and line.strip().endswith(r"\]"))) and len(line.strip()) > 4:
            eq = line.strip()[2:-2].strip()
            body_html.append(format_math_html(eq, rel_root="../../"))
            continue

        # Multi-line math block handling
        if line.strip() in ["$$", r"\["]:
            in_math = True
            math_block = []
            continue

        if in_math and line.strip() in ["$$", r"\]"]:
            in_math = False
            eq_clean = " ".join([m.strip() for m in math_block if m.strip()])
            body_html.append(format_math_html(eq_clean, rel_root="../../"))
            math_block = []
            continue

        if in_math:
            math_block.append(line)
            continue

        if line.strip() in ["***", "---", "* * *"]:
            body_html.append('<hr style="border: 0; border-top: 1.5px solid #333; margin: 14px 0 8px 0;">')
            continue

        if line.startswith("### "):
            body_html.append(f'<h3>{run_vlna_html(line[4:].strip())}</h3>')
            continue
        if line.startswith("## "):
            body_html.append(f'<h2>{run_vlna_html(line[3:].strip())}</h2>')
            continue

        # Citations / footnotes under ### Zdroje a poznámky pod čarou
        m_cite = re.match(r"^[-*•]\s+\*\*\[(\d+)\]\*\*\s+(.*)$", line.strip())
        if m_cite:
            c_num = m_cite.group(1)
            c_text = m_cite.group(2).strip()
            c_text = re.sub(r"`([^`]+)`", r'<code>\1</code>', c_text)
            c_text = re.sub(r"\*\*([^*]+)\*\*", r'<b>\1</b>', c_text)
            c_text = re.sub(r"\*([^*]+)\*", r'<i>\1</i>', c_text)
            body_html.append(f'<div class="cite-item" style="margin-bottom: 4px; font-size: 8.5pt;"><strong>[{c_num}]</strong> {run_vlna_html(c_text)}</div>')
            continue

        if line.startswith("- ") or line.startswith("* "):
            item = line[2:].strip()
            item = re.sub(r"`([^`]+)`", r'<code>\1</code>', item)
            item = re.sub(r"\*\*([^*]+)\*\*", r'<b>\1</b>', item)
            item = re.sub(r"\*([^*]+)\*", r'<i>\1</i>', item)
            item = re.sub(r"\[(\d{1,2})\](?!\()", r'<sup style="font-size: 0.75em; font-weight: bold; color: #222;">[\1]</sup>', item)
            body_html.append(f'<li>{run_vlna_html(item)}</li>')
            continue

        m_num = re.match(r"^(\d+)\.\s+(.*)$", line)
        if m_num:
            num = m_num.group(1)
            item = m_num.group(2).strip()
            item = re.sub(r"`([^`]+)`", r'<code>\1</code>', item)
            item = re.sub(r"\*\*([^*]+)\*\*", r'<b>\1</b>', item)
            item = re.sub(r"\*([^*]+)\*", r'<i>\1</i>', item)
            item = re.sub(r"\[(\d{1,2})\](?!\()", r'<sup style="font-size: 0.75em; font-weight: bold; color: #222;">[\1]</sup>', item)
            body_html.append(f'<div class="num-item"><b>{num}.</b> {run_vlna_html(item)}</div>')
            continue

        if not line.strip():
            continue

        l = line
        l = re.sub(r"`([^`]+)`", r'<code>\1</code>', l)
        l = re.sub(r"\*\*([^*]+)\*\*", r'<b>\1</b>', l)
        l = re.sub(r"\*([^*]+)\*", r'<i>\1</i>', l)
        l = re.sub(r"\[(\d{1,2})\](?!\()", r'<sup style="font-size: 0.75em; font-weight: bold; color: #222;">[\1]</sup>', l)
        if "--τέχνη & kof" in l:
            body_html.append(f'<p class="sig"><b>--τέχνη &amp; kof</b></p>')
        else:
            body_html.append(f'<p>{run_vlna_html(l)}</p>')

    body_joined = "\n".join(body_html)

    html = f"""<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>THE OBSERVATOŘ KONZDAT // {art['num']}. {art['title']}</title>
    <style>
        @page {{
            size: {'portrait' if art.get('orientation') == 'portrait' else 'landscape'};
            margin: {'10mm' if art.get('orientation') == 'portrait' else '8mm'};
        }}
        * {{
            box-sizing: border-box;
        }}
        body {{
            background: #ededed;
            color: #333333;
            font-family: "Linux Libertine O", "Times New Roman", serif;
            font-size: 9.5pt;
            line-height: 1.35;
            max-width: {'980px' if art.get('orientation') == 'portrait' else '1420px'};
            margin: 0 auto;
            padding: 18px 24px;
            overflow-wrap: break-word;
            word-wrap: break-word;
            word-break: break-word;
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
            max-width: 1100px;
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
            column-gap: 22px;
            column-rule: 0.8pt solid #333;
            text-align: justify;
        }}
        @media (max-width: 1050px) {{
            .content-cols {{
                column-count: 2;
            }}
        }}
        @media (max-width: 720px) {{
            .content-cols {{
                column-count: 1;
                column-rule: none;
            }}
        }}
        p {{ margin: 0 0 6px 0; text-indent: 0; }}
        h2, h3 {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 9.5pt;
            margin: 10px 0 4px 0;
            border-bottom: 0.5px solid #999;
            break-after: avoid;
        }}
        pre {{
            background: #f7f7f7;
            border: 0.8pt solid #333;
            padding: 4px 6px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 7.5pt;
            margin: 6px 0;
            white-space: pre-wrap;
            word-break: break-all;
            max-width: 100%;
            box-sizing: border-box;
            overflow-x: hidden;
        }}
        code {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            background: #e2e2e2;
            padding: 1px 3px;
            word-break: break-word;
        }}
        .math-block {{
            background: #fdfdfd;
            border: 0.8pt dashed #777;
            padding: 6px 10px;
            margin: 8px 0;
            text-align: center;
            overflow-x: auto;
        }}
        .math-block img {{
            max-width: 100%;
            height: auto;
            vertical-align: middle;
        }}
        .cite-item {{
            margin-bottom: 4px;
            font-size: 8pt;
            line-height: 1.3;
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
            font-size: 7.5pt;
            margin-top: 3px;
        }}
        .sig {{
            text-align: right;
            margin-top: 10px;
            font-family: "IBM Plex Mono", monospace;
        }}
        footer {{
            border-top: 1.5px solid #333;
            margin-top: 16px;
            padding-top: 6px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 7.5pt;
            text-align: center;
        }}
    </style>
</head>
<body>
    <div class="top-nav">
        <a href="/konzdat/clanky/">[← Zpět na seznam článků]</a>
        <span>ČLÁNEK {art['num']} // VYDÁNÍ {art.get('issue', 'W47')}</span>
        <a href="/konzdat/clanky/{art['slug']}/clanek.pdf">[Stáhnout tiskové PDF 600 DPI]</a>
    </div>
    <header>
        <div style="font-family:'IBM Plex Mono',monospace; font-size:9pt; font-weight:bold;">THE OBSERVATOŘ KONZDAT // ČLÁNEK {art['num']}</div>
        <h1>{art['title']}</h1>
        <div class="subtitle">{art['subtitle']}</div>
        <div class="meta-line">DATUM: {art.get('date', '19. LISTOPADU 2026')} | {art['rubric']} | AUTOR: KOF &amp; TÉCHNÉ</div>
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
    txt_lines.append(f"DATUM: {art.get('date', '19. LISTOPADU 2026')} | {art['rubric']} | AUTOR: KOF & TÉCHNÉ")
    txt_lines.append(sep)
    txt_lines.append("")

    skip = True
    for line in lines:
        if skip:
            if line.startswith("!["):
                skip = False
            continue
        if line.strip().startswith("```") or line.strip() == "$$":
            continue
        txt_lines.append(line)

    return "\n".join(txt_lines)


def build_all():
    for art in ARTICLES:
        art_dir = os.path.join(CLANKY_ROOT, art["slug"])
        os.makedirs(art_dir, exist_ok=True)
        md_path = os.path.join(art_dir, "clanek.md")
        if not os.path.exists(md_path):
            print(f"[ERR] Not found: {md_path}")
            continue

        with open(md_path, "r", encoding="utf-8") as f:
            md_content = f.read()

        # Sanitize any stray allowbreak or corrupted code fences
        clean_md = re.sub(r"\\+allowbreak(?:\{\})?", "", md_content)
        clean_md = re.sub(r"\{\s*„`(\w*)", r"```\1", clean_md)
        clean_md = re.sub(r"„`(\w*)", r"```\1", clean_md)
        clean_md = re.sub(r"„`\s*\}", r"```", clean_md)
        clean_md = re.sub(r"„`", r"```", clean_md)
        if clean_md != md_content:
            md_content = clean_md
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(md_content)
            print(f"[OK] Cleaned allowbreak/fences from {md_path}")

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
        if shutil.which("xelatex"):
            cmd = ["xelatex", "-interaction=nonstopmode", "clanek.tex"]
            res = subprocess.run(cmd, cwd=art_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            pdf_path = os.path.join(art_dir, "clanek.pdf")
            if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
                print(f"[OK] Compiled PDF: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
            else:
                print(f"[ERR] XeLaTeX failed for {art['slug']}: rc={res.returncode}")
                # print snippet of log
                log_path = os.path.join(art_dir, "clanek.log")
                if os.path.exists(log_path):
                    with open(log_path, "r", errors="ignore") as lf:
                        lines = lf.readlines()[-25:]
                        print("".join(lines))
        else:
            print(f"[INFO] xelatex not found locally on this node, skipping local PDF compilation for {art['slug']}")

if __name__ == "__main__":
    build_all()

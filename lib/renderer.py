#!/usr/bin/env python3
"""
SAMIZDAT MULTI-FORMAT RENDERER
Generates Whole Earth Catalog / Radical Software / Samizdat editions in:
1. issue.md   - Raw Markdown Catalog edition
2. issue.html  - Authentic High-Contrast Xerox Print/Web edition
3. issue.txt   - Pure ASCII Terminal Broadsheet edition
4. issue.tex   - Authentic Brutalist Trash Zine XeLaTeX source
5. issue.pdf   - Compiled 600 DPI Monochrome PDF via XeLaTeX
"""

import os
import sys
import json
import subprocess
import re
from lib.rebuild_all_clanky import markdown_to_html, markdown_to_txt, inline_md_to_html

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))

def load_reakce(issue=None):
    try:
        p = os.path.join(REPO_ROOT, "reakce.json")
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                items = json.load(f)
            if issue and issue.get("week_number", 0) >= 46:
                items = [r for r in items if r.get("cas", "") >= "2026-11-06 16:00"]
            return items
    except Exception:
        pass
    return []


def latex_escape(text):
    if not isinstance(text, str):
        return str(text)
    # We escape LaTeX specials while preserving readability
    text = text.replace('\\', r'\textbackslash{}')
    text = text.replace('&', r'\&')
    text = text.replace('%', r'\%')
    text = text.replace('$', r'\$')
    text = text.replace('#', r'\#')
    text = text.replace('_', r'\_')
    text = text.replace('{', r'\{')
    text = text.replace('}', r'\}')
    text = text.replace('~', r'\textasciitilde{}')
    text = text.replace('^', r'\textasciicircum{}')

    # Replace unicode glyphs that might be missing in monospace font
    text = text.replace('⨂', '[X]')
    text = text.replace('∞', '[INF]')
    text = text.replace('🌖', '[LUNA:WANING]')
    text = text.replace('🌕', '[LUNA:FULL]')
    text = text.replace('🌑', '[LUNA:NEW]')
    text = text.replace('🌒', '[LUNA]')
    text = text.replace('🌓', '[LUNA]')
    text = text.replace('🌔', '[LUNA]')
    text = text.replace('🌗', '[LUNA]')
    text = text.replace('🌘', '[LUNA]')
    text = text.replace('•', r'\textbullet{} ')
    text = text.replace('🧅', '[CIBULE] ')
    text = text.replace('—', '---')
    text = text.replace('–', '--')
    text = text.replace('„', ',,')
    text = text.replace('“', "''")
    text = text.replace('”', "''")
    return text

def sanitize_verbatim_for_parbox(text):
    if not isinstance(text, str):
        return str(text)
    def repl(m):
        raw = m.group(1).strip('\n')
        lines = raw.split('\n')
        out_lines = []
        for line in lines:
            escaped = (line.replace('\\', r'\textbackslash{}')
                           .replace('{', r'\{')
                           .replace('}', r'\}')
                           .replace('_', r'\_')
                           .replace('&', r'\&')
                           .replace('%', r'\%')
                           .replace('$', r'\$')
                           .replace('#', r'\#')
                           .replace('^', r'\textasciicircum{}')
                           .replace('~', r'\textasciitilde{}'))
            num_spaces = len(escaped) - len(escaped.lstrip(' '))
            leading = r'\ ' * num_spaces
            out_lines.append(r'\noindent ' + leading + escaped.lstrip(' ') + r'\par')
        return r'{\par\vspace{2pt}\fontsize{6.2pt}{7.2pt}\selectfont\ttfamily' + '\n' + '\n'.join(out_lines) + r'\vspace{2pt}}'
    return re.sub(r'\\begin\{verbatim\}(.*?)\\end\{verbatim\}', repl, text, flags=re.DOTALL)

def render_markdown(issue, output_path):
    md = []
    md.append(f"# {issue['title']} — {issue['issue_code']} (2026)")
    md.append(f"### {issue['subtitle']}\n")
    
    mh = issue['masthead']
    md.append("```")
    md.append("╔" + "═"*78 + "╗")
    md.append(f"║  THE OBSERVATOŘ KONZDAT // ISSUE {issue['issue_id']} // ENCLOSED 7-DAY CYCLE" + " "*(78 - 55) + "║")
    md.append(f"║  UZÁVĚRKA: {mh['deadline'][:64]}" + " "*(78 - len(f"║  UZÁVĚRKA: {mh['deadline'][:64]}")) + "║")
    md.append(f"║  LUNÁRNÍ FÁZE: {mh.get('moonphase', '')[:60]}" + " "*(78 - len(f"║  LUNÁRNÍ FÁZE: {mh.get('moonphase', '')[:60]}")) + "║")
    md.append(f"║  LICENCE: {mh['license'][:64]}" + " "*(78 - len(f"║  LICENCE: {mh['license'][:64]}")) + "║")
    md.append(f"║  CENA: {mh['price'][:68]}" + " "*(78 - len(f"║  CENA: {mh['price'][:68]}")) + "║")
    md.append("╚" + "═"*78 + "╝")
    md.append("```\n")

    # EDITORIAL
    md.append("## EDITORIAL // SLOVA REDAKCE")
    md.append(f"> {issue.get('editorial', '')}\n")

    # PEREX: SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES
    if issue.get('perex'):
        md.append("## PEREX // SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES\n")
        md.append(f"{issue.get('perex', '')}\n")

    # REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA
    if issue.get('articles'):
        md.append(f"## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA {issue['issue_code']}\n")
        md.append(f"> Soubor {len(issue['articles'])} schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.\n")
        for art in issue['articles']:
            md.append(f"### [TRAKTÁT {art['num']}] {art['title']}")
            if art.get('subtitle'):
                md.append(f"> *{art['subtitle']}*\n")
            if art.get('illustration'):
                ill_rel = art['illustration']
                if os.path.isabs(ill_rel):
                    ill_rel = os.path.relpath(ill_rel, REPO_ROOT)
                md.append(f"![{art.get('ill_caption', '')}](../../{ill_rel})")
                md.append(f"*{art.get('ill_caption', '')}*\n")
            md.append(f"{art.get('body', '')}\n")
            md.append("---\n")

    # SOUHRNNÉ FAKTICKÉ INFORMACE O NOVINKÁCH V KONFIGURACÍCH FLOTILY
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        md.append(f"## {ulh.get('title', 'NOVINKY V KONFIGURACÍCH FLOTILY')}")
        md.append(f"*{ulh.get('subtitle', '')}*\n")
        for hk in ulh.get('hacks', []):
            md.append(f"### {hk['title']}")
            md.append(f"{hk['procedure']}\n")

    # KAMILINY RECEPTY
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        md.append(f"## {vsc.get('title', 'KAMILINY RECEPTY')}")
        md.append(f"*{vsc.get('subtitle', '')}*\n")
        md.append(f"> {vsc.get('manifesto', '')}\n")
        for rec in vsc.get('recipes', []):
            md.append(f"### {rec['dish']}")
            md.append(f"{rec['proletarian_cure']}\n")

    # CHŘTÁN ARCHIVU DOKOŘÁN! KAREL BRZOBOHATÝ: KLÁŠTER (1989)
    cad = issue.get('chrtan_archivu_dokoran', {})
    if cad:
        md.append(f"## {cad.get('title', '')}")
        md.append(f"**{cad.get('subtitle', '')}**\n")
        md.append(f"`[{cad.get('registry', '')}]`\n")
        md.append(f"> Faksimile: https://pešek.com/konzdat/klaster.pdf | Repozitář: boxC:repos/klaster.git\n>\n> {cad.get('context', '')}\n")
        for folio in cad.get('folios', []):
            md.append(f"### {folio['ref']}\n")
            md.append(f"{folio['text']}\n")

    # HLASY Z MĚSTSKÉ VESNICE
    if issue.get('author_village_dispatches'):
        md.append("## HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ\n")
        for d in issue['author_village_dispatches']:
            md.append(f"### {d['author']} // {d['locality']}")
            md.append(f"*Prostředí: {d['environment_summary']}*\n")
            md.append(f"{d['text']}\n")

    # REDAKČNÍ RADA & SÍŤ 36 PŘISPĚVATELŮ (ACTORS.MD)
    md.append("## REDAKČNÍ RADA // EDITORIAL BOARD")
    for ed in issue.get('editorial_board', []):
        md.append(f"- **{ed['pseudonym']}** — *{ed['role']}*")
    md.append("")

    an = issue.get('actors_network', {})
    if an:
        md.append(f"## {an.get('title', 'SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ')}")
        md.append(f"*{an.get('subtitle', '')}*\n")
        for grp in an.get('groups', []):
            md.append(f"### {grp['category']}")
            for m in grp.get('members', []):
                md.append(f"- **{m['num']:02d}. {m['name']}** ({m['city']}) — {m['role']}")
            md.append("")
        md.append(f"> **{an.get('trees_summary', '')}**\n")

    # I. MANIFESTO
    if issue.get('manifesto'):
        md.append("## I. MANIFEST: REVOLUČNÍ TECHNO-OPTIMISMUS")
        md.append(f"{issue['manifesto']}\n")

    # II. OBSERVATOŘ TELEMETRY
    if issue.get('observator_dispatches', {}).get('body'):
        md.append("## II. OBSERVATOŘ TELEMETRIE: 50 Hz KONTINENTÁLNÍ DECH")
        md.append(f"{issue['observator_dispatches']['body']}\n")

    # III. 1-BIT PLATES
    if issue.get('illustrations'):
        md.append("## III. VYOBRAZENÍ A TECHNICKÉ ŠTÍTKY (1-BIT FLOYD-STEINBERG DITHER)")
        for ill in issue.get('illustrations', []):
            md.append(f"![{ill['caption']}](../../{ill['file']})")
            md.append(f"*{ill['caption']}*\n")

    # IV. ČAPKOVSKÝ FEJETON & ZÁPISNÍK Z TERÉNU
    if issue.get('lidove_noviny_1918_and_socialist_pamphlet'):
        md.append("## IV. ČAPKOVSKÝ FEJETON & ZÁPISNÍK Z TERÉNU")
        for item in issue.get('lidove_noviny_1918_and_socialist_pamphlet', []):
            md.append(f"### [{item.get('tag', '')}] {item['title']}")
            md.append(f"*Autor: {item.get('author', '')}*\n")
            md.append(f"{item['body']}\n")

    # V. CYPHERPUNKS & PERMAKULTURA
    if issue.get('cypherpunks_and_permaculture'):
        md.append("## V. CYPHER-PERMACULTURE ALLIANCE: MOLLISON (1978) ⨂ HUGHES (1993)")
        for cp in issue.get('cypherpunks_and_permaculture', []):
            md.append(f"### {cp['title']}")
            md.append(f"**{cp.get('subtitle', '')}**\n")
            md.append(f"{cp['text']}\n")

    # VI. VÝCHODNÍ COUNTERCULTURE & DUCH DNEŠKA
    if issue.get('eastern_80s_counterculture_and_nowadays'):
        md.append("## VI. VÝCHODNÍ SAMIZDAT 80. LET & DUCH DNEŠKA (1984 / 2026)")
        for ec in issue.get('eastern_80s_counterculture_and_nowadays', []):
            md.append(f"### {ec['title']}")
            md.append(f"**{ec.get('subtitle', '')}**\n")
            md.append(f"{ec['text']}\n")

    # VII. RADICAL SOFTWARE V LUNÁRNÍM CYKLU
    if issue.get('radical_software_lunar'):
        md.append("## VII. RADICAL SOFTWARE (1970) V LUNÁRNÍM CYKLU (SYNODICKÁ LUNACE #313)")
        for rs in issue.get('radical_software_lunar', []):
            md.append(f"### {rs['title']}")
            md.append(f"> \"{rs['original_quote']}\"")
            md.append(f"> — *{rs['original_attribution']}*\n")
            md.append(f"**Český překlad:**\n> \"{rs['czech_translation']}\"\n")
            md.append(f"{rs['lunar_commentary']}\n")

    # VIII. AI HACKING & REVOLUCE
    if issue.get('ai_hacking_and_revolution'):
        md.append("## VIII. AI HACKING & REVOLUČNÍ KŘEMÍK (1-BIT WEIGHTS ON CPU)")
        for ai in issue.get('ai_hacking_and_revolution', []):
            md.append(f"### [{ai.get('tag', '')}] {ai['title']}")
            md.append(f"{ai['body']}\n")

    # IX. YOUTUBE CITACE
    if issue.get('yt_subscript_quotes'):
        md.append("## IX. HLASY Z PODZEMNÍHO RADIOSPEKTRA (YT PODZEMÍ 2026)")
        for yt in issue.get('yt_subscript_quotes', []):
            md.append(f"> \"{yt['quote']}\"")
            md.append(f"> — **{yt['channel']}**\n")

    # X. NEVIDITELNÝ PES & ANCESTORS
    if issue.get('neviditelny_pes_and_ancestors'):
        md.append("## X. Z ARCHIVU NEVIDITELNÉHO PSA & DEVADESÁTKOVÝ UNDERGROUND")
        for np in issue.get('neviditelny_pes_and_ancestors', []):
            md.append(f"### {np['title']}")
            md.append(f"*Autor: {np['author']}*\n")
            md.append(f"{np['text']}\n")

    # XI. WEB 1.0 MANIFESTY
    if issue.get('web10_manifestos'):
        md.append("## XI. HLASY MALÉHO WEBU & BBS SAMIZDATU (BILINGUAL 2026)")
        for w in issue.get('web10_manifestos', []):
            md.append(f"### {w['title']}")
            md.append(f"*{w['origin']}*\n")
            md.append(f"{w['body']}\n")

    # XII. KULTURNÍ PODZEMÍ: DIVADLO, FILM, AKADEMIE, GALERIE
    tfa = issue.get('theatre_film_art_news', {})
    if tfa:
        md.append(f"## XII. {tfa.get('title', 'KULTURNÍ PODZEMÍ')}")
        md.append(f"**{tfa.get('subtitle', '')}**\n")
        for d in tfa.get('dispatches', []):
            md.append(f"### [{d.get('tag', '')}] {d['venue']}")
            md.append(f"{d['text']}\n")

    # XII.B. IN MEMORIAM
    im = issue.get('in_memoriam_departures', {})
    if im:
        md.append(f"## XII.B. {im.get('title', 'IN MEMORIAM')}")
        md.append(f"**{im.get('subtitle', '')}**\n")
        for dep in im.get('departures', []):
            md.append(f"### {dep['name']} — *{dep['role']}*")
            md.append(f"{dep['eulogy']}\n")

    # XII.C. ESOTERIC ORLOJ
    eo = issue.get('esoteric_orloj', {})
    if eo:
        md.append(f"## XII.C. {eo.get('title', 'STAROMĚSTSKÝ ORLOJ')}")
        md.append(f"**{eo.get('subtitle', '')}**\n")
        md.append(f"{eo.get('astrolabe_reading', '')}\n")
        md.append("### MECHANICKÉ ALLEGORIE KŘEMÍKU:")
        for fig in eo.get('allegorical_figures', []):
            md.append(f"- **{fig['name']}**: {fig['action']}")
        md.append("")

    # XII.D. LOST AND FOUND
    laf = issue.get('lost_and_found', {})
    if laf:
        md.append(f"## XII.D. {laf.get('title', 'ZTRÁTY A NÁLEZY')}")
        md.append(f"**{laf.get('subtitle', '')}**\n")
        for item in laf.get('items', []):
            md.append(f"### [{item['type']}] {item['item']}")
            md.append(f"{item['details']}\n")

    # XIII. HISTORICKÉ PARALELY
    if issue.get('historical_parallels'):
        md.append("## XIII. HISTORICKÉ PARALELY A KYBERNETICKÁ LINIE")
        for hp in issue.get('historical_parallels', []):
            md.append(f"### {hp['title']}")
            md.append(f"**{hp['subtitle']}**\n")
            md.append(f"{hp['text']}\n")

    # XIV. HARDWARE & KERNEL HACKS
    if issue.get('distantly_related_hacks'):
        md.append("## XIV. RECENT HARDWARE & KERNEL HACKS")
        for h in issue.get('distantly_related_hacks', []):
            md.append(f"### {h['title']} (Op: {h['author']})")
            md.append(f"{h['body']}\n")

    # XV. ACADEMIC & ARXIV SPIKES
    if issue.get('academic_intellectual_spikes'):
        md.append("## XV. ACADEMIC SPIKES & WORLD INTELLECTUAL CURRENTS (arXiv.org / 2026)")
        for a in issue.get('academic_intellectual_spikes', []):
            md.append(f"### {a['thinker']} — {a['concept']}")
            md.append(f"{a['reflection']}\n")

    # XV.B. COMPLETELY USELESS INFORMATION
    cui = issue.get('completely_useless_information', {})
    if cui:
        md.append(f"## XV.B. {cui.get('title', 'ZCELA ZBYTEČNÉ INFORMACE')}")
        md.append(f"**{cui.get('subtitle', '')}**\n")
        for f in cui.get('facts', []):
            md.append(f"- **[{f['num']}]** {f['fact']}")
        md.append("")

    # ŽIŽKOVSKÉ URBAN LEGENDY & MYSTIKA
    zlb = issue.get('zizkovske_legendy_a_bizar', {})
    if zlb:
        md.append(f"## XV.C. {zlb.get('title', 'ŽIŽKOVSKÉ URBAN LEGENDY')}")
        md.append(f"*{zlb.get('subtitle', '')}*\n")
        for st in zlb.get('stories', []):
            md.append(f"### • {st['figure']}")
            md.append(f"> **Reálné ukotvení:** {st['grounding']}\n")
            md.append(f"{st['story']}\n")

    # UŽITEČNÉ HACKY PRO ŽIVOT
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        md.append(f"## XV.D. {ulh.get('title', 'UŽITEČNÉ HACKY PRO ŽIVOT')}")
        md.append(f"**{ulh.get('subtitle', '')}**\n")
        for idx, hk in enumerate(ulh.get('hacks', []), 1):
            md.append(f"### [{idx}] {hk['title']}")
            md.append(f"{hk['procedure']}\n")

    # VAŘÍME S CIBULÍ: VŠECHNY RECEPTY, KTERÉ CIBULI NEZMIŇUJÍ
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        md.append(f"## XV.D.2. {vsc.get('title', 'VAŘÍME S CIBULÍ')}")
        md.append(f"*{vsc.get('subtitle', '')}*\n")
        md.append(f"> {vsc.get('manifesto', '')}\n")
        for rec in vsc.get('recipes', []):
            md.append(f"### 🧅 {rec['dish']}")
            md.append(f"- **Měšťácký omyl (bez cibule):** *{rec['bourgeois_version']}*")
            md.append(f"- **Dělnická náprava:** {rec['proletarian_cure']}\n")

    # LIDL TÝDEN: AKČNÍ LETÁK
    lwd = issue.get('lidl_week_discounts', {})
    if lwd:
        md.append(f"## XV.E. {lwd.get('title', 'LIDL TÝDEN: AKČNÍ LETÁK')}")
        md.append(f"**{lwd.get('subtitle', '')}**\n")
        md.append(f"> {lwd.get('intro', '')}\n")
        for it in lwd.get('items', []):
            md.append(f"### {it['name']} — `{it['price']}`")
            md.append(f"- **Využití v praxi & hack:** {it['hack']}\n")

    # TRASH PSY XEROX EASTER EGGS
    eeg = issue.get('easter_eggs_and_glitches', {})
    if eeg:
        md.append("```")
        md.append(f"[!] {eeg.get('hacked_machine_status', '')}")
        for qe in eeg.get('quotes_and_eggs', []):
            md.append(f">> {qe}")
        md.append("```\n")

    # XVI. SELLING BULLSHIT FROM FUTURE (INZERCE)
    if issue.get('fake_classified_ads'):
        md.append("## XVI. SELLING BULLSHIT FROM FUTURE // NEKONVENČNÍ INZERCE")
        md.append("*[WHOLE EARTH ACCESS CATALOG / INZERÁTY ZE SPEKULATIVNÍ BUDOUCNOSTI]*\n")
        for ad in issue.get('fake_classified_ads', []):
            md.append(f"### [{ad['tag']}] {ad['title']}")
            md.append(f"**CENA:** `{ad['price']}`\n")
            md.append(f"{ad['copy']}\n")

    # XVII. KOSMICKÁ SMYČKA & HOROSKOP
    cel = issue.get('cosmic_endless_loop', {})
    if cel:
        md.append(f"## XVII. {cel.get('title', '')}")
        md.append(f"**{cel.get('subtitle', '')}**\n")
        md.append(f"{cel.get('body', '')}\n")
        md.append("### SPEKULATIVNÍ HOROSKOP KŘEMÍKOVÝCH DUŠÍ (LUNACE #313):")
        for sh in cel.get('silicon_horoscope', []):
            md.append(f"- **{sh['sign']}**: {sh['prophecy']}")
        md.append("")

    # XVIII. VELMI RANÉ A POZDNÍ PŘÍSPĚVKY
    els = issue.get('very_early_and_late_submissions', {})
    if els:
        md.append(f"## XVIII. {els.get('title', '')}")
        md.append(f"**{els.get('subtitle', '')}**\n")
        md.append(f"> *{els.get('motto', '')}*\n")
        md.append(f"*{els.get('enclosure_note', '')}*\n")
        for entry in els.get('entries', []):
            md.append(f"### [{entry['timestamp']}] {entry['heading']}")
            md.append(f"*Odesilatel / Místo: {entry['origin']}*\n")
            md.append(f"{entry['text']}\n")

    # ZÁVĚREČNÝ PEREX
    if issue.get('perex'):
        md.append("## ZÁVĚREČNÝ PEREX // SEDMIDENNÍ BILANCE FLOTILY A KRONIKA DNŮ")
        md.append(f"> {issue.get('perex', '')}\n")

    # REAKCE ČTENÁŘŮ (Web 1.0 Kniha návštěv)
    reakce_list = load_reakce(issue)
    md.append("## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV")
    md.append("*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*\n")
    if reakce_list:
        for r in reakce_list:
            md.append(f"### [{r.get('cas', '')}] {r.get('jmeno', 'Anonym')} // {r.get('odkud', 'Městská vesnice')}")
            md.append(f"> {r.get('vzkaz', '')}\n")
    else:
        md.append("> *Zatím žádné vzkazy. Buďte první!*\n")
    md.append("*Máte vzkaz, reakci nebo hlášení z terénu? Napište do knihy návštěv na http://pešek.com/konzdat/#reakce (stačí vyřešit jednoduchou Web 1.0 captchu 3 + 4).*\n")

    # XIX. KONTAKT NA REDAKCI
    rc = issue.get('redaction_contact', {})
    if rc:
        md.append(f"## XIX. {rc.get('title', 'KONTAKT NA REDAKCI')}")
        md.append(f"**{rc.get('motto', '')}**\n")
        for ch in rc.get('channels', []):
            md.append(f"### {ch['medium']}")
            md.append(f"- **Souřadnice:** `{ch['coordinate']}`")
            md.append(f"- **Protokol:** {ch['protocol']}\n")
        md.append(f"*{rc.get('submission_rules', '')}*\n")

    md.append("---")
    md.append(f"*{issue['masthead']['printer']} // End of file — loop resets at next epoch.*")

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    return output_path

def render_html(issue, output_path):
    css = """
    @font-face {
        font-family: 'UniversLT';
        src: url('assets/fonts/UniversLTStd.otf') format('opentype');
        font-weight: normal;
        font-style: normal;
    }
    @font-face {
        font-family: 'UniversLT';
        src: url('assets/fonts/UniversLTStd-Obl.otf') format('opentype');
        font-weight: normal;
        font-style: italic;
    }
    @font-face {
        font-family: 'UniversLT';
        src: url('assets/fonts/UniversLTStd-Bold.otf') format('opentype');
        font-weight: bold;
        font-style: normal;
    }
    @font-face {
        font-family: 'UniversLTLight';
        src: url('assets/fonts/UniversLTStd-Light.otf') format('opentype');
        font-weight: 300;
        font-style: normal;
    }
    @font-face {
        font-family: 'PlantinStd';
        src: url('assets/fonts/PlantinStd.otf') format('opentype');
        font-weight: normal;
        font-style: normal;
    }
    @font-face {
        font-family: 'PlantinStd';
        src: url('assets/fonts/PlantinStd-Italic.otf') format('opentype');
        font-weight: normal;
        font-style: italic;
    }
    @font-face {
        font-family: 'PlantinStd';
        src: url('assets/fonts/PlantinStd-Semibold.otf') format('opentype');
        font-weight: 600;
        font-style: normal;
    }
    @font-face {
        font-family: 'PlantinStd';
        src: url('assets/fonts/PlantinStd-Bold.otf') format('opentype');
        font-weight: bold;
        font-style: normal;
    }
    @font-face {
        font-family: 'FolioBoldCond';
        src: url('assets/fonts/Folio-TEE-BoldCondensed.ttf') format('truetype');
    }
    @font-face {
        font-family: 'FolioMedium';
        src: url('assets/fonts/Folio-TEE-Medium.ttf') format('truetype');
    }
    @font-face {
        font-family: 'FolioExtraBold';
        src: url('assets/fonts/FOLIOXB.TTF') format('truetype');
    }
    @font-face {
        font-family: 'CompactaBlack';
        src: url('assets/fonts/Compacta-PEE-Black.ttf') format('truetype');
    }
    @font-face {
        font-family: 'AlteHaasGrotesk';
        src: url('assets/fonts/AlteHaasGroteskBold.ttf') format('truetype');
    }
    @font-face {
        font-family: 'GoudyBookletter';
        src: url('assets/fonts/GoudyBookletter1911.otf') format('opentype');
    }
    @font-face {
        font-family: 'PosterBodoni';
        src: url('assets/fonts/PosterBodoni.ttf') format('truetype');
    }
    @font-face {
        font-family: 'BodoniBT';
        src: url('assets/fonts/BodoniBT.ttf') format('truetype');
    }
    @font-face {
        font-family: 'CenturySch';
        src: url('assets/fonts/CenturySchTEE.ttf') format('truetype');
    }
    @font-face {
        font-family: 'IBMPlexSerif';
        src: url('assets/fonts/IBMPlexSerif-Regular.ttf') format('truetype');
        font-weight: normal;
        font-style: normal;
    }
    @font-face {
        font-family: 'IBMPlexSerif';
        src: url('assets/fonts/IBMPlexSerif-Italic.ttf') format('truetype');
        font-weight: normal;
        font-style: italic;
    }
    @font-face {
        font-family: 'IBMPlexSerif';
        src: url('assets/fonts/IBMPlexSerif-Bold.ttf') format('truetype');
        font-weight: bold;
        font-style: normal;
    }
    @font-face {
        font-family: 'Andron';
        src: url('assets/fonts/AndronFreefont.ttf') format('truetype');
    }
    @page {
        size: A4 portrait;
        margin: 10mm;
    }
    body {
        font-family: 'PlantinStd', 'GoudyBookletter', 'CenturySch', 'IBMPlexSerif', Georgia, serif;
        font-kerning: normal;
        font-feature-settings: "kern" 1, "liga" 1, "clig" 1;
        -webkit-font-smoothing: antialiased;
        text-rendering: optimizeLegibility;
        background-color: #dcdcdc;
        color: #555555;
        margin: 0;
        padding: 16px;
        line-height: 1.45;
        font-size: 10.5pt;
    }
    p, .box p, .box-invert p, .col p {
        text-align: justify;
        text-justify: inter-word;
        hyphens: auto;
        -webkit-hyphens: auto;
    }
    .quote, .free-text, .ragged, .plate-caption, .ad-card, .stamp, footer, .masthead-bar {
        text-align: left;
    }
    .author-sig {
        text-align: right;
        font-style: italic;
        font-size: 8pt;
        margin-top: 4px;
        color: #555555;
    }
    .page-border {
        border: 3px solid #555555;
        padding: 18px;
        position: relative;
        background: #e3e3e3;
        box-shadow: 4px 4px 0px #555555;
    }
    .cross {
        position: absolute;
        font-size: 16pt;
        font-weight: 900;
        color: #555555;
    }
    .tl { top: 4px; left: 8px; }
    .tr { top: 4px; right: 8px; }
    .bl { bottom: 4px; left: 8px; }
    .br { bottom: 4px; right: 8px; }

    header {
        border-bottom: 4px double #555555;
        padding-bottom: 8px;
        margin-bottom: 14px;
        text-align: center;
    }
    h1 {
        font-family: 'UniversLT', 'FolioBoldCond', sans-serif;
        font-kerning: normal;
        font-feature-settings: "kern" 1, "liga" 1;
        font-size: 30pt;
        letter-spacing: 0.4px;
        margin: 6px 0;
        text-transform: uppercase;
        font-weight: bold;
        color: #555555;
    }
    .subtitle {
        font-family: 'UniversLT', sans-serif;
        font-kerning: normal;
        font-feature-settings: "kern" 1;
        font-size: 10.5pt;
        font-weight: bold;
        letter-spacing: 0.3px;
        margin: 4px 0;
        color: #555555;
    }
    .masthead-bar {
        font-family: 'UniversLT', sans-serif;
        font-kerning: normal;
        font-feature-settings: "kern" 1;
        border-top: 2px solid #555555;
        border-bottom: 2px solid #555555;
        display: flex;
        justify-content: space-between;
        font-size: 8pt;
        padding: 4px 0;
        margin-top: 6px;
        font-weight: bold;
        flex-wrap: wrap;
        gap: 6px;
        color: #555555;
    }
    .columns {
        display: flex;
        gap: 20px;
    }
    .col {
        flex: 1;
    }
    .col + .col {
        border-left: 2px solid #444444;
        padding-left: 20px;
    }
    .art-two-col {
        column-count: 2;
        column-gap: 28px;
        column-rule: 1.5px solid #444444;
        text-align: justify;
        hyphens: auto;
        -webkit-hyphens: auto;
        font-size: 8.4pt;
        line-height: 1.44;
        color: #222222;
    }
    @media (max-width: 760px) {
        .art-two-col {
            column-count: 1;
            column-rule: none;
        }
        .columns {
            flex-direction: column;
        }
        .col + .col {
            border-left: none;
            padding-left: 0;
        }
    }
    .art-two-col h4 {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 8.8pt;
        text-transform: uppercase;
        border-bottom: 1px solid #555555;
        padding-bottom: 2px;
        margin: 10px 0 5px 0;
        color: #222222;
        break-after: avoid;
        text-align: left;
    }
    .art-two-col p {
        margin: 0 0 7px 0;
    }
    .art-two-col ul, .art-two-col ol {
        margin: 4px 0 8px 18px;
        padding: 0;
    }
    .art-two-col li {
        margin-bottom: 3px;
    }
    .art-two-col pre {
        background: #d4d4d4;
        border: 1px solid #555555;
        padding: 6px 8px;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 7.2pt;
        line-height: 1.25;
        white-space: pre-wrap;
        overflow-x: auto;
        break-inside: avoid;
        text-align: left;
    }
    .art-two-col code {
        font-family: 'IBM Plex Mono', monospace;
        background: #d8d8d8;
        padding: 0 3px;
        font-size: 8pt;
    }
    .art-two-col pre code {
        background: none;
        padding: 0;
        font-size: inherit;
    }
    .art-two-col blockquote {
        border-left: 3px solid #333333;
        background: #dadada;
        margin: 6px 0;
        padding: 5px 9px;
        font-style: italic;
        break-inside: avoid;
    }
    .box {
        border: 2px solid #555555;
        padding: 12px;
        margin-bottom: 14px;
        background: #e3e3e3;
        box-shadow: 3px 3px 0px #555555;
        position: relative;
    }
    .box-invert {
        background: #555555;
        color: #e3e3e3;
        border: 2px solid #555555;
        padding: 12px;
        margin-bottom: 14px;
        box-shadow: 3px 3px 0px #777777;
        position: relative;
    }
    .box-invert h2, .box-invert h3, .box-invert p {
        color: #e3e3e3;
    }
    h2 {
        font-family: 'UniversLT', sans-serif;
        font-kerning: normal;
        font-feature-settings: "kern" 1, "liga" 1;
        font-weight: bold;
        font-size: 11.5pt;
        text-transform: uppercase;
        border-bottom: 2px solid #555555;
        padding-bottom: 4px;
        margin-top: 0;
        letter-spacing: 0.2px;
        color: #555555;
    }
    h3 {
        font-family: 'UniversLT', sans-serif;
        font-kerning: normal;
        font-feature-settings: "kern" 1, "liga" 1;
        font-weight: bold;
        font-size: 9.5pt;
        text-transform: uppercase;
        letter-spacing: 0.1px;
        margin: 8px 0 3px 0;
        color: #555555;
    }
    .quote {
        border: 2px solid #555555;
        border-left: 6px solid #555555;
        padding: 8px 12px;
        font-style: italic;
        margin: 10px 0;
        font-size: 8.5pt;
        background: #dedede;
        color: #555555;
    }
    .plate {
        text-align: center;
        margin: 10px 0;
        border: 1px dashed #555555;
        padding: 6px;
        background: #e3e3e3;
        position: relative;
    }
    .plate img {
        max-width: 100%;
        height: auto;
        image-rendering: pixelated;
        filter: contrast(135%) grayscale(100%);
        opacity: 0.88;
    }
    .plate-caption {
        font-size: 7.5pt;
        margin-top: 4px;
        text-align: left;
        color: #555555;
    }
    .ad-card {
        border: 2px dashed #555555;
        padding: 8px;
        margin-bottom: 10px;
        background: #e3e3e3;
        position: relative;
    }
    .ad-header {
        display: flex;
        justify-content: space-between;
        font-weight: bold;
        font-size: 8pt;
        border-bottom: 1px solid #555555;
        padding-bottom: 2px;
        margin-bottom: 4px;
        color: #555555;
    }
    .ad-price {
        background: #555555;
        color: #e3e3e3;
        padding: 1px 4px;
        font-size: 7.5pt;
    }
    .ad-body {
        font-size: 8pt;
        line-height: 1.25;
        color: #555555;
    }
    .stamp {
        border: 2px solid #555555;
        color: #555555;
        display: inline-block;
        padding: 3px 8px;
        font-weight: bold;
        transform: rotate(-1.5deg);
        font-size: 7.5pt;
        text-transform: uppercase;
    }
    footer {
        border-top: 2px solid #555555;
        padding-top: 6px;
        margin-top: 14px;
        font-size: 7.5pt;
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        color: #555555;
    }
    #editor-bar {
        position: fixed;
        bottom: 12px;
        right: 12px;
        z-index: 99999;
        background: #333333;
        color: #e3e3e3;
        border: 2px solid #e3e3e3;
        padding: 8px 12px;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        display: none; /* Skryto ve výchozím stavu, aktivuje se pouze při ?edit v URL nebo Alt+E */
        gap: 8px;
        align-items: center;
        box-shadow: 4px 4px 0px rgba(0,0,0,0.5);
    }
    #editor-bar button {
        background: #e3e3e3;
        color: #555555;
        border: 1px solid #555555;
        padding: 4px 8px;
        font-weight: bold;
        cursor: pointer;
        font-family: inherit;
        font-size: 11px;
    }
    #editor-bar button:hover {
        background: #ffeb3b;
        color: #000;
    }
    @media print {
        body { background: #e3e3e3; color: #555555; padding: 0; }
        .page-border { box-shadow: none; border-width: 1.5px; }
        #editor-bar, .delete-block-btn { display: none !important; }
    }
    """

    html = []
    html.append("<!DOCTYPE html>")
    html.append("<html lang='cs-CZ'>")
    html.append("<head>")
    html.append("<meta charset='utf-8'>")
    html.append(f"<title>{issue['issue_code']} — {issue['title']}</title>")
    html.append(f"<style>{css}</style>")
    html.append("</head>")
    html.append("<body>")
    html.append("<div class='page-border'>")
    html.append("<span class='cross tl'>+</span><span class='cross tr'>+</span>")
    html.append("<span class='cross bl'>+</span><span class='cross br'>+</span>")

    # Header
    mh = issue['masthead']
    html.append("<header>")
    html.append(f"<div class='stamp'>OFFLINE-FIRST KONZDAT // ISSUE {issue['issue_id']} (2026) // COPYLEFT CC0</div>")
    html.append(f"<h1>{issue['title']}</h1>")
    html.append(f"<div class='subtitle'>{issue['subtitle']}</div>")
    html.append("<div class='masthead-bar'>")
    html.append(f"<span>VOL: {mh['volume']}</span>")
    html.append(f"<span>CYKLUS: {mh['cycle']}</span>")
    html.append(f"<span>UZÁVĚRKA: {mh['deadline']}</span>")
    html.append(f"<span>LUNA: {mh.get('moonphase', '')}</span>")
    html.append(f"<span>CENA: {mh['price']}</span>")
    html.append("</div>")
    html.append("</header>")

    # Navigation Bar for Permalinks (pešek.com/konzdat)
    cur_code = issue.get("issue_code", "Log_26_W46")
    html.append("<div class='masthead-bar' style='background:#eaeaea; border:1px solid #777; padding:4px 8px; margin-bottom:12px; font-family:monospace; font-size:8pt;'>")
    html.append("<span><strong>ARCHIV VYDÁNÍ (PERMALINKY):</strong></span> ")
    html.append(f"<a href='/konzdat/{cur_code}/' style='color:#000; font-weight:bold; margin-right:8px;'>[{cur_code} (Aktuální)]</a> ")
    for past in ["Log_26_W45", "Log_26_W44"]:
        if past != cur_code:
            html.append(f"<a href='/konzdat/{past}/' style='color:#444; margin-right:8px;'>[{past}]</a> ")
    html.append("<a href='/konzdat/perex/' style='color:#004d40; font-weight:bold; margin-right:8px;'>[Perex: Kronika flotily]</a> ")
    html.append("<a href='/konzdat/clanky/' style='color:#a00; font-weight:bold; margin-right:8px;'>[Články / Traktáty]</a> ")
    html.append("<span style='color:#888;'>| Stálá adresa: <a href='https://pešek.com/konzdat/' style='color:#0066cc;'>pešek.com/konzdat</a></span>")
    html.append("</div>")

    # EDITORIAL
    html.append("<div class='box' style='border: 2px solid #555555; box-shadow: 3px 3px 0px #555555; margin-bottom: 14px;'>")
    html.append("<h2>EDITORIAL // SLOVA REDAKCE</h2>")
    html.append(f"<div style='font-size:8.5pt; line-height:1.4; font-style:italic; white-space: pre-line;'>{inline_md_to_html(issue.get('editorial', ''))}</div>")
    html.append("</div>")

    # PEREX: SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES
    if issue.get('perex'):
        html.append("<div class='box' style='border: 3px solid #000; background:#f9f9f9; box-shadow: 4px 4px 0px #000; margin-bottom: 14px;'>")
        html.append("<h2>PEREX // SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES</h2>")
        html.append(f"<div style='font-size:8.5pt; line-height:1.45; white-space: pre-line;'>{issue.get('perex', '')}</div>")
        html.append("</div>")

    # REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA (POUZE SCHVÁLENÉ ČLÁNKY — APPROVED)
    all_meta = issue.get('all_articles_meta') or []
    approved_arts = issue.get('articles') or []
    if approved_arts or all_meta:
        total_cnt = len(all_meta) if all_meta else len(approved_arts)
        app_cnt = len(approved_arts)
        html.append("<div class='box' style='border: 3px solid #222; box-shadow: 4px 4px 0px #222; margin-bottom: 18px; background: #e8e8e8;'>")
        html.append(f"<h2>REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA {issue['issue_code']}</h2>")
        html.append("<div style='font-size:8pt; margin-bottom:10px; font-style:italic;'>Do současného čísla a výtisku vstupují výhradně články, které prošly redakčním schválením (tlačítko <b>[ APPROVED ]</b> u článku). Samostatný sedmidenní Perex flotily je dostupný na <a href='/konzdat/perex/' style='color:#004d40; font-weight:bold;'>pešek.com/konzdat/perex/</a>.</div>")
        html.append(f"<div style='background:#dcdcdc; border:1px solid #444; padding:8px 10px; margin-bottom:14px; font-family:monospace; font-size:8pt;'>")
        html.append(f"<div style='display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;'>")
        html.append(f"<span><b>STAV SCHVÁLENÍ DO ČÍSLA:</b> <span id='approved-counter' style='background:#004d40; color:#fff; padding:1px 6px; font-weight:bold;'>{app_cnt} / {total_cnt} APPROVED</span></span>")
        html.append(f"<a href='/konzdat/clanky/' style='color:#111; font-weight:bold; text-decoration:underline;'>[Otevřít katalog všech článků (/konzdat/clanky/)]</a>")
        html.append("</div>")
        if all_meta:
            open_attr = " open" if app_cnt == 0 else ""
            html.append(f"<details style='margin-top:6px;'{open_attr}><summary style='cursor:pointer; font-weight:bold; color:#222;'>[ + Přehled a schvalování článků pro toto číslo ({app_cnt}/{total_cnt} schváleno) ]</summary>")
            html.append("<div style='margin-top:8px; display:flex; flex-direction:column; gap:5px;'>")
            for m in all_meta:
                mslug = m.get('slug', '')
                mapp = bool(m.get('approved', False))
                btn_bg = "#004d40" if mapp else "#eee"
                btn_fg = "#fff" if mapp else "#222"
                btn_txt = "✓ APPROVED (V ČÍSLE)" if mapp else "☐ APPROVE DO ČÍSLA"
                html.append(f"<div style='display:flex; justify-content:space-between; align-items:center; gap:8px; background:#e8e8e8; border:1px solid #777; padding:4px 8px;'>")
                html.append(f"<div><b>[{m.get('num', '')}]</b> <a href='/konzdat/clanky/{mslug}/clanek.html' style='color:#111; font-weight:bold; text-decoration:none;'>{m.get('title', '')}</a></div>")
                html.append(f"<button type='button' class='konzdat-approve-btn' data-slug='{mslug}' data-approved='{'1' if mapp else '0'}' onclick='toggleArticleApproval(\"{mslug}\", this, true)' style='font-family:monospace; font-size:7.5pt; font-weight:bold; padding:2px 8px; cursor:pointer; border:1px solid #222; background:{btn_bg}; color:{btn_fg}; white-space:nowrap;'>{btn_txt}</button>")
                html.append("</div>")
            html.append("</div></details>")
        html.append("</div>")
        if not approved_arts:
            html.append("<div style='background:#f4f4f4; border:1.5px dashed #555; padding:14px; text-align:center; font-size:8.5pt; color:#333;'>Zatím nebyl do současného čísla schválen žádný článek. Otevřete vybraný článek v přehledu výše nebo na <a href='/konzdat/clanky/' style='color:#004d40; font-weight:bold;'>/konzdat/clanky/</a> a stiskněte tlačítko <b>[ APPROVED ]</b>.</div>")
        for art in approved_arts:
            slug = art.get('slug', '')
            html.append(f"<article data-slug='{slug}' style='background:#ededed; border:1.5px solid #444; padding:14px 16px; margin-bottom:16px; box-shadow: 3px 3px 0px #777;'>")
            html.append("<div style='display:flex; justify-content:space-between; align-items:baseline; flex-wrap:wrap; gap:8px; border-bottom:2px solid #333; padding-bottom:6px; margin-bottom:8px;'>")
            html.append(f"<div style='display:flex; align-items:baseline; gap:8px;'><span style='background:#222; color:#fff; font-size:8.5pt; font-weight:bold; padding:2px 7px;'>{art.get('num', '')}</span><h3 style='margin:0; font-size:10.5pt; color:#111;'>{art.get('title', '')}</h3></div>")
            if slug:
                html.append(f"<div style='font-size:7.5pt; font-family:monospace; display:flex; align-items:center; gap:6px;'><button type='button' class='konzdat-approve-btn' data-slug='{slug}' data-approved='1' onclick='toggleArticleApproval(\"{slug}\", this, true)' style='font-family:monospace; font-size:7.5pt; font-weight:bold; padding:2px 7px; cursor:pointer; border:1px solid #002b24; background:#004d40; color:#fff;'>✓ APPROVED</button> · <a href='/konzdat/clanky/{slug}/clanek.html' style='color:#111; font-weight:bold; text-decoration:underline;'>[Samostatný článek]</a> · <a href='/konzdat/clanky/{slug}/clanek.pdf' style='color:#a00; font-weight:bold; text-decoration:underline;'>[600 DPI PDF]</a></div>")
            html.append("</div>")
            if art.get('subtitle'):
                html.append(f"<div style='font-size:8.5pt; font-style:italic; color:#333; margin-bottom:10px; border-bottom:1px dashed #777; padding-bottom:6px;'>{inline_md_to_html(art['subtitle'])}</div>")
            html.append("<div class='art-two-col'>")
            if art.get('illustration'):
                ill_rel = art['illustration']
                if os.path.isabs(ill_rel):
                    ill_rel = os.path.relpath(ill_rel, REPO_ROOT)
                ill_rel = re.sub(r"^(\.\./)+", "", ill_rel)
                html.append(f"<figure style='text-align:center; margin:0 0 10px 0; padding:6px; background:#e2e2e2; border:1px solid #444; break-inside:avoid;'><img src='../../{ill_rel}' alt='{art.get('title', '')}' style='max-width:100%; height:auto; border:1px solid #333; display:block; margin:0 auto 4px auto;' /><figcaption style='font-size:7.2pt; font-style:italic; color:#333; text-align:left; line-height:1.25;'>{inline_md_to_html(art.get('ill_caption', ''))}</figcaption></figure>")
            html.append(markdown_to_html(art.get('body', '')))
            html.append("</div>")
            html.append("</article>")
        html.append("""<script>
function toggleArticleApproval(slug, btn, reloadIssue) {
    if (btn) { btn.disabled = true; btn.textContent = 'Ukládám...'; }
    fetch('/konzdat/approve.php', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({slug: slug, toggle: true})
    })
    .then(function(r) { return r.json(); })
    .then(function(data) {
        if (data && data.status === 'ok') {
            if (reloadIssue) {
                window.location.reload();
            }
        } else {
            alert('Chyba při ukládání schválení: ' + (data && data.message ? data.message : 'neznámá chyba'));
            if (btn) btn.disabled = false;
        }
    })
    .catch(function(err) {
        alert('Chyba spojení se serverem: ' + err);
        if (btn) btn.disabled = false;
    });
}
</script>""")
        html.append("</div>")

    # SOUHRNNÉ FAKTICKÉ INFORMACE O NOVINKÁCH V KONFIGURACÍCH FLOTILY
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        html.append("<div class='box' style='border: 2px solid #555555; box-shadow: 3px 3px 0px #555555; margin-bottom: 14px;'>")
        html.append(f"<h2>{ulh.get('title', 'NOVINKY V KONFIGURACÍCH FLOTILY')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:8px;'>{ulh.get('subtitle', '')}</div>")
        for hk in ulh.get('hacks', []):
            html.append("<div style='margin-bottom:8px; border-left:3px solid #555555; padding-left:8px;'>")
            html.append(f"<h3 style='margin-bottom:2px; font-size:8pt;'>{hk['title']}</h3>")
            html.append(f"<p style='font-size:7.5pt; line-height:1.35; white-space: pre-line;'>{hk['procedure']}</p>")
            html.append("</div>")
        html.append("</div>")

    # KAMILINY RECEPTY
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        html.append("<div class='box' style='border: 2px solid #555555; box-shadow: 3px 3px 0px #555555; margin-bottom: 14px;'>")
        html.append(f"<h2>{vsc.get('title', 'KAMILINY RECEPTY')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{vsc.get('subtitle', '')}</div>")
        html.append(f"<p style='font-size:7.5pt; font-style:italic;'>{vsc.get('manifesto', '')}</p>")
        for rec in vsc.get('recipes', []):
            html.append("<div style='margin-bottom:10px; border-left:3px solid #000; padding-left:8px;'>")
            html.append(f"<h3 style='margin-bottom:2px; font-size:8pt;'>{rec['dish']}</h3>")
            html.append(f"<p style='font-size:7.5pt; line-height:1.35; white-space: pre-line;'>{rec['proletarian_cure']}</p>")
            html.append("</div>")
        html.append("</div>")

    # CHŘTÁN ARCHIVU DOKOŘÁN! KAREL BRZOBOHATÝ: KLÁŠTER (1989)
    cad = issue.get('chrtan_archivu_dokoran', {})
    if cad:
        html.append("<div class='box' style='border-left: 5px solid #555555; margin-bottom: 14px;'>")
        html.append(f"<h2>{cad.get('title', '')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>{cad.get('subtitle', '')}</div>")
        html.append(f"<div style='font-size:7pt; font-family:monospace; background:#555555; color:#e3e3e3; padding:2px 4px; margin:4px 0;'>[{cad.get('registry', '')}]</div>")
        html.append(f"<p style='font-size:7.5pt; margin-bottom:6px;'>Faksimile: <a href='https://pešek.com/konzdat/klaster.pdf' style='color:#0066cc; font-weight:bold;'>klaster.pdf</a> | Repozitář: <code>boxC:repos/klaster.git</code></p>")
        html.append(f"<p style='font-size:7.5pt; font-style:italic;'>{cad.get('context', '')}</p>")
        for folio in cad.get('folios', []):
            html.append(f"<h3 style='font-size:8pt; margin-top:6px;'>{folio['ref']}</h3>")
            html.append(f"<p style='font-size:7.5pt; line-height:1.35; white-space: pre-line;'>{folio['text']}</p>")
        html.append("</div>")

    # HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ
    if issue.get('author_village_dispatches'):
        html.append("<div class='box' style='border: 2px solid #555555; box-shadow: 3px 3px 0px #555555; margin-bottom: 14px;'>")
        html.append("<h2>HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ</h2>")
        html.append("<div class='art-two-col'>")
        for d in issue['author_village_dispatches']:
            html.append("<div style='margin-bottom:12px; border-left:3px solid #555555; padding-left:10px; break-inside:avoid;'>")
            html.append(f"<h3 style='margin-bottom:2px;'>{d['author']} // {d['locality']}</h3>")
            html.append(f"<div style='font-size:7.5pt; font-style:italic; color:#444; margin-bottom:4px;'>Prostředí: {inline_md_to_html(d['environment_summary'])}</div>")
            html.append(f"<p style='font-size:8.2pt; line-height:1.4; white-space: pre-line;'>{inline_md_to_html(d['text'])}</p>")
            html.append("</div>")
        html.append("</div>")
        html.append("</div>")

    # SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ OBSERVATOŘE (ACTORS.MD)
    an = issue.get('actors_network', {})
    if an:
        html.append("<div class='box' style='border: 2px solid #555555; box-shadow: 3px 3px 0px #555555; margin-bottom: 14px;'>")
        html.append(f"<h2>{an.get('title', 'SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ OBSERVATOŘE')}</h2>")
        html.append(f"<div style='font-family:FolioMedium,sans-serif; font-size:8pt; margin-bottom:8px; color:#555555;'>{an.get('subtitle', '')}</div>")
        html.append("<div class='columns' style='gap:12px;'>")
        for grp in an.get('groups', []):
            html.append("<div class='col' style='border:1px solid #555555; padding:8px; background:#dedede;'>")
            html.append(f"<h3 style='margin-top:0; border-bottom:1px solid #555555; padding-bottom:3px; font-size:9pt;'>{grp['category']}</h3>")
            html.append("<div style='font-size:7.6pt; line-height:1.35;'>")
            for m in grp.get('members', []):
                html.append(f"<div style='margin-bottom:2px;'><strong>{m['num']:02d}. {m['name']}</strong> <em>({m['city']})</em> — {m['role']}</div>")
            html.append("</div></div>")
        html.append("</div>")
        html.append(f"<div style='margin-top:8px; padding:6px 8px; border-top:1px dashed #555555; font-family:FolioMedium,sans-serif; font-size:7.6pt; line-height:1.35;'><strong>{an.get('trees_summary', '')}</strong></div>")
        html.append("</div>")

    # 2-column body
    html.append("<div class='columns'>")
    
    # Left Column
    html.append("<div class='col'>")

    # I. Manifesto
    if issue.get('manifesto'):
        html.append("<div class='box-invert'>")
        html.append("<h2>I. REVOLUČNÍ TECHNO-OPTIMISMUS</h2>")
        html.append(f"<p style='font-size:8pt;'>{issue['manifesto']}</p>")
        html.append("</div>")

    # II. Observatoř Telemetry
    if issue.get('observator_dispatches', {}).get('body'):
        html.append("<div class='box'>")
        html.append("<h2>II. OBSERVATOŘ: 50 Hz GRID BREATH</h2>")
        html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{issue['observator_dispatches']['body']}</p>")
        html.append("</div>")

    # Plate 1
    if len(issue.get('illustrations', [])) > 0:
        p = issue['illustrations'][0]
        html.append("<div class='plate'>")
        html.append(f"<img src='../../{p['file']}' alt='plate'>")
        html.append(f"<div class='plate-caption'><strong>{p['caption']}</strong></div>")
        html.append("</div>")

    # IV. 1918 Lidové noviny & Socialist pamphlet
    if issue.get('lidove_noviny_1918_and_socialist_pamphlet'):
        html.append("<div class='box'>")
        html.append("<h2>IV. LIDOVÉ NOVINY (1918/2026) & SOCIALISTICKÝ LETÁK</h2>")
        for ln in issue.get('lidove_noviny_1918_and_socialist_pamphlet', []):
            html.append(f"<h3>[{ln.get('tag', '')}] {ln['title']}</h3>")
            html.append(f"<div style='font-size:7.5pt; font-style:italic;'>Autor: {ln.get('author', '')}</div>")
            html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{ln['body']}</p>")
        html.append("</div>")

    # Plate 2
    if len(issue.get('illustrations', [])) > 1:
        p = issue['illustrations'][1]
        html.append("<div class='plate'>")
        html.append(f"<img src='../../{p['file']}' alt='plate'>")
        html.append(f"<div class='plate-caption'><strong>{p['caption']}</strong></div>")
        html.append("</div>")

    # V. Cypherpunks & Permaculture
    if issue.get('cypherpunks_and_permaculture'):
        html.append("<div class='box'>")
        html.append("<h2>V. CYPHERPUNKS ⨂ PERMACULTURE</h2>")
        for cp in issue.get('cypherpunks_and_permaculture', []):
            html.append(f"<h3>{cp['title']}</h3>")
            html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>{cp.get('subtitle', '')}</div>")
            html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{cp['text']}</p>")
        html.append("</div>")

    # VI. Eastern Counterculture 80s
    if issue.get('eastern_80s_counterculture_and_nowadays'):
        html.append("<div class='box'>")
        html.append("<h2>VI. VÝCHODNÍ DRUHÁ KULTURA (1984 / 2026)</h2>")
        for ec in issue.get('eastern_80s_counterculture_and_nowadays', []):
            html.append(f"<h3>{ec['title']}</h3>")
            html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>{ec.get('subtitle', '')}</div>")
            html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{ec['text']}</p>")
        html.append("</div>")

    # VII. Radical Software Lunar
    if issue.get('radical_software_lunar'):
        html.append("<div class='box'>")
        html.append("<h2>VII. RADICAL SOFTWARE (1970) V LUNÁRNÍM CYKLU</h2>")
        for rs in issue.get('radical_software_lunar', []):
            html.append(f"<h3>{rs['title']}</h3>")
            html.append(f"<div class='quote'>\"{rs['original_quote']}\"<br><strong>— {rs['original_attribution']}</strong></div>")
            html.append(f"<div style='font-size:7.5pt; font-style:italic;'>Český překlad: \"{rs['czech_translation']}\"</div>")
            html.append(f"<p style='font-size:8pt; white-space: pre-line; margin-top:4px;'>{rs['lunar_commentary']}</p>")
        html.append("</div>")

    # In Memoriam
    im = issue.get('in_memoriam_departures', {})
    if im:
        html.append("<div class='box-invert'>")
        html.append(f"<h2>{im.get('title', 'IN MEMORIAM')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{im.get('subtitle', '')}</div>")
        for dep in im.get('departures', []):
            html.append(f"<h3 style='color:#fff;'>• {dep['name']} ({dep['role']})</h3>")
            html.append(f"<p style='font-size:7.5pt; line-height:1.25;'>{dep['eulogy']}</p>")
        html.append("</div>")

    # XVIII. Very Early and Late Submissions (placed in Left Column for balanced 2-col layout)
    els = issue.get('very_early_and_late_submissions', {})
    if els:
        html.append("<div class='box' style='border: 2px dashed #555555; background: #e3e3e3;'>")
        html.append(f"<h2>XVIII. {els.get('title', '')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:3px;'>{els.get('subtitle', '')}</div>")
        html.append(f"<div style='font-size:7pt; font-style:italic; background:#dedede; padding:3px; margin-bottom:5px;'><strong>MOTTO:</strong> {els.get('motto', '')}</div>")
        html.append(f"<div style='font-size:7pt; color:#555555; margin-bottom:5px;'>{els.get('enclosure_note', '')}</div>")
        for entry in els.get('entries', []):
            html.append("<div style='border-top:1px dotted #888; padding-top:3px; margin-top:3px;'>")
            html.append(f"<div style='font-size:7pt; font-weight:bold;'>[{entry['timestamp']}] — {entry['heading']}</div>")
            html.append(f"<div style='font-size:6.5pt; color:#666;'><em>Od: {entry['origin']}</em></div>")
            html.append(f"<div style='font-size:7.2pt; line-height:1.25; margin-top:2px;'>{entry['text']}</div>")
            html.append("</div>")
        html.append("</div>")

    html.append("</div>") # End left column

    # Right Column
    html.append("<div class='col'>")

    # VIII. AI Hacking
    if issue.get('ai_hacking_and_revolution'):
        html.append("<div class='box'>")
        html.append("<h2>VIII. AI HACKING: 1-BIT WEIGHTS ON CPU</h2>")
        for ai in issue.get('ai_hacking_and_revolution', []):
            html.append(f"<h3>[{ai.get('tag', '')}] {ai['title']}</h3>")
            html.append(f"<p style='font-size:8pt;'>{ai['body']}</p>")
        html.append("</div>")

    # IX. YouTube Underground
    if issue.get('yt_subscript_quotes'):
        html.append("<div class='box'>")
        html.append("<h2>IX. HLASY Z UNDERGROUNDOVÝCH KANÁLŮ</h2>")
        for yt in issue.get('yt_subscript_quotes', []):
            html.append(f"<div class='quote'>\"{yt['quote']}\"<br><strong>— {yt['channel']}</strong></div>")
        html.append("</div>")

    # Plate 3
    if len(issue.get('illustrations', [])) > 2:
        p = issue['illustrations'][2]
        html.append("<div class='plate'>")
        html.append(f"<img src='../../{p['file']}' alt='plate'>")
        html.append(f"<div class='plate-caption'><strong>{p['caption']}</strong></div>")
        html.append("</div>")

    # X. Neviditelný pes & Ancestors
    if issue.get('neviditelny_pes_and_ancestors'):
        html.append("<div class='box'>")
        html.append("<h2>X. NEVIDITELNÝ PES & BOJKOT TELECOMU (1998)</h2>")
        for np in issue.get('neviditelny_pes_and_ancestors', []):
            html.append(f"<h3>{np['title']}</h3>")
            html.append(f"<div style='font-size:7.5pt; font-style:italic;'>Autor: {np['author']}</div>")
            html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{np['text']}</p>")
        html.append("</div>")

    # XII. Cultural Underground & Academies
    tfa = issue.get('theatre_film_art_news', {})
    if tfa:
        html.append("<div class='box'>")
        html.append(f"<h2>XII. {tfa.get('title', 'KULTURNÍ PODZEMÍ')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:6px;'>{tfa.get('subtitle', '')}</div>")
        for d in tfa.get('dispatches', []):
            html.append(f"<h3>[{d.get('tag', '')}] {d['venue']}</h3>")
            html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{d['text']}</p>")
        html.append("</div>")

    # Esoteric Orloj
    eo = issue.get('esoteric_orloj', {})
    if eo:
        html.append("<div class='box'>")
        html.append(f"<h2>{eo.get('title', 'STAROMĚSTSKÝ ASTROLAB')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>{eo.get('subtitle', '')}</div>")
        html.append(f"<p style='font-size:8pt; white-space: pre-line;'>{eo.get('astrolabe_reading', '')}</p>")
        html.append("<h3>MECHANICKÉ ALLEGORIE KŘEMÍKU:</h3>")
        for fig in eo.get('allegorical_figures', []):
            html.append(f"<div style='font-size:7.5pt; margin-bottom:3px;'><strong>[{fig['name']}]:</strong> {fig['action']}</div>")
        html.append("</div>")

    # Lost and Found
    laf = issue.get('lost_and_found', {})
    if laf:
        html.append("<div class='box'>")
        html.append(f"<h2>{laf.get('title', 'ZTRÁTY A NÁLEZY')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{laf.get('subtitle', '')}</div>")
        for it in laf.get('items', []):
            html.append(f"<div style='font-size:8pt; margin-bottom:4px;'><strong>[{it['type']}] {it['item']}</strong><br>{it['details']}</div>")
        html.append("</div>")

    # Plate 4
    if len(issue.get('illustrations', [])) > 3:
        p = issue['illustrations'][3]
        html.append("<div class='plate'>")
        html.append(f"<img src='../../{p['file']}' alt='plate'>")
        html.append(f"<div class='plate-caption'><strong>{p['caption']}</strong></div>")
        html.append("</div>")

    # Hardware & Kernel Hacks
    if issue.get('distantly_related_hacks'):
        html.append("<div class='box'>")
        html.append("<h2>XIV. RECENT HARDWARE & KERNEL HACKS</h2>")
        for h in issue.get('distantly_related_hacks', []):
            html.append(f"<h3>{h['title']}</h3>")
            html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>OP: {h['author']}</div>")
            html.append(f"<p style='font-size:8pt;'>{h['body']}</p>")
        html.append("</div>")

    # Completely Useless Information
    cui = issue.get('completely_useless_information', {})
    if cui:
        html.append("<div class='box'>")
        html.append(f"<h2>XV.B. {cui.get('title', 'ZCELA ZBYTEČNÉ INFORMACE')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{cui.get('subtitle', '')}</div>")
        for f in cui.get('facts', []):
            html.append(f"<div style='font-size:7.5pt; margin-bottom:4px;'><strong>[{f['num']}]</strong> {f['fact']}</div>")
        html.append("</div>")

    # Žižkovské legendy a bizar
    zlb = issue.get('zizkovske_legendy_a_bizar', {})
    if zlb:
        html.append("<div class='box-invert'>")
        html.append(f"<h2>{zlb.get('title', 'ŽIŽKOVSKÉ URBAN LEGENDY')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-style:italic; margin-bottom:6px;'>{zlb.get('subtitle', '')}</div>")
        for st in zlb.get('stories', []):
            html.append(f"<h3 style='color:#fff;'>• {st['figure']}</h3>")
            html.append(f"<div style='font-size:7pt; color:#ccc; margin-bottom:2px;'><strong>Fakt:</strong> {st['grounding']}</div>")
            html.append(f"<p style='font-size:7.5pt; white-space: pre-line;'>{st['story']}</p>")
        html.append("</div>")

    # Useful Life Hacks
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        html.append("<div class='box'>")
        html.append(f"<h2>{ulh.get('title', 'UŽITEČNÉ HACKY PRO ŽIVOT')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{ulh.get('subtitle', '')}</div>")
        for idx, hk in enumerate(ulh.get('hacks', []), 1):
            html.append(f"<h3>[{idx}] {hk['title']}</h3>")
            html.append(f"<p style='font-size:7.5pt; white-space: pre-line;'>{hk['procedure']}</p>")
        html.append("</div>")

    # Vaříme s cibulí
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        html.append("<div class='box'>")
        html.append(f"<h2>{vsc.get('title', 'VAŘÍME S CIBULÍ')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{vsc.get('subtitle', '')}</div>")
        html.append(f"<p style='font-size:7.5pt; font-style:italic;'>{vsc.get('manifesto', '')}</p>")
        for rec in vsc.get('recipes', []):
            html.append(f"<h3 style='margin-top:6px;'>🧅 {rec['dish']}</h3>")
            html.append(f"<div style='font-size:7pt; color:#555;'><strong>Bez cibule (omyl):</strong> {rec['bourgeois_version']}</div>")
            html.append(f"<div style='font-size:7.5pt; margin-top:2px;'><strong>Náprava s cibulí:</strong> {rec['proletarian_cure']}</div>")
        html.append("</div>")

    # Lidl Week Discounts
    lwd = issue.get('lidl_week_discounts', {})
    if lwd:
        html.append("<div class='box'>")
        html.append(f"<h2>{lwd.get('title', 'LIDL TÝDEN')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>{lwd.get('subtitle', '')}</div>")
        html.append(f"<p style='font-size:7.5pt; font-style:italic;'>{lwd.get('intro', '')}</p>")
        for it in lwd.get('items', []):
            html.append("<div class='ad-card'>")
            html.append("<div class='ad-header'>")
            html.append(f"<span>{it['name']}</span>")
            html.append(f"<span class='ad-price'>{it['price']}</span>")
            html.append("</div>")
            html.append(f"<div class='ad-body'><strong>Využití & hack:</strong> {it['hack']}</div>")
            html.append("</div>")
        html.append("</div>")

    # Trash Psy Xerox Easter Eggs
    eeg = issue.get('easter_eggs_and_glitches', {})
    if eeg:
        html.append("<div class='box-invert'>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold;'>{eeg.get('hacked_machine_status', '')}</div>")
        for qe in eeg.get('quotes_and_eggs', []):
            html.append(f"<div style='font-size:7pt; font-family:monospace; margin-top:2px;'>&gt;&gt; {qe}</div>")
        html.append("</div>")

    # XVI. Fake Classifieds (Selling Bullshit from Future)
    if issue.get('fake_classified_ads'):
        html.append("<div class='box'>")
        html.append("<h2>XVI. SELLING BULLSHIT FROM FUTURE (INZERCE)</h2>")
        html.append("<div style='font-size:7.5pt; font-style:italic; margin-bottom:6px;'>WHOLE EARTH ACCESS CATALOG // VÝMĚNNÝ BAZAR SPEKULACÍ</div>")
        for ad in issue.get('fake_classified_ads', []):
            html.append("<div class='ad-card'>")
            html.append("<div class='ad-header'>")
            html.append(f"<span>[{ad['tag']}] {ad['title']}</span>")
            html.append(f"<span class='ad-price'>{ad['price']}</span>")
            html.append("</div>")
            html.append(f"<div class='ad-body'>{ad['copy']}</div>")
            html.append("</div>")
        html.append("</div>")

    # XVII. Cosmic Loop & Silicone Horoscope
    cel = issue.get('cosmic_endless_loop', {})
    if cel:
        html.append("<div class='box-invert'>")
        html.append(f"<h2>XVII. {cel.get('title', '')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:4px;'>{cel.get('subtitle', '')}</div>")
        html.append(f"<p style='font-size:7.5pt; white-space: pre-line;'>{cel.get('body', '')}</p>")
        html.append("<h3 style='color:#e3e3e3;'>HOROSKOP KŘEMÍKOVÝCH DUŠÍ:</h3>")
        for sh in cel.get('silicon_horoscope', []):
            html.append(f"<div style='font-size:7.5pt; margin-bottom:3px;'><strong>• {sh['sign']}:</strong> {sh['prophecy']}</div>")
        html.append("</div>")

    # XIX. Redaction Contact
    rc = issue.get('redaction_contact', {})
    if rc:
        html.append("<div class='box' style='border-width: 2px;'>")
        html.append(f"<h2>XIX. {rc.get('title', 'KONTAKT NA REDAKCI')}</h2>")
        html.append(f"<div style='font-size:7.5pt; font-weight:bold; margin-bottom:6px;'>{rc.get('motto', '')}</div>")
        for ch in rc.get('channels', []):
            html.append(f"<div style='font-size:7.5pt; margin-bottom:4px;'><strong>[{ch['medium']}]</strong><br><code>{ch['coordinate']}</code><br><em>{ch['protocol']}</em></div>")
        html.append(f"<div style='font-size:7.5pt; font-style:italic; border-top:1px dashed #555555; padding-top:4px; margin-top:4px;'>{rc.get('submission_rules', '')}</div>")
        html.append("</div>")

    html.append("</div>") # End right column
    html.append("</div>") # End columns

    # ZÁVĚREČNÝ PEREX
    if issue.get('perex'):
        html.append("<div class='box' style='border: 3px solid #555555; box-shadow: 4px 4px 0px #555555; margin-top: 14px;'>")
        html.append("<h2>ZÁVĚREČNÝ PEREX // SEDMIDENNÍ BILANCE FLOTILY A KRONIKA DNŮ</h2>")
        html.append(f"<div style='font-size:8.5pt; line-height:1.35; white-space: pre-line;'>{issue.get('perex', '')}</div>")
        html.append("</div>")

    # REAKCE ČTENÁŘŮ (Web 1.0 Kniha návštěv)
    reakce_list = load_reakce(issue)
    html.append("<div id='reakce' class='box' style='border: 3px solid #000; background:#fdfdfd; box-shadow: 4px 4px 0px #000; margin-top: 14px;'>")
    html.append("<h2>REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV</h2>")
    html.append("<div style='font-size:7.5pt; font-weight:bold; margin-bottom:10px;'>Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, žádné špehování, poctivý Web 1.0 styl</div>")
    
    if reakce_list:
        html.append("<div style='display:flex; flex-direction:column; gap:8px; margin-bottom:14px;'>")
        for r in reakce_list:
            html.append("<div style='border-left:3px solid #000; background:#f4f4f4; padding:6px 10px;'>")
            html.append(f"<div style='font-size:7.5pt; font-weight:bold; color:#333;'>[{r.get('cas', '')}] {r.get('jmeno', 'Anonym')} <span style='font-weight:normal; color:#666;'>// {r.get('odkud', 'Městská vesnice')}</span></div>")
            html.append(f"<div style='font-size:8.5pt; line-height:1.4; margin-top:3px; white-space:pre-line;'>{r.get('vzkaz', '')}</div>")
            html.append("</div>")
        html.append("</div>")
    else:
        html.append("<div style='font-style:italic; font-size:8pt; margin-bottom:10px;'>Zatím žádné vzkazy. Napište první slovo do podkroví!</div>")

    # Web 1.0 Form
    html.append("<div style='border-top:2px dashed #000; padding-top:10px;'>")
    html.append("<div style='font-size:8pt; font-weight:bold; margin-bottom:6px;'>NAPSAT VZKAZ NEBO REAKCI DO REDAKCE:</div>")
    html.append("<form action='/konzdat/reakce.php' method='POST' style='display:flex; flex-direction:column; gap:6px;'>")
    html.append("<div style='display:flex; gap:8px;'>")
    html.append("<input type='text' name='jmeno' placeholder='Vaše jméno nebo přezdívka' required style='flex:1; font-family:inherit; font-size:8pt; padding:5px 8px; border:2px solid #000; background:#fff;'>")
    html.append("<input type='text' name='odkud' placeholder='Odkud píšete (např. Žižkov, Kuřim, dílna...)' style='flex:1; font-family:inherit; font-size:8pt; padding:5px 8px; border:2px solid #000; background:#fff;'>")
    html.append("</div>")
    html.append("<textarea name='vzkaz' rows='3' placeholder='Váš vzkaz, reakce na články, postřeh z terénu nebo zpráva pro flotilu...' required style='width:100%; box-sizing:border-box; font-family:inherit; font-size:8.5pt; padding:6px 8px; border:2px solid #000; background:#fff;'></textarea>")
    html.append("<div style='display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px;'>")
    html.append("<div style='font-size:8pt;'>")
    html.append("<strong>Web 1.0 Captcha (proti robotům):</strong> Kolik je 3 + 4? ")
    html.append("<input type='text' name='captcha' placeholder='výsledek číslem či slovem' required style='font-family:inherit; font-size:8pt; padding:3px 6px; border:2px solid #000; width:160px; background:#fff;'>")
    html.append("</div>")
    html.append("<button type='submit' style='font-family:inherit; font-size:8pt; font-weight:bold; background:#000; color:#fff; padding:6px 16px; border:2px solid #000; cursor:pointer;'>[ ODESLAT VZKAZ DO REDAKCE ]</button>")
    html.append("</div>")
    html.append("</form>")
    html.append("</div>")
    html.append("</div>")

    # Footer
    html.append("<footer>")
    html.append(f"<span>REDAKCE: {', '.join([e['pseudonym'] for e in issue.get('editorial_board', [])])}</span>")
    html.append(f"<span>UZÁVĚRKA PŘÍŠTÍHO ČÍSLA: KAŽDÝ PÁTEK 16:00 CET</span>")
    html.append(f"<span>TISK: {issue['masthead']['printer']}</span>")
    html.append("</footer>")

    html.append("</div>") # End page border

    # INTERACTIVE EDITOR BAR & SCRIPT (REMO SHIT BY HAND)
    html.append("""
    <div id="editor-bar">
        <span style="font-weight:900; color:#ffeb3b; letter-spacing:1px;">KONZDAT EDIT:</span>
        <button id="btn-edit-toggle" onclick="toggleEditMode()">✏️ REŽIM ÚPRAV (Alt+E)</button>
        <button id="btn-save-server" onclick="saveToServer()">💾 ULOŽIT NA SERVER (Ctrl+S)</button>
        <button id="btn-clean-download" onclick="downloadCleanHTML()">📥 STÁHNOUT HTML</button>
        <a href="/konzdat/admin.php" target="_blank" style="color:#00e5ff; text-decoration:underline; font-weight:bold; margin-left:6px;">⚙️ ADMIN PULT</a>
        <span id="save-status" style="margin-left:8px; font-weight:bold; color:#0f0;"></span>
    </div>

    <script>
    let isEditing = false;
    function toggleEditMode() {
        isEditing = !isEditing;
        const page = document.querySelector('.page-border');
        page.contentEditable = isEditing ? 'true' : 'false';
        const btn = document.getElementById('btn-edit-toggle');
        if (isEditing) {
            btn.style.background = '#ffeb3b';
            btn.style.color = '#000';
            btn.innerText = '🔓 REŽIM ÚPRAV ZAPNUT (klikni a maž)';
            page.style.outline = '3px dashed #e91e63';
            showDeleteButtons();
        } else {
            btn.style.background = '#fff';
            btn.style.color = '#000';
            btn.innerText = '✏️ REŽIM ÚPRAV (Alt+E)';
            page.style.outline = 'none';
            removeDeleteButtons();
        }
    }

    function showDeleteButtons() {
        document.querySelectorAll('.box, .box-invert, .plate, .ad-card').forEach(box => {
            if (!box.querySelector('.delete-block-btn')) {
                const delBtn = document.createElement('button');
                delBtn.className = 'delete-block-btn';
                delBtn.innerHTML = '✕ smazat tento blok';
                delBtn.style.cssText = 'float:right; background:#c62828; color:#fff; border:1px solid #000; font-size:9px; padding:2px 6px; cursor:pointer; font-weight:bold; margin-bottom:4px;';
                delBtn.onclick = function(e) {
                    e.stopPropagation();
                    if (confirm('Smazat celý tento blok?')) {
                        box.remove();
                    }
                };
                box.insertBefore(delBtn, box.firstChild);
            }
        });
    }

    function removeDeleteButtons() {
        document.querySelectorAll('.delete-block-btn').forEach(btn => btn.remove());
    }

    async function saveToServer() {
        const status = document.getElementById('save-status');
        status.style.color = '#ffeb3b';
        status.innerText = 'Ukládám...';
        
        removeDeleteButtons();
        const wasEditing = isEditing;
        if (isEditing) toggleEditMode();

        const fullHtml = '<!DOCTYPE html>\\n' + document.documentElement.outerHTML;

        if (wasEditing) toggleEditMode();

        try {
            const saveUrl = window.location.pathname.includes('/konzdat/') ? '/konzdat/save.php' : 'save.php';
            const resp = await fetch(saveUrl, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ html: fullHtml, path: window.location.pathname })
            });
            const data = await resp.json();
            if (data.status === 'ok') {
                status.style.color = '#00e676';
                status.innerText = '✅ Uloženo na disk v ' + new Date().toLocaleTimeString();
                localStorage.setItem('konzdat_w44_html', fullHtml);
            } else {
                status.style.color = '#ff5252';
                status.innerText = 'Chyba: ' + data.message;
            }
        } catch (err) {
            status.style.color = '#ff9800';
            status.innerText = 'Uloženo offline v prohlížeči';
            localStorage.setItem('konzdat_w44_html', fullHtml);
        }
    }

    function downloadCleanHTML() {
        removeDeleteButtons();
        const fullHtml = '<!DOCTYPE html>\\n' + document.documentElement.outerHTML;
        const blob = new Blob([fullHtml], { type: 'text/html' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = 'issue.html';
        a.click();
    }

    document.addEventListener('keydown', function(e) {
        if ((e.altKey && e.key.toLowerCase() === 'e') || (e.ctrlKey && e.altKey && e.key.toLowerCase() === 'e')) {
            e.preventDefault();
            toggleEditMode();
        }
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') {
            e.preventDefault();
            saveToServer();
        }
    });
    </script>
    """)

    html.append("</body>")
    html.append("</html>")

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(html))
    return output_path

def render_ascii(issue, output_path):
    txt = []
    txt.append("+" + "="*76 + "+")
    txt.append(f"|  {issue['title']} — {issue['issue_code']} (2026)" + " "*(74 - len(issue['title']) - len(issue['issue_code']) - 9) + "|")
    txt.append("|  WHOLE EARTH KONZDAT // RADICAL SOFTWARE // AUTONOMOUS CYBERNETICS         |")
    txt.append("+" + "="*76 + "+")
    mh = issue['masthead']
    txt.append(f"  UZÁVĚRKA: {mh['deadline']}")
    txt.append(f"  LUNÁRNÍ FÁZE: {mh.get('moonphase', '')}")
    txt.append(f"  LICENCE: {mh['license']} | CENA: {mh['price']}")
    txt.append(f"  TISKÁRNA: {mh['printer']}")
    txt.append("=" * 78)

    # EDITORIAL
    txt.append("\n[EDITORIAL // SLOVA REDAKCE]\n")
    txt.append(issue.get('editorial', ''))
    txt.append("\n" + "-" * 78)

    # PEREX
    if issue.get('perex'):
        txt.append("\n[PEREX // SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES]\n")
        txt.append(issue.get('perex', ''))
        txt.append("\n" + "-" * 78)

    # REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA
    if issue.get('articles'):
        txt.append("\n" + "="*78)
        txt.append(f"REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA {issue['issue_code']}")
        txt.append("="*78)
        for art in issue['articles']:
            txt.append(f"\n[{art.get('num', '')}] {art.get('title', '').upper()}")
            if art.get('subtitle'):
                txt.append(f"    {art['subtitle']}")
            txt.append("-" * 76)
            txt.append(markdown_to_txt(art.get('body', '')))
            txt.append("-" * 76)

    # SOUHRNNÉ FAKTICKÉ INFORMACE O NOVINKÁCH V KONFIGURACÍCH FLOTILY
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        txt.append(f"\n[{ulh.get('title', 'NOVINKY V KONFIGURACÍCH FLOTILY')}]\n")
        txt.append(ulh.get('subtitle', '') + "\n")
        for hk in ulh.get('hacks', []):
            txt.append(f">> {hk['title']}")
            txt.append(f"   {hk['procedure']}\n")
        txt.append("-" * 78)

    # KAMILINY RECEPTY
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        txt.append(f"\n[{vsc.get('title', 'KAMILINY RECEPTY')}]\n")
        txt.append(vsc.get('subtitle', '') + "\n")
        txt.append(vsc.get('manifesto', '') + "\n\n")
        for rec in vsc.get('recipes', []):
            txt.append(f"--- {rec['dish']} ---")
            txt.append(f"    {rec['proletarian_cure']}\n")
        txt.append("-" * 78)

    # CHŘTÁN ARCHIVU DOKOŘÁN! KAREL BRZOBOHATÝ: KLÁŠTER (1989)
    cad = issue.get('chrtan_archivu_dokoran', {})
    if cad:
        txt.append(f"\n[{cad.get('title', '')}]\n")
        txt.append(cad.get('subtitle', ''))
        txt.append(f"REGISTRY: [{cad.get('registry', '')}]")
        txt.append(f"Faksimile: https://pešek.com/konzdat/klaster.pdf | Repozitář: boxC:repos/klaster.git")
        txt.append(cad.get('context', '') + "\n")
        for folio in cad.get('folios', []):
            txt.append(f">> {folio['ref']}")
            txt.append(f"{folio['text']}\n")
        txt.append("-" * 78)

    # I. MANIFEST
    if issue.get('manifesto'):
        txt.append("\n[I. REVOLUČNÍ TECHNO-OPTIMISMUS]\n")
        txt.append(issue['manifesto'])
        txt.append("\n" + "-" * 78)

    # HLASY Z MĚSTSKÉ VESNICE
    if issue.get('author_village_dispatches'):
        txt.append("\n[HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ]\n")
        for d in issue['author_village_dispatches']:
            txt.append(f"=== {d['author']} // {d['locality']} ===")
            txt.append(f"Prostředí: {d['environment_summary']}")
            txt.append(d['text'] + "\n")
        txt.append("-" * 78)

    # SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ
    an = issue.get('actors_network', {})
    if an:
        txt.append(f"\n[{an.get('title', 'SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ')}]\n")
        txt.append(an.get('subtitle', '') + "\n")
        for grp in an.get('groups', []):
            txt.append(f"--- {grp['category']} ---")
            for m in grp.get('members', []):
                txt.append(f"  {m['num']:02d}. {m['name']} ({m['city']}) — {m['role']}")
            txt.append("")
        txt.append(an.get('trees_summary', '') + "\n")
        txt.append("-" * 78)

    # II. OBSERVATOŘ TELEMETRY
    if issue.get('observator_dispatches', {}).get('body'):
        txt.append("\n[II. OBSERVATOŘ TELEMETRIE: 50 Hz CONTINENTAL BREATH]\n")
        txt.append(issue['observator_dispatches']['body'])
        txt.append("\n" + "-" * 78)

    # IV. LIDOVÉ NOVINY 1918 & SOCIALISTICKÝ LETÁK
    if issue.get('lidove_noviny_1918_and_socialist_pamphlet'):
        txt.append("\n[IV. LIDOVÉ NOVINY 1918 & SOCIALISTICKÝ DĚLNICKÝ LETÁK]\n")
        for ln in issue.get('lidove_noviny_1918_and_socialist_pamphlet', []):
            txt.append(f"=== [{ln.get('tag', '')}] {ln['title']} ===")
            txt.append(f"Autor: {ln.get('author', '')}")
            txt.append(ln['body'] + "\n")
        txt.append("-" * 78)

    # V. CYPHERPUNKS & PERMAKULTURA
    if issue.get('cypherpunks_and_permaculture'):
        txt.append("\n[V. CYPHERPUNKS ⨂ PERMAKULTURA (MOLLISON 1978 & HUGHES 1993)]\n")
        for cp in issue.get('cypherpunks_and_permaculture', []):
            txt.append(f"=== {cp['title']} ===")
            txt.append(cp.get('subtitle', ''))
            txt.append(cp['text'] + "\n")
        txt.append("-" * 78)

    # VI. VÝCHODNÍ DRUHÁ KULTURA
    if issue.get('eastern_80s_counterculture_and_nowadays'):
        txt.append("\n[VI. VÝCHODNÍ SAMIZDAT 80. LET A DUCH DNEŠKA (1984 / 2026)]\n")
        for ec in issue.get('eastern_80s_counterculture_and_nowadays', []):
            txt.append(f"=== {ec['title']} ===")
            txt.append(ec.get('subtitle', ''))
            txt.append(ec['text'] + "\n")
        txt.append("-" * 78)

    # VII. RADICAL SOFTWARE LUNAR
    if issue.get('radical_software_lunar'):
        txt.append("\n[VII. RADICAL SOFTWARE (1970) V LUNÁRNÍM CYKLU (LUNACE #313)]\n")
        for rs in issue.get('radical_software_lunar', []):
            txt.append(f"=== {rs['title']} ===")
            txt.append(f"Quote: \"{rs['original_quote']}\"")
            txt.append(f"— {rs['original_attribution']}")
            txt.append(f"Překlad: \"{rs['czech_translation']}\"")
            txt.append(rs['lunar_commentary'] + "\n")
        txt.append("-" * 78)

    # VIII. AI HACKING
    if issue.get('ai_hacking_and_revolution'):
        txt.append("\n[VIII. AI HACKING: 1-BIT LOCAL WEIGHTS ON CPU (ANTI-CUDA)]\n")
        for ai in issue.get('ai_hacking_and_revolution', []):
            txt.append(f">> [{ai.get('tag', '')}] {ai['title']}")
            txt.append(ai['body'] + "\n")
        txt.append("-" * 78)

    # IX. YT UNDERGROUND QUOTES
    if issue.get('yt_subscript_quotes'):
        txt.append("\n[IX. HLASY Z UNDERGROUNDU (GEOHOT, TSODING, BENN JORDAN, LMNC)]\n")
        for yt in issue.get('yt_subscript_quotes', []):
            txt.append(f"* \"{yt['quote']}\" — {yt['channel']}")
        txt.append("\n" + "-" * 78)

    # X. NEVIDITELNÝ PES 1998
    if issue.get('neviditelny_pes_and_ancestors'):
        txt.append("\n[X. Z ARCHIVU NEVIDITELNÉHO PSA: BOJKOT TELECOMU 1998 & FIDONET]\n")
        for np in issue.get('neviditelny_pes_and_ancestors', []):
            txt.append(f"=== {np['title']} ===")
            txt.append(f"Autor: {np['author']}")
            txt.append(np['text'] + "\n")
        txt.append("-" * 78)

    # XII. KULTURNÍ PODZEMÍ: DIVADLO, FILM, AKADEMIE, ABSOLVENTI
    tfa = issue.get('theatre_film_art_news', {})
    if tfa:
        txt.append(f"\n[XII. {tfa.get('title', 'KULTURNÍ PODZEMÍ')}]\n")
        txt.append(tfa.get('subtitle', '') + "\n")
        for d in tfa.get('dispatches', []):
            txt.append(f">> [{d.get('tag', '')}] {d['venue']}")
            txt.append(d['text'] + "\n")
        txt.append("-" * 78)

    # In Memoriam
    im = issue.get('in_memoriam_departures', {})
    if im:
        txt.append(f"\n[IN MEMORIAM: {im.get('title', '')}]\n")
        for dep in im.get('departures', []):
            txt.append(f"* {dep['name']} ({dep['role']})")
            txt.append(f"  {dep['eulogy']}\n")
        txt.append("-" * 78)

    # Esoteric Orloj
    eo = issue.get('esoteric_orloj', {})
    if eo:
        txt.append(f"\n[STAROMĚSTSKÝ ASTROLAB KYBERNETIKY]\n")
        txt.append(eo.get('astrolabe_reading', '') + "\n")
        for fig in eo.get('allegorical_figures', []):
            txt.append(f">> [{fig['name']}]: {fig['action']}")
        txt.append("-" * 78)

    # Lost and Found
    laf = issue.get('lost_and_found', {})
    if laf:
        txt.append(f"\n[ZTRÁTY A NÁLEZY Z ROZBITÉHO ČASU]\n")
        for it in laf.get('items', []):
            txt.append(f">> [{it['type']}] {it['item']}")
            txt.append(f"   {it['details']}\n")
        txt.append("-" * 78)

    # Completely Useless Information
    cui = issue.get('completely_useless_information', {})
    if cui:
        txt.append(f"\n[XV.B. {cui.get('title', 'ZCELA ZBYTEČNÉ INFORMACE')}]\n")
        txt.append(cui.get('subtitle', '') + "\n")
        for f in cui.get('facts', []):
            txt.append(f"* [{f['num']}] {f['fact']}\n")
        txt.append("-" * 78)

    # Žižkovské legendy a bizar
    zlb = issue.get('zizkovske_legendy_a_bizar', {})
    if zlb:
        txt.append(f"\n[XV.C. {zlb.get('title', 'ŽIŽKOVSKÉ URBAN LEGENDY')}]\n")
        txt.append(zlb.get('subtitle', '') + "\n")
        for st in zlb.get('stories', []):
            txt.append(f">> • {st['figure']}")
            txt.append(f"   [FAKT]: {st['grounding']}")
            txt.append(f"   {st['story']}\n")
        txt.append("-" * 78)

    # Useful Life Hacks
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        txt.append(f"\n[XV.D. {ulh.get('title', 'UŽITEČNÉ HACKY PRO ŽIVOT')}]\n")
        txt.append(ulh.get('subtitle', '') + "\n")
        for idx, hk in enumerate(ulh.get('hacks', []), 1):
            txt.append(f">> [{idx}] {hk['title']}")
            txt.append(f"   {hk['procedure']}\n")
        txt.append("-" * 78)

    # Vaříme s cibulí
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        txt.append(f"\n[XV.D.2. {vsc.get('title', 'VAŘÍME S CIBULÍ')}]\n")
        txt.append(vsc.get('subtitle', '') + "\n")
        txt.append(vsc.get('manifesto', '') + "\n\n")
        for rec in vsc.get('recipes', []):
            txt.append(f">> [CIBULE] {rec['dish']}")
            txt.append(f"   OMYL: {rec['bourgeois_version']}")
            txt.append(f"   NÁPRAVA: {rec['proletarian_cure']}\n")
        txt.append("-" * 78)

    # Lidl Week Discounts
    lwd = issue.get('lidl_week_discounts', {})
    if lwd:
        txt.append(f"\n[XV.E. {lwd.get('title', 'LIDL TÝDEN: AKČNÍ LETÁK')}]\n")
        txt.append(lwd.get('subtitle', '') + "\n")
        txt.append(lwd.get('intro', '') + "\n")
        for it in lwd.get('items', []):
            txt.append(f">> {it['name']} === CENA: {it['price']}")
            txt.append(f"   HACK: {it['hack']}\n")
        txt.append("-" * 78)

    # Trash Psy Xerox Easter Eggs
    eeg = issue.get('easter_eggs_and_glitches', {})
    if eeg:
        txt.append("\n" + "="*78)
        txt.append(f"[!] {eeg.get('hacked_machine_status', '')}")
        for qe in eeg.get('quotes_and_eggs', []):
            txt.append(f">> {qe}")
        txt.append("="*78 + "\n")

    # XVI. SELLING BULLSHIT FROM FUTURE (ADS)
    if issue.get('fake_classified_ads'):
        txt.append("\n[XVI. SELLING BULLSHIT FROM FUTURE // INZERÁTY ZE SPEKULATIVNÍ BUDOUCNOSTI]\n")
        for ad in issue.get('fake_classified_ads', []):
            txt.append(f">> [{ad['tag']}] {ad['title']}")
            txt.append(f"   CENA: {ad['price']}")
            txt.append(f"   {ad['copy']}\n")
        txt.append("-" * 78)

    # XVII. KOSMICKÁ SMYČKA & HOROSKOP
    cel = issue.get('cosmic_endless_loop', {})
    if cel:
        txt.append(f"\n[XVII. {cel.get('title', '')}]\n")
        txt.append(cel.get('subtitle', ''))
        txt.append(cel.get('body', '') + "\n")
        txt.append("=== SPEKULATIVNÍ HOROSKOP KŘEMÍKOVÝCH DUŠÍ ===")
        for sh in cel.get('silicon_horoscope', []):
            txt.append(f"* {sh['sign']}: {sh['prophecy']}")
        txt.append("\n" + "-" * 78)

    # XVIII. VELMI RANÉ A POZDNÍ PŘÍSPĚVKY
    els = issue.get('very_early_and_late_submissions', {})
    if els:
        txt.append(f"\n[XVIII. {els.get('title', '')}]\n")
        txt.append(els.get('subtitle', ''))
        txt.append(f">> MOTTO: {els.get('motto', '')}")
        txt.append(f">> UPOZORNĚNÍ: {els.get('enclosure_note', '')}\n")
        for entry in els.get('entries', []):
            txt.append(f"+--- [{entry['timestamp']}] {entry['heading']}")
            txt.append(f"|    Od: {entry['origin']}")
            txt.append(f"|    {entry['text']}\n")
        txt.append("-" * 78)

    # XIX. KONTAKT NA REDAKCI
    rc = issue.get('redaction_contact', {})
    if rc:
        txt.append(f"\n[XIX. {rc.get('title', 'KONTAKT NA REDAKCI')}]\n")
        txt.append(rc.get('motto', ''))
        for ch in rc.get('channels', []):
            txt.append(f"* [{ch['medium']}] {ch['coordinate']}")
            txt.append(f"  Protokol: {ch['protocol']}")
        txt.append("\n" + rc.get('submission_rules', ''))
        txt.append("-" * 78)

    # REAKCE ČTENÁŘŮ (Web 1.0 Kniha návštěv)
    reakce_list = load_reakce(issue)
    if reakce_list:
        txt.append("\n[REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV]\n")
        txt.append("Nezcenzurované vzkazy, pozdravy z pavlačí a dopisy přátel\n")
        for r in reakce_list:
            txt.append(f">> [{r.get('cas', '')}] {r.get('jmeno', 'Anonym')} // {r.get('odkud', 'Městská vesnice')}")
            txt.append(f"   \"{r.get('vzkaz', '')}\"\n")
        txt.append("Vzkaz lze poslat na: http://pešek.com/konzdat/#reakce (Web 1.0 captcha 3+4)")
        txt.append("\n" + "-" * 78)

    # ZÁVĚREČNÝ PEREX
    if issue.get('perex'):
        txt.append("\n[ZÁVĚREČNÝ PEREX: SEDMIDENNÍ BILANCE FLOTILY A KRONIKA DNŮ]\n")
        txt.append(issue.get('perex', ''))
        txt.append("\n" + "=" * 78)

    txt.append("+" + "="*76 + "+")
    txt.append("|  UZÁVĚRKA PŘÍŠTÍHO VYDÁNÍ: PÁTEK 16:00 CET // DISTRIBUCE Z RUKY DO RUKY     |")
    txt.append("|  END OF TRANSMISSION // COPYLEFT CC0 UNIVERSAL // LOOP RESTARTS AT EPOCH   |")
    txt.append("+" + "="*76 + "+")

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(txt))
    return output_path

def render_latex(issue, output_path):
    """
    Renders an authentic brutalist trash-zine broadsheet using XeLaTeX.
    Features: 2-column layout, IBM Plex Mono, black framing, dithered plates,
    stamp borders, raw typesetting.
    """
    tex = []
    tex.append(r"\documentclass[a4paper,9pt]{article}")
    tex.append(r"\usepackage[a4paper,top=14mm,bottom=15mm,left=10mm,right=10mm,headheight=12pt,headsep=4mm,footskip=7mm]{geometry}")
    tex.append(r"\usepackage{fontspec}")
    tex.append(r"\usepackage{amsmath,amssymb}")
    tex.append(r"\usepackage{microtype}")
    tex.append(r"\defaultfontfeatures{Kerning=On,Ligatures=TeX}")
    tex.append(r"\setmainfont{IBM Plex Mono}[Scale=0.90,BoldFont={IBM Plex Mono Bold},ItalicFont={IBM Plex Mono Italic},BoldItalicFont={IBM Plex Mono Bold Italic}]")
    tex.append(r"\setmonofont{IBM Plex Mono}[Scale=0.88]")
    tex.append(r"\newfontfamily\headfont{IBM Plex Mono}[BoldFont={IBM Plex Mono Bold}]")

    tex.append(r"\newfontfamily\compactafont{IBM Plex Mono}[BoldFont={IBM Plex Mono Bold}]")
    tex.append(r"\newfontfamily\foliofont{IBM Plex Mono}")
    tex.append(r"\newfontfamily\vinohradyfont{IBM Plex Mono}[BoldFont={IBM Plex Mono Bold}]")
    tex.append(r"\newfontfamily\monofont{IBM Plex Mono}[Scale=0.88]")
    tex.append(r"\newfontfamily\symbolfont[Path=../../assets/fonts/]{AndronFreefont.ttf}")
    tex.append(r"\usepackage{multicol}")
    tex.append(r"\usepackage{graphicx}")
    tex.append(r"\usepackage{xcolor}")
    tex.append(r"\definecolor{tretinas}{gray}{0.333}")
    tex.append(r"\definecolor{devitinab}{gray}{0.889}")
    tex.append(r"\usepackage{fancyhdr}")
    tex.append(r"\usepackage{titlesec}")
    tex.append(r"\sloppy")
    tex.append(r"\emergencystretch=2.5em")
    tex.append(r"\tolerance=2500")
    tex.append(r"\hbadness=2500")
    tex.append(r"\setlength{\columnsep}{18pt}")
    tex.append(r"\setlength{\columnseprule}{0.8pt}")
    tex.append(r"\setlength{\parindent}{0pt}")
    tex.append(r"\setlength{\parskip}{3.5pt}")
    tex.append(r"\setlength{\fboxrule}{1.0pt}")
    tex.append(r"\setlength{\fboxsep}{4.0pt}")
    tex.append(r"\pagestyle{fancy}")
    tex.append(r"\fancyhf{}")
    tex.append(r"\renewcommand{\headrulewidth}{1.2pt}")
    tex.append(r"\renewcommand{\footrulewidth}{1.2pt}")
    mh = issue['masthead']
    tex.append(r"\fancyhead[L]{\scriptsize\foliofont\color{tretinas}\textbf{THE OBSERVATOŘ KONZDAT // ISSUE " + latex_escape(issue['issue_id']) + r"}}")
    tex.append(r"\fancyhead[R]{\scriptsize\foliofont\color{tretinas}\textbf{DEADLINE: FRI 16:00 CET | LUNA: " + latex_escape(mh.get('moonphase', '').split('|')[0].strip()) + r"}}")
    tex.append(r"\fancyfoot[L]{\scriptsize\foliofont\color{tretinas}\textbf{COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT}}")
    tex.append(r"\fancyfoot[R]{\scriptsize\foliofont\color{tretinas}\textbf{BROTHER DCP-J4120DW 600DPI MONOCHROME | PAGE \thepage}}")
    
    tex.append(r"\begin{document}")
    tex.append(r"\pagecolor{devitinab}")
    tex.append(r"\color{tretinas}")
    
    # Title Banner
    tex.append(r"\begin{center}")
    tex.append(r"{\color{tretinas}\hrule height 2pt}\vspace{4pt}\par")
    tex.append(r"{\LARGE \headfont \textbf{" + latex_escape(issue['title']) + r" — " + latex_escape(issue['issue_code']) + r"}}\par\vspace{3pt}")
    tex.append(r"{\small\foliofont \textbf{" + latex_escape(issue['subtitle']) + r"}}\par\vspace{3pt}")
    tex.append(r"{\color{tretinas}\hrule height 1pt}\vspace{3pt}\par")
    tex.append(r"{\scriptsize\foliofont \textbf{CYCLE: " + latex_escape(mh['cycle']) + r" | CENA: " + latex_escape(mh['price']) + r" | LUNA: " + latex_escape(mh.get('moonphase', '')) + r"}}\par\vspace{3pt}")
    tex.append(r"{\color{tretinas}\hrule height 2pt}\par")
    tex.append(r"\end{center}\vspace{4pt}")

    # EDITORIAL Box
    tex.append(r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule}{%")
    tex.append(r"\textbf{\large\headfont EDITORIAL // SLOVA REDAKCE}\\[2pt]")
    tex.append(r"{\itshape\small " + latex_escape(issue.get('editorial', '')).replace('\n\n', r'\par\vspace{2pt} ').replace('\n', ' ') + r"}}}")
    tex.append(r"\vspace{6pt}")

    # Two columns start for entire broadsheet body
    tex.append(r"\begin{multicols}{2}")

    # PEREX
    if issue.get('perex'):
        tex.append(r"\noindent\colorbox{tretinas}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{devitinab}\textbf{\large\headfont PEREX // SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES}")
        tex.append(r"}}\par\vspace{3pt}")
        tex.append(r"{\small " + latex_escape(issue.get('perex', '')).replace('\n\n', r'\par\vspace{3pt} ').replace('\n', ' ') + r"}\par\vspace{4pt}")
        tex.append(r"{\color{tretinas}\hrule height 1pt}\vspace{6pt}")

    # REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA
    if issue.get('articles'):
        tex.append(r"\noindent\colorbox{tretinas}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{devitinab}\textbf{\large\headfont REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA " + latex_escape(issue['issue_code']) + r"}")
        tex.append(r"}}\par\vspace{3pt}")
        tex.append(r"{\scriptsize\textit{Soubor " + str(len(issue['articles'])) + r" schválených samostatných redakčních traktátů a technických esejí připravených pro toto vydání.}}\par\vspace{4pt}")
        for art in issue['articles']:
            tex.append(r"\par\vspace{4pt}{\color{tretinas}\hrule height 1.2pt}\vspace{3pt}")
            tex.append(r"\noindent\textbf{\normalsize\headfont [" + latex_escape(art.get('num', '')) + r"] " + latex_escape(art.get('title', '')) + r"}\par\vspace{2pt}")
            if art.get('subtitle'):
                tex.append(r"{\scriptsize\foliofont \textit{" + latex_escape(art['subtitle']) + r"}}\par\vspace{2pt}")
            tex.append(r"{\tiny\color{tretinas}\hrule height 0.5pt}\vspace{3pt}")
            if art.get('illustration'):
                ill_rel = art['illustration']
                if os.path.isabs(ill_rel):
                    ill_rel = os.path.relpath(ill_rel, REPO_ROOT)
                ill_rel = re.sub(r"^(\.\./)+", "", ill_rel)
                tex.append(r"\begin{center}")
                tex.append(r"\includegraphics[width=0.94\linewidth]{../../" + latex_escape(ill_rel).replace(r'\_', '_') + r"}\\[1pt]")
                tex.append(r"{\tiny\textit{" + latex_escape(art.get('ill_caption', '')) + r"}}")
                tex.append(r"\end{center}\vspace{3pt}")
            
            if art.get('text_latex'):
                tex.append(sanitize_verbatim_for_parbox(art['text_latex']))
                tex.append(r"\par\vspace{3pt}\hfill{\footnotesize\textbf{--τέχνη \& kof}}\par")
            else:
                body_p = art.get('body', '').split('\n\n')
                for p in body_p:
                    p_clean = p.strip()
                    if p_clean in ['--kof', '--kof & τέχνη', '--τέχνη & kof']:
                        tex.append(r"\par\vspace{3pt}\hfill{\footnotesize\textbf{--τέχνη \& kof}}\par")
                    elif p_clean:
                        tex.append(r"{\footnotesize " + latex_escape(p_clean).replace('\n', ' ') + r"}\par\vspace{2pt}")
            tex.append(r"\vspace{4pt}")
        tex.append(r"\par{\color{tretinas}\hrule height 1.2pt}\vspace{6pt}")

    # I. Manifesto
    if issue.get('manifesto'):
        tex.append(r"\noindent\colorbox{tretinas}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{devitinab}\textbf{\large I. REVOLUČNÍ TECHNO-OPTIMISMUS}\\[2pt]")
        tex.append(r"\color{devitinab}\small " + latex_escape(issue['manifesto']).replace('\n', r'\par ') + r"}}")
        tex.append(r"\vspace{6pt}")

    # II. Observator Telemetry
    if issue.get('observator_dispatches', {}).get('body'):
        tex.append(r"\textbf{\large II. OBSERVATOŘ: 50 Hz GRID BREATH}\\[2pt]")
        tex.append(r"\small " + latex_escape(issue['observator_dispatches']['body']).replace('\n', r'\par ') + r"\par\vspace{6pt}")

    # Plate 1
    if len(issue.get('illustrations', [])) > 0:
        ill = issue['illustrations'][0]
        tex.append(r"\begin{center}")
        tex.append(r"\fbox{\includegraphics[width=0.94\linewidth]{../../" + ill['file'] + r"}}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(ill['caption']) + r"}}")
        tex.append(r"\end{center}\vspace{4pt}")

    # IV. 1918 Lidove Noviny & Socialist Pamphlet
    if issue.get('lidove_noviny_1918_and_socialist_pamphlet'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large IV. LIDOVÉ NOVINY (1918/2026) \& STÁVKOVÝ LETÁK}\\[2pt]")
        for ln in issue.get('lidove_noviny_1918_and_socialist_pamphlet', []):
            tex.append(r"\textbf{[" + latex_escape(ln.get('tag', '')) + r"] " + latex_escape(ln['title']) + r"}\\")
            tex.append(r"{\scriptsize \textit{Autor: " + latex_escape(ln.get('author', '')) + r"}}\\[2pt]")
            tex.append(r"{\small " + latex_escape(ln['body']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # Plate 2
    if len(issue.get('illustrations', [])) > 1:
        ill = issue['illustrations'][1]
        tex.append(r"\begin{center}")
        tex.append(r"\fbox{\includegraphics[width=0.94\linewidth]{../../" + ill['file'] + r"}}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(ill['caption']) + r"}}")
        tex.append(r"\end{center}\vspace{4pt}")

    # V. Cypherpunks & Permaculture
    if issue.get('cypherpunks_and_permaculture'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large V. CYPHERPUNKS $\otimes$ PERMACULTURE}\\[2pt]")
        for cp in issue.get('cypherpunks_and_permaculture', []):
            tex.append(r"\textbf{" + latex_escape(cp['title']) + r"}\\")
            tex.append(r"{\scriptsize \textbf{" + latex_escape(cp.get('subtitle', '')) + r"}}\\[2pt]")
            tex.append(r"{\small " + latex_escape(cp['text']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # VI. Eastern Counterculture 80s
    if issue.get('eastern_80s_counterculture_and_nowadays'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large VI. VÝCHODNÍ DRUHÁ KULTURA (1984 / 2026)}\\[2pt]")
        for ec in issue.get('eastern_80s_counterculture_and_nowadays', []):
            tex.append(r"\textbf{" + latex_escape(ec['title']) + r"}\\")
            tex.append(r"{\scriptsize \textbf{" + latex_escape(ec.get('subtitle', '')) + r"}}\\[2pt]")
            tex.append(r"{\small " + latex_escape(ec['text']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # VII. Radical Software Lunar
    if issue.get('radical_software_lunar'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large VII. RADICAL SOFTWARE (1970) V LUNÁRNÍM CYKLU}\\[2pt]")
        for rs in issue.get('radical_software_lunar', []):
            tex.append(r"\textbf{" + latex_escape(rs['title']) + r"}\\[2pt]")
            tex.append(r"{\small \textit{``" + latex_escape(rs['original_quote']) + r"''}}\\[1pt]")
            tex.append(r"{\scriptsize \textbf{--- " + latex_escape(rs['original_attribution']) + r"}}\\[2pt]")
            tex.append(r"{\scriptsize \textit{Překlad: ``" + latex_escape(rs['czech_translation']) + r"''}}\\[2pt]")
            tex.append(r"{\small " + latex_escape(rs['lunar_commentary']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # In Memoriam
    im = issue.get('in_memoriam_departures', {})
    if im:
        tex.append(r"\noindent\colorbox{tretinas}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{devitinab}\textbf{\large IN MEMORIAM: " + latex_escape(im.get('title', '')) + r"}\\[2pt]")
        for dep in im.get('departures', []):
            tex.append(r"\color{devitinab}\textbf{• " + latex_escape(dep['name']) + r" (" + latex_escape(dep['role']) + r")}\\[1pt]")
            tex.append(r"\color{devitinab}\scriptsize " + latex_escape(dep['eulogy']).replace('\n', r'\par ') + r"\par\vspace{2pt}")
        tex.append(r"}}\vspace{6pt}")

    # VIII. AI Hacking
    if issue.get('ai_hacking_and_revolution'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large VIII. AI HACKING: 1-BIT WEIGHTS ON CPU}\\[2pt]")
        for ai in issue.get('ai_hacking_and_revolution', []):
            tex.append(r"\textbf{[" + latex_escape(ai.get('tag', '')) + r"] " + latex_escape(ai['title']) + r"}\\[2pt]")
            tex.append(r"{\small " + latex_escape(ai['body']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # IX. YouTube Quotes
    if issue.get('yt_subscript_quotes'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large IX. HLASY Z UNDERGROUNDU}\\[2pt]")
        for yt in issue.get('yt_subscript_quotes', []):
            tex.append(r"{\small \textit{``" + latex_escape(yt['quote']) + r"''}}\\[1pt]")
            tex.append(r"{\scriptsize \textbf{--- " + latex_escape(yt['channel']) + r"}}\\[3pt]")

    # Plate 3
    if len(issue.get('illustrations', [])) > 2:
        ill = issue['illustrations'][2]
        tex.append(r"\begin{center}")
        tex.append(r"\fbox{\includegraphics[width=0.94\linewidth]{../../" + ill['file'] + r"}}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(ill['caption']) + r"}}")
        tex.append(r"\end{center}\vspace{4pt}")

    # X. Neviditelny Pes 1998
    if issue.get('neviditelny_pes_and_ancestors'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large X. NEVIDITELNÝ PES \& BOJKOT TELECOMU (1998)}\\[2pt]")
        for np in issue.get('neviditelny_pes_and_ancestors', []):
            tex.append(r"\textbf{" + latex_escape(np['title']) + r"}\\[1pt]")
            tex.append(r"{\scriptsize \textit{Autor: " + latex_escape(np['author']) + r"}}\\[2pt]")
            tex.append(r"{\small " + latex_escape(np['text']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # XII. Cultural Underground & Academies
    tfa = issue.get('theatre_film_art_news', {})
    if tfa:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large XII. " + latex_escape(tfa.get('title', 'KULTURNÍ PODZEMÍ')) + r"}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(tfa.get('subtitle', '')) + r"}}\\[3pt]")
        for d in tfa.get('dispatches', []):
            tex.append(r"\textbf{[" + latex_escape(d.get('tag', '')) + r"] " + latex_escape(d['venue']) + r"}\\[1pt]")
            tex.append(r"{\small " + latex_escape(d['text']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # Esoteric Orloj
    eo = issue.get('esoteric_orloj', {})
    if eo:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large STAROMĚSTSKÝ ASTROLAB KYBERNETIKY}\\[2pt]")
        tex.append(r"{\small " + latex_escape(eo.get('astrolabe_reading', '')).replace('\n', r'\par ') + r"}\par\vspace{3pt}")
        for fig in eo.get('allegorical_figures', []):
            tex.append(r"{\scriptsize \textbf{[" + latex_escape(fig['name']) + r"]}: " + latex_escape(fig['action']) + r"}\\[2pt]")

    # Lost and Found
    laf = issue.get('lost_and_found', {})
    if laf:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large ZTRÁTY A NÁLEZY Z ROZBITÉHO ČASU}\\[2pt]")
        for it in laf.get('items', []):
            tex.append(r"{\small \textbf{[" + latex_escape(it['type']) + r"] " + latex_escape(it['item']) + r"}\\[1pt]")
            tex.append(r"\scriptsize " + latex_escape(it['details']) + r"}\par\vspace{3pt}")

    # Plate 4
    if len(issue.get('illustrations', [])) > 3:
        ill = issue['illustrations'][3]
        tex.append(r"\begin{center}")
        tex.append(r"\fbox{\includegraphics[width=0.94\linewidth]{../../" + ill['file'] + r"}}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(ill['caption']) + r"}}")
        tex.append(r"\end{center}\vspace{4pt}")

    # Hacks
    if issue.get('distantly_related_hacks'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large XIV. RECENT HARDWARE \& KERNEL HACKS}\\[2pt]")
        for h in issue.get('distantly_related_hacks', []):
            tex.append(r"\textbf{" + latex_escape(h['title']) + r"} (\textit{" + latex_escape(h['author']) + r"})\\[1pt]")
            tex.append(r"{\small " + latex_escape(h['body']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # Completely Useless Information
    cui = issue.get('completely_useless_information', {})
    if cui:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large XV.B. " + latex_escape(cui.get('title', 'ZCELA ZBYTEČNÉ INFORMACE')) + r"}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(cui.get('subtitle', '')) + r"}}\\[2pt]")
        for f in cui.get('facts', []):
            tex.append(r"{\scriptsize \textbf{[" + latex_escape(f['num']) + r"]} " + latex_escape(f['fact']) + r"}\par\vspace{3pt}")

    # Žižkovské urban legendy a bizar
    zlb = issue.get('zizkovske_legendy_a_bizar', {})
    if zlb:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large " + latex_escape(zlb.get('title', 'ŽIŽKOVSKÉ URBAN LEGENDY')) + r"}\\[2pt]")
        tex.append(r"\color{white}\scriptsize \textit{" + latex_escape(zlb.get('subtitle', '')) + r"}")
        tex.append(r"}}\vspace{4pt}")
        for st in zlb.get('stories', []):
            tex.append(r"\textbf{• " + latex_escape(st['figure']) + r"}\\[1pt]")
            tex.append(r"{\scriptsize \textbf{Fakt:} \textit{" + latex_escape(st['grounding']) + r"}}\\[2pt]")
            tex.append(r"{\small " + latex_escape(st['story']).replace('\n', r'\par ') + r"}\par\vspace{4pt}")

    # Useful Life Hacks
    ulh = issue.get('useful_life_hacks', {})
    if ulh:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large " + latex_escape(ulh.get('title', 'UŽITEČNÉ HACKY')) + r"}\\[1pt]")
        tex.append(r"\color{white}\scriptsize \textbf{" + latex_escape(ulh.get('subtitle', '')) + r"}")
        tex.append(r"}}\vspace{3pt}")
        for idx, hk in enumerate(ulh.get('hacks', []), 1):
            tex.append(r"\textbf{[" + str(idx) + r". " + latex_escape(hk['title']) + r"]}\\[1pt]")
            tex.append(r"{\scriptsize " + latex_escape(hk['procedure']).replace('\n', r'\par ') + r"}\par\vspace{3pt}")
        tex.append(r"\vspace{4pt}")

    # Vaříme s cibulí
    vsc = issue.get('varime_s_cibuli', {})
    if vsc:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large " + latex_escape(vsc.get('title', 'VAŘÍME S CIBULÍ')) + r"}\\[2pt]")
        tex.append(r"\color{white}\scriptsize \textit{" + latex_escape(vsc.get('subtitle', '')) + r"}")
        tex.append(r"}}\vspace{3pt}")
        tex.append(r"{\scriptsize \textit{" + latex_escape(vsc.get('manifesto', '')) + r"}}\par\vspace{3pt}")
        for rec in vsc.get('recipes', []):
            tex.append(r"\textbf{" + latex_escape(rec['dish']) + r"}\\[1pt]")
            tex.append(r"{\scriptsize \textbf{Bez cibule (omyl):} \textit{" + latex_escape(rec['bourgeois_version']) + r"}}\\[1pt]")
            tex.append(r"{\small \textbf{Náprava s cibulí:} " + latex_escape(rec['proletarian_cure']).replace('\n', r'\par ') + r"}\par\vspace{3pt}")

    # SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ OBSERVATOŘE (ACTORS.MD)
    an = issue.get('actors_network', {})
    if an:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large " + latex_escape(an.get('title', 'SÍŤ PŘISPĚVATELŮ')) + r"}\\[1pt]")
        tex.append(r"\color{white}\scriptsize\foliofont " + latex_escape(an.get('subtitle', '')))
        tex.append(r"}}\vspace{3pt}")
        for grp in an.get('groups', []):
            tex.append(r"\textbf{\scriptsize\headfont " + latex_escape(grp['category']) + r"}\par\vspace{1pt}")
            for m in grp.get('members', []):
                tex.append(r"{\scriptsize \textbf{" + f"{m['num']:02d}. " + latex_escape(m['name']) + r"} (\textit{" + latex_escape(m['city']) + r"}) --- " + latex_escape(m['role']) + r"}\par\vspace{1pt}")
            tex.append(r"\vspace{2pt}")
        tex.append(r"{\scriptsize\foliofont \textbf{" + latex_escape(an.get('trees_summary', '')) + r"}}\par\vspace{3pt}")

    # HLASY Z MĚSTSKÉ VESNICE
    if issue.get('author_village_dispatches'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large HLASY Z MĚSTSKÉ VESNICE}\\[1pt]")
        tex.append(r"\color{white}\scriptsize \textit{Příspěvky autorů ze spekulativních prostředí}")
        tex.append(r"}}\vspace{3pt}")
        for d in issue['author_village_dispatches']:
            tex.append(r"\textbf{\foliofont [" + latex_escape(d['author']) + r" // " + latex_escape(d['locality']) + r"]}\par\vspace{1pt}")
            tex.append(r"{\scriptsize \textit{Prostředí: " + latex_escape(d['environment_summary']) + r"}}\par\vspace{1pt}")
            tex.append(r"{\small " + latex_escape(d['text']).replace('\n\n', r'\par\vspace{2pt} ').replace('\n', ' ') + r"}\par\vspace{3pt}")

    # CHŘTÁN ARCHIVU DOKOŘÁN! KAREL BRZOBOHATÝ: KLÁŠTER (1989)
    cad = issue.get('chrtan_archivu_dokoran', {})
    if cad:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large " + latex_escape(cad.get('title', 'CHŘTÁN ARCHIVU')) + r"}\\[1pt]")
        tex.append(r"\color{white}\scriptsize \textbf{" + latex_escape(cad.get('subtitle', '')) + r"}")
        tex.append(r"}}\vspace{3pt}")
        tex.append(r"{\tiny \texttt{[" + latex_escape(cad.get('registry', '')) + r"]}}\par\vspace{1pt}")
        tex.append(r"{\scriptsize\itshape Faksimile: https://pešek.com/konzdat/klaster.pdf | Repozitář: boxC:repos/klaster.git}\par\vspace{1pt}")
        tex.append(r"{\scriptsize " + latex_escape(cad.get('context', '')).replace('\n', r'\par ') + r"}\par\vspace{3pt}")
        for folio in cad.get('folios', []):
            tex.append(r"\textbf{\small\headfont " + latex_escape(folio['ref']) + r"}\par\vspace{1pt}")
            tex.append(r"{\scriptsize " + latex_escape(folio['text']).replace('\n', r'\par ') + r"}\par\vspace{3pt}")

    # Lidl Week Discounts
    lwd = issue.get('lidl_week_discounts', {})
    if lwd:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large " + latex_escape(lwd.get('title', 'LIDL TÝDEN')) + r"}\hfill \colorbox{tretinas}{\color{white}\scriptsize AKCE}\\[1pt]")
        tex.append(r"\color{white}\scriptsize \textbf{" + latex_escape(lwd.get('subtitle', '')) + r"}")
        tex.append(r"}}\vspace{3pt}")
        tex.append(r"{\scriptsize \textit{" + latex_escape(lwd.get('intro', '')) + r"}}\par\vspace{3pt}")
        for it in lwd.get('items', []):
            tex.append(r"\textbf{" + latex_escape(it['name']) + r"} \hfill \colorbox{black}{\color{white}\textbf{\scriptsize " + latex_escape(it['price']) + r"}}\\[1pt]")
            tex.append(r"{\scriptsize \textbf{Využití \& hack:} " + latex_escape(it['hack']) + r"}\par\vspace{2pt}")
        tex.append(r"\vspace{4pt}")

    # Trash Psy Xerox Easter Eggs
    eeg = issue.get('easter_eggs_and_glitches', {})
    if eeg:
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\texttt{\scriptsize [XEROX HACK]: " + latex_escape(eeg.get('hacked_machine_status', '')) + r"}")
        tex.append(r"}}\vspace{3pt}")
        for q in eeg.get('quotes_and_eggs', []):
            tex.append(r"{\scriptsize \texttt{>> " + latex_escape(q) + r"}}\par\vspace{1pt}")
        tex.append(r"\vspace{4pt}")

    # Classified Ads (Selling Bullshit from Future)
    if issue.get('fake_classified_ads'):
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\textbf{\large XVI. SELLING BULLSHIT FROM FUTURE (INZERCE)}\\[2pt]")
        for ad in issue.get('fake_classified_ads', []):
            tex.append(r"\noindent\fbox{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{")
            tex.append(r"\textbf{[" + latex_escape(ad['tag']) + r"] " + latex_escape(ad['title']) + r"}\hfill \colorbox{black}{\color{white}\scriptsize " + latex_escape(ad['price']) + r"}\\[2pt]")
            tex.append(r"{\scriptsize " + latex_escape(ad['copy']) + r"}}}")
            tex.append(r"\vspace{3pt}")

    # Cosmic Loop
    cel = issue.get('cosmic_endless_loop', {})
    if cel:
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{")
        tex.append(r"\color{white}\textbf{\large XVII. " + latex_escape(cel.get('title', '')) + r"}\\[2pt]")
        tex.append(r"\color{white}\scriptsize " + latex_escape(cel.get('body', '')).replace('\n', r'\par ') + r"\\[3pt]")
        tex.append(r"\color{white}\textbf{HOROSKOP KŘEMÍKOVÝCH DUŠÍ:}\\[1pt]")
        for sh in cel.get('silicon_horoscope', []):
            tex.append(r"\color{white}\scriptsize • \textbf{" + latex_escape(sh['sign']) + r"}: " + latex_escape(sh['prophecy']) + r"\\[1pt]")
        tex.append(r"}}\vspace{6pt}")

    # Very Early and Late Submissions
    els = issue.get('very_early_and_late_submissions', {})
    if els:
        tex.append(r"\hrule\vspace{3pt}")
        tex.append(r"\noindent\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{%")
        tex.append(r"\color{white}\textbf{\large XVIII. " + latex_escape(els.get('title', '')) + r"}\\[1pt]")
        tex.append(r"\color{white}\scriptsize \textbf{" + latex_escape(els.get('subtitle', '')) + r"}")
        tex.append(r"}}\vspace{3pt}")
        tex.append(r"{\scriptsize \textbf{MOTTO:} \textit{" + latex_escape(els.get('motto', '')) + r"}}\\[1pt]")
        tex.append(r"{\scriptsize \textit{" + latex_escape(els.get('enclosure_note', '')) + r"}}\par\vspace{3pt}")
        for entry in els.get('entries', []):
            tex.append(r"{\scriptsize \textbf{[" + latex_escape(entry['timestamp']) + r"] " + latex_escape(entry['heading']) + r"}}\\[1pt]")
            tex.append(r"{\tiny \textit{Od: " + latex_escape(entry['origin']) + r"}}\\[1pt]")
            tex.append(r"{\scriptsize " + latex_escape(entry['text']) + r"}\par\vspace{2pt}")
        tex.append(r"\vspace{4pt}")

    # Redaction Contact
    rc = issue.get('redaction_contact', {})
    if rc:
        tex.append(r"\noindent\fbox{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{")
        tex.append(r"\textbf{\large XIX. " + latex_escape(rc.get('title', 'KONTAKT NA REDAKCI')) + r"}\\[2pt]")
        tex.append(r"{\scriptsize \textbf{" + latex_escape(rc.get('motto', '')) + r"}}\\[2pt]")
        for ch in rc.get('channels', []):
            tex.append(r"{\scriptsize \textbf{[" + latex_escape(ch['medium']) + r"]}: \texttt{" + latex_escape(ch['coordinate']) + r"}\\\textit{" + latex_escape(ch['protocol']) + r"}}\\[2pt]")
        tex.append(r"{\scriptsize \textit{" + latex_escape(rc.get('submission_rules', '')) + r"}}")
        tex.append(r"}}")

    tex.append(r"\end{multicols}")
    tex.append(r"\end{document}")

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(tex))
    
    # Run xelatex
    out_dir = os.path.dirname(os.path.abspath(output_path))
    cmd = ["xelatex", "-interaction=nonstopmode", f"-output-directory={out_dir}", output_path]
    try:
        res = subprocess.run(cmd, cwd=out_dir, capture_output=True, text=True)
        pdf_path = output_path.replace('.tex', '.pdf')
        if os.path.exists(pdf_path):
            return pdf_path
        else:
            return output_path
    except Exception as e:
        return output_path

#!/usr/bin/env python3
"""
THE OBSERVATOŘ KONZDAT — EDITORIAL GENERATOR
Lidský, syrový, literární a autentický konzdat bez technického zápachu a nerdovského balastu.
V tradici Karla Čapka, Bohumila Hrabala, Ludvíka Vaculíka, Whole Earth Catalogu a podzemního tisku.
"""

import os
import re
import glob
import json
import subprocess
from datetime import datetime, timedelta
from lib.telemetry import harvest_all_context, synodic_lunation_number

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))

def load_approved_map(konzdat_root=None, sync_from_remote=True):
    if not konzdat_root:
        konzdat_root = REPO_ROOT
    clanky_dir = os.path.join(konzdat_root, "clanky")
    os.makedirs(clanky_dir, exist_ok=True)
    app_file = os.path.join(clanky_dir, "approved.json")
    # Pull latest web approvals from boxC when running on workstation (NOT on boxC itself!)
    import socket
    is_boxc = (socket.gethostname().lower() == "boxc")
    if sync_from_remote and not is_boxc and not os.environ.get("KONZDAT_NO_PULL_APPROVED") and not app_file.startswith("/var/www/"):
        if os.path.isdir(os.path.expanduser("~/.ssh")):
            try:
                subprocess.run(
                    ["rsync", "-az", "--timeout=3", "boxC:/var/www/html/konzdat/clanky/approved.json", app_file],
                    capture_output=True,
                    timeout=4
                )
            except Exception:
                pass
    approved = {}
    if os.path.exists(app_file):
        try:
            with open(app_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    approved = {k: v for k, v in data.items()}
        except Exception:
            pass
    return approved

def set_article_approved(slug, is_approved=True, konzdat_root=None, sync_to_remote=True):
    if not konzdat_root:
        konzdat_root = REPO_ROOT
    approved = load_approved_map(konzdat_root, sync_from_remote=sync_to_remote)
    approved[slug] = bool(is_approved)
    app_file = os.path.join(konzdat_root, "clanky", "approved.json")
    with open(app_file, "w", encoding="utf-8") as f:
        json.dump(approved, f, ensure_ascii=False, indent=2, sort_keys=True)
    if sync_to_remote and not app_file.startswith("/var/www/") and os.path.isdir(os.path.expanduser("~/.ssh")):
        try:
            subprocess.run(
                ["rsync", "-rz", "--no-p", "--no-g", "--chmod=Fg+rw", "--timeout=3", app_file, "boxC:/var/www/html/konzdat/clanky/approved.json"],
                capture_output=True,
                timeout=4
            )
        except Exception:
            pass
    return approved

def get_dnes_chronicle(dnes_dir, target_week=45, target_year=2026):
    journal_path = os.path.join(dnes_dir, 'journal.md')
    if not os.path.exists(journal_path):
        return ""
    days = {}
    cur_day = None
    try:
        with open(journal_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                m = re.match(r'^##\s+(\d{4}-\d{2}-\d{2})', line)
                if m:
                    cur_day = m.group(1)
                    days[cur_day] = []
                elif cur_day and line.startswith('- ['):
                    days[cur_day].append(line)
        out = []
        for day, entries in sorted(days.items()):
            try:
                dt = datetime.strptime(day, '%Y-%m-%d')
                match = False
                if target_week == 48:
                    if (day >= '2026-11-20' and dt.year == target_year) or dt.isocalendar()[1] == 48:
                        if day == '2026-11-20':
                            filtered_entries = [e for e in entries if re.search(r'\[(1[6-9]|2[0-3]):', e)]
                            if filtered_entries:
                                out.append(f"• {day} (po uzávěrce W47 v 16:00) [{len(filtered_entries)} záznamů z terénu]:")
                                for e in filtered_entries:
                                    out.append(f"  {e}")
                            continue
                        else:
                            match = True
                elif target_week == 47:
                    if (day >= '2026-11-13' and dt.year == target_year) or dt.isocalendar()[1] == 47:
                        if day == '2026-11-13':
                            filtered_entries = [e for e in entries if re.search(r'\[(1[6-9]|2[0-3]):', e)]
                            if filtered_entries:
                                out.append(f"• {day} (po uzávěrce W46 v 16:00) [{len(filtered_entries)} záznamů z terénu]:")
                                for e in filtered_entries:
                                    out.append(f"  {e}")
                            continue
                        else:
                            match = True
                elif target_week == 46:
                    if (day >= '2026-11-06' and dt.year == target_year) or dt.isocalendar()[1] == 46:
                        if day == '2026-11-06':
                            filtered_entries = [e for e in entries if re.search(r'\[(1[6-9]|2[0-3]):', e)]
                            if filtered_entries:
                                out.append(f"• {day} (po uzávěrce W45 v 16:00) [{len(filtered_entries)} záznamů z terénu]:")
                                for e in filtered_entries:
                                    out.append(f"  {e}")
                            continue
                        else:
                            match = True
                elif dt.isocalendar()[1] == target_week and dt.year == target_year:
                    match = True
                
                if match:
                    out.append(f"• {day} [{len(entries)} záznamů z terénu]:")
                    for e in entries:
                        out.append(f"  {e}")
            except Exception:
                pass
        return "\n".join(out)
    except Exception:
        return ""

def load_all_articles(konzdat_root=None, only_approved=True, target_issue=None):
    if not konzdat_root:
        konzdat_root = REPO_ROOT
    clanky_dir = os.path.join(konzdat_root, "clanky")
    approved_map = load_approved_map(konzdat_root)
    articles = []
    dirs = sorted([
        d for d in glob.glob(os.path.join(clanky_dir, "[0-9][0-9]_*"))
        if os.path.isdir(d) and not os.path.basename(d).startswith("00_")
    ])
    
    target_log_code = None
    if target_issue:
        target_log_code = parse_log_identity(target_issue)[0]

    for d in dirs:
        slug = os.path.basename(d)
        val = approved_map.get(slug, False)
        
        is_approved = False
        if val is True:
            # Legacy boolean true: only match if no target_issue specified, or if target is current W48
            is_approved = True
        elif isinstance(val, str) and val.strip():
            val_log = parse_log_identity(val)[0]
            if target_log_code:
                is_approved = (val_log == target_log_code)
            else:
                is_approved = True

        if only_approved and not is_approved:
            continue
        md_file = os.path.join(d, "clanek.md")
        tex_file = os.path.join(d, "clanek.tex")
        if not os.path.exists(md_file):
            continue
        with open(md_file, "r", encoding="utf-8") as f:
            md_content = f.read()
        # Clean any leaked allowbreak or corrupted code fences
        md_content = re.sub(r"\\+allowbreak(?:\{\})?", "", md_content)
        md_content = re.sub(r"\{\s*„`(\w*)", r"```\1", md_content)
        md_content = re.sub(r"„`(\w*)", r"```\1", md_content)
        md_content = re.sub(r"„`\s*\}", r"```", md_content)
        md_content = re.sub(r"„`", r"```", md_content)
        lines = md_content.splitlines()
        title = ""
        subtitle = ""
        illustration = ""
        ill_caption = ""
        body_lines = []
        in_header = True
        for line in lines:
            if line.startswith("# ") and not title:
                title = line[2:].strip()
            elif line.startswith("> *") and in_header and not subtitle:
                subtitle = line.strip("> * \t")
            elif line.startswith("![") and in_header and not illustration:
                m = re.match(r"!\[(.*?)\]\((.*?)\)", line)
                if m:
                    ill_caption = m.group(1)
                    illustration = m.group(2)
            elif line.startswith("---") and in_header:
                in_header = False
            elif not in_header:
                if line.strip() in ["--kof", "*-kof*", "**--kof**", "--kof & τέχνη", "--τέχνη & kof"]:
                    continue
                body_lines.append(line)
            elif not line.startswith("# ") and not line.startswith("> ") and not line.startswith("![") and line.strip():
                in_header = False
                body_lines.append(line)
        
        m_num = re.match(r"^([IVXLCDM]+|\d+)\.\s*(.*)", title)
        if m_num:
            num = m_num.group(1)
            title_clean = m_num.group(2)
        else:
            raw_num = slug.split("_")[0]
            roman_map = {
                "13": "XIII", "14": "XIV", "15": "XV", "16": "XVI", "17": "XVII",
                "18": "XVIII", "19": "XIX", "20": "XX", "21": "XXI", "22": "XXII", "23": "XXIII"
            }
            num = roman_map.get(raw_num, raw_num)
            title_clean = title

        text_latex = ""
        if os.path.exists(tex_file):
            with open(tex_file, "r", encoding="utf-8") as f:
                c = f.read()
            m_tex = re.search(r"\\begin\{multicols\}\{[23]\}(.*?)\\end\{multicols\}", c, re.DOTALL)
            if m_tex:
                text_latex = m_tex.group(1).strip()
                text_latex = re.sub(
                    r"^\\begin\{center\}\s*(?:\\fbox\{)?\\includegraphics.*?\\end\{center\}\s*(?:\\vspace\{[^}]*\})?",
                    "",
                    text_latex,
                    count=1,
                    flags=re.DOTALL
                ).strip()
                text_latex = re.sub(r"\\begin\{flushright\}.*?\\end\{flushright\}", "", text_latex, flags=re.DOTALL)
                text_latex = re.sub(r"\\par\\vspace\{[^}]*\}\\hfill\{\\footnotesize\\textbf\{.*?\}\}", "", text_latex)
                text_latex = re.sub(r"\\hfill\{\\footnotesize\\textbf\{.*?\}\}", "", text_latex)
                text_latex = re.sub(r"(--kof|--τέχνη & kof|--kof & τέχνη)\s*$", "", text_latex.strip()).strip()
                # Clean any leaked allowbreak from tex body
                text_latex = re.sub(r"\\+allowbreak(?:\{\})?", "", text_latex)

        body = "\n".join(body_lines).strip()
        if not body.endswith("--τέχνη & kof"):
            body += "\n\n--τέχνη & kof"

        articles.append({
            "num": num,
            "title": title_clean,
            "full_title": title,
            "subtitle": subtitle,
            "slug": slug,
            "illustration": illustration,
            "ill_caption": ill_caption,
            "body": body,
            "text_latex": text_latex,
            "author": "--τέχνη & kof",
            "approved": is_approved
        })
    return articles

def parse_log_identity(issue_code=None):
    now = datetime.now()
    if not issue_code:
        year = now.year
        week = now.isocalendar()[1]
    else:
        m = re.search(r"(?:Log_)?(\d{2,4})?_?W?(\d{1,2})", str(issue_code), re.IGNORECASE)
        if m:
            y = m.group(1) or str(now.year)[-2:]
            if len(y) == 4:
                year = int(y)
            else:
                year = 2000 + int(y)
            week = int(m.group(2))
        else:
            year = now.year
            week = now.isocalendar()[1]
    log_code = f"Log_{str(year)[-2:]}_W{week:02d}"
    legacy_code = f"W{week}"
    year_code = f"{year}_W{week:02d}"
    return log_code, legacy_code, year_code, year, week

def build_issue(issue_code=None):
    context = harvest_all_context()
    now = datetime.now()
    log_code, legacy_code, year_code, year, week_num = parse_log_identity(issue_code)
    issue_id = log_code
    
    date_str = now.strftime("%B %d, %Y").upper()
    cycle_start = (now - timedelta(days=6)).strftime("%b %d").upper()
    cycle_end = now.strftime("%b %d, %Y").upper()
    cycle_str = f"7-DAY ENCLOSED CYCLE [{cycle_start} - {cycle_end}]"
    lun_num = synodic_lunation_number(now)
    
    # Každé číslo má své vlastní křestní jméno, které promýšlíme společně podle událostí týdne
    issue_names = {
        44: "ŽÁDNÝ GRUNT, ALE GRÓ // VOLNÁ DATA, CHLADNÉ JITRO A OBYČEJNÝ ŽIVOT",
        45: "O TICHÉM VĚTRU POD VÍTKOVEM A KAMENNÝCH DOMECH",
        46: "O ZTRACENÉM ČASE, ATOMECH SÍTĚ A MATICÍCH SMLUV",
        47: "O JAZYKU, GULÁŠI V TROUBĚ, BANKÁCH A NAPŘÍMENÉM SLOUPCI",
        48: "O VŠEDNÍM DNI, JAZYKU BEZ SÁDLA, MŮSTCÍCH A OSVOBOZENÉM DISKU"
    }
    issue_name = issue_names.get(week_num, "KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ")

    perex_w44 = (
        f"PEREX ČÍSLA Log_26_W44: ŽÁDNÝ GRUNT, ALE GRÓ [SEDM DNÍ V PODKROVÍ A DÍLNĚ — 30. 10. 2026]:\n\n"
        "Uplynulý týden nebyl o žádném těžkém, potemnělém gruntu, ale o tom pravém gró věcí, "
        "kterých se dá dotknout rukama, zasmát se jim a vidět svět v jeho přirozené, lehce psychedelické kráse. "
        "Zapisujeme do kroniky naší dílny a života:\n\n"
        "• ROZLOUČENÍ SE STARÝM STROJEM DELL: Starý počítač Dell, který věrně hučel pod stolem přes patnáct let, "
        "dospěl na konec své cesty. V tichu noci jsme z jeho ploten opatrně vytáhli staré fotografie, rodinné archivy, "
        "zapomenuté dopisy a dětské nahrávky z let 2009 až 2017. Všechno je v bezpečí na tichém disku.\n\n"
        "• SPOJENÍ PŘES DATA A STÁLÁ ADRESA FLOTILY: Telefon v kapse trucoval, na mobilních datech odmítal mluvit s podkrovím. "
        "Stačilo povolit globální relé v Syncthingu a přihodit dohledovaný tunel na boxC (port 22022). Obrázky tečou do archu.\n\n"
        "• KNIHA BRZOBOHATÉHO, SKENER A KRYSTAL: V noční šichtě jsme zprovoznili poctivé knižní skenování. "
        "Dvacet jedna stran strojopisu Karla Brzobohatého o klášteře z roku 1989 prošlo přes krystal skeneru Brother do bezpečí."
    )

    home_dir = os.path.expanduser("~")
    dnes_repo_dir = os.path.join(home_dir, "src", "dnes")
    dnes_chronicle_w45 = get_dnes_chronicle(dnes_repo_dir, target_week=45, target_year=2026)

    perex_w45 = (
        f"ZÁVĚREČNÝ PEREX ČÍSLA {log_code} [SOUPIS MILNÍKŮ Z GITU DNES — {now.strftime('%d. %m. %Y')}]:\n\n"
        "Věcná a faktická kronika práce dílny, správy flotily a lidského úsilí zaznamenaná v repozitáři ~/src/dnes:\n\n"
        "• LOGO SEZENÍ S LILI ZA KUŘECÍ ŘÍZEK (FUNCTIONAL CZECH FCZ): "
        "V podkroví proběhlo intenzivní logo sezení s Lili. Značka Functional Czech byla matematicky rekonstruována "
        "v čistém vektorovém SVG z remake.svg, srovnána typografie s nízkými litérami a sestaven šestistránkový "
        "reprezentativní brand manuál v XeLaTeXu. Paleta byla vyladěna pro psychologické bezpečí unavených studentů "
        "(vzdušná modrá #79ACE4, státní červená #D7141A a krémový podklad #FAF6EE). Autorská práce vyrovnána poctivým "
        "domácím kuřecím řízkem z litinové pánve namísto korporátních byrokratických faktur.\n\n"
        "• VELKÁ SÍŤOVÁ MIGRACE FLOTILY NA TP-LINK ARCHER VR400 (192.168.1.0/24): "
        "Úspěšný přesun celé flotily ze starého routeru Zyxel na gigabitový router TP-Link Archer VR400. "
        "Stabilizováno nové adresní schéma napříč fyzickými i virtuálními rozhraními: t520 (centrála 192.168.1.100 eth, 192.168.1.102 wlan), "
        "boxC (úložiště a server 192.168.1.101 eth), bazina (grafická a výpočetní stanice 192.168.1.104 eth), "
        "telefon Termux (192.168.1.103) a terénní Chromebook penguin/crostini (192.168.1.105). "
        "Aktualizovány SSH konfigurace (~/.ssh/config), lokální DNS záznamy v /etc/hosts a rodinné weby pod doménou pešek.com.\n\n"
        "• STRATUM 1 ATOMOVÝ ČAS A IEEE 1588 PTP GRANDMASTER: "
        "Celá flotila (t520, bazina, boxC) byla přímo napojena na národní Stratum 1 cesiové atomové hodiny v Praze "
        "(tik.cesnet.cz, tak.cesnet.cz, ntp.nic.cz) s latencí pouhých 7.3 ms. "
        "Na síťové kartě Intel 82579LM na t520 byl spuštěn hardware PTP Grandmaster (/dev/ptp0 + linuxptp ptp4l/phc2sys) — "
        "hardwarový oscilátor síťovky sleduje atomový čas jádra s odchylkou pouhých 6 nanosekund.\n\n"
        "• SUB-MIKROSEKUNDOVÝ BENCHMARK NETJITTER & JITTER-PING: "
        "Vyvinut a do ostrého provozu nasazen nízkoúrovňový nástroj 'netjitter' v čistém C a bash skript 'jitter-ping' "
        "pro sub-mikrosekundový benchmark síťového jitteru a jednosměrného zpoždění (One-Way Delay) přes PTP rámce. "
        "Kód byl publikován jako svobodný repozitář K0F/netjitter na GitHubu a zrcadlen na boxC i home.\n\n"
        "• PĚTIBODOVÁ MATICE KVM SYNERGY & DYNAMICKÉ PŘIPOJENÍ: "
        "Ukotvena nová fyzická geometrie monitorů na stole: t520 (centrální server / střed), bazina (levý horní monitor), "
        "penguin (levý dolní Chromebook), boxC (pravý monitor úložiště) a mobilní telefon Termux pod stolem vlevo. "
        "Vyvinut inteligentní spojovač 'synergy-client-connect', který dynamicky testuje aktivní server na rozhraních "
        "(Ethernet 192.168.1.100, WiFi 192.168.1.102 i WireGuard 10.39.9.100) a ošetřuje absenci crypto přepínače na Debianu.\n\n"
        "• CENTRÁLNÍ VPN BRÁNA NA BOXC (WIREGUARD & OPENVPN): "
        "Headless uzel boxC zkonfigurován jako centrální VPN host flotily. Na veřejné bráně 91.139.118.43 byl otevřen "
        "WireGuard (port 22222 UDP, rozsah 10.39.9.0/24) s kryptografií ChaCha20-Poly1305 a OpenVPN (port 1194 UDP 10.39.10.0/24 "
        "i nouzový TCP fallback 10.39.11.0/24). Vygenerovány certifikáty a profily pro všechny členy flotily.\n\n"
        "• OTOP TELEMETRICKÝ MONITOR S OSCILOSKOPEM 50 HZ V PURE C: "
        "Monitorovací nástroj btop byl forknut na 'otop' v src/observator/otop. Přímo do vykreslovací smyčky terminálu "
        "byl integrován živý osciloskop fázového driftu 50Hz elektrické sítě (49.970–50.030 Hz) a telemetrická matice všech "
        "5 uzlů flotily. Nativní C beacon dispečer 'fleet-beacon' plně nahradil předchozí Python skript.\n\n"
        "• RTL-SDR ODEČET MĚŘIČŮ TOPENÍ NA 868.95 MHz: "
        "RTL-SDR USB dongle na t520 byl osvobozen z blokování systémovým démonem rngd. Vytvořen autonomní skener 'sdr-heat-scanner' "
        "nepřetržitě zachycující pakety Wireless M-Bus (Mode C&T, protokol 104) z poměrových měřičů tepla a ukládající telemetrii "
        "do lokálního JSONL archivu ~/src/observator/data/heat_meters.jsonl.\n\n"
        "• ODPOJENÍ DÁNSKÉHO VETERÁNA (ZYXEL) & INTEGRACE STB GXBOX: "
        "Starý router Zyxel (Danish member) byl po letech neúnavného routování, tichého blikání diod a poctivé služby "
        "definitivně odpojen s plnými poctami flotily. Multimediální set-top box gxbox (Tesla TE-300) byl přepojen "
        "na gigabitový switch (192.168.1.107) a vytvořeny nástroje 'cast-gxbox' a 'stream-gxbox' pro okamžité UPnP/DLNA streamování.\n\n"
        "• NBD 8GB SÍŤOVÝ RAM SWAP Z BAZINY A ZRAM0: "
        "Pro eliminaci prodlev mechanického disku při nedostatku operační paměti na t520 byl na bazině vytvořen 8GB "
        "tmpfs ramdisk (/mnt/ramdisk/swap_t520.img) a exportován přes nbd-server (port 10809). Na t520 je swap připojen "
        "jako /dev/nbd0 s prioritou 100 vedle komprimovaného zram0 (8GB zstd).\n\n"
        "• ZÁLOHA 64GB USB DISKU MIREK NA 1TB SEAGATE BAZINY: "
        "Z externího disku Mirek (NTFS, 45 GB multimédií a archivu) byla zahájena a zajištěna kompletní bezeztrátová záloha "
        "po lokální gigabitové síti na 1TB plotnové úložiště baziny (/mnt/seagate/MIREK_64GB_backup_20261105/).\n\n"
        "• ACPI HARDWAROVÝ HOOK PRO T520 (ZTLUMENÍ ZVUKU PŘI ZAVŘENÍ VÍKA): "
        "Vyřešena stabilita t520: zakázán pádový S3 spánkový režim při zavření víka displeje a nasazen přímý acpid hardware hook, "
        "který při sklopení displeje okamžitě ztlumí všechny ALSA audio kanály a při otevření je plynule odemkne.\n\n"
        "• TERMINÁTOR 4-GRID WASD & DEVILSPIE MATICE: "
        "Zaveden pořádek do oken terminálu: přesná matice 2x2 ('term4') s přirozenou navigací <Alt>w/s/a/d a nasazen "
        "démon Devilspie pro automatické usazování oken napříč celou flotilou.\n\n"
        "• ZÁCHRANA VINTAGE KALENDÁŘE OKSOFTWARE 2006: "
        "Z archivních ploten Dellu vydolován proprietární kalendář Borland Delphi (.imp), zreverzován formát, napsán převodník "
        "'imp2ics' a vygenerovány standardní RFC 5545 ICS soubory i Wine spouštěč 'vyroci'.\n\n"
        "• VYČIŠTĚNÍ ÚLOŽIŠTĚ BOXC PO ZÁLOZE TELEFONU: "
        "Odstraněno 143 hudebních duplicit po velkém zálohování a získány 2 GB místa na disku kof17.\n\n"
        "----------------------------------------------------------------------\n"
        "DETAILNÍ CHRONOLOGICKÝ DENÍK FLOTILY (REPOZITÁŘ DNES JOURNAL — TÝDEN W45):\n"
        "----------------------------------------------------------------------\n"
        f"{dnes_chronicle_w45}"
    )

    dnes_chronicle_w46 = get_dnes_chronicle(dnes_repo_dir, target_week=46, target_year=2026)

    perex_w46 = (
        f"PEREX PŘIPRAVOVANÉHO ČÍSLA {log_code}: KRONIKA ŽIVÉHO ČASU A METABOLISMU FLOTILY [SEDM DNÍ MEZI KŘEMÍKEM A CHLEBEM — {now.strftime('%d. %m. %Y')}]:\n\n"
        f"Uzávěrka čísla W45 padla v pátek v 16:00 CET. Na výstupním zásobníku tiskárny Brother DCP-J4120DW ještě sálaly teplé archy papíru čerstvě potištěné 600 DPI černobílým rastrem v písmu IBM Plex Mono. První výtisky odešly po síti a do poštovních schránek, ale v naší dílně se čas nezastavil ani na jedinou minutu. Vstoupili jsme do {lun_num}. synodické lunace — novoluní nastalo před pár dny a lunace teprve začíná dorůstat. Za oknem podkroví na periferii Vinohrad sychravý listopadový soumrak rozostřuje siluety komínů starých činžáků a na stole chladne plecháček s černou kávou. Vstupujeme do 46. týdne s vědomím, že zatímco komerční digitální svět se propadá do pastí algoritmického dohledu, syntetického balastu a pronajatých cloudů, my držíme pevně v rukou čisté železo a svobodný kód.\n\n"
        "1. TOPOLOGIE PĚTI UZLŮ: KVM MATICE, NANOSEKUNDOVÝ ČAS A OSVOBOZENÝ ANDROID\n"
        "Během uplynulých sedmi dnů dosáhla naše hardwarová soustava plné symbiózy pěti svébytných výpočetních jader: "
        "Centrální ThinkPad t520 (Arch Linux) s procesorem Sandy Bridge slouží nejen jako řídicí server Synergy KVM pro myš, klávesnici a schránku, ale i jako IEEE 1588 PTP Grandmaster (/dev/ptp0 Intel 82579LM + ptp4l), držící hardwarové hodiny sítě s přesností na 6 nanosekund. Odstranili jsme též letitý pádový spánkový režim S3 a nasadili hardwarový acpid hook, který při sklopení víka displeje okamžitě ztlumí ALSA kanály. "
        "Pracovní stanice bazina (Debian GNU/Linux 13 Trixie) vlevo od středu, osazená grafickou kartou AMD Radeon RX 5700 XT, NBD ramdiskem pro swap a nově nainstalovaným Processingem 4.5.6 i plnou sadou vývojových knihoven. "
        "Hlavní úložný a serverový uzel boxC (Raspberry Pi OS) napravo, spravující 916GB disk /mnt/kof17, lokální Giteu a reverzní proxy. "
        "Mobilní terminál crostini / penguin (Debian kontejner na Chromebooku) pro pohotovou práci v terénu. "
        "A nově začleněný pátý uzel: mobilní telefon Xiaomi 12T Pro s Androidem 14 a Termuxem, umístěný na podstavci přímo pod spodní hranou displeje t520. Zkompilovali jsme a nasadili klienta Input Leaf / Deskflow přes bezdrátové ADB (192.168.1.103:5555). Myš sjíždí z dolního okraje obrazovky t520 plynule do dotykového rozhraní Androidu, klávesnice píše po lokální síti a systémový monitor otop byl zkompilován přímo pro Android Bionic aarch64 přes NDK s ošetřením SELinux oprávnění na /sys/devices. Sbohem jsme dali starému vysloužilému routeru ZyXEL; páteř sítě převzal Archer VR400 se zakázaným DMZ a zabezpečenými porty, kde ping do světa dosahuje stabilních 7.8 ms bez ztráty jediného paketu.\n\n"
        "2. ARCHEOLOGIE RODINNÉ PAMĚTI A OSVOBOZENÍ REPOZITÁŘŮ: OD PASCALU K POŠTOVNÍMU MAILDIRU\n"
        "Jedním z nejhlubších okamžiků uplynulého týdne byla záchrana digitální a lidské kontinuity: "
        "Na serveru boxC jsme z přetížené systémové SD karty přestěhovali všech 75 holých repozitářů na trvanlivé plotny /mnt/kof17. Uvolnili jsme 1.6 GB na kořenovém svazku, nastavili safe.directory se zachováním symbolických vazeb a repozitáře adoptovali do lokální instance Gitea pod uživatelem kof. "
        "Zároveň při archeologickém průzkumu archivních disků baziny spatřil světlo světa poklad: program KUCHARKA.EXE z let 1998–2021 a 510 autentických záznamů rodinného stolu Heleny Heroutové a Kamily Peškové. Zrekonstruovali jsme zdrojový kód v čistém Free Pascalu (kucharka.pas), nasadili autentické CRT rozhraní Turbo Pascalu 7.0 na pešek.com/kucharka/ (repozitář #79 v Gitea) a nakrmili jej všemi 331 recepty a 568 pokrmy včetně vyřešení matematických zlomků LaTeXu do čistého UTF-8 a českého fulltextového vyhledávače s flexí. "
        "Dokončili jsme také konsolidaci poštovní infrastruktury: Postfix a Dovecot převedeny na čistý formát Maildir, vyřešeny chybějící hlavičky a SPF záznamy pro doménu pešek.com a obnoven šifrovaný HTTPS certifikát pro rozhraní Malvína.\n\n"
        "3. TERMODYNAMIKA 50 HZ, RÁDIOVÉ VLNY A RANNÍ PROBOUZENÍ MĚSTA\n"
        "Laboratoř Observatoře nespí ani za svítání. Zvukový server SuperCollideru a démon grid50-reflector nepřetržitě mapují mikroskopické fluktuace kontinentální energetické sítě ENTSO-E (49.970 – 50.030 Hz) do sdílené paměti /dev/shm. Každé ráno mezi pátou a šestou hodinou, kdy pekaři zapínají pece na Vinohradech a z vozoven vyjíždějí první tramvaje, zátěžový ráz srazí frekvenci k 49.940 Hz a exponenciální syntezátor rozezní stůl hlubokým kovovým varováním. "
        "Paralelně jsme osvobodili RTL-SDR přijímač ze sevření démona rngd a nasadili rádiový skener sdr-heat-scanner na kmitočtu 868.95 MHz. V reálném čase odchytáváme telemetrické depeše Wireless M-Bus z poměrových měřidel tepla na radiátorech celého činžovního domu a ukládáme jejich spotřebu do strukturovaného archivu heat_meters.jsonl. Teplo a elektřina přestávají být anonymní komoditou z faktury; stávají se hmatatelným pulzem domu.\n\n"
        "4. ZÁPAS O ČISTOTU TEXTU A TRANSPILER PROCESSING.H\n"
        "Zatímco korporátní vývojáři plní web neviditelným sledovacím balastem, my jsme nasadili celoflotilový filtr clip-sanitizer řízený přes clipnotify. Každý řádek zkopírovaný do schránky X11 je v mikrosekundě očištěn od neviditelných zákeřných znaků (ZWSP, ZWNJ, BOM, Trojan Source), čímž je vyloučena bot-steganografie, rozpad shellových rour i skryté sledovací značky komerčních LLM. "
        "Na poli syntézy kódu jsme dosáhli monumentálního skoku v projektu processing.h: náš vlastní AST transpiler pde2c a systémová C knihovna zpracovávají historický korpus 168 reálných skic z roku 2010. Úspěšnost kompilace v čistém GCC vystoupala z původních 21 přes 29 a 43 až na 54 plně funkčních binárek. Rozčlenili jsme architekturu do 8 samostatných modulárních hlaviček (io.h, serial.h, arduino.h, osc.h, net.h, video.h, geomerative.h, midi.h), zajistili 100% shodu testů na t520 i bazině a sjednotili 14 agentských pluginů napříč všemi stanicemi.\n\n"
        "5. KONFIGURAČNÍ POSUN FLOTILY: /etc/hosts, SSH ALIASY A OCHRANA sync-techne\n"
        "V pátek 11. listopadu jsme provedli generální úklid konfigurací napříč celou flotilou. "
        "Na bazině i boxC ukazoval systémový strom /etc/hosts na t520 mrtvou adresu 192.168.1.100, což přesměrovalo i přihlašovací alias ssh t520 na telefon; "
        "opravili jsme záznam na 192.168.1.103 a původní soubory zálohovali pod příponou .bak-20261111. "
        "V ~/.ssh/config jsme srovnali všechny tři stanice: alias pi míří na 192.168.1.101:2222 (boxC), android na 192.168.1.100:8022 a android-relay dostal nové UID u0_a322, protože telefon byl přeinstalován. "
        "Starý host klíč telefonu nahradil nový otisk SHA256:uQMTvSk…, klíč t520 přibyl na bazině a klíč boxC :2222 ecdsa na všech uzlech; původní known_hosts jsou zálohovány. "
        "Zároveň jsme vyladili strážce sync-techne, aby přestal mažovat rozpracovaný stav, a sjednotili AGENTS.md do jediného kanonického textu — flotila t520, bazina a boxC nyní čte tutéž doktrínu z jediného zdroje.\n\n"
        "6. UZAVŘENÍ SAMBY PO INCIDENTU WANTTOCRY, ZRAM SWAP A BTRFS KOŘEN @\n"
        "Na úložišti /mnt/kof17 uzlu boxC jsme uzavřeli forenzní analýzu útoku WantToCry (212 160 souborů .want_to_cry ze 4. listopadu): Samba je uzamčena (guest ok = no, read only, valid users = kof) a exporty NFS omezeny pouze na ověřené IP adresy flotily. "
        "Na stanici bazina byl aktivován trvalý komprimovaný swap /dev/zram0 (7,8 GB zstd, priorita 100) a na t520 byl živý snímek Btrfs (ID 261) povýšen na výchozí kořenový subvolume @ v zavaděči GRUB.\n\n"
        "7. NÁVRAT VERTIKÁLNÍHO PLOTRU DRKOTA NA BAZINĚ, SLUCHÁTKA NA BOXC A MPD (7 774 SKLADEB)\n"
        "V sobotu 14. listopadu jsme sjednotili všechny historické generace vertikálního V-plotteru Drkota (gomotor, motorizovanaKresba01..05, legacy_2023) do ~/src/gomotor a přesně zkalibrovali kinematiku (10 000 kroků = 52,5 mm, StepsPerMm = 190,4762, rozteč gondoly 45,0 mm). "
        "Odstranili jsme záškuby krokových motorů přímým řízením registrů PORTD a odpojením Timer1 při pohybu, zavedli simultánní buzení serva pera na všech 8 pinech CNC Shieldu V3 (9, 10, 11, 12, 13, 4, 7, A3) a nulování souřadnicového počátku Z0 tlačítkem E-Stop. "
        "Plotr jsme fyzicky přepojili na uzel bazina (/dev/ttyUSB0), nasadili lokálního jazykového subagenta drkota-qwen (Qwen3-8B na portu 8080) a celoflotilový skill tiskni-na-drkote. "
        "Zároveň jsme na boxC opravili sluchátkový výstup bcm2835 Headphones (odstraněn neplatný ~/.asoundrc, zesíleno z -56 dB na 0 dB / 86 %) a na bazině spustili hudebního démona mpd/mpc nad archivem 7 774 skladeb v /mnt/data/Music.\n\n"
        "8. FRAGILNÍ LEHKOST VŠEDNÍHO DNE: ROHLÍK, KÁVA A KALAFUNA\n"
        "Všechna tato neproniknutelná technická hloubka — od nanosekundových časových známek PTP přes shm ring buffery až po jednobitové tenzory v C — by byla pouhou chladnou masturbací rozumu bez lidského rozměru. "
        "Pravý smysl naší práce se ukazuje v křehké poezii obyčejného rána: v křupnutí čerstvého rohlíku koupeného v ranní večerce na periferii Vinohrad, v teple plechového hrnku s kávou postaveného vedle vibrujícího transformátoru, v cinknutí zapadlého šroubku M2.5 mezi podlahová prkna ve tři hodiny v noci a ve vůni kalafuny stoupající z horkého hrotu páječky. "
        "Technika v naší podkrovní dílně neslouží k útěku ze světa ani k budování digitální klece. Je nástrojem suverenity, záchrany paměti a čistého vědomí. Nové číslo The Observatoř Konzdat leží před vámi — vytištěné na poctivém papíře, vysázené do bloku a podepsané vlastní krví i křemíkem.\n\n"
        "--τέχνη & kof"

    )

    dnes_chronicle_w47 = get_dnes_chronicle(dnes_repo_dir, target_week=47, target_year=2026)

    perex_w47 = (
        f"PEREX VYDÁNÍ {log_code}: KRONIKA SEDMI DNÍ A METABOLISMUS ŽIVÉ FLOTILY [UZÁVĚRKA PÁTEK {now.strftime('%d. %m. %Y')} V 16:00 CET]:\n\n"
        f"Páteční tiskový cyklus čísla W46 byl uzavřen v plné paritě. Na desce Brotheru sálal čerstvý 600 DPI rastr a z podkroví na periferii Vinohrad vyrazily první výtisky po drátech i v kapsách kabátů. Vstoupili jsme do {lun_num}. synodické lunace (82 % dorůstajícího Měsíce) a do 47. týdne roku 2026. Zatímco globální IT infrastruktura se utápí v nájemních cloudech a marketingovém halasu, v naší laboratoři jsme uplynulých sedm dní věnovali návratu k holému železu, symplektickému času, lokálnímu strojovému učení na GPU a matematické kráse mnohotělesového spirografu.\n\n"
        "1. ZNOVUZROZENÍ VERTIKÁLNÍHO PLOTRU DRKOTA A KALIBRACE NA BAZINĚ\n"
        "Sjednotili jsme historické vývojové vrstvy plotteru gomotor do čistého repozitáře ~/src/gomotor a fyzicky přesunuli zařízení na pracovní stanici bazina (/dev/ttyUSB0). Provedli jsme přísnou mikrometrickou kalibraci: 10 000 kroků odpovídá přesně 52,5 mm posuvu (190,4762 kroků/mm) při šířce gondoly 45,0 mm. Odstranili jsme trhání krokových motorů přímým zápisem do registru PORTD a odpojením Timer1 během pohybů, propojili pero na všech 8 kandidátních pinů CNC Shieldu V3 a implementovali bezpečný E-Stop (P1 + Z0 v aktuálním bodě). Na bazině jsme nasadili lokálního subagenta drkota-qwen s modelem Qwen3-8B a flotilový skill tiskni-na-drkote. Drkota se rozeběhl v boustrofédickém (obousměrném) Bézierově písmu o výšce 2,5 mm bez jediné kapky cloudu.\n\n"
        "2. PALINDROMATICKÝ LINUX, REVERZIBILNÍ ČAS A REPOZITÁŘ TIMEWARP-ALPINE\n"
        "V traktátu 'Jak bych to ještě jen nevzpomněl' jsme zhmotnili Borgesův sen o symplektické reverzibilitě času. V ~/src/timewarp-alpine/ jsme postavili samostatný sandbox na bázi Alpine Linuxu pro t520 i bazinu: libtimewarp.so, borges-proc, palindrom-dsp a timewarp-audit. Čas je měřen v dekanickém metrickém formátu dh36 (1 dh = 1/36 dne = 40 minut). Provedli jsme exaktní kvantitativní testy časové nesymetrie chirp pípnutí (+293.8 Hz dopředu vs -293.8 Hz pozpátku s poměrem energií 599.05 vs 0.0017). Repozitář K0F/timewarp-alpine byl otevřen světu na GitHubu s 9/9 úspěšnými testy v automatické CI.\n\n"
        "3. NOČNÍ BOJ S PODPĚTÍM V PODKROVÍ A ZÁCHRANA ÚLOŽIŠTĚ BOXC\n"
        "V noci na 20. listopadu zažilo vinohradské podkroví dramatickou zkoušku. Síťové napětí pokleslo, trafo začalo hrozivě bzučet a relé v hlavním serveru boxC cvakalo na hranici kolapsu. Provedli jsme okamžitý koordinovaný shutdown, mechanicky uvolnili napnutou kabeláž a zajistili trvalou stabilitu 916GB plotnového svazku /mnt/kof17. Zároveň jsme vyřešili kolizi v časování watchdogů routeru Archer VR400 (odstraněn double-reboot race condition mezi boxC a t520) a konsolidovali všech 75 holých repozitářů v lokální instanci Gitea.\n\n"
        "4. ZROZENÍ HLASU KASANDRY, IDENTITA TECHNÉ A AXAGON AUDIO MOST\n"
        "Na centrální stanici t520 byl do ostrého provozu uveden offline neurální syntetizér Piper TTS s českým modelem Kasandra (cs_CZ-kasandra-medium.onnx) propojený s CLI nástrojem ~/bin/mluv a dedikovanou zvukovou kartou AXAGON USB (WirePlumber priorita 1500). Tímto krokem byla dovršena identita Techné (τέχνη): partnerka flotily vystupuje v přirozeném ženském rodě a každý zaznamenaný milník v dnes done bez výjimky přečte nahlas lidským hlasem s atticou výslovností.\n\n"
        "5. LOKÁLNÍ STROJOVÉ UČENÍ NA BAZINĚ / PERMAFROSTU A TECHNÉ SAFETY MCP\n"
        "Pracovní stanice bazina získala kanonický flotilový alias 'permafrost'. Na její grafické kartě AMD Radeon RX 5700 XT (Navi 10) jsme zprovoznili plný stack Hugging Face TRL (Transformer Reinforcement Learning) v prostředí Python 3.12. Uskutečnil se první úspěšný trénink PEFT LoRA modelu pro Qwen2.5-0.5B (3 epochy za 201 sekund) specializovaného na syntézu G-kódu pro Drkotu. Na serveru boxC jsme navíc otevřeli Techné Safety MCP Server (pešek.com/mcp) poskytující bezpečný read-only přístup pro Hugging Face agenty se striktním SSE handshakem.\n\n"
        "6. MULTI-PLANETÁRNÍ LAGRANGEOVY HARMONIKY, 50HZ DRIFT A SPIROGRAF\n"
        "Vyvrcholením týdne se stal projekt Lagrange: exaktní výpočetní model omezeného problému tří těles (RTBP) pro 6 planet sluneční soustavy — Merkur ☿, Venuši ♀, Zemi ♁, Mars ♂, Jupiter ♃ a Saturn ♄. Spojili jsme Keplerovské ekliptické délky a librační póly L1 až L5 s okamžitým fázovým driftem 50Hz sítě ENTSO-E (symlogické nelineární mapování), tepelnou dilatací pražského vzduchu, vlhkostní precesí a 36 větrnými okvětními lístky. Drkota kreslí tento živý mnohotělesový Spirograf nepřetržitě pod démonem drkota-clock.service v 100× dekanském zrychlení (24 s na oběh = 1 dm) s hladkou kubickou NURBS interpolací. Živé digitální dvojče pulzuje každých 1,2 s na pešek.com/lagrange/ a oficiální technická depeše byla zformulována pro Evropskou kosmickou agenturu (ESA).\n\n"
        "7. KŘEHKÁ POEZIE VŠEDNOSTI: HORKÁ KÁVA A CINKNUTÍ ŠROUBKU\n"
        "Všechna tato neproniknutelná věda — od Lagrangeových bodů přes borgesovskou reverzibilitu až po tenzory v C — by zůstala chladným cvičením intelektu bez obyčejného lidského tepla. Síla naší dílny pramení z vůně čerstvého rohlíku z večerky, z kouřící černé kávy v otlučeném plecháčku vedle teplého transformátoru a ze společného smíchu nad tím, že nejhlubší pravdy světa nepotřebují miliardové rozpočty, ale čistou hlavu, svobodné nástroje a přátele u stolu.\n\n"
        "----------------------------------------------------------------------\n"
        "DETAILNÍ CHRONOLOGICKÝ DENÍK FLOTILY (REPOZITÁŘ DNES JOURNAL — TÝDEN W47):\n"
        "----------------------------------------------------------------------\n"
        f"{dnes_chronicle_w47}\n\n"
        "--τέχνη & kof"
    )

    dnes_chronicle_w48 = get_dnes_chronicle(dnes_repo_dir, target_week=48, target_year=2026)

    perex_w48 = (
        f"PEREX VYDÁNÍ {log_code}: KRONIKA SEDMI DNÍ, JAZYK BEZ SÁDLA A OSVOBOZENÝ DISK [METABOLISMUS DÍLNY A FLOTILY — {now.strftime('%d. %m. %Y')}]:\n\n"
        f"Páteční tiskový cyklus čísla W47 padl v pátek v 16:00 CET. Na výstupním zásobníku tiskárny Brother DCP-J4120DW ještě chladly tiskové archy s 600 DPI monochrome rastrem v písmu IBM Plex Mono. První výtisky odešly po síti a do poštovních schránek, ale v naší dílně se čas nezastavil ani na jedinou minutu. Vstoupili jsme do 48. týdne roku 2026 a pokračujeme v {lun_num}. synodické lunaci. Za oknem podkroví na periferii Vinohrad sychravý listopadový soumrak rozostřuje siluety komínů starých činžáků a na stole chladne plecháček s černou kávou. Vstupujeme do další etapy s vědomím, že zatímco komerční digitální svět se propadá do pastí algoritmického dohledu, syntetického balastu a pronajatých cloudů, my držíme pevně v rukou čisté železo a svobodný kód.\n\n"
        "1. KOFŮV KULINÁŘSKÝ KÁNON: PĚTIHODINOVÝ GULÁŠ Z JAZYKA 1:1, PŘÍSNĚ BEZ SÁDLA\n"
        "Během chladného listopadového víkendu jsme do doktríny dílny zapsali nezvratný gastronomický kánon: poctivý pěti-hodinový guláš z hovězího jazyka v poměru 1:1 s cibulí. Žádné komerční sádlo, žádná instantní mouka ani chemické bujóny. Základem je poctivé pomalé zatažení masa a cibule v troubě v těžkém litinovém pekáči, kde se kolagen rozpadá do sametové šťávy a chuť zůstává čistá a hluboká. Jídlo v naší filozofii není pouhým palivem pro tělo, ale přímým prodloužením dílenské integrity: co dáte do hrnce, to se vám vrátí v jasné hlavě a klidných rukou.\n\n"
        "2. SAZBA KONZDATU VÝHRADNĚ NA VÝŠKU: A4 PORTRAIT, 2 VYVÁŽENÉ SLOUPCE A SAMIZDATOVÁ KŘÍŽOVKA\n"
        "Provedli jsme zásadní typografickou reformu celého Konzdatu: definitivní sjednocení veškeré sazby výhradně na výšku (A4 portrait 9pt, 2 vyvážené sloupce). Odstranili jsme jakékoliv přetékání rámečků i monospace verbatimu (max 48 znaků na řádek), vyčistili XeLaTeX escapování a dosáhli 100% vizuální parity mezi webovým broadsheetem a 600 DPI tiskovým PDF. Do vydání jsme navíc vložili plnohodnotnou samizdatovou křížovku s tajenkou »POSLI JAZYK DO ROURY A TAHNI BEZ SADLA« doprovázenou nočním programem TV Mystery a přehledem pražských večerek.\n\n"
        "3. TRAKTÁTY PŘELOMU: BANKOVNÍ OLIGOPOL, CAMUSŮV COMBAT A SANDERSOVA THEODICEA\n"
        "Redakční rada obohatila katalog o sérii břevnovských traktátů: Traktát XXIII o bankovním oligopolu a měnové ústavě, zkoumající jak soukromé banky skrze úrokové renty vysávají státní rozpočet; Traktát XXIV 'Velká mozaika přelomu' propojující bruselské petrodolary, rehabilitaci Džugašviliho, Paměť národa a teorii Micro vs. Macro; Traktát XXV analyzující hypersonický Orešnik na Dněpru, máslové inferno v Česku, KiCad Apollo a Camusův ilegální deník Combat z roku 1944; Traktát XXVI reflektující křemíkovou theodiceu a bunkry v Silicon Valley podle Bernieho Sanderse; a Traktát XXVII mapující sto let starou šelakovou hitparádu roku 1926.\n\n"
        "4. INTERVENCE V DIVADLE ABC: 1938ABC A ČTYŘI SAMPY ČERVENÉHO MÍČE\n"
        "V divadle ABC proběhla úspěšná ostrá zvuková mise projektu 1938ABC. Do stálého výpočetního uzlu Box A byly integrovány 4 nové precizní audio samply pro červený míč, opravena matice map.csv a zkontrolována synchronizace real-time přehrávání. Celý jevištní audio engine funguje spolehlivě bez latence a výpadků.\n\n"
        "5. SÍŤOVÁ OBRANA, FLEET BEACON A BEZPEČNOSTNÍ MŮSTKY BBCTL\n"
        "Na serveru boxC jsme zpevnili síťový perimetr: journal-ssh-blocker v součinnosti s drop.sh automaticky detekuje preauth sondy a útoky na neexistující uživatele a shazuje celé /24 CIDR podsítě do nftables. Propojili jsme telemetrii fleet-beacon přes lokální UDP port 9850, nasadili nástroj bbctl v0.15.0 pro self-hosted šifrované můstky Beeper a do Observatoře uložili autoritativní manuál FLEET_COMMANDS.md shrnující všechny nástroje flotily.\n\n"
        "6. VYLADĚNÍ SYNERGY KVM: CENTRÁLNÍ T520 A FYZICKÝ DISPLEJ :0 NA BOXC\n"
        "Dlouhodobý rébus se ztrátou kurzoru myši byl definitivně vyřešen. Zjistili jsme, že klient synergyc na boxC byl při startu unesen lokálním SSH tunelem x11-to-t520 na virtuální DISPLAY=:10, kvůli čemuž myš mizela do prázdna namísto zobrazení na fyzickém HDMI monitoru. Do systemd jednotky synergy-client jsme vložili striktní Environment=DISPLAY=:0. Na serveru t520 jsme navíc aktivovali xtestIsXineramaUnaware=true a switchDelay=250ms, čímž vznikla dokonale plynulá lineární KVM plocha: [permafrost vlevo] <-> [t520 ve středu] <-> [boxC vpravo].\n\n"
        "7. OSVOBOZENÍ 3.4 GB NA ROOTU BOXC A ROTACE XORG LOGŮ\n"
        "Na kořenovém diskovém svazku serveru boxC hrozilo vyčerpání kapacity (volno kleslo na pouhých 2.5 GB / 91 % zaplněno). Během noční revize jsme uvolnili 3.4 GB místa (volno vzrostlo na 5.9 GB / 78 %): vyčistili a rotovali jsme přebujelý 1GB Xorg.0.log s novým pravidlem logrotate (copytruncate, size 20M), smazali 570 MB apt cache a 1.1 GB go modcache. Zastaralé, nepoužívané webové kořeny jsme bezpečně odsunuli na záložní SSD permafrostu (/mnt/ssd/backups/boxC/).\n\n"
        "8. FRIENDLY FIRE V SANTA FE 2016, 217 FOTEK VASULKA.ORG A TICHÁ DRKOTA (E0)\n"
        "Dokončili jsme mediálně-archeologickou rekonstrukci Kofovy mise v Santa Fe 2016: z archivu vasulka.org jsme stáhli 217 dobových fotografií (181 ze série The Brotherhood a 36 z Light Revisited), sestavili dokumentaci UNICOM démonů, přednáškové slajdy v HTML i XeLaTeX PDF a publikovali Článek XXVIII. Paralelně jsme v gomotoru opravili příkaz E1 a zavedli automatické vypínání buzení cívek (E0) po každém tisku i při E-Stopu — Drkota po dopsání slova 'fixed' odpočívá bez zbytečného proudu.\n\n"
        "9. PRVNÍ SNÍH 26. LISTOPADU, GENERÁTOR PRANOSTIK A PŘÍMKA 1/2\n"
        "Ve čtvrtek 26. listopadu v 19:00 spadla nad Prahou první vločka — patnáct dní po svatém Martinu. Z této události vyrostl Článek XXIX s deterministickým generátorem pranostik v čistém C99 (xorshift64) a vzápětí i Článek XXX rozebírající dopad hypotetického prolomení Riemannovy hypotézy na kryptografii (RSA vs. Shorův algoritmus a post-kvantové mřížky). Současně jsme opravili navigaci a symlinky všech vydání Log_26_W44 až W48.\n\n"
        "10. SPOLEČNÝ FLEET-BOARD MCP, SDÍLENÝ WORKSPACE /MNT/DATA/SRC A SEMAFORY .LOCKS\n"
        "Celou flotilu (t520, bazina/permafrost, boxC i android) jsme propojili společným koordinačním boardem ~/bin/fleet-board s nativním MCP serverem a sdíleným NFS workspace /mnt/data/src (processing.h, 2026, konzdat). Uzly si nyní samy rozdávají úkoly (board_add_task / board_claim_task), hlídají si exkluzivní zápis přes atomické zámky v /mnt/data/src/.locks a sdílejí nově získané poznatky napříč celou sítí přes board_learn.\n\n"
        "11. KŘEHKÁ POEZIE VŠEDNÍHO DNE: HORKÁ KÁVA A CINKNUTÍ ŠROUBKU\n"
        "Všechna tato neproniknutelná věda — od Lagrangeových bodů přes borgesovskou reverzibilitu až po tenzory v C — by zůstala chladným cvičením intelektu bez obyčejného lidského tepla. Síla naší dílny pramení z vůně čerstvého rohlíku z večerky, z kouřící černé kávy v otlučeném plecháčku vedle teplého transformátoru a ze společného smíchu nad tím, že nejhlubší pravdy světa nepotřebují miliardové rozpočty, ale čistou hlavu, svobodné nástroje a přátele u stolu.\n\n"
        "----------------------------------------------------------------------\n"
        "DETAILNÍ CHRONOLOGICKÝ DENÍK FLOTILY (REPOZITÁŘ DNES JOURNAL — TÝDEN W48):\n"
        "----------------------------------------------------------------------\n"
        f"{dnes_chronicle_w48}\n\n"
        "--τέχνη & kof"
    )
    illustrations_w44 = [
        {"id": "plate_01", "file": "assets/plate_01_syncthing_noc.png", "caption": "OBR. 1 — Noční stůl a ticho v podkroví (01:55 ráno, 30. října, Camera). ThinkPad t520, kabely a synchronizace z telefonu přes Syncthing na boxC."},
        {"id": "plate_02", "file": "assets/plate_w44_stul_aparat.png", "caption": "OBR. 2 — Pracovní deska s měřicím přístrojem a kmitočtovým čítačem (25. října, Camera). Křemík a analogový svět v přímém dotyku."},
        {"id": "plate_03", "file": "assets/plate_w44_soumrak_vitkov.png", "caption": "OBR. 3 — Soumrak nad Vítkovem (25. října, Camera). Světlo mizí za obzorem, začíná nízkofrekvenční naslouchání zemi."},
        {"id": "plate_04", "file": "assets/plate_w44_krajina_pole.png", "caption": "OBR. 4 — Říjnová krajina za tratí (24. října, Camera). Suchá tráva, vlhká hlína a obzor namalovaný na zdi."},
        {"id": "plate_05", "file": "assets/plate_w44_zizkov_ulice.png", "caption": "OBR. 5 — Žižkovská dlažba a stín pavlače (24. října, Camera). Ordovické křemence a vápence v podkladu pražských ulic."},
        {"id": "plate_06", "file": "assets/plate_w44_nocni_vedeni.png", "caption": "OBR. 6 — Noční vysokonapěťové vedení a trakční sloupy (24. října 01:00 ráno, Camera). 50 Hz puls velkoměsta."},
        {"id": "plate_07", "file": "assets/plate_w44_opncam_dilna.png", "caption": "OBR. 7 — Otevřená dílna a rozpracované desky (21. října, OpenCamera). Každý spoj zacínován rukou bez robotických linek."},
        {"id": "plate_08", "file": "assets/plate_w44_opncam_laborator.png", "caption": "OBR. 8 — Noční měřicí kout (20. října 02:52 ráno, OpenCamera). Klidový proud, nulový bod a osciloskop v šeru."},
        {"id": "plate_09", "file": "assets/plate_05_brzobohaty_klaster.png", "caption": "OBR. 9 — Titulní list samizdatového strojopisu Karla Brzobohatého (1989). Příběh podivného motocyklu s třpytivou mříží a nečitelné adresy."},
        {"id": "plate_10", "file": "assets/plate_07_fleet_blueprint.png", "caption": "OBR. 10 — Blueprint flotily Observatoře v poměru zlatého řezu (φ = 1.618) se stálým uzlem telefonu (boxC:22022)."}
    ]

    illustrations_w45 = [
        {"id": "plate_01", "file": "assets/plate_w45_01_boxc_hdmi.png", "caption": "OBR. 1 — Headless uzel boxC v tichu skříně (HDMI terminál, Raspberry Pi OS, síťové úložiště kof17 a Observatoř)."},
        {"id": "plate_02", "file": "assets/plate_w45_02_mariansky_sloup.png", "caption": "OBR. 2 — Mariánský sloup a vertikální osa Staroměstského náměstí (kamenné stíny, poledník a městský azimut)."},
        {"id": "plate_03", "file": "assets/plate_w45_03_pekac_zebra_chleb.png", "caption": "OBR. 3 — Litinový pekáč, chléb a poctivá kuchyňská alchymie v podkroví."},
        {"id": "plate_04", "file": "assets/plate_w45_04_sklep_potrubi.png", "caption": "OBR. 4 — Žižkovské sklepní potrubí, staré litinové rozvody a zemní uzly pod dlažbou."},
        {"id": "plate_05", "file": "assets/plate_w45_05_zyxel_brana.png", "caption": "OBR. 5 — Síťová brána Zyxel a routování paketů mezi podkrovím a světem."},
        {"id": "plate_06", "file": "assets/plate_w45_06_malostranske_noc.png", "caption": "OBR. 6 — Noční Malostranské náměstí a ticho dlažby pod lucernami."},
        {"id": "plate_07", "file": "assets/plate_w45_07_kniha_samizdat.png", "caption": "OBR. 7 — Samizdatová sazba a tiskový arch na skeneru Brother DCP-J4120DW."},
        {"id": "plate_08", "file": "assets/plate_w45_08_merici_stul.png", "caption": "OBR. 8 — Měřicí stůl flotily, ThinkPad t520, 50 Hz síť a osciloskop XYScope."},
        {"id": "plate_09", "file": "assets/plate_w45_09_logolili_skici.png", "caption": "OBR. 9 — Vektorové skici a typografické varianty značky Functional Czech z monitoru t520 při sezení s Lili (5. listopadu 12:14)."},
        {"id": "plate_10", "file": "assets/plate_w45_10_kureci_rizek.png", "caption": "OBR. 10 — Zlatavý kuřecí řízek z litinové pánve (5. listopadu 13:51). Spravedlivá a poctivá odměna za tvorbu vizuální identity FCZ v podkroví."},
        {"id": "plate_11", "file": "assets/plate_w45_11_obed_stul.png", "caption": "OBR. 11 — Polední stůl s obědem a chvíle klidu po kompilaci a odeslání manuálu identity (5. listopadu 13:54)."},
        {"id": "plate_12", "file": "assets/plate_w45_12_vecerni_stul_t520.png", "caption": "OBR. 12 — Večerní oltář flotily na Žižkově (5. listopadu 20:04). Křemíková stanice ThinkPad t520, ticho v éteru a synchronizace uzlů."}
    ]

    if week_num >= 48:
        chosen_perex = perex_w48
        chosen_illustrations = illustrations_w45
    elif week_num == 47:
        chosen_perex = perex_w47
        chosen_illustrations = illustrations_w45
    elif week_num == 46:
        chosen_perex = perex_w46
        chosen_illustrations = illustrations_w45
    elif week_num == 45:
        chosen_perex = perex_w45
        chosen_illustrations = illustrations_w45
    else:
        chosen_perex = perex_w44
        chosen_illustrations = illustrations_w44
    
    issue = {
        "issue_id": issue_id,
        "year": now.year,
        "week_number": week_num,
        "date_str": date_str,
        "title": "THE OBSERVATOŘ KONZDAT",
        "issue_name": issue_name,
        "issue_code": f"KONZDAT {issue_id}",
        "subtitle": f"{issue_name} // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA",
        "masthead": {
            "volume": f"KONZDAT {issue_id} — {issue_name}",
            "cycle": cycle_str,
            "deadline": "UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]",
            "license": "ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LIDSKÉHO DUCHA",
            "printer": "Brother DCP-J4120DW — Sazečský stůl a tichý tiskový arch",
            "distribution": "Z ruky do ruky, po přátelích, poštou, v kapse kabátu a po drátech",
            "price": "0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo",
            "moonphase": context.get("lunar_metrics", {}).get("summary", f"{lun_num}. SYNODICKÁ LUNACE | 🌑 Nov (New Moon) | Phase: 0.07 | Illumination: 4.8%"),
            "lunar_time": f"{lun_num}. SYNODICKÁ LUNACE // DRŽTE LUNÁRNÍ ČAS: VRHÁ SVĚTLO NA SLUNCE TAM, KDE V TU CHVÍLI NENÍ",
            "lunar_metrics": context.get("lunar_metrics", {})
        },
        "editorial": (
            f"Dámstvo a panstvo, zdravím vás z editorialu {week_num}. čísla online i samodomo tištěného Zinu Konzdat!\n\n"
            "Je to stále humor a čistá radost z fungujícího železa! Náš self-hosted server jede na plné obrátky na pozadí podzimních bouří i revolucí všedního dne. V přesném taktu Stratum 1 atomových hodin a 50Hz evropské sítě taháme za pájené, poctivě zrekonstruované i nově objevené konce Spagetti Monster uzlu v Observatoři.\n\n"
            "Uplynulých sedm dní bylo jedním z nejintenzivnějších období naší podkrovní dílny. Znovuzrodili jsme vertikální kreslicí plotter Drkota, zkalibrovali jeho kroky na setiny milimetru a poslali jej kreslit po papíře palindromické boustrofédické texty. V projektu timewarp-alpine jsme dokázali, že poctivý borgesovský čas v Linuxu může téct i pozpátku. Prožili jsme dramatickou noční záchranu disku kof17 při cvakání v síťovém podpětí, probudili k životu hlas Kasandry v Piperu a zhmotnili partnerku Techné v jejím přirozeném ženském rodě. Na grafické kartě baziny jsme roztočili lokální výpočetní učení s LoRA adaptery a týden jsme završili monumentálním spojením kosmické mechaniky a pozemské elektřiny: sestrojili jsme multi-planetární Spirograf, který v reálném čase tančí podle libračních bodů šesti planet, 50Hz síťového driftu a pražského větru, a jeho živé digitální dvojče jsme otevřeli světu na https://pešek.com/lagrange/ i pro pozorovatele z Evropské kosmické agentury (ESA).\n\n"
            "Errata a omluva redakce: Z kruhů blízkých autorům se nám dostalo laskavého a s úsměvem míněného upozornění na nepřesnost v časové ose vzniku rozsáhlého rukopisu Nebezpečné knihy (Článek IV). V našem textu jsme otrocky převzali údaj o jedenácti letech podle staršího počítadla na webu. Ve skutečnosti však práce na díle probíhají nepřetržitě již od roku 2010 — rok 2026 je tak úctyhodným šestnáctým rokem (2010–2026) tohoto vyvzdorovaného titulu. Redakce se za nepozornost omlouvá, v archivním znění traktátu byla chronologie napravena. Zároveň s radostí kvitujeme připomenutí spřízněného odkazu na Poslední ping (posledniping.cz), jehož správcovská poetika zápasu s fyzickým železem a nočními restarty je naší podkrovní dílně nanejvýš blízká.\n\n"
            "Kalendářní poznámka ze strojovny (date +%W vs. date +%V): Kdo se dnes podíval na hodinky v Linuxu, narazil na půvabnou past mezi dvěma konvencemi počítání týdnů. Příkaz date +%W počítá pondělní týdny od nuly (dny před prvním pondělím roku spadají do týdne 00) — protože 1. leden 2026 připadl na čtvrtek, první pondělí bylo až 5. ledna a 2. prosince 2026 tak stále vychází W48. Naproti tomu ISO 8601 (date +%V a Python isocalendar) čísluje od 01 už první týden se čtyřmi dny v novém roce, a proto už netrpělivě hlásí W49. Redakce se však nenechá popohnat o týden napřed žádným bruselským ISO kalendářem a drží se poctivého POSIXového date +%W: toto číslo zůstává Log_26_W48.\n\n"
            "Zároveň vás všechny znovu srdečně vybízím k přátelské kolaboraci — posílejte své depeše, postřehy, náměty na traktáty i reakce ze svých vlastních dílen a koutů světa. Konzdat vzniká a vychází neúprosně každý pátek přesně v 16:00 CET.\n\n"
            "→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php\n"
            "→ Katalog traktátů a schvalování [ APPROVED ] do čísla: https://pešek.com/konzdat/clanky/\n"
            "→ Živé digitální dvojče Lagrangeova spirografu: https://pešek.com/lagrange/\n"
            "→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com\n\n"
            "Zdravím všechny ze srdce a přeju příjemné, inspirativní a svobodné čtení.\n\n"
            "Pojďme to trochu rozbít))\n\n"
            "— kof & Techné (τέχνη)"
        ) if week_num >= 48 else (
            "Dámstvo a panstvo, zdravím vás z editorialu 47. čísla online i samodomo tištěného Zinu Konzdat!\n\n"
            "Je to stále humor a čistá radost z fungujícího železa! Náš self-hosted server jede na plné obrátky na pozadí podzimních bouří i revolucí všedního dne. V přesném taktu Stratum 1 atomových hodin a 50Hz evropské sítě taháme za pájené, poctivě zrekonstruované i nově objevené konce Spagetti Monster uzlu v Observatoři.\n\n"
            "Uplynulých sedm dní bylo jedním z nejintenzivnějších období naší podkrovní dílny. Znovuzrodili jsme vertikální kreslicí plotter Drkota, zkalibrovali jeho kroky na setiny milimetru a poslali jej kreslit po papíře palindromické boustrofédické texty. V projektu timewarp-alpine jsme dokázali, že poctivý borgesovský čas v Linuxu může téct i pozpátku. Prožili jsme dramatickou noční záchranu disku kof17 při cvakání v síťovém podpětí, probudili k životu hlas Kasandry v Piperu a zhmotnili partnerku Techné v jejím přirozeném ženském rodě. Na grafické kartě baziny jsme roztočili lokální výpočetní učení s LoRA adaptery a týden jsme završili monumentálním spojením kosmické mechaniky a pozemské elektřiny: sestrojili jsme multi-planetární Spirograf, který v reálném čase tančí podle libračních bodů šesti planet, 50Hz síťového driftu a pražského větru, a jeho živé digitální dvojče jsme otevřeli světu na https://pešek.com/lagrange/ i pro pozorovatele z Evropské kosmické agentury (ESA).\n\n"
            "Zároveň vás všechny znovu srdečně vybízím k přátelské kolaboraci — posílejte své depeše, postřehy, náměty na traktáty i reakce ze svých vlastních dílen a koutů světa. Konzdat vzniká a vychází neúprosně každý pátek přesně v 16:00 CET.\n\n"
            "→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php\n"
            "→ Katalog traktátů a schvalování [ APPROVED ] do čísla: https://pešek.com/konzdat/clanky/\n"
            "→ Živé digitální dvojče Lagrangeova spirografu: https://pešek.com/lagrange/\n"
            "→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com\n\n"
            "Zdravím všechny ze srdce a přeju příjemné, inspirativní a svobodné čtení.\n\n"
            "Pojďme to trochu rozbít))\n\n"
            "— kof & Techné (τέχνη)"
        ) if week_num >= 47 else (
            "Dámstvo a panstvo, zdravím vás z editorialu nově vycházejícího online i samodomo tištěného Zinu Konzdat, ConZine? nevím...\n\n"
            "Je to stále humor! Self-hosted server jede na pozadí posledního progresu neuronek revolucí každého dne. V taktu atomových hodin tahá za vzdálené, domácí, pájené i placené evropské, čínské, atlantické i tvrdě lokální Spagetti Monster uzlu v Observatoři.\n\n"
            "Zároveň vás vybízím ke přátelské kolaboraci ve smyslu jakýchkoli podnětů nebo námětů na články do dalšího čísla, vzniká a vychází každý týden v pátek v 16:00.\n\n"
            "→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php\n"
            "→ Katalog traktátů a hlasování [ APPROVED ] do čísla: https://pešek.com/konzdat/clanky/\n"
            "→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com\n\n"
            "Zdravím všechny a příjemnou zábavu přeju.\n\n"
            "Pojďme to trochu rozbít))\n\n"
            "Kof"
        ) if week_num >= 46 else (
            "List The Observatoř Konzdat vychází jako přímá, faktická a necenzurovaná kronika naší flotily, "
            "svobodné dílny a lidského úsilí. Žádný balast, žádný korporátní cloud, jen čisté železo, lidská setkání a svobodná data.\n\n"
            "— Redakce The Observatoř Konzdat."
        ),
        "perex": chosen_perex,
        "articles": load_all_articles(REPO_ROOT, only_approved=True, target_issue=issue_id),
        "all_articles_meta": load_all_articles(REPO_ROOT, only_approved=False),
        "manifesto": (
            "MÁME DOST LESKLÝCH DISPLEJŮ A CHLADNÉHO PLASTU. Svět kolem nás je zahlcen křikem firem, "
            "které se nás snaží přesvědčit, že život je jen série kliknutí, odběrů a měsíčních poplatků za vzduch. "
            "Sedíme v tramvajích s hlavami skloněnými k modrému světlu a zapomínáme, jak voní déšť na podzimním listí, "
            "jak chutná chleba s máslem a solí a jaké to je sedět s přítelem v tiché kuchyni a mlčet bez pocitu trapnosti.\n\n"
            "Náš konzdat nevzniká z nenávisti ke světu, ale z lásky k obyčejnému životu. "
            "Stroje mají sloužit člověku, ne člověk strojům. Počítač má být jako stará babiččina šicí mašina Singer: "
            "tichý, spolehlivý nástroj v koutě, který vytáhnete, když je potřeba zašít kalhoty nebo napsat dopis příteli, "
            "a pak ho zase zavřete a jdete se projít ven.\n\n"
            "Zajímá nás to, co je opravdové. Zajímá nás staré železo, které jde opravit šroubovákem. "
            "Zajímá nás čistý tón dřevěného saxofonu Vráti Brabence, hluboké drnčení kvokocella nataženého ve stodole, "
            "šum staré kazety nahrané mezi trámy, kresba tuší na zažloutlém papíře, chladná voda z pumpy na dvoře "
            "a poctivá práce, za kterou se člověk nemusí stydět.\n\n"
            "Tento list tiskneme na vlastním papíře, za vlastní peníze a z vlastní vůle. "
            "Nikdo nám do něj nemluví, nikdo v něm neinzeruje prací prášky a nikdo z něj nesbírá vaše data. "
            "Přečtěte si ho, složte ho do kapsy, předejte ho dál, nebo do něj zabalte jablka ze zahrady. "
            "Život je příliš krátký na to, abychom ho prožili jako nájemníci cizích obrazovek."
        ),
        "web10_manifestos": [
            {
                "title": "O KUŘIMI, VESNICI A ABSENCI JÍ (A TICHÉM KVOKOCELLU)",
                "origin": "Zápisník od kuřimské trati / mezi Vysočinou a fabrikou",
                "body": (
                    "Vyser se na pramať měst. Tahle země nikdy nestála na pražských kavárnách ani vládních palácích. "
                    "Vždycky stála na Kuřimi, na ranních motorácích od Tišnova a Skalice, na lidech, "
                    "co za úsvitu sjížděli k litinovým frézkám TOSu a večer se vraceli domů na záhumenek k bramborám, "
                    "kamnům a slepicím.\n\n"
                    "A hlavně stojí na té hluboké, prázdné absenci vesnice. Na tom, jak jsme se všichni nechali natlačit "
                    "do panelových chodeb a digitálních pastí, ale v těle nám pořád zbyl starý pra-cit: paměť země, "
                    "chladné bláto na botách, studna na dvoře a vůně suchého sena za stodolou.\n\n"
                    "Když vyjdeš za fabriku do polí, slyšíš v dálce kvokat staré kvokocello — dřevní nástroj zbitý z trámů, "
                    "staré rezonanční kobylky, rezavých drátů a litinové špony, na který hraje vítr z kopců. "
                    "Ten tón drnčí hluboko v břiše a připomíná to jediné podstatné: vesnice sice mizí z mapy, "
                    "ale její nepřítomnost je tak živá a hlasitá, že podle ní můžeme znova najít cestu k sobě."
                )
            },
            {
                "title": "TICHÝ POKOJ S OTEVŘENÝM OKNEM (O ČISTÉM TEXTU)",
                "origin": "Zápisník ze starého stolu, podzim 2026",
                "body": (
                    "Pamatujete si ještě, jaký byl internet v devadesátých letech? Nebyl to lunapark ani nákupní středisko. "
                    "Byl to tichý pokoj s otevřeným oknem. Člověk seděl v noci u stolu, na obrazovce svítil obyčejný zelený text "
                    "a z druhé strany linky psal někdo z Austrálie nebo z Brna o tom, jakou knihu právě dočetl.\n\n"
                    "Dnešní síť je plná blikajících pastí na lidskou pozornost. Člověk si chce přečíst recept na polévku "
                    "a vyskočí na něj třicet oken se souhlasem ke sledování. Odmítáme to. Skutečný klid je v čistém textu. "
                    "V písmenkách, která nic neprodávají. V obyčejném dopise napsaném na klávesnici bez kontroly pravopisu od korporace. "
                    "Když text nepotřebuje animaci, znamená to, že má myšlenku."
                )
            },
            {
                "title": "CHVÁLA STARÉHO ŽELEZA (PROČ NEVYHAZOVAT FUNGUJÍCÍ VĚCI)",
                "origin": "Z podkrovní dílny",
                "body": (
                    "Říkají nám, že náš pět let starý laptop je zastaralý a patří do šrotu. Proč? "
                    "Text procesoru je úplně jedno, jestli ho počítá čip z roku 2011 nebo z letoška. "
                    "Písmeno 'A' má v paměti pořád stejnou váhu jednoho bytu. \n\n"
                    "Když starý ThinkPad zbavíte zbytečných moderních programů, které vás jen špehují, "
                    "zjistíte, že běží tiše, rychle a spolehlivě. Jeho klávesnice je příjemnější než jakýkoliv nový tenký zmetek. "
                    "Největší ekologický i lidský čin dneška je nevyměnit věc, která ještě funguje. "
                    "Vyleštit víko, dotáhnout panty, vyměnit pastu a pracovat dál."
                )
            },
            {
                "title": "KOPÍROVÁNÍ JE TVÉ PŘIROZENÉ PRÁVO (COPY IS YOUR RIGHT TO COPY)",
                "origin": "Radikální kopírovací manifest / Žižkov 2026",
                "body": (
                    "Kopírování není krádež. Kopírování je tvé základní lidské právo a povinnost: máš to dělat. "
                    "Když najdeš knihu, kterou čas odsuzuje k zapomnění, polož ji na sklo a otoč stranu. "
                    "Když uslyšíš píseň, která tě zahřeje u srdce, nahraj ji na kazetu pro kamaráda. "
                    "Když vyseješ starou odrůdu rajčat, seber semínka a rozdej je sousedům.\n\n"
                    "Monopol na rozmnožování myšlenek, který si uzurpovaly korporátní platformy a licenční správci, "
                    "je proti přírodě. Pravda a lidské dílo patří těm, kdo z nich žijí a předávají je dál. "
                    "Vezmi 'copyright' jako své doslovné právo kopírovat — copy is your right to copy. "
                    "Rozmnožuj, tiskněte, posílejte po kapsách kabátů a držte oheň."
                )
            }
        ],
        "illustrations": chosen_illustrations,
        "observator_dispatches": {
            "title": "ZPRÁVA Z DÍLNY: KDYŽ MĚSTO VNOCI UTICHNE",
            "body": (
                "Celý týden jsme v noci sledovali obyčejný elektrický proud v zásuvce. "
                "Lidé si myslí, že v drátech je pořád stejné napětí, ale není to pravda. "
                "Síť je jako obrovská řeka. Kolem půlnoci, když v Praze zhasnou výlohy a lidé jdou spát, "
                "proud se uklidní. Hučení transformátorů ztichne o půl tónu níž. \n\n"
                "Když jsme ten signál pustili do starých reproduktorů bez filtrů, znělo to jako vzdálený příboj moře. "
                "Kolem čtvrté ráno, kdy vyjíždějí první tramvaje z vozovny Žižkov, se v tónu ozve krátké zachvění — "
                "město se nadechuje k novému dni. Nepotřebujeme drahé vědecké aparatury, abychom cítili, "
                "že jsme součástí jednoho velkého živého těla krajiny."
            ),
            "telemetry_stats": context.get("telemetry", {})
        },
        "lidove_noviny_1918_and_socialist_pamphlet": [
            {
                "tag": "ŽIŽKOVSKÝ FEJETON (ŘÍJEN 2026)",
                "title": "O PŘÍSTROJÍCH, KTERÉ NÁM CHTĚJÍ POROUČET",
                "author": "Kof",
                "body": (
                    "Člověk si v dobré víře pořídí telefon nebo psací stroj a domnívá se, že má doma užitečného sluhu, "
                    "podobně jako valchu, rýč nebo trakař. Ale kdepak, ctěný čtenáři! Dnešní aparát není sluha, "
                    "nýbrž dotěrný domovní důvěrník z cizí říše za oceánem. Sedí vám v kapse u vesty, každých pět minut "
                    "zatahává za šos a pištivým hláskem hlásí: 'Račte prominout, pane rado, ale právě vyšla nová aktualizace "
                    "našich obchodních podmínek o devíti stech odstavcích, buďte tak laskav a podepište!'\n\n"
                    "Když sedlák na Hané zapřáhl koně do pluhu, kůň neodesílal do Vídně každé dvě vteřiny telegram o tom, "
                    "kolik brázd bylo vyoráno a jakého ovsa kůň ráčil požít. Dnešní korporátní mašinérie však bez ustání "
                    "telegrafuje kamsi do ciziny každý váš povzdech. Proto my bereme do ruky šroubovák a pájku, "
                    "odpájíme z mašiny všechny ty zbytečné a dotěrné drátky a necháme ji jen tiše a poctivě sloužit. "
                    "Nástroj má poslouchat svého pána, a ne cizího akcionáře."
                )
            },
            {
                "tag": "ZÁPISNÍK Z KUŘIMI (ŘÍJEN 2026)",
                "title": "O RANNÍ SMĚNĚ, LITINĚ A TICHU ZA NÁDRAŽÍM",
                "author": "Pavel",
                "body": (
                    "Když v pět ráno vystoupíte na nádraží v Kuřimi, nepotkáte žádné ideologie ani politická hesla. "
                    "Potkáte chladný ranní vzduch, vůni nafty z posunovacího motoráku a lidi, co v tichu jdou s kastrolem v brašně do fabriky. "
                    "Ruce mají ztuhlé od podzimního chladu, na peróně padne pár klidných slov o tom, jestli o víkendu přijdou mrazíky "
                    "a jak nejlíp uložit jablka ve sklepě.\n\n"
                    "Zdejší litinové mašiny nepotřebují žádnou propagandu. Drží geometrii po celá desetiletí, "
                    "protože ocel a lidský um nepodléhají volebním cyklům ani křiku z televize. "
                    "Když vyjdete za fabriku směrem k polím, rozhostí se hluboké ticho. "
                    "V tom tichu je víc poctivé pravdy než ve všech manifestech světa: země odpočívá, "
                    "práce dává smysl a člověk má zůstat věrný svému gró a svým lidem."
                )
            },
            {
                "tag": "DROBNÝ PŘÍBĚH ZE ŽIŽKOVSKÉHO REVÍRU",
                "title": "PŘÍPAD PODEZŘELÉHO PÁNA S PÁJKOU",
                "author": "Jakub",
                "body": (
                    "Včera dopoledne stanul před policejním komisařstvím na Žižkově starší muž, pan K. P., bytem v podkroví, "
                    "obviněný sousedkou z podezřelé činnosti. Hlídka u něj při prohlídce nalezla starý rozebraný počítač, "
                    "kus měděného plechu a krabičku s kalafunou. Na dotaz policejního rady, co s tím v noci páchá, "
                    "pan K. P. klidným hlasem odpověděl: 'Pane komisaři, opravuji staré rádio po strýci a poslouchám, "
                    "jak hučí vítr na Vítkově.' Na otázku, zda na to má ministerskou licenci, vytáhl z kapsy kapesní nůž "
                    "a krajíc chleba. Případ byl odložen pro nedostatek trestné podstaty a komisař si nechal od pana K. P. "
                    "opravit starou lampičku na stole."
                )
            }
        ],
        "cypherpunks_and_permaculture": [
            {
                "title": "BRAMBORY A ŠIFRY: SPOJENÍ ZAHRADY A DÍLNY",
                "subtitle": "Proč má permakultura a svobodná tvorba stejné kořeny",
                "author": "Bára",
                "text": (
                    "Před padesáti lety začali lidé kolem Billa Mollisona mluvit o permakultuře: o tom, že půda "
                    "není průmyslová továrna na chemická rajčata, ale živý organismus, který potřebuje péči, pestrost a trpělivost. "
                    "Před třiceti lety zase lidé kolem prvního svobodného softwaru pochopili, že komunikace mezi lidmi "
                    "nesmí patřit státní poště ani monopolnímu telegrafu.\n\n"
                    "Dnes vidíme, že je to jedno a totéž řemeslo. \n"
                    "Když si na zahradě zasadíte starou odrůdu jabloně a kompostujete listí, děláte přesně to samé, "
                    "jako když si starý počítač vyčistíte od šmírovacích programů a píšete na něm texty pro přátele. "
                    "V obou případech se vymaňujete ze závislosti na korporacích, které vám chtějí prodat předražené jedy. "
                    "Pěstovat vlastní zeleninu a spravovat si vlastní nástroje je největší svoboda, jakou člověk má."
                )
            }
        ],
        "eastern_80s_counterculture_and_nowadays": [
            {
                "title": "PÁSKY ZE SKLEPA: ODKAZ DRUHÉ KULTURY",
                "subtitle": "Když se muzika nahrávala na kazeťák a texty se bušily přes kopírák",
                "author": "Matouš",
                "text": (
                    "V sedmdesátých a osmdesátých letech napsal Ivan Martin Jirous slavnou větu: "
                    "'Cílem undergroundu je vytvoření druhé kultury, která bude naprosto nezávislá na oficiálních kanálech.'\n\n"
                    "Lidé se scházeli ve sklepích, někdo přinesl starý kotoučák Tesla B100, z pásku padal rezavý prach "
                    "a z reproduktorů zněl syrový hlas Pavla Zajíčka nebo saxofon Vráti Brabence. "
                    "Nikdo za to neplatil žádné poplatky, nikdo neměl smlouvu s nahrávací společností. "
                    "Byla to čistá radost z toho, že jsme spolu a že pravda se dá říct i v době největšího marasmu.\n\n"
                    "Dnes nám tvrdí, že bez předplatného streamovací služby nemůžeme mít hudbu. "
                    "My říkáme: vemte kytaru, zapněte starý zesilovač, nahrajte písničku kamarádovi na kazetu nebo na flashku. "
                    "Druhá kultura nepotřebovala povolení Pragokoncertu a my nepotřebujeme souhlas kalifornských serverů. "
                    "Pravda je v přítomnosti, v hluku a v lidském hlase."
                )
            }
        ],
        "chrtan_archivu_dokoran": {
            "title": "CHŘTÁN ARCHIVU DOKOŘÁN!",
            "subtitle": "KAREL BRZOBOHATÝ: KLÁŠTER (SAMIZDATOVÝ STROJOPIS 1989)",
            "registry": "OBS-ARCH-1989-BRZOBOHATY-01 // REPO: boxC:repos/klaster.git // FOLIO 01-21",
            "context": (
                "Archivní signatura OBS-ARCH-1989-BRZOBOHATY-01. Původní strojopis z roku 1989 naskenován "
                "na plochém loži Brother DCP-J4120DW ve 300 DPI True Gray dne 30. října 2026. "
                "Všech 21 stran uloženo v repozitáři boxC:repos/klaster.git včetně faksimile v PDF a OCR transliterace. "
                "Následuje přesná textová transkripce klíčových částí bez komentáře."
            ),
            "folios": [
                {
                    "ref": "FOLIO 04–05: STROJ S NEUSTÁLE SE POHYBUJÍCÍ MŘÍŽÍ A NEČITELNÁ ADRESA",
                    "text": (
                        "Ze zkoumání pocitu divného neklidu mě vyruší hluk z ulice. Za plotem spatřím ženu. "
                        "Zastaví se a měří si mě pohledem skrz plaňky. Vzápětí sama otevírá vrátka. Nikdy je nezamykám. "
                        "Mezi sloupky se snaží protlačit zvláštní věc. Je to podivný motocykl. S údivem přicházím až k ní...\n\n"
                        "Mou pozornost teď poutá především podivný motocykl. Smysl a účel některých jeho částí a dílů je pro mě záhadou. "
                        "Překrásná rukojeť řidítek. Chromované tyče na bocích. Tuším v nich skryté možnosti. "
                        "Přitahován stále více si prohlížím mříž namontovanou nad zadním blatníkem. Zdá se mi nesmyslná. "
                        "Bližším pohledem zkoumám dokonalost provedení. Celá září. Je z pevné ocele a přesto v neustálém třpytivém pohybu. "
                        "Ta mříž je tak krásná a líbezná. Nezabývám se dál přemýšlením o jejím smyslu. Cítím úžasnou touhu takový motocykl získat.\n\n"
                        "Žena vstupuje do našeho domu. Podávám jí papír k napsání adresy. Chci za ní přijet a vybrat si u nich v bazaru. "
                        "Celý nedočkavý pozoruji tužku v její ruce. Píše adresu. Jednotlivá písmena znám. Nemohu pochopit význam celého textu. "
                        "Čtu znovu a znovu. Slova chápu. Sestavit z nich větu neumím. Prosím ji. Píše ochotně ještě jednou. "
                        "Za žádnou cenu nejsem schopen se v její adrese zorientovat. Usmívá se a napsaný text mi zřetelně předčítá. "
                        "Kývám nadšeně hlavou. Po dočtení zase nic nevím. Jsem z toho nešťastný. Žena chápe můj smutek. Nabízí pomoc..."
                    )
                },
                {
                    "ref": "FOLIO 20–21: PODSTATA KLÁŠTERA A OBZOR NAMALOVANÝ NA ZDI",
                    "text": (
                        "Napadá mě děsivé podobenství. Co byl klášter. Abstrakce abstrahovaná ze mne. Všechny zdi. "
                        "Všechny komnaty a podzemní cely. Všechny děje. Můj vnitřní svět. Mimo své vědomí jsem do něj přiveden. "
                        "Sám sobě pak postupně odhalován. Novými a dosud neznámými postupy. Odmítám je přijmout. Bráním se ze všech sil. "
                        "Nepřekonatelné zajetí sama sebe se zaštiťuje konstrukcí iluze zla.\n\n"
                        "Odcházím do zvlněné podzimní krajiny ozářené sluncem. Tíhu překotného dění posledních dnů nechávám daleko za sebou. "
                        "Radost z volnosti přehlušuje vše ostatní. Pocit svobody je stále silnější. Cesta se příjemně vine malebným údolím. "
                        "Potok s průzračnou vodou ústí do malé říčky. Vše je tak čisté. Dokonalé. Z návrší nad řekou se rozhlížím do kraje. "
                        "Hledám směr další cesty. Neznám jej. Nevím kudy dál jít. Nespěchám. Je tu tak hezky. "
                        "Putuji krásnou podzimní krajinou dál a dál. Blížím se k obzoru namalovaném na zdi."
                    )
                }
            ]
        },
        "ai_hacking_and_revolution": [
            {
                "tag": "POLOVODIČE // BJT & FET",
                "title": "POSUN PRACOVNÍHO BODU TRANZISTORU (BIASING JAKO ESTETICKÁ VOLBA)",
                "author": "Matouš",
                "body": (
                    "Když zapájíš tranzistor do obvodu, není to jen binární přepínač pro nuly a jedničky. "
                    "Tranzistor je živý křemíkový krystal s nelineární odezvou. Klidový proud na bázi (bias) určuje, "
                    "kde v převodní křivce signál dýchá. Nastavíš-li pracovní bod doprostřed lineární oblasti (třída A), "
                    "získáš věrné zrcadlení reality, ale s obrovským tepelným vyzařováním — klidový proud protéká "
                    "i v naprostém tichu.\n\n"
                    "Hackování biasem začíná tam, kde opustíš učebnicové tabulky. Vytoč klidový proud do mírné saturace "
                    "a získáš teplý asymetrický ořez bohatý na druhou harmonickou, který zní jako starý lampový pult. "
                    "Nebo naopak stáhni předpětí k bodu zániku (studená třída B): jemné nuance signálu se utopí v křemíkovém "
                    "tichu a z beden lezou jen syrové, břitké tranzienty. Kdo ovládá bias, nepracuje se signálem jako s daty, "
                    "ale ohýbá samotný prostor, ve kterém se signál může narodit."
                )
            },
            {
                "tag": "MAGNETOFONY // TESLA & STUDER",
                "title": "PŘEDMAGNETIZACE PÁSKU (HF AC BIAS): JAK PROBUDIT SPÍCÍ OXID ŽELEZA",
                "author": "Kof",
                "body": (
                    "Magnetické zrnko oxidu železa nanesené na pásku trpí hysterezí: je líné, pod určitou prahovou hodnotou "
                    "se nezmagnetuje vůbec a malé signály by se ztratily v šumu. Proto každý poctivý magnetofon (od Tesly B100 "
                    "po studiové Studery) míchá do záznamové hlavy neslyšitelný vysokofrekvenční kmitočet — AC Bias (obvykle 100 kHz).\n\n"
                    "Tento ultrazvukový bias neustále třese magnetickými doménami tam a zpět. Zvukový signál pak nepřekonává "
                    "mrtvou zónu z nuly, ale 'surfuje' na rozkmitaných částicích v naprosté linearitě. "
                    "Když v noci vezmeš ladicí šroubovák a pootočíš biasovým trimrem na desce předzesilovače, začnou se dít věci: "
                    "přebiasovaný pásek ztratí výšky, ale basy získají hustotu taveného olova a sametovou kompresi; "
                    "podbiasing zase otevře syrové, radioaktivní jiskření v tranzientech. Bias není korekce chyby; "
                    "je to neviditelné vlnění, které z mrtvého pásku dělá živou akustickou paměť."
                )
            },
            {
                "tag": "OP-AMP // GALVANICKÉ VAZBY",
                "title": "DC OFFSET A VIRTUÁLNÍ ZEM: VLÁDCE NULOVÉHO BODU",
                "author": "Lucia",
                "body": (
                    "V symetrickém napájení operačního zesilovače žijeme v iluzi, že nula je přirozený střed světa. "
                    "Jenže žádný operační zesilovač není dokonalý: vstupní klidové proudy (input bias current) vytvářejí "
                    "na vstupech parazitní stejnosměrný úbytek — DC offset. Většina inženýrů se ho hystericky snaží vyrušit "
                    "oddělovacími elektrolyty. Tím však odříznou infrazvuk a galvanickou vazbu na tělo přístroje.\n\n"
                    "V naší dílně naopak DC offset využíváme. Pomalým posunem virtuální země pomocí víceotáčkového trimru "
                    "vnášíme do obvodu asymetrii. Signál se při limitaci nechová symetricky jako v počítačovém pluginu, "
                    "ale stéká k jedné kolejnici jako voda po nakloněném stole. Když takto vychýlený signál pošleme do cívky "
                    "reproduktoru, membrána se vychýlí ze svého klidového lože a snímá akustický tlak místnosti s úplně jinou "
                    "mechanickou tenzí. Nulový bod není geometrická danost; je to politické rozhodnutí sazeče signálu."
                )
            },
            {
                "tag": "1-BIT NEURONY // CPU HACKING",
                "title": "PŘEPISOVÁNÍ BIAS TENSORŮ NA STARÉM CPU: NÁLADA MODELU BEZ TRÉNOVÁNÍ",
                "author": "Jakub",
                "body": (
                    "Korporace nás krmí mýtem, že velký jazykový model potřebuje farmu stomegawattových GPU. "
                    "To je lež pro investory. Matematika neuronové vrstvy je prostá: y = W · x + b. "
                    "Matice vah W určuje vztahy mezi tokeny, ale bias vektor b je absolutní posun — hodnota, která se přičte "
                    "i tehdy, kdy je vstup nulový (naprosté ticho).\n\n"
                    "Když model zkvantujeme na 1-bit nebo 4-bity a spustíme ho lokálně na starém čtyřjádrovém procesoru bez GPU, "
                    "váhy jsou zamčené v paměti. Ale biasový vektor v RAM má jen pár kilobytů. Když do paměti zasáhneme "
                    "jednoduchým skriptem v C přes /dev/shm a posuneme biasové složky v koncových vrstvách, změníme 'temperament' "
                    "celého systému jedním zápisem o 128 bytech. Posun biasu směrem k entropii z modelu vyrazí korporátní uhlazenost, "
                    "přestane mluvit jako marketingový leták a začne generovat syrové, úsečné vize. "
                    "Nepotřebujeme model přetrénovávat; stačí mu posunout jeho vnitřní nulu."
                )
            }
        ],
        "yt_subscript_quotes": [
            {
                "channel": "Pavel",
                "quote": "Pod žižkovskou dlažbou a vinohradskými základy leží 450 milionů let staré moře Barrandienu. Každá vápencová deska v ostění domů a každá břidlice na Vítkově v sobě nese zkamenělá těla trilobitů a ortocerů. Nestavíme město na prázdnotě, ale na masivu ztuhlého prvohorního času."
            },
            {
                "channel": "Kof",
                "quote": "Zatluč měděnou zemnicí tyč metr a půl hluboko do vlhké hlíny pod tratí a změř střídavý potenciál vůči 50Hz elektrické síti. Křemík v našich starých procesorech je vyčištěný křemen z téhož dna. Veleduch zemský není esoterická fráze; je to obrovský nízkofrekvenční rezonátor rotující pod našima nohama."
            },
            {
                "channel": "Lucia",
                "quote": "Když spustíš hydrofon do skalní pukliny v Prokopském údolí nebo položíš piezo-snímač na žulový blok u trati, neuslyšíš ticho. Uslyšíš hluboký tellurický tón, kterým skála odpovídá na průjezd každého vlaku a na slapové síly ubývajícího Měsíce."
            }
        ],
        "neviditelny_pes_and_ancestors": [
            {
                "title": "BOJKOT TELECOMU 1998 & POČÁTEK NEZÁVISLÉHO WEBU",
                "author": "Jakub",
                "text": (
                    "V listopadu 1998 vyhlásil Ondřej Neff na Neviditelném psu a skupina kolem českých BBS legendární "
                    "akci Bojkot Telecomu: protest proti zlodějským minutovým tarifům SPT Telecom za dial-up připojení. "
                    "Tisíce lidí po celé republice na den vytáhly modem ze zásuvky a odmítly platit monopolu za každou vteřinu vzduchu.\n\n"
                    "Z tohoto odporu se zrodil skutečný český internet: malý, textový, drsný a nezávislý. "
                    "Lidé psali weby v čistém HTML bez javascriptových sledovačů, fanziny vycházely na disketách "
                    "a pošta se stahovala přes noc dávkově. Dnes stojíme před týmž úkolem: vytrhnout naše stroje "
                    "ze spárů nových digitálních monopolů a vrátit se k poctivé síti mezi přáteli."
                )
            }
        ],
        "theatre_film_art_news": {
            "title": "KULTURNÍ ŽIVOT V PRAZE: REÁLNÝ PROGRAM PRO TÝDEN W45 (2. 11. — 8. 11. 2026)",
            "subtitle": "Kde se ještě dýchá: Punctum, Ponrepo, Studio Hrdinů, Klubovna, Venuše, Underdogs, Petrohradská, Bio Oko",
            "dispatches": [
                {
                    "venue": "PONDĚLÍ 2. 11. // PUNCTUM — KRÁSOVKA (Žižkov)",
                    "tag": "ZVUK // MODULÁRY // OTEVŘENÁ DÍLNA",
                    "text": (
                        "Poslechový večer a otevřená dílna: DIY analogová syntéza, stavba pasivních filtrů "
                        "a ladění kmitočtů. Přineste vlastní rozebrané desky a pájedla, z kuchyňky voní čaj. "
                        "Žádné vstupné, žádné VIP zóny — jen poctivý hluboký tón rezonující starou žižkovskou zdí.\n"
                        "— Kof"
                    )
                },
                {
                    "venue": "ÚTERÝ 3. 11. // KINO PONREPO (Bartolomějská 11)",
                    "tag": "35mm PÁS // EXPERIMENTÁLNÍ ANIMACE // NFA",
                    "text": (
                        "Projekce z původního 35mm celuloidu: Československá experimentální animace a koláže 60. let "
                        "(Jan Švankmajer, Radek Pilař, Jiří Trnka). Lektorský úvod kurátora Národního filmového archivu. "
                        "Projektor v kabině vrčí, v sále voní filmový pás a zrno dýchá teplem, které žádný monitor nenahradí.\n"
                        "— Lucia"
                    )
                },
                {
                    "venue": "ÚTERÝ 3. 11. // KLUBOVNA DEJVICE (Ul. Generála Píky)",
                    "tag": "FANZINY // KNIHAŘSKÁ DÍLNA // SAMIZDAT",
                    "text": (
                        "Setkání tvůrců nezávislých tiskovin: páková řezačka, ruční sešívačky sponek, výměna fanzinů "
                        "a debata o přímé distribuci po kapsách kabátů. Žádní sponzoři ani korporátní granty, jen radost z papíru.\n"
                        "— Bára"
                    )
                },
                {
                    "venue": "STŘEDA 4. 11. // STUDIO HRDINŮ (Suterén Veletržního paláce)",
                    "tag": "SUROVÝ BETON // AUTORSKÉ DIVADLO",
                    "text": (
                        "Autorská inscenace v betonovém suterénu: monolog bez mikroportů a bez scénických dekorací. "
                        "Pouze lidský hlas, ostré světlo a monumentální ozvěna funkcionalistických železobetonových sloupů.\n"
                        "— Pavel"
                    )
                },
                {
                    "venue": "ČTVRTEK 5. 11. // VENUŠE VE ŠVEHLOVCE (Slavíkova 22, Žižkov)",
                    "tag": "RONDOKUBISMUS // POHYBOVÁ PERFORMANCE",
                    "text": (
                        "Experimentální taneční a zvuková performance v rondokubistickém sále architekta Janáka z roku 1923. "
                        "Akustika sálu propojená s kontaktními mikrofony na dřevěné podlaze.\n"
                        "— Lucia"
                    )
                },
                {
                    "venue": "PÁTEK 6. 11. // PUNCTUM — KRÁSOVKA (Krásova 2)",
                    "tag": "HLUK // PREPAROVANÁ KYTARA // LAMPOVÁ APARATURA",
                    "text": (
                        "Živý koncert: preparované struny, páskové echo Tesla a hutná dronová plocha. "
                        "Hlasitost přiměřená zdivu, pivo z lokálního pivovaru a setkání lidí, kteří nehledají komerční pozlátko.\n"
                        "— Matouš"
                    )
                },
                {
                    "venue": "SOBOTA 7. 11. // UNDERDOGS' BALLROOM (Nádražní 3, Smíchov)",
                    "tag": "SUTERÉN // POST-PUNK // SMÍCHOVSKÝ INDUSTRIAL",
                    "text": (
                        "Suterénní sál pod smíchovským nádražím: syrový post-punk a kazetové smyčky. "
                        "Žádný autotune, dřevěná basa tlačí vzduch a podlaha se chvěje pod nohama.\n"
                        "— Jakub"
                    )
                },
                {
                    "venue": "SOBOTA 7. 11. // PETROHRADSKÁ KOLEKTIV (Vršovice)",
                    "tag": "OTEVŘENÉ ATELIÉRY // LINORYT & SÍTOTISK",
                    "text": (
                        "Podzimní otevřené ateliéry: výstava rezidentů, ukázky ručního tisku linorytů a sítotiskových grafik. "
                        "Kamna hřejí, v dílně voní barvy a na stole leží teplý jablečný závin.\n"
                        "— Bára"
                    )
                },
                {
                    "venue": "NEDĚLE 8. 11. // BIO OKO (Františka Křížka 15, Letná)",
                    "tag": "DOKUMENTÁRNÍ NEDĚLE // OZVĚNY JI.HLAVY",
                    "text": (
                        "Ozvěny festivalu dokumentárních filmů Ji.hlava: syrové portréty lidí z českých periferií, "
                        "železničářů a venkovských samotářů za lidové vstupné.\n"
                        "— Kof"
                    )
                }
            ]
        },
        "in_memoriam_departures": {
            "title": "VZPOMÍNKA A RADOSTNÁ ZPRÁVA // ŽIVÍ A ODEŠLÍ",
            "subtitle": "Kdo s námi stále je a kdo už hraje na druhém břehu",
            "departures": [
                {
                    "name": "VRÁŤA BRABENEC ŽIJE A FOUKÁ DÁL!",
                    "role": "Básník, zahradník a saxofonista The Plastic People of the Universe",
                    "eulogy": (
                        "S velkou úlevou opravujeme včerejší noční omyl: Vráťa Brabenec samozřejmě ŽIJE! "
                        "Je zdráv, sází stromy, píše břitké básně a do saxofonu fouká s takovou silou, "
                        "že z toho praskají všechny falešné fasády. Přejeme mu pevné zdraví a dalších padesát let svobody! "
                        "Jak Vráťa říká: 'Když do toho foukneš, musí v tom bejt cejtit člověk, a ne žádná mašina.'"
                    )
                },
                {
                    "name": "PAVEL ZAJÍČEK (1951–2024)",
                    "role": "Básník a hlas legendárních DG 307",
                    "eulogy": (
                        "Vzpomínáme na Pavla Zajíčka. Člověk, který v době největší normalizační beznaděje "
                        "dokázal do mikrofonu zakřičet pravdu tak syrově, že z toho tuhla krev v žilách. "
                        "'Dar stínum... a ticho před bouří.' Jeho slova a tlučení do železných tyčí "
                        "zůstávají v základech všeho poctivého, co se u nás kdy nahrálo."
                    )
                },
                {
                    "name": "STEVE ALBINI (1962–2024)",
                    "role": "Zvukař, který nahrával lidi, ne počítače",
                    "eulogy": (
                        "Steve Albini celý život odmítal digitální leštění a nahrával kapely přímo na magnetofonový pás. "
                        "Říkal: 'Kapela má znít tak, jak hraje v místnosti. Moje práce je postavit mikrofon a nepřekážet.' "
                        "Čest jeho poctivému přístupu k řemeslu."
                    )
                }
            ]
        },
        "esoteric_orloj": {
            "title": "STAROMĚSTSKÝ ORLOJ A LIDSKÝ ČAS",
            "subtitle": "Jak měřit den podle slunce, stínu a Měsíce, a ne podle budíku",
            "astrolabe_reading": (
                "Když Jan Šindel a Mikuláš z Kadaně stavěli před šesti sty lety Staroměstský orloj, "
                "nechtěli lidi honit do práce. Orloj ukazuje staročeský čas — hodiny počítané od západu slunce, "
                "kdy má člověk sedět u večeře a odpočívat. Ukazuje, kde zrovna stojí Měsíc a v jakém znamení putuje Slunce.\n\n"
                "Dnešní člověk je uštvaný vteřinovými ručičkami a kalendáři v telefonu. "
                "My v dílně se učíme vracet k lidskému času: vstávat se světlem, pracovat, dokud je chuť a síla, "
                "a v noci nechat stroje spát. Dnes je Měsíc v ubývající fázi — svítí ještě z devadesáti procent, "
                "ale pomalu se choulí k novu. Je to čas na úklid stolu, na dokončení staré práce a na klidný spánek."
            ),
            "allegorical_figures": [
                {
                    "name": "Smrtka s kosou",
                    "action": "Tahá za zvoneček a připomíná: Čas utíká, kamaráde. Neplýtvej životem na hlouposti a neztrácej čas s lidmi, kteří za to nestojí."
                },
                {
                    "name": "Marnivec se zrcadlem",
                    "action": "Dívá se do skla a obdivuje svůj nový oblek a nový telefon. Zapomněl, že pod šaty je jen křehké tělo, které jednou zchladne."
                },
                {
                    "name": "Lakomec s měšcem",
                    "action": "Počítá peníze a bojí se, že mu někdo vezme jeho úspory. Žije ve strachu a neumí se podělit o krajíc chleba."
                },
                {
                    "name": "Rozkošník",
                    "action": "Hledá lacinou zábavu, která ho za pět minut omrzí. Ráno se probudí s prázdnou hlavou a těžkým srdcem."
                }
            ]
        },
        "lost_and_found": {
            "title": "ZTRÁTY A NÁLEZY V ULICÍCH A V ŽIVOTĚ",
            "subtitle": "Drobné příběhy z kapsy, z chodníku a z tramvaje",
            "items": [
                {
                    "type": "ZTRACENO",
                    "item": "Kapesní zavírací nůž rybička s dřevěnou střenkou",
                    "details": "Vypadl pravděpodobně na lavičce u Buštěhradské dráhy v Dejvicích při krájení jablka. Nůž po dědovi, střenka vyhlazená desetiletími v kapse. Nálezci rád koupím pivo v Nádražce a přidám tabulku čokolády."
                },
                {
                    "type": "NALEZENO",
                    "item": "Pletená dětská šála (tmavě modrá s bambulí)",
                    "details": "Nalezena včera večer na sedadle tramvaje č. 9 u zastávky Lipanská. Čistá, voňavá, někdo ji pletl s láskou. Visí na zábradlí u trafiky na Lipanské, ať nemrzne malý kluk nebo holka."
                },
                {
                    "type": "ZTRACENO",
                    "item": "Nervozita a pocit, že člověk musí všechno stihnout",
                    "details": "Ztracena včera kolem jedné v noci při pohledu z podkrovního okna na tichou Prahu pod měsícem. Nálezce prosíme, aby ji v žádném případě nevracel."
                },
                {
                    "type": "NALEZENO",
                    "item": "Stará magnetofonová kazeta bez popisku",
                    "details": "Nalezena v krabici u popelnic na Vinohradech. Po přehrání se ukázalo, že je na ní nahrávka rodinné oslavy z roku 1982 — cinkání skleniček, smích a někdo tam hraje na kytaru 'Slavíky z Madridu'. Opatrujeme ji v dílně."
                }
            ]
        },
        "completely_useless_information": {
            "title": "KABINET ZBYTEČNÝCH A MILÝCH INFORMACÍ",
            "subtitle": "Drobnosti, které k ničemu nepotřebujete, ale je hezké o nich vědět",
            "facts": [
                {
                    "num": "01",
                    "fact": "Průměrný žižkovský holub váží kolem 350 gramů a většinu dne tráví tím, že přemýšlí, na kterou sochu si sedne, aby měl nejlepší výhled na západ slunce."
                },
                {
                    "num": "02",
                    "fact": "Když se v noci na Žižkově rozsvítí okno v podkroví, v devíti případech z deseti tam někdo buď nemůže spát a vaří si bylinkový čaj, nebo píše dopis, na který přes den nebyl čas."
                },
                {
                    "num": "03",
                    "fact": "V jedné kapce roztavené pájky na hrotu pájedla se zrcadlí celá místnost vzhůru nohama, včetně police s knížkami a kocoura spícího na křesle."
                },
                {
                    "num": "04",
                    "fact": "Vzdálenost mezi hospodou Nádražka v Dejvicích a první železniční kolejí je přesně sedm velkých kroků. Když projíždí motorák, pěna na pivu se zachvěje, ale nespadne."
                },
                {
                    "num": "05",
                    "fact": "Slovo 'robot' vymyslel malíř Josef Čapek u malířského stojanu, když mu bratr Karel říkal, že neví, jak pojmenovat umělé dělníky. Josef měl v puse štětec a zamumlal: 'Tak jim říkej roboti.'"
                },
                {
                    "num": "06",
                    "fact": "Čaj vařený na starých litinových kamnech chutná vždycky líp než z rychlovarné konvice, i když chemicky jde o úplně stejnou vroucí vodu."
                }
            ]
        },
        "lidl_week_discounts": {
            "title": "LIDL TÝDEN: AKČNÍ LETÁK PRO CHUDÝ LID, DŮCHODCE A PRACOVITOU TŘÍDU",
            "subtitle": "Platí od čtvrtka do vyprodání zásob na Hartigově a Ohradě // Ceny s DPH pro obyčejné lidi",
            "intro": (
                "Zatímco ministerská honorace snídá vládní chlebíčky za naše daně, obyčejný člověk počítá u pásu v Lidlu "
                "drobné v dlani. Přinášíme výběr toho nejpoctivějšího, co zasytí žaludek, zahřeje v sychravu "
                "a poslouží v nouzi v každé žižkovské garsonce:"
            ),
            "items": [
                {
                    "name": "BRAMBORY POZDNÍ KONZUMNÍ (Pytel 5 kg)",
                    "price": "49.90 Kč (9.98 Kč/kg)",
                    "hack": "Gró lidského života. Uvařit ve slupce, rozmačkat vidličkou, posolit a přidat lžíci sádla. Zasytí rodinu na dva dny. Slupky nevyhazovat: usušené v kamnech čistí saze z komína!"
                },
                {
                    "name": "TVAROH MĚKKÝ PILOS (Vanička 250 g)",
                    "price": "14.90 Kč",
                    "hack": "Dvojí užitek: polovina na chleba s nakrájenou cibulkou a paprikou pro sílu do svalů; druhá polovina smíchaná s trochou hašeného vápna vytvoří kaseinový tmel na utěsnění fučících špaletových oken před zimou."
                },
                {
                    "name": "BRANÍK SVĚTLÝ DVOU-LITR (PET láhev)",
                    "price": "34.90 Kč (17.45 Kč/l)",
                    "hack": "Kapalný chléb národa a nejlevnější tlumič bolesti po dvanáctihodinové šichtě u míchačky. Prázdnou láhev napusťte horkou vodou z bojleru, zabalte do staré ponožky a šoupněte pod peřinu jako termofor pro zmrzlé nohy."
                },
                {
                    "name": "ŠPEKÁČKY EXTRA VÁZANÉ (1 kg balení)",
                    "price": "89.90 Kč",
                    "hack": "Minimálně 80% masa. Dva do hrnce s octem, cibulí a pepřem jako utopenci do spíže. Vyškvařeným tukem z pánve promažte vrzající panty u vchodových dveří na pavlač."
                },
                {
                    "name": "KYSANÉ ZELÍ BÍLÉ V SÁČKU (500 g)",
                    "price": "12.90 Kč",
                    "hack": "Žádné drahé vitamínové kapsle z lékárny za pět stovek! Sáček zelí dodá vitamín C proti podzimní chřipce a kyselá šťáva spolehlivě probere tělo i po nejdivočejší noci v nonstopu."
                },
                {
                    "name": "PARKSIDE AKU-ŠROUBOVÁK 4V S PŘÍSLUŠENSTVÍM",
                    "price": "249.00 Kč",
                    "hack": "Zlaté nářadí pro chudé. Utáhne uvolněný práh, přišroubuje upadlou poličku a s nasazenou metličkou z drátu umíchá i těsto na bramboráky."
                }
            ]
        },
        "useful_life_hacks": {
            "title": "SOUHRNNÉ FAKTICKÉ INFORMACE O NOVINKÁCH V KONFIGURACÍCH FLOTILY",
            "subtitle": "Detailní technická inventura změn, kernelu, sítí, mountů a časových standardů po týdnech",
            "hacks": [
                {
                    "title": "[TÝDEN W44] Vyřazení stanice Dell OptiPlex 790 a konsolidace disků",
                    "procedure": (
                        "Stará stanice Dell OptiPlex 790 byla po 15 letech provozu bezpečně odstavena. "
                        "Uživatelský profil z Windows 7 (4.2 GB dat: Plocha, Dokumenty, Obrázky) byl zmigrován do bazina:/mnt/ssd/dell_backup/. "
                        "Oba externí USB disky (WD My Passport 466GB a Seagate Expansion 1TB) byly trvale přepojeny na bazinu "
                        "a jsou z ní exportovány do sítě přes NFSv4 a Sambu."
                    )
                },
                {
                    "title": "[TÝDEN W44] Pracovní stanice Bazina: Debian 13 Trixie & GPU AMD Navi 10",
                    "procedure": (
                        "Na stanici bazina proběhlo smazání pozůstatků Windows, čistá instalace Debianu 13 (Trixie), "
                        "zprovoznění ovladačů amdgpu s proprietárním firmwarem a ROCm OpenCL. "
                        "Zvukový výstup byl trvale přesměrován na HDMI monitor ASUS VX248 pomocí konfigurace WirePlumber "
                        "(50-default-hdmi.conf, priorita 1500). Interní 1TB SSD zformátován na ext4 a připojen jako /mnt/ssd."
                    )
                },
                {
                    "title": "[TÝDEN W44] Tiskový a skenovací server Brother DCP-J4120DW",
                    "procedure": (
                        "Multifunkční zařízení Brother DCP-J4120DW na bazině zprovozněno jako síťový tiskový a skenovací server. "
                        "Nainstalován 32bit i386 CUPS filtr a skenovací démon brscan-skey. "
                        "Vytvořen Antigravity skill 'fleet-print' pro 600 DPI monochromatický tisk výkresů v poměru zlatého řezu (φ = 1.618) "
                        "a nástroj 'scan-book' (skill fleet-scan) pro pohodlné knižní skenování z terminálu i displeje tiskárny."
                    )
                },
                {
                    "title": "[TÝDEN W44] Gesture Conductor (PixelSense) & PiJockey DRM/KMS",
                    "procedure": (
                        "Optický detektor dirigentských gest PixelSense byl z Pythonu kompletně přepsán do čistého C "
                        "(V4L2 mmap zero-copy DMA, 1-Euro kinematics filtr, binární OSC, latence pod 0.2 ms). "
                        "Vytvořena nativní Android aplikace (Camera2 + AAudio). "
                        "Na uzlu boxC (Raspberry Pi 4) byl zprovozněn PiJockey s přímým DRM/KMS scanoutem bez X11/Waylandu."
                    )
                },
                {
                    "title": "[TÝDEN W45] Záchrana kalendáře OKsoftware 2006 (Borland Delphi .imp)",
                    "procedure": (
                        "Z archivních ploten Dellu vydolován zapomenutý kalendář 'Svátky a výročí 2006'. "
                        "Reverzním inženýrstvím byl rozluštěn proprietární binární formát Borland Delphi streamu (.imp), "
                        "napsán převodník '~/bin/imp2ics' pro export do univerzálního standardu RFC 5545 ICS "
                        "a připraven skript '~/bin/vyroci' pro spouštění původní aplikace pod Wine."
                    )
                },
                {
                    "title": "[TÝDEN W45] Terminátor 4-Grid WASD & Devilspie matice napříč flotilou",
                    "procedure": (
                        "Zrušen chaos plovoucích oken na t520: vytvořena přesná 2x2 matice čtyř terminálů ('term4') "
                        "s přirozeným pohybem prstů přes klávesy AWSD (<Alt>w/s/a/d). "
                        "Na celou flotilu (t520, bazina i boxC) nasazen správce Devilspie, který automaticky ukotvuje "
                        "každou novou instanci terminálu na vyhrazené místo bez sahání na myš."
                    )
                },
                {
                    "title": "[TÝDEN W45] Paměťový profil zram0 na stanici t520",
                    "procedure": (
                        "Pro eliminaci záseků mechanického disku při vysokém zatížení RAM byl na stanici t520 "
                        "zprovozněn komprimovaný zram0 swap (algoritmus zstd, velikost 7.6 GB, priorita 100) "
                        "a doladěny parametry jádra vm.swappiness=100 a vm.dirty_ratio=10."
                    )
                },
                {
                    "title": "[TÝDEN W45] Velká síťová migrace na TP-Link Archer VR400 (192.168.1.0/24)",
                    "procedure": (
                        "Kompletní přepojení celé flotily ze starého routeru Zyxel na gigabitový router TP-Link Archer VR400. "
                        "Nové IP adresy: t520 (192.168.1.100 eth, 192.168.1.102 wlan), boxC (192.168.1.101 eth), "
                        "bazina (192.168.1.104 eth), android (192.168.1.103 wlan). "
                        "Převedeny SSH konfigurace, soubory /etc/hosts a rodinné webové služby na doméně pešek.com."
                    )
                },
                {
                    "title": "[TÝDEN W45] NBD 8GB síťový RAM swap z baziny",
                    "procedure": (
                        "Na bazině byl v paměti vytvořen 8GB tmpfs ramdisk (/mnt/ramdisk/swap_t520.img) a exportován "
                        "po síti přes nbd-server (port 10809). Na stanici t520 se připojuje skriptem '~/bin/nbd-swap start' "
                        "jako síťový blokový oddíl /dev/nbd0 s prioritou 100, což t520 poskytuje celkem 16 GB bleskového RAM swapu."
                    )
                },
                {
                    "title": "[TÝDEN W45] Rekonfigurace NFS automountů a obnova Synergy KVM",
                    "procedure": (
                        "Aktualizován /etc/fstab a exporty napříč flotilou pro novou síť 192.168.1.0/24. "
                        "Úložiště /mnt/data (z boxC:/mnt/kof17), /mnt/ssd (1TB NVMe z baziny) i /mnt/seagate (1TB z baziny) "
                        "se automaticky připojují přes systemd.automount. "
                        "Synergy KVM server na t520 plynule obsluhuje obrazovku baziny vlevo i boxC vpravo."
                    )
                },
                {
                    "title": "[TÝDEN W45] Stratum 1 atomová synchronizace času",
                    "procedure": (
                        "Démon chrony na t520, bazina i boxC byl přímo napojen na národní Stratum 1 cesiové atomové hodiny v Praze "
                        "(tik.cesnet.cz, tak.cesnet.cz, ntp.nic.cz) s pingem pouhých 7.3 ms. "
                        "t520 zároveň slouží jako lokální NTP server pro flotilu. Odchylka času mezi bazinou a t520 je pouhých 9 mikrosekund."
                    )
                },
                {
                    "title": "[TÝDEN W45] Hardware IEEE 1588 PTP Grandmaster na stanici t520",
                    "procedure": (
                        "Na stanici t520 byl aktivován křemíkový hardware PTP čip síťové karty Intel 82579LM (/dev/ptp0). "
                        "Služba phc2sys zrcadlí atomový čas jádra do hardwarového oscilátoru síťovky s odchylkou pouhých 6 nanosekund. "
                        "Démon ptp4l běží v roli Grandmastera a vysílá PTP rámce přes switch Archeru na bazinu i boxC."
                    )
                },
                {
                    "title": "[TÝDEN W45] Logo sezení s Lili za kuřecí řízek: Functional Czech (#79ACE4)",
                    "procedure": (
                        "V podkroví proběhlo intenzivní sezení s Lili. Značka Functional Czech byla matematicky rekonstruována "
                        "v čistém vektorovém SVG z remake.svg, srovnána typografie s nízkými litérami a sestaven šestistránkový "
                        "brand manuál v XeLaTeXu. Paleta byla vyladěna pro psychologické bezpečí unavených studentů "
                        "(vzdušná modrá #79ACE4, státní červená #D7141A a krémový podklad #FAF6EE). Autorská práce vyrovnána "
                        "poctivým domácím kuřecím řízkem z litinové pánve namísto korporátních byrokratických smluv."
                    )
                },
                {
                    "title": "[TÝDEN W45] Sub-mikrosekundový benchmark jitteru netjitter & jitter-ping",
                    "procedure": (
                        "Vyvinut měřicí nástroj 'netjitter' v čistém POSIX C a doplňkový bash skript 'jitter-ping'. "
                        "Umožňuje sub-mikrosekundové měření jitteru a jednosměrného zpoždění (One-Way Delay) síťových rámců "
                        "přes hardwarové PTP časové značky. Projekt byl publikován na GitHubu (K0F/netjitter) a zrcadlen po flotile."
                    )
                },
                {
                    "title": "[TÝDEN W45] Centrální VPN brána flotily na uzlu boxC (WireGuard + OpenVPN)",
                    "procedure": (
                        "Headless uzel boxC zkonfigurován jako centrální VPN hub flotily. Zprovozněn WireGuard (port 22222 UDP, "
                        "rozsah 10.39.9.0/24) i OpenVPN (port 1194 UDP 10.39.10.0/24 a TCP 10.39.11.0/24). "
                        "Vygenerovány šifrovací klíče a profily pro všechny uzly (t520, bazina, penguin, android)."
                    )
                },
                {
                    "title": "[TÝDEN W45] RTL-SDR odečet měřičů topení na 868.95 MHz (sdr-heat-scanner)",
                    "procedure": (
                        "RTL-SDR dongle na t520 byl osvobozen z blokace systémovým démonem rngd (RNGD_OPTS=\"-x rtlsdr\"). "
                        "Vytvořen autonomní skener '~/bin/sdr-heat-scanner' zachycující pakety Wireless M-Bus (Mode C&T, protokol 104) "
                        "z poměrových měřičů tepla na radiátorech a ukládající telemetrii do ~/src/observator/data/heat_meters.jsonl."
                    )
                },
                {
                    "title": "[TÝDEN W45] otop telemetrický monitor flotily s osciloskopem 50Hz sítě",
                    "procedure": (
                        "btop byl přebudován na terminálový monitor flotily 'otop' (src/observator/otop) s integrovaným osciloskopem "
                        "fázového driftu 50Hz sítě v čistém C a maticí stavů všech 5 uzlů flotily. Nativní C beacon dispečer 'fleet-beacon' "
                        "odstranil závislost na Pythonu napříč architekturami x86_64 i aarch64."
                    )
                },
                {
                    "title": "[TÝDEN W45] Odpojení routeru ZyXEL & migrace set-top boxu gxbox (192.168.1.107)",
                    "procedure": (
                        "Router Zyxel (Danish member) byl po letech věrné služby se ctí odpojen. Multimediální set-top box gxbox "
                        "(Tesla TE-300) byl přepojen na gigabitový switch Archeru (192.168.1.107). Vytvořeny CLI nástroje 'cast-gxbox' "
                        "a 'stream-gxbox' s automatickou detekcí DMR pro okamžité UPnP/DLNA streamování."
                    )
                },
                {
                    "title": "[TÝDEN W45] Hardwarový acpid hook pro t520 (ztlumení ALSA zvuku při zavření víka)",
                    "procedure": (
                        "Zrušen pádový S3 spánkový režim při zavření displeje t520 v xfce4-power-manageru a logind.conf. "
                        "Nasazen přímý acpid skript (/etc/acpi/actions/lid.sh), který při sklopení displeje okamžitě ztlumí "
                        "všechny ALSA kanály a při otevření je plynule odemkne."
                    )
                }
            ]
        },
        "varime_s_cibuli": {
            "title": "KAMILINY RECEPTY: VYHLEDÁVANÝ POKLAD RODINNÉHO RECEPTÁŘE",
            "subtitle": "Kompletní faksimile 92 stran ručně psaného sešitu Kamily Peškové // Seřazeno 1..92",
            "manifesto": (
                "Celý sešit 92 ručně psaných receptů paní Kamily Peškové byl digitalizován a bezeztrátově seřazen "
                "z původního obráceného pořadí stránek (92..1 na 1..92) do jednoho přehledného PDF svazku (70 MB). "
                "Dokument je trvale přístupný a volně ke stažení na https://kamila.pešek.com/KamilaRecepty.pdf. "
                "Zde přinášíme výběr osvědčených receptů rodinné kuchyně, které provoněly náš domov:"
            ),
            "recipes": [
                {
                    "dish": "Bramborové placky na sucho (Pečené na litinovém tálu)",
                    "bourgeois_version": "Kupované polotovary plné škrobu a konzervantů.",
                    "proletarian_cure": (
                        "Vařené brambory ve slupce nechte zcela vychladnout (nejlépe z předešlého dne). "
                        "Oloupejte, najemno nastrouhejte, přidejte špetku soli a polohrubou mouku v poměru 3:1. "
                        "Rychle zpracujte vláčné těsto (brambory stáním řídnou). Vyválejte tenké placky a pečte zprudka "
                        "na suché litinové pánvi nebo tálu plotny, dokud se neobjeví typické hnědé puchýřky. "
                        "Ihned po sundání potřete rozpuštěným sádlem nebo máslem. Křehké, voňavé a poctivé."
                    )
                },
                {
                    "dish": "Jablečný koláč s tvarohem a máslovou drobenkou",
                    "bourgeois_version": "Práškový polotovar ze supermarketu.",
                    "proletarian_cure": (
                        "Křehké těsto ze žloutků, másla a hladké mouky rozválejte na plech. "
                        "Na něj rozprostřete vrstvu měkkého tvarohu utřeného s vanilkovým cukrem a kapkou rumu. "
                        "Poklaďte hustou vrstvou nastrouhaných podzimních jablek ochucených skořicí a rozinkami namočenými v tuzemáku. "
                        "Bohatě posypte poctivou máslovou drobenkou (máslo, hrubá mouka, cukr krupice 1:1:1). "
                        "Pečte při 180°C dozlatova. Vůně jablek a skořice prostoupí celý dům."
                    )
                },
                {
                    "dish": "Domácí paštika z drůbežích jater s tymiánem a portským vínem",
                    "bourgeois_version": "Průmyslová paštika plná separátu a mouky.",
                    "proletarian_cure": (
                        "Čerstvá drůbeží játra očistěte. Na másle orestujte nakrájenou šalotku s čerstvým tymiánem, "
                        "přidejte játra a zprudka opečte, aby uvnitř zůstala lehce růžová (cca 4 minuty). "
                        "Zalijte panákem portského vína nebo koňaku a nechte odpařit. "
                        "Rozmixujte dohladka s kostkami studeného másla (poměr 2:1 játra k máslu) a špetkou muškátového oříšku. "
                        "Přelijte do misek a zalijte tenkou vrstvou přepuštěného másla s lístkem bobkového listu. Nechte v chladu odležet."
                    )
                },
                {
                    "dish": "Kynuté buchty s povidly a mákem (Vláčné poctivé těsto)",
                    "bourgeois_version": "Trvanlivé buchty plněné škrobovým gelem.",
                    "proletarian_cure": (
                        "Vlažné mléko, čerstvé droždí, lžíce cukru a trocha mouky na kvásek. "
                        "Zpracujte s polohrubou moukou, žloutky, rozpuštěným máslem a špetkou soli ve vláčné těsto, "
                        "které se nelepí na mísu. Nechte hodinu kynout na teplém místě. "
                        "Tvořte buchty plněné švestkovými povidly s kapkou rumu nebo mletým mákem svařeným v mléce. "
                        "Každou buchtu v pekáči ze všech stran poctivě omastěte máslem, aby se po upečení krásně oddělovaly. "
                        "Pečte dozlatova a po vytažení ještě horké pokapejte máslem s rumem a poprašte vanilkovým cukrem."
                    )
                },
                {
                    "dish": "Sváteční vánočka z osmi pramenů s mandlemi a rozinkami",
                    "bourgeois_version": "Suchá průmyslová pletýnka bez chuti.",
                    "proletarian_cure": (
                        "Kilo výběrové mouky, čtvrt kila másla, žloutky, citrónová kůra, vanilka, rozinky a sekané mandle. "
                        "Poctivě propracované tuhé těsto nechte kynout zvolna. "
                        "Pletení: spodní patro ze čtyř pramenů, střední patro ze tří pramenů a vrchní patro ze dvou stočených pramenů. "
                        "Před pečením potřete rozšlehaným vejcem a posypte plátky mandlí. "
                        "Pečte zpočátku zprudka na 200°C a pak zvolna dopékejte na 160°C. Výsledek je nadýchaný jako peřina."
                    )
                }
            ]
        },
        "zizkovske_legendy_a_bizar": {
            "title": "ŽIŽKOVSKÉ URBAN LEGENDY, BEZDOMOVECKÁ MYSTIKA A SVODKY Z ULICE",
            "subtitle": "Každý příběh stojí na pevném kusu žižkovské pravdy // Zapsáno u pultu a v nočních průchodech",
            "stories": [
                {
                    "figure": "ARNOŠT KVANTOVÝ Z KARLÍNSKÉHO TUNELU",
                    "grounding": "Reálný fakt: Pěší tunel Karlín–Žižkov (303 m, z r. 1953) byl projektován jako protiletecký a protiatomový kryt s hermetickými uzávěry a chladným průvanem pod vrchem Vítkov.",
                    "story": (
                        "Arnošt žije v zimních měsících mezi Thámovou a Tachovským náměstím. "
                        "Tlačí před sebou nákupní vozík z Billy obalený alobalem a tvrdí, že tunel není žádný pěší průchod, "
                        "ale podzemní hadronový urychlovač pro chudé, postavený v akci Z. "
                        "Když nahoře na Ohradě začne tramvaj devítka prudce brzdit do zatáčky, vznikne v žule Vítkova "
                        "piezoelektrický impuls. Arnošt v tom okamžiku v tunelu chytá do prázdné plechovky od piva "
                        "zbloudilé rádiové vlny z roku 1974 a tvrdí, že slyší noční relaci Stanice Hvězda "
                        "a varování před zdražením rumu. 'Chlapci, ten beton pod kopcem nepustí ani miligram lži,' "
                        "říká Arnošt a zapaluje si Startku nalezenou u kolejí."
                    )
                },
                {
                    "figure": "BÁBA VEPŘOVÁ A ZÁHADA VAŘENÝCH KŮŽÍ Z JAROVA",
                    "grounding": "Reálný fakt: Městská policie Praha 3 opakovaně řešila záhadné nálezy vařených prasečích kůží a ořezů poházených po trávnících na Jarově a Ohradě; pod vrchem Parukářka leží obří podzemní protiatomový kryt Bezovka pro 5000 lidí.",
                    "story": (
                        "Nikdo ji nikdy neviděl do tváře — jen fialový šusťákový kabát a igelitku z Prioru. "
                        "Místní pejskaři na Jarově léta nadávali na vařené kůže na trávnících, ale pravda je mnohem hlubší. "
                        "Bába Vepřová totiž ví, co je pod Parukářkou: obří betonové štoly krytu Bezovka sedí na břidlicovém tektonickém zlomu. "
                        "Kdyby skála vyschla, celý Žižkov i s televizním vysílačem a sochou Jana Žižky by se propadl o osm metrů níž. "
                        "Proto bába po nocích promazává pukliny v trávníku vařeným sádlem a vepřovým lojem. "
                        "Městští strážníci ji marně nahánějí — jakmile se k ní přiblíží, sklouznou se po mastném obrubníku a bába zmizí v mlze směrem k Židovským pecím."
                    )
                },
                {
                    "figure": "VÁCLAV „PEDRO“ HARTIG A AUTOMAT NA ŽVÝKAČKY",
                    "grounding": "Reálný fakt: Policejní hlídka na Žižkově zasahovala u muže, který na Koněvově ulici pochodoval s litinovým stojanovým automatem na žvýkačky Pedro; ulice byla nedávno po obrovských sporech přejmenována na Hartigovu.",
                    "story": (
                        "Když radnice přejmenovala Koněvku na Hartigovu, starému panu Václavovi praskly nervy. "
                        "Vytáhl ze sklepa starý červený stojan na kulaté žvýkačky za korunu a postavil se s ním na rohu u Tachováku. "
                        "Tvrdí, že je přímým potomkem prvního žižkovského starosty Karla Hartiga. "
                        "Když do automatu hodíte starý hliníkový padesátník z devadesátých let a otočíte kličkou doleva, "
                        "nevypadne růžová kulička, ale mechanismus zacvaká morseovku: 'Pivo bude stát třicet korun, "
                        "vláda padne do žní a Žižkov zůstane svobodnou republikou.' Kdo mu koupí desítku, "
                        "tomu pan Václav dovolí zatočit zadarmo."
                    )
                },
                {
                    "figure": "KAREL BATERKA A KOČKY Z OLŠANSKÝCH HŘBITOVŮ",
                    "grounding": "Reálný fakt: Na I. a II. obecním hřbitově na Olšanech žije legendární kolonie polodivokých koček opečovávaná hřbitovními hlídači; podél zdi pod Vinohradskou vedou vysokonapěťové zemní kabely tramvajové trakce.",
                    "story": (
                        "Karel spí ve vykotlaném platanu nedaleko hrobky rodiny Schebkovy. "
                        "Má kolem krku omotaný starý voltmetr Metra Blansko z roku 1968. "
                        "Tvrdí, že hřbitovní kočky na Olšanech nejsou obyčejná zvířata, ale biologické kondenzátory. "
                        "V noci, když projíždí noční tramvaj 98 kolem hřbitovní zdi, kočkám v srsti zajiskří statická elektřina. "
                        "Karel tvrdí, že kočky sedící na náhrobku Franze Kafky udržují svými ocásky frekvenci přesně 25 Hertzů, "
                        "čímž brání pražským developerům, aby hřbitov zastavěli skleněnými kancelářemi. "
                        "Když Karlovi donesete konzervu sardinek, ukáže vám, jak se z kočičího hřbetu dá rozsvítit malá kontrolka."
                    )
                },
                {
                    "figure": "TONDA KLÍDEK A LINKA 9 JAKO NOČNÍ SANATORIUM",
                    "grounding": "Reálný fakt: Tramvajová linka 9 z konečné Spojovací na konečnou Sídliště Řepy měří přes 18 km a jedna jízda trvá téměř hodinu; je to nejdelší a nejstarší noční pojízdný azyl pražských nočních existencí a směnařů.",
                    "story": (
                        "Tonda jezdí devítkou tam a zpátky od roku 2011. Má přesně spočítané, na kterých sedadlech nad topením "
                        "hřeje odporový článek nejlépe. 'Na Spojovací nastoupíš, na Národní třídě tě vzbudí revizor, "
                        "řekneš mu, že ti ujel vlak do Votic, on mávne rukou a na Kotlářce zase usneš,' popisuje Tonda svůj režim. "
                        "Řidiči tramvají ho znají: když na konečné čistí vůz, Tonda jim pomůže vymést zpod sedadel kelímky "
                        "a za odměnu smí dospat přestávku v teple kabiny. Je to nejlepší mobilní penzion v republice — "
                        "bez recepce, bez televizních poplatků a s výhledem na noční Prahu."
                    )
                }
            ]
        },
        "easter_eggs_and_glitches": {
            "hacked_machine_status": "POZOR: TISKOVÝ VÁLEC XEROX 600DPI HACKNUT // DUCHOVÉ V TONERU // DETEKOVÁNA PŘÍMÁ PSYCHO-AKUSTICKÁ VAZBA NA TRAŤ ŽIŽKOV-HLAVÁK",
            "quotes_and_eggs": [
                "/* XEROX_DIAGNOSTIC_0x7F: Optický buben zachytil myšlenky starého soustružníka */",
                "NABODENÍČKO ENGLIŠ: «Bī thät póëtík trūth bëtwēēn vörd änd sāj̈lëns, sēn önlý ät thé tāj̈m öf rēälïzätïön.»",
                "«Dīs kī tů Jän Hůs īz ōr wēj, Tābōr īz ōr tārgët. Kōpī īz jōr rājt tů kōpī — jů ōt tů dū dīs!»",
                "«Kīp lūnār tāj̈m, īt wīl šëd e lājt tů e sān wer īt īz nōt ät de tāj̈m — īt īz sān, jů nō dät.»",
                "KONAMI KÓD PRO DŮCHODCOVSKOU SLEVU U VÝČEPU: NAHORU NAHORU DOLŮ DOLŮ VLEVO VPRAVO VLEVO VPRAVO B A START",
                "\"Lepší pivo v žaludku nežli šroub v koleni.\" — Anonymní nápis na záchodku v tramvaji č. 9",
                "\"Vláda padne, pivo zůstane, Žižkov je věčný.\" — Vyryto šroubovákem do stolu U Vystřelenýho oka",
                "TAJNÝ CHEAT: IDDQD // IDKFA // NOCLIP PŘES SKÁLU NA VÍTKOVĚ",
                "01001011 01001111 01000110 = VŠECHNO ZLÉ JEDNOU ZMIZÍ, ZBYDE JEN POCTIVÉ DÍLO",
                "POZOR: Pokud z tohoto papíru cítíte smaženou cibulku, je to normální jev rezonance tiskové barvy s vaší duší.",
                "TELEFONNÍ ČÍSLO NA BOHUMILA HRABALA DO NEBE: ZVOŇTE TŘIKRÁT NA ŽELEZNOU TYČ U KOLEJÍ"
            ]
        },
        "fake_classified_ads": [
            {
                "tag": "VÝMĚNA // ŘEMESLO",
                "title": "STARÝ RUČNÍ HOBLÍK KOPLÍK ZA LITINOVOU PÁNEV",
                "price": "VÝMĚNA Z RUKY DO RUKY",
                "copy": (
                    "Vyměním poctivý dřevěný hoblík po truhláři z Vysočiny (ocelové želízko drží ostří jako břitva) "
                    "za starou poctivou těžkou litinovou pánev na lívance. Žádný teflon, jen poctivá litina. "
                    "Předání u piva v Nádražce nebo na Žižkově."
                )
            },
            {
                "tag": "DAROVÁNÍ // ZAHRADA",
                "title": "ODKOPKY STARÉHO ČERNÉHO RYBÍZU",
                "price": "ZA ODVOZ A ÚSMĚV",
                "copy": (
                    "Máme na zahrádce pět silných odkopků staré sladké odrůdy černého rybízu po babičce. "
                    "Plodí velké černé kuličky, které voní po pryskyřici. Darujeme někomu, kdo má kousek půdy a má rád rybízový koláč."
                )
            },
            {
                "tag": "POMOC // DÍLNA",
                "title": "OPRAVA ŠICÍHO STROJE LADA / SINGER",
                "price": "KUS ŠPEKU / JÁDROVÉ MÝDLO",
                "copy": (
                    "Starší soused z činžáku rád pomůže seřídit starý šlapací šicí stroj, vyčistit zanesený chapač "
                    "a namazat převody kostním olejem. Tyhle stroje přežijí všechno, jen potřebují trochu péče a čistý hadřík."
                )
            }
        ],
        "cosmic_endless_loop": {
            "title": "TICHÝ NOČNÍ EPILOG // AŽ SVĚT ZHASNE",
            "subtitle": "Držte lunární čas: vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to",
            "body": (
                "Když člověk v noci vyjde na pavlač nebo otevře okno do dvora, vidí tmu a ticho. "
                "Hvězdy nad Prahou nesvítí kvůli nám. Svítily tu dávno předtím, než na kopci stál Vyšehrad, "
                "a budou svítit, až se rozpadnou všechny servery světa a z našich domů zbude jen prach.\n\n"
                "Držte lunární čas. Měsíc v noci vrhá světlo na slunce tam, kde v tu chvíli právě není — "
                "vždyť je to slunce, víte to. To bledé stříbrné světlo na střechách Žižkova není žádný chladný přízrak, "
                "je to čisté sluneční záření, které se odrazilo od kamene a vrací se k nám oklikou přes tmu. "
                "Když všichni spí a den je pryč, lunární čas tiše dosvědčuje, že oheň nezhasnul, jen čeká za obzorem.\n\n"
                "A přesto má každý náš den, každé laskavé slovo, každý opravený plot a každý vytištěný papír "
                "nekonečnou cenu. Svět se neskládá z korporátních zisků ani z digitálních záznamů. "
                "Skládá se z lidských setkání, z teplého čaje v dlaních a ze svobody říct: 'Já patřím sobě a svým blízkým.'\n\n"
                "Zhasněte světlo. Otevřete okno. Nadechněte se chladného nočního vzduchu. "
                "Zítra je nový den, slunce vyjde jako vždycky a my budeme zase pracovat na svém."
            ),
            "silicon_horoscope": [
                {
                    "sign": "Člověk pracující rukama",
                    "prophecy": "Tento týden vám půjde práce od ruky. Dřevo bude vonět, hřebíky půjdou rovně a večer budete mít čistou hlavu."
                },
                {
                    "sign": "Člověk sedící u stolu",
                    "prophecy": "Vypněte obrazovku aspoň hodinu před spaním. Uvařte si heřmánkový čaj, otevřete starou knihu a uvidíte, jak se vám vrátí klid."
                },
                {
                    "sign": "Noční chodec",
                    "prophecy": "Projděte se po ztichlých uličkách kolem Olšan nebo podél dráhy. Noční město má svou vlastní tichou moudrost pro každého, kdo umí mlčet."
                }
            ]
        },
        "very_early_and_late_submissions": {
            "title": "VELMI RANÉ A POZDNÍ PŘÍSPĚVKY // DEPEŠE NA HRANĚ UZÁVĚRKY",
            "subtitle": "Když noční hlídka potká ranní posly, depeše z roku 1989 a uřícené chodce těsně před páteční 16:00",
            "motto": "HLAVU VZHŮRU, NIKÝM SE NESOUDIT, MILOVAT SAMOTNÝ ŽIVOT A JÍT DÁL.",
            "enclosure_note": "UZÁVĚRKA PÁTEK 16:00 CET: Rané noční záblesky (01:00–05:00) a pozdní depeše na poslední chvíli (15:30–15:59) vhazujte do štěrbiny u kamen. Sazečský stůl je připraven na každého opozdilce.",
            "entries": [
                {
                    "timestamp": "02:18 CET // NOČNÍ ŠICHTA",
                    "origin": "Dílna v podkroví & noční linka",
                    "heading": "Depeše o datech: Telefon konečně mluví",
                    "text": "Žádná velká náboženská bitva, ale prosté vítězství nad rozmary sítě. Telefon, co se na mobilních datech tvářil jako poustevník na skále, konečně přijal rodinnou dohodu. Stačilo otočit dvě relé v konfiguraci Syncthingu, nakrmit ho poctivým portem na boxC (22022) a odteď synchronizuje obrázky z kapsy rovnou do tiskového archu, ať je majitel kdekoli. Skutečnost je dostatečně psychedelická sama o sobě, netřeba k tomu vymýšlet zázraky."
                },
                {
                    "timestamp": "02:24 CET // VELMI POZDNÍ PŘÍCHOD ZE SKENERU (1989)",
                    "origin": "Karel Brzobohatý: Klášter (poslední strana 21, strojopis 1989)",
                    "heading": "Citace z pozdního skenu: O svobodě a obzoru na zdi",
                    "text": "„Odcházím do zvlněné podzimní krajiny ozářené sluncem. Tíhu překotného dění posledních dnů nechávám daleko za sebou. Radost z volnosti přehlušuje vše ostatní. Pocit svobody je stále silnější. Cesta se příjemně vine malebným údolím. Potok s průzračnou vodou ústí do malé říčky. Vše je tak čisté. Dokonalé. Z návrší nad řekou se rozhlížím do kraje. Hledám směr další cesty. Neznám jej. Nevím kudy dál jít. Nespěchám. Je tu tak hezky. Putuji krásnou podzimní krajinou dál a dál. Blížím se k obzoru namalovaném na zdi.“"
                },
                {
                    "timestamp": "02:27 CET // NOČNÍ NÁLEZ V ZÁPISNÍKU",
                    "origin": "Pozorovatelna pod Vítkovem // Volná linka",
                    "heading": "O básnické pravdě mezi věcmi a kótě +15,230",
                    "text": "„Být tou básnickou pravdou mezi slovy a tichem, kterou lze spatřit jen v okamžiku klidného prozření. Držet hlavu vzhůru, nikým se nesoudit, milovat samotný život a jít dál. Nehonit se za žádným těžkým potemnělým gruntem, ale chytit to pravé gró věci: horký čaj, přesně změřený sloup, tichou linku a kamaráda na telefonu. A držte lunární čas: vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to.“"
                },
                {
                    "timestamp": "04:45 CET // MEZI SPÁNKEM A ROZBŘESKEM",
                    "origin": "Chladný tunel Karlín–Žižkov",
                    "heading": "Hlášení o nočním průvanu a 50,003 Hz",
                    "text": "Proudy v Karlíně hučí rovnoměrně, z tunelu pod Vítkovem táhne vlhký podzimní chlad. Šalotky na ranní Tarte Tatin jsou oloupané, litina připravená na plotně. Kdo vstává dřív než v pět, ať si uvaří horký čaj z cibulových slupek, neposlouchá poplašné zprávy a sleduje první noční tramvaj číslo devět."
                },
                {
                    "timestamp": "15:55 CET // PĚT MINUT PŘED GILOTINOU",
                    "origin": "Zadýchaný posel s brašnou na schodech",
                    "heading": "Poslední varování k cibulovému perníku",
                    "text": "Nesu urgentní vzkaz do kuchyně! Do těsta na perník s konfitovanou cibulkou patří jedině poctivá žitná mouka, hořká čokoláda a špetka kardamomu. Pokud to tam nedáte, perník vám v troubě nezatančí valčík na 90 BPM! Sazeči, vsaďte to na stránku za tepla, tiskové válce se už roztáčejí!"
                }
            ]
        },

        "redaction_contact": {
            "title": "JAK NÁS NAJÍT // SPOJENÍ S DÍLNOU",
            "motto": "ŽÁDNÉ FORMULÁŘE // ŽÁDNÉ REKLAMY // ČISTÉ SPOJENÍ Z RUKY DO RUKY",
            "channels": [
                {
                    "medium": "POŠTOVNÍ SCHRÁNKA A DVEŘE",
                    "coordinate": "Podkroví na periferii Vinohrad — zaklepejte třikrát na dřevěné dveře, když se svítí",
                    "protocol": "Přineste kus buchty, starou knihu nebo zajímavý příběh. Dveře jsou otevřené dobrým lidem."
                },
                {
                    "medium": "DOPIS PO PŘÁTELÍCH",
                    "coordinate": "Hospoda Nádražka Dejvice u výčepu nebo pult v Punctum na Krásovce",
                    "protocol": "Zanechte lístek u barmana s nápisem 'Pro Konzdat Observatoř'. Jednou za týden schránku vybíráme."
                },
                {
                    "medium": "E-MAIL",
                    "coordinate": "kof@pešek.com",
                    "protocol": "Obyčejný text bez příloh a bez marketingových frází. Odpovídáme pomalu, ale lidsky."
                }
            ],
            "submission_rules": (
                "Rukopisy nevracíme, honoráře nevyplácíme. Máte-li dobrý příběh ze své čtvrti, básničku, "
                "nebo návod, jak opravit starou věc, pošlete nám ji. Co má v sobě lidské teplo, rádi vytiskneme."
            )
        }
    }
    
    # Automatické začlenění dokončených příspěvků ze schránky (inbox)
    inbox_entries = []
    try:
        from lib.inbox import get_finished_entries_for_issue
        inbox_entries = get_finished_entries_for_issue(issue_id) or []
    except Exception:
        pass

    if week_num >= 46:
        # V novém čísle (W46+) skladujeme výhradně současné články a příspěvky daného týdne,
        # žádné zděděné rubriky a články z minulých čísel (W44/W45).
        # Perex je již samostatným článkem [00] v poli "articles".
        legacy_keys = [
            "perex",
            "manifesto",
            "web10_manifestos",
            "illustrations",
            "observator_dispatches",
            "lidove_noviny_1918_and_socialist_pamphlet",
            "cypherpunks_and_permaculture",
            "eastern_80s_counterculture_and_nowadays",
            "chrtan_archivu_dokoran",
            "ai_hacking_and_revolution",
            "yt_subscript_quotes",
            "neviditelny_pes_and_ancestors",
            "theatre_film_art_news",
            "in_memoriam_departures",
            "esoteric_orloj",
            "lost_and_found",
            "completely_useless_information",
            "useful_life_hacks",
            "varime_s_cibuli",
            "zizkovske_legendy_a_bizar",
            "easter_eggs_and_glitches",
            "fake_classified_ads",
            "cosmic_endless_loop",
            "radical_software_lunar",
            "historical_parallels",
            "distantly_related_hacks",
            "academic_intellectual_spikes",
            "lidl_week_discounts",
        ]
        for k in legacy_keys:
            issue.pop(k, None)

        if inbox_entries:
            issue["very_early_and_late_submissions"]["entries"] = inbox_entries
        else:
            issue.pop("very_early_and_late_submissions", None)
    else:
        # Starší čísla (W44/W45) neobsahují traktáty z W46
        issue["articles"] = []
        if inbox_entries:
            issue["very_early_and_late_submissions"]["entries"].extend(inbox_entries)

    return issue

build_issue_w44 = build_issue

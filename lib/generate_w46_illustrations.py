#!/usr/bin/env python3
"""
Generates bespoke 1-bit monochrome technical illustrations, charts, and schematics
for The Observatoř Konzdat Log_26_W46 articles (01..15) so that every article's
illustration directly depicts its exact subject matter.
"""
import os
import math
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = "/home/kof/src/konzdat"
ASSETS_DIR = os.path.join(REPO_ROOT, "assets")
W, H = 960, 540  # Clean 16:9 / Golden-ratio friendly technical plate size

def get_font(size=16, bold=False):
    candidates = [
        "/usr/share/fonts/TTF/IBMPlexMono-Bold.ttf" if bold else "/usr/share/fonts/TTF/IBMPlexMono-Regular.ttf",
        "/usr/share/fonts/opentype/ibm-plex/IBMPlexMono-Bold.otf" if bold else "/usr/share/fonts/opentype/ibm-plex/IBMPlexMono-Regular.otf",
        "/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def new_plate(title, subtitle, plate_code):
    img = Image.new("L", (W, H), 235)
    d = ImageDraw.Draw(img)
    # Outer double frame
    d.rectangle([6, 6, W - 7, H - 7], outline=30, width=3)
    d.rectangle([12, 12, W - 13, H - 13], outline=30, width=1)
    # Header bar
    d.rectangle([12, 12, W - 13, 64], fill=40)
    f_title = get_font(18, bold=True)
    f_sub = get_font(12, bold=False)
    f_code = get_font(12, bold=True)
    d.text((24, 18), title, fill=235, font=f_title)
    d.text((24, 42), subtitle, fill=200, font=f_sub)
    d.text((W - 190, 20), f"[{plate_code}]", fill=235, font=f_code)
    # Subtle grid
    for x in range(40, W - 20, 40):
        for y in range(80, H - 30, 8):
            d.point((x, y), fill=190)
    for y in range(80, H - 30, 40):
        for x in range(24, W - 24, 8):
            d.point((x, y), fill=190)
    return img, d

def save_plate(img, filename):
    out = os.path.join(ASSETS_DIR, filename)
    img.save(out, "PNG")
    return out

def build_all():
    f_b14 = get_font(14, True)
    f_r13 = get_font(13, False)
    f_r11 = get_font(11, False)
    f_b12 = get_font(12, True)
    f_b16 = get_font(16, True)

    # 1. Article 01: Invisible Unicode & clip-sanitizer
    img, d = new_plate(
        "SPEKTRÁLNÍ ANALÝZA NEVIDITELNÝCH ZNAKŮ UNICODE",
        "Porovnání vizuální vrstvy WYSIWYG vs. surový UTF-8 bajtový proud a filtr clip-sanitizer",
        "FIG-W46-01"
    )
    d.rectangle([30, 85, W - 30, 215], fill=245, outline=40, width=2)
    d.text((45, 95), "1. VIZUÁLNÍ OKLAM V PROHLÍŽEČI (WYSIWYG):", fill=30, font=f_b14)
    d.text((45, 122), '   cat config.txt | grep "admin"     [Vypadá jako čistý 29B příkaz]', fill=30, font=f_r13)
    d.text((45, 152), "2. SKUTEČNÝ HEXDUMP V PAMĚTI (UTF-8 BAJTY S BOT-STEGANOGRAFIÍ):", fill=30, font=f_b14)
    d.rectangle([45, 176, W - 45, 205], fill=40)
    d.text((55, 182), "63 61 74 [E2 80 8B] 20 63 6F [E2 80 8C] 6E 66 [EF BB BF] 69 67 [E2 80 AE]", fill=235, font=f_b12)

    boxes = [
        ("U+200B (ZWSP)", "Hex: E2 80 8B", "Nulová šířka mezery:\nrozbíjí názvy binárek\nv bash rourách"),
        ("U+200C / 200D", "Hex: E2 80 8C/8D", "Binární steganografie:\nkóduje 0/1 vodoznaky\nLLM a trackerů"),
        ("U+202E (RLO)", "Hex: E2 80 AE", "Trojan Source útok:\npřevrací směr čtení\nkódu doprava-doleva"),
        ("U+FEFF (BOM)", "Hex: EF BB BF", "Neviditelný prefix:\nničí #! shebang na\nprvním řádku skriptu")
    ]
    for idx, (code, hx, desc) in enumerate(boxes):
        bx = 30 + idx * 228
        d.rectangle([bx, 235, bx + 216, 390], fill=245, outline=40, width=2)
        d.rectangle([bx, 235, bx + 216, 265], fill=55)
        d.text((bx + 10, 242), code, fill=235, font=f_b12)
        d.text((bx + 10, 275), hx, fill=30, font=f_b12)
        for li, line in enumerate(desc.split("\n")):
            d.text((bx + 10, 302 + li * 20), line, fill=30, font=f_r11)

    d.rectangle([30, 415, W - 30, 510], fill=220, outline=30, width=2)
    d.text((45, 425), "OBRANNÁ ROURA FLOTILY (~/bin/clip-sanitizer):", fill=30, font=f_b14)
    d.text((45, 452), "[X11 Schránka] ──> [clipnotify] ──> [tr/sed strip U+200B..U+206F, FEFF] ──> [Čisté ASCII/UTF-8]", fill=30, font=f_b12)
    d.text((45, 480), "Latence filtrace: < 0.4 ms | Odstraněno 100 % neviditelných řídicích a steganografických znaků", fill=50, font=f_r11)
    save_plate(img, "art01_unicode_stego.png")

    # 2. Article 02: Student streets & public media transmitters
    img, d = new_plate(
        "CHRONOLOGIE ZÁPASU O VEŘEJNOPRÁVNÍ VYSÍLAČE A SVOBODU SLOVA",
        "Od listopadových ulic 1989 přes krizi na Kavčích horách 2000 až po obranu médií 2024–2026",
        "FIG-W46-02"
    )
    events = [
        ("1989", "LISTOPADOVÉ ULICE", "Studenti a herci berou\npřenosové vozy;\nkonec monopolu ÚV KSČ"),
        ("2000/01", "KAVČÍ HORY (ČT)", "Spacáky ve zpravodajství,\n100 000 lidí na Václaváku,\npád Bobošíkové"),
        ("2024/25", "BRATISLAVA (STVR)", "Účelové zrušení RTVS,\npolitický dohled nad\nslovenským vysíláním"),
        ("2026", "PRAHA & REGIONY", "Tlak na zestátnění ČT/ČRo\npod státní rozpočet vs.\nobčanský odpor")
    ]
    d.line([60, 210, W - 60, 210], fill=30, width=4)
    for i, (yr, head, txt) in enumerate(events):
        cx = 120 + i * 240
        d.ellipse([cx - 14, 210 - 14, cx + 14, 210 + 14], fill=30, outline=235, width=2)
        d.rectangle([cx - 105, 95, cx + 105, 185], fill=245, outline=30, width=2)
        d.rectangle([cx - 105, 95, cx + 105, 122], fill=45)
        d.text((cx - 95, 100), f"{yr}: {head}", fill=235, font=f_b12)
        for li, line in enumerate(txt.split("\n")):
            d.text((cx - 95, 130 + li * 16), line, fill=30, font=f_r11)

    # Bottom contrast diagram: Public vs State vs Oligarch
    d.rectangle([30, 250, 465, 505], fill=245, outline=30, width=2)
    d.text((45, 262), "MODEL A: NEZÁVISLÉ VEŘEJNOPRÁVNÍ MÉDIUM", fill=30, font=f_b14)
    d.text((45, 292), "• Financováno přímo občany (koncesionářské poplatky)", fill=30, font=f_r13)
    d.text((45, 318), "• Nezávislé na aktuální vládní koalici a státním rozpočtu", fill=30, font=f_r13)
    d.text((45, 344), "• Investigativní kontrola moci, archiv a regionální kultura", fill=30, font=f_r13)
    d.rectangle([45, 385, 445, 485], fill=225, outline=40, width=1)
    d.text((55, 398), "[OBČANÉ] ──(poplatek)──> [ČT / ČRo] ──(kontrola)──> [STÁT]", fill=30, font=f_b12)
    d.text((55, 430), "Pojistka demokracie: Vláda nemůže redakci vypnout", fill=50, font=f_r11)
    d.text((55, 450), "při každoročním hlasování o státním rozpočtu.", fill=50, font=f_r11)

    d.rectangle([495, 250, W - 30, 505], fill=245, outline=30, width=2)
    d.text((510, 262), "MODEL B: STÁTNÍ HLÁSNÁ TROUBA & OLIGARCHOVÉ", fill=30, font=f_b14)
    d.text((510, 292), "• Financováno ze státního rozpočtu (pod krkem ministerstva)", fill=30, font=f_r13)
    d.text((510, 318), "• Komerční tisk skoupený holdingy a uhlobarony", fill=30, font=f_r13)
    d.text((510, 344), "• Nedělní televizní tyjátr namísto skutečné žurnalistiky", fill=30, font=f_r13)
    d.rectangle([510, 385, W - 45, 485], fill=50, outline=30, width=1)
    d.text((520, 398), "[VLÁDA / HOLDING] ──(rozpočet)──> [POSLUŠNÁ REDAKCE]", fill=235, font=f_b12)
    d.text((520, 430), "Důsledek: Autocenzura, strach o rozpočet na příští rok", fill=210, font=f_r11)
    d.text((520, 450), "a likvidace nepohodlných investigativních pořadů.", fill=210, font=f_r11)
    save_plate(img, "art02_vysilace_timeline.png")

    # 4. Article 04: Eldar.cz & Klokánek
    img, d = new_plate(
        "TOPOLOGIE NEZÁVISLÉHO SERVERU ELDAR.CZ (NYMBURK, 1999–2026)",
        " Komunitní Linuxový uzel (Hade · Klokánek · Picard) a 11. rok projektu Nebezpečná kniha",
        "FIG-W46-04"
    )
    # Central server node
    d.rectangle([330, 95, 630, 195], fill=40, outline=20, width=3)
    d.text((350, 108), "SERVER ELDAR.CZ (Est. 1999)", fill=235, font=f_b14)
    d.text((350, 134), "Linux bare-metal v chodbě paneláku", fill=215, font=f_r11)
    d.text((350, 154), "Správci: Hade, Klokánek (K. L. Barvitius), Picard", fill=215, font=f_r11)
    d.text((350, 172), "0 Kč grantů · 0 reklam · 27 let provozu", fill=235, font=f_b12)

    nodes = [
        (30, 240, "ARCHIV RÁDIA AKROPOLIS", "• 8 GB MP3 záznamů (1998–2005)\n• Pořad Jitro kouzelníků\n• Hovory s Bohuslavem Blažkem"),
        (350, 240, "PROJEKT KOUZELNÁZEMĚ", "• Mapa českých menhirů a megalitů\n• Zaniklé keltské svatyně a lomy\n• Terénní GPS a foto dokumentace"),
        (670, 240, "P2P VYHLEDÁVAČ YACY", "• Decentralizovaný index českého webu\n• Nezávislost na cenzuře Googlu\n• Lokální kovářství a komunitní weby"),
        (30, 390, "NEBEZPEČNÁ KNIHA (11. ROK)", "• Sběr rukopisů od r. 2015\n• Odmítnutí grantových komisí\n• Syrová paměť druhé kultury"),
        (350, 390, "LITERÁRNÍ ARCHIV ELDARU", "• Sci-fi, poezie, kyberpunk 90. let\n• Texty, které neprošly komercí\n• Čisté HTML bez trackerů"),
        (670, 390, "PARALELA S OBSERVATOŘÍ", "• Vlastní železo (boxC / t520)\n• Odmítnutí pronajatých cloudů\n• Trvalá kontinuita paměti")
    ]
    for nx, ny, ntitle, nbody in nodes:
        d.line([480, 195, nx + 130, ny], fill=60, width=2)
        d.rectangle([nx, ny, nx + 260, ny + 120], fill=245, outline=30, width=2)
        d.rectangle([nx, ny, nx + 260, ny + 28], fill=60)
        d.text((nx + 10, ny + 6), ntitle, fill=235, font=f_b12)
        for li, line in enumerate(nbody.split("\n")):
            d.text((nx + 10, ny + 36 + li * 22), line, fill=30, font=f_r11)
    save_plate(img, "art04_eldar_topology.png")

    # 5. Article 05: NYC Stock Crash & Speculators
    img, d = new_plate(
        "WALL STREET 2026: PRASKNUTÍ SPEKULATIVNÍ AI BUBLINY VS. REÁLNÁ EKONOMIKA",
        "Index papírové kapitalizace (P/E > 45x) oproti fyzické výrobě energie a průmyslu",
        "FIG-W46-05"
    )
    # Axes
    ox, oy, gw, gh = 90, 440, 810, 320
    d.rectangle([ox, oy - gh, ox + gw, oy], fill=248, outline=30, width=2)
    for i in range(1, 5):
        yy = oy - i * (gh // 4)
        d.line([ox, yy, ox + gw, yy], fill=190, width=1)
        d.text((25, yy - 8), f"{i*100} idx", fill=40, font=f_r11)

    # Real economy steady line
    pts_real = [(ox + int(i * gw / 20), oy - 85 - int(i * 1.2)) for i in range(21)]
    d.line(pts_real, fill=80, width=3)
    d.text((ox + 20, oy - 112), "Fyzická ekonomika (50 Hz síť, strojírenství, potraviny) — stabilní metabolická základna", fill=50, font=f_b12)

    # Speculative bubble & crash curve
    heights = [85, 95, 110, 130, 155, 185, 220, 255, 285, 305, 310, 290, 210, 145, 115, 128, 95, 80, 75, 72, 70]
    pts_spec = [(ox + int(i * gw / 20), oy - h) for i, h in enumerate(heights)]
    d.line(pts_spec, fill=20, width=4)
    for x, y in pts_spec:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=20)

    d.text((ox + 280, oy - 308), "VRCHOL AI HYSTERIE (P/E 48x)", fill=20, font=f_b12)
    d.text((ox + 490, oy - 230), "MARGIN CALL CASCADE\n& ALGORITMICKÝ VÝPRODEJ\n(-18.4 % za 72 hodin)", fill=20, font=f_b12)

    years = ["2022", "2023", "2024", "2025", "Q1/26", "Q2/26", "Q3/26", "LISTOPAD 2026 (KRACH)"]
    for i, ystr in enumerate(years):
        xx = ox + int(i * gw / (len(years) - 1))
        d.line([xx, oy, xx, oy + 6], fill=30, width=2)
        d.text((xx - 25, oy + 10), ystr, fill=30, font=f_b12)

    d.rectangle([30, 475, W - 30, 520], fill=40)
    d.text((45, 488), "ZÁKON SPEKULACE: Papírové biliony v cloudu shoří za jedno odpoledne; kus litiny a vlastní pole zůstávají.", fill=235, font=f_b12)
    save_plate(img, "art05_nyse_crash_chart.png")

    # 6. Article 06: Vyškov polite thieves & court blotter
    img, d = new_plate(
        "SOUDNÍČEK TÝDNE: PROTOKOL O SLUŠNÝCH ZLODĚJÍCH VE VYŠKOVĚ",
        "Rekonstrukce nočního vloupání, morálního obratu a vrácení lupu s omluvným dopisem",
        "FIG-W46-06"
    )
    steps = [
        ("FAZE 1: 01:40 CET", "VLOUPÁNÍ DO DÍLNY", "Vypáčený visací zámek FAB\nna zahradní chatce ve Vyškově.\nOdcizena vrtačka Narex,\nbaterie a sada gola klíčů."),
        ("FAZE 2: 03:15 CET", "NÁLEZ ZÁPISNÍKU", "Zloději v brašně objevují\nručně psaný deník důchodce\no stavbě dřevěného houpacího\nkoně pro vnučku."),
        ("FAZE 3: 04:50 CET", "NÁVRAT NA MÍSTO ČINU", "Pachatelé se vracejí před\nrozedněním, skládají nářadí\nzpět na ponk a přikládají\nnový zámek + 200 Kč."),
        ("FAZE 4: 07:00 CET", "OMLUVNÝ DOPIS", "„Pane majiteli, promiňte,\nnetušili jsme, že bereme\ndědkovi z dílny. Zámek jsme\nvyměnili, klíče máte v hrnku.“")
    ]
    for i, (t_str, st_title, st_body) in enumerate(steps):
        bx = 30 + i * 228
        d.rectangle([bx, 95, bx + 216, 355], fill=245, outline=30, width=2)
        d.rectangle([bx, 95, bx + 216, 145], fill=45)
        d.text((bx + 10, 102), t_str, fill=200, font=f_r11)
        d.text((bx + 10, 120), st_title, fill=235, font=f_b12)
        for li, line in enumerate(st_body.split("\n")):
            d.text((bx + 10, 160 + li * 22), line, fill=30, font=f_r13)

    d.rectangle([30, 380, W - 30, 510], fill=230, outline=30, width=2)
    d.text((45, 392), "SROVNÁNÍ MORÁLNÍ INTEGRITY V ČESKÉ KOTLINĚ (LISTOPAD 2026):", fill=30, font=f_b14)
    d.text((45, 422), "• Vyškovský zloděj s páčidlem:   Stydí se vzít důchodci vrtačku Narex -> vrací lup + přidává 200 Kč na zámek.", fill=30, font=f_b12)
    d.text((45, 450), "• Nadnárodní obchodní řetězec:   Prodává seniorům máslo s falešnou 40% slevou -> inkasuje miliardové dividendy bez studu.", fill=30, font=f_b12)
    d.text((45, 478), "Klasifikace: Čapkovský kapsář stále žije; lidské svědomí se ještě úplně nerozpustilo v korporátním PR.", fill=60, font=f_r11)
    save_plate(img, "art06_soudnicky_vyskov.png")

    # 7. Article 07: Bob Dylan at Pope Leo XIV in Vatican (Nov 4, 2026)
    img, d = new_plate(
        "APOŠTOLSKÝ PALÁC, 4. LISTOPADU 2026: BOB DYLAN U PAPEŽE LVA XIV.",
        "Dva muži ze Středozápadu: černá kapuce a Letopisy proti bílé klerice, růženci a citátu „Go Away You Bomb“",
        "FIG-W46-07"
    )
    # Left node: Bob Dylan (Robert Allen Zimmerman, Hibbing, Minnesota)
    d.rectangle([30, 95, 315, 340], fill=245, outline=30, width=2)
    d.rectangle([30, 95, 315, 128], fill=30)
    d.text((42, 104), "BOB DYLAN (85 LET, MINNESOTA)", fill=235, font=f_b12)
    d.text((42, 140), "• Obč. jm.: Robert Allen Zimmerman", fill=30, font=f_r11)
    d.text((42, 160), "• Hibbing, Minnesota (Středozápad)", fill=30, font=f_r11)
    d.text((42, 184), "• Oděv v Apoštolském paláci:", fill=30, font=f_b12)
    d.text((42, 204), "  černý kabát, černé rukavice,", fill=30, font=f_r11)
    d.text((42, 224), "  černá kapuce vytažená do čela", fill=30, font=f_r11)
    d.text((42, 250), "• Dar papeži:", fill=30, font=f_b12)
    d.text((42, 270), "  podepsané paměti Chronicles:", fill=30, font=f_r11)
    d.text((42, 290), "  Volume One (Letopisy)", fill=30, font=f_r11)

    # Center node: Pope Leo XIV (Robert Francis Prevost, Chicago, Illinois)
    d.rectangle([340, 95, 625, 340], fill=245, outline=30, width=3)
    d.rectangle([340, 95, 625, 128], fill=30)
    d.text((352, 104), "PAPEŽ LEV XIV. (71 LET, CHICAGO)", fill=235, font=f_b12)
    d.text((352, 140), "• Obč. jm.: Robert Francis Prevost", fill=30, font=f_r11)
    d.text((352, 160), "• 1. americký papež (zvolen 8. 5. 2025)", fill=30, font=f_r11)
    d.text((352, 184), "• Dar Dylanovi:", fill=30, font=f_b12)
    d.text((352, 204), "  požehnaný papežský růženec", fill=30, font=f_r11)
    d.text((352, 230), "• Červenec 2026 (kniha o míru):", fill=30, font=f_b12)
    d.text((352, 250), "  citoval Dylanův nevydaný text", fill=30, font=f_r11)
    d.text((352, 270), "  „Go Away You Bomb“ (1963):", fill=30, font=f_r11)
    d.text((352, 290), "  „I hate a bomb that destroys...“", fill=30, font=f_r11)

    # Right node: 29-year historical arc (1997 -> 2026)
    d.rectangle([650, 95, W - 30, 340], fill=245, outline=30, width=2)
    d.rectangle([650, 95, W - 30, 128], fill=65)
    d.text((662, 104), "OBLOUK 29 LET (1997 -> 2026)", fill=235, font=f_b12)
    d.text((662, 140), "• 27. 9. 1997 (Bologna):", fill=30, font=f_b12)
    d.text((662, 160), "  Jan Pavel II. & 300 000 mladých", fill=30, font=f_r11)
    d.text((662, 180), "  (Blowin' in the Wind = dech Ducha)", fill=30, font=f_r11)
    d.text((662, 204), "• Kardinál J. Ratzinger (1997):", fill=30, font=f_b12)
    d.text((662, 224), "  skepse vůči „popovému prorokovi“", fill=30, font=f_r11)
    d.text((662, 250), "• 4. 11. 2026 (Vatikán):", fill=30, font=f_b12)
    d.text((662, 270), "  tiché smíření dvou Robertů", fill=30, font=f_r11)
    d.text((662, 290), "  v knihovně Apoštolského paláce", fill=30, font=f_r11)

    # Timeline & acoustic wave at bottom
    d.rectangle([30, 365, W - 30, 510], fill=240, outline=30, width=2)
    d.text((45, 375), "HISTORICKÁ OSA SETKÁNÍ (1963 „GO AWAY YOU BOMB“ -> 1997 BOLOGNA -> 4. 11. 2026 VATIKÁN):", fill=30, font=f_b12)
    wave_pts = []
    for x in range(45, W - 45, 2):
        t = (x - 45) / 35.0
        amp = 32 * math.sin(t * 2.3) * math.cos(t * 0.45)
        wave_pts.append((x, int(450 + amp)))
    d.line(wave_pts, fill=30, width=2)
    save_plate(img, "art07_bologna_1997.png")

    # 8. Article 08: Supermarket discount cartel (Lidl, Albert, Penny)
    img, d = new_plate(
        "MECHANISMUS CENOVÉ PILOVÉ VLNY A OLIGOPOLU ŘETĚZCŮ (LIDL · ALBERT · PENNY)",
        "Umělé navýšení referenční ceny před „akcí“ a digitální klec věrnostních aplikací",
        "FIG-W46-08"
    )
    ox, oy, gw, gh = 90, 410, 540, 290
    d.rectangle([ox, oy - gh, ox + gw, oy], fill=248, outline=30, width=2)
    # Real cost line
    d.line([(ox, oy - 70), (ox + gw, oy - 70)], fill=80, width=2)
    d.text((ox + 10, oy - 65), "Výkupní cena od českého zemědělce / pekárny (~28 Kč)", fill=60, font=f_r11)
    # Normal fair retail line
    d.line([(ox, oy - 120), (ox + gw, oy - 120)], fill=50, width=2)
    d.text((ox + 10, oy - 140), "Reálná běžná tržní cena (~42 Kč)", fill=40, font=f_b12)

    # Sawtooth cartel price curve
    saw = [
        (ox, oy - 125),
        (ox + 90, oy - 125),
        (ox + 95, oy - 255),   # Spike to artificial "original price" 69.90 Kč
        (ox + 210, oy - 255),
        (ox + 215, oy - 135),  # "MEGA AKCE -36% s aplikací" (44.90 Kč - still higher than 42 Kč!)
        (ox + 330, oy - 135),
        (ox + 335, oy - 265),  # Spike again
        (ox + 440, oy - 265),
        (ox + 445, oy - 135),
        (ox + gw, oy - 135)
    ]
    d.line(saw, fill=20, width=4)
    d.text((ox + 100, oy - 278), "Falešná „původní cena“: 69,90 Kč (+66 %)", fill=20, font=f_b12)
    d.text((ox + 218, oy - 160), "„AKCE -36 % S APLIKACÍ“: 44,90 Kč", fill=20, font=f_b12)

    # Right panel: App surveillance cage
    d.rectangle([655, 120, W - 30, 410], fill=40, outline=20, width=2)
    d.text((670, 132), "DIGITÁLNÍ KLEC APLIKACE", fill=235, font=f_b14)
    d.text((670, 162), "(Lidl Plus / Můj Albert):", fill=200, font=f_r11)
    d.text((670, 194), "1. Dvojí ceny u regálu:", fill=235, font=f_b12)
    d.text((670, 214), "   Pokuta +40 % pro lidi", fill=215, font=f_r11)
    d.text((670, 232), "   bez chytrého telefonu.", fill=215, font=f_r11)
    d.text((670, 262), "2. Sběr behaviorálních dat:", fill=235, font=f_b12)
    d.text((670, 282), "   Čas nákupu, koš, geolokace", fill=215, font=f_r11)
    d.text((670, 300), "   a individuální cenová", fill=215, font=f_r11)
    d.text((670, 318), "   elasticita zákazníka.", fill=215, font=f_r11)
    d.text((670, 350), "3. Řešení:", fill=235, font=f_b12)
    d.text((670, 370), "   Hotovost + nákup přímo", fill=215, font=f_r11)
    d.text((670, 388), "   od sedláka a pekaře.", fill=215, font=f_r11)

    d.rectangle([30, 435, W - 30, 510], fill=230, outline=30, width=2)
    d.text((45, 448), "ZJIŠTĚNÍ: 78 % potravin v ČR se prodává v umělých „slevových akcích“ synchronizovaných mezi 3 řetězci.", fill=30, font=f_b12)
    d.text((45, 476), "Zákazník v domnělé slevě platí více než v běžném prodeji u nezávislého výrobce a ještě odevzdává telemetrii.", fill=50, font=f_r11)
    save_plate(img, "art08_slevovy_kartel_graf.png")

    # 10. Article 10: Gasoline prices 2026-2027 chart
    img, d = new_plate(
        "ROČNÍ KŘIVKA CEN POHONNÝCH HMOT V ČR (2026) A PREDIKČNÍ PÁSMO 2027",
        "Natural 95 / Nafta (Kč/l), vliv Blízkého východu, marže rafinerií a emisní povolenky ETS2",
        "FIG-W46-10"
    )
    ox, oy, gw, gh = 85, 420, 825, 300
    d.rectangle([ox, oy - gh, ox + gw, oy], fill=248, outline=30, width=2)
    # Y axis labels: 32 to 48 Kč/l
    for p_val in [34, 36, 38, 40, 42, 44, 46]:
        yy = oy - int((p_val - 32) * (gh / 16.0))
        d.line([ox, yy, ox + gw, yy], fill=195, width=1)
        d.text((25, yy - 8), f"{p_val} Kč/l", fill=30, font=f_b12)

    # Vertical divider between 2026 (measured) and 2027 (prediction)
    split_x = ox + int(gw * 0.58)
    d.line([split_x, oy - gh, split_x, oy], fill=40, width=2)
    d.text((ox + 15, oy - gh + 10), "2026: NAMĚŘENÁ REALITA (ČSÚ / CCS)", fill=30, font=f_b12)
    d.text((split_x + 15, oy - gh + 10), "2027: PREDIKCE (ETS2 + HORMUZ RIZIKO)", fill=30, font=f_b12)

    # Measured 2026 curve + 2027 base & stress scenarios
    prices_base = [36.2, 36.8, 37.9, 39.4, 38.8, 40.1, 40.6, 39.2, 37.5, 36.9, 37.4, 37.8,
                   39.5, 40.2, 41.0, 41.8, 42.4, 41.9, 42.5, 43.1]
    prices_high = prices_base[:12] + [41.2, 42.8, 44.5, 45.8, 46.4, 45.9, 46.5, 47.2]
    pts_b = [(ox + int(i * gw / (len(prices_base) - 1)), oy - int((v - 32) * (gh / 16.0))) for i, v in enumerate(prices_base)]
    pts_h = [(ox + int(i * gw / (len(prices_high) - 1)), oy - int((v - 32) * (gh / 16.0))) for i, v in enumerate(prices_high)]

    d.line(pts_h[11:], fill=90, width=2)
    d.line(pts_b, fill=20, width=4)
    for x, y in pts_b:
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=20)

    d.text((split_x + 120, oy - int((46.4 - 32) * (gh / 16.0)) - 22), "Krizový scénář (Hormuz + ETS2): 46.50 Kč/l", fill=40, font=f_b12)
    d.text((split_x + 120, oy - int((42.4 - 32) * (gh / 16.0)) + 10), "Základní predikce 2027: 41.50–43.00 Kč/l", fill=20, font=f_b12)

    months = ["I/26", "III/26", "V/26", "VII/26", "IX/26", "XI/26", "I/27", "III/27", "V/27", "VII/27", "IX/27"]
    for i, mstr in enumerate(months):
        xx = ox + int(i * gw / (len(months) - 1))
        d.text((xx - 18, oy + 8), mstr, fill=30, font=f_r11)

    d.rectangle([30, 452, W - 30, 515], fill=230, outline=30, width=2)
    d.text((45, 462), "STRUKTURA CENY LITRU (37,50 Kč): Spotřební daň 12,84 Kč + DPH 6,50 Kč (stát bere 51,5 %) | Ropa + rafinerie: 18,16 Kč", fill=30, font=f_b12)
    d.text((45, 488), "Asymetrie („raketa a pírko“): Při růstu Brentu zdraží stojan do 24 h; při poklesu ropy drží marži týdny.", fill=50, font=f_r11)
    save_plate(img, "art10_benzin_2026_2027_graf.png")

    # 11. Article 11: Ruzyně bomb threats & Prague Chodov V411/V412 blackout
    img, d = new_plate(
        "ANATOMIE PRAŽSKÉHO BLACKOUTU A KRITICKÉ INFRASTRUKTURY METROPOLITNÍ SÍTĚ",
        "Kaskádový výpadek rozvodny 400/110 kV Chodov (vedení V411/V412) a bezpečnostní perimetr Letiště Ruzyně",
        "FIG-W46-11"
    )
    # Top flow: 400kV -> Chodov -> Prague 110kV -> Metro/Trams/Hospitals
    chain = [
        (30, 105, "NADŘAZENÁ SÍŤ 400 kV", "Vedení V411 / V412 (ČEPS)\nPřetížení tranzitním tokem\nsever–jih + tepelná dilatace"),
        (265, 105, "ROZVODNA CHODOV", "400/110 kV transformátory\nZásah distančních ochran\nOdpojení uzlu v < 120 ms"),
        (500, 105, "PRAŽSKÝ OKRUH 110 kV", "Ztráta napájení Jih, Střed,\nVinohrady, Žižkov, Pankrác\n250 000 odběrných míst"),
        (735, 105, "SEKUNDÁRNÍ KOLAPS", "Zastavení metra A/B/C,\ntramvajové trakce 600V DC,\nvýpadky vodárenských čerpadel")
    ]
    for i, (bx, by, bt, bb) in enumerate(chain):
        d.rectangle([bx, by, bx + 200, by + 135], fill=245, outline=30, width=2)
        d.rectangle([bx, by, bx + 200, by + 30], fill=40)
        d.text((bx + 8, by + 7), bt, fill=235, font=f_b12)
        for li, line in enumerate(bb.split("\n")):
            d.text((bx + 8, by + 38 + li * 20), line, fill=30, font=f_r11)
        if i < 3:
            d.line([bx + 200, by + 65, bx + 235, by + 65], fill=20, width=4)

    # Bottom: Ruzyně airport vs Offline-first resilience
    d.rectangle([30, 265, 470, 510], fill=245, outline=30, width=2)
    d.text((45, 278), "VEKTOR 1: ASYMETRICKÁ PARALÝZA LETIŠTĚ RUZYNĚ", fill=30, font=f_b14)
    d.text((45, 308), "• 1 anonymní e-mail / telefonát přes Tor/VoIP (náklad: 0 Kč)", fill=30, font=f_r13)
    d.text((45, 334), "• Aktivace protokolu IZS, pyrotechnické kontroly terminálů", fill=30, font=f_r13)
    d.text((45, 360), "• Odklon letů, evakuace tisíců cestujících, škody v desítkách mil.", fill=30, font=f_r13)
    d.text((45, 396), "Poučení: Centralizovaný just-in-time uzel nemá toleranci k šumu.", fill=50, font=f_b12)

    d.rectangle([490, 265, W - 30, 510], fill=245, outline=30, width=2)
    d.text((505, 278), "VEKTOR 2: OSTROVNÍ ODOLNOST OBSERVATOŘE", fill=30, font=f_b14)
    d.text((505, 308), "• Notebook ThinkPad t520 + 9článková Li-Ion baterie + 12V LiFePO4", fill=30, font=f_r13)
    d.text((505, 334), "• Lokální repozitáře na boxC, komunikace přes paketové rádio", fill=30, font=f_r13)
    d.text((505, 360), "• Když zhasne Chodov i cloudové platební terminály, podkroví běží", fill=30, font=f_r13)
    d.text((505, 396), "Poučení: Co neběží na baterii a v čistém textu, není v krizi tvoje.", fill=30, font=f_b12)
    save_plate(img, "art11_blackout_chodov_schema.png")

    # 12. Article 12: Morning 50Hz sonification waveform
    img, d = new_plate(
        "AKUSTICKÁ TELEMETRIE RANNÍHO PROBOUZENÍ SÍTĚ ENTSO-E (03:30 – 06:30 CET)",
        "Pokles frekvence 50 Hz při ranním náběhu pekáren, tepláren a tramvajové trakce + exponenciální syntéza v SuperCollideru",
        "FIG-W46-12"
    )
    ox, oy, gw, gh = 95, 390, 815, 270
    d.rectangle([ox, oy - gh, ox + gw, oy], fill=248, outline=30, width=2)
    # Frequency lines: 50.020, 50.000, 49.980, 49.960, 49.940 Hz
    freqs = [(50.020, "50.020 Hz"), (50.000, "50.000 Hz (NOMINÁL)"), (49.980, "49.980 Hz"), (49.960, "49.960 Hz"), (49.940, "49.940 Hz (RANNÍ RÁZ)")]
    for fv, flabel in freqs:
        yy = oy - int((fv - 49.930) / 0.100 * gh)
        d.line([ox, yy, ox + gw, yy], fill=80 if fv == 50.0 else 195, width=2 if fv == 50.0 else 1)
        d.text((16, yy - 7), flabel[:9], fill=30, font=f_b12 if fv in (50.0, 49.940) else f_r11)

    # Generate realistic 03:30 -> 06:30 frequency trace
    trace = []
    for i in range(181):
        # i=0 is 03:30, i=90 is 05:00, i=120 is 05:30 (deep dip), i=180 is 06:30
        if i < 75:
            f = 50.004 + 0.004 * math.sin(i * 0.25)
        elif i < 125:
            dip = (i - 75) / 50.0
            f = 50.004 - 0.062 * (math.sin(dip * math.pi * 0.85) ** 1.6) + 0.003 * math.cos(i * 0.6)
        else:
            rec = (i - 125) / 55.0
            f = 49.952 + 0.042 * rec + 0.004 * math.sin(i * 0.4)
        xx = ox + int(i * gw / 180.0)
        yy = oy - int((f - 49.930) / 0.100 * gh)
        trace.append((xx, yy))
    d.line(trace, fill=20, width=3)

    d.text((ox + 30, oy - 220), "03:30–04:45: Noční klid sítě (~50.005 Hz)\nTichý sub-basový dron v /dev/shm/grid50.json", fill=40, font=f_r11)
    d.text((ox + 410, oy - 65), "05:15–05:45: RANNÍ ZÁTĚŽOVÝ RÁZ (49.942 Hz, Δ = -58 mHz)\nExponenciální nárůst vyšších harmonických v scsynth!", fill=20, font=f_b12)

    times = ["03:30", "04:00", "04:30", "05:00 (Pekárny & Tramvaje)", "05:30", "06:00 (Primární regulace)", "06:30"]
    for i, tstr in enumerate(times):
        xx = ox + int(i * gw / (len(times) - 1))
        d.text((xx - 20, oy + 8), tstr, fill=30, font=f_b12)

    d.rectangle([30, 430, W - 30, 512], fill=40)
    d.text((45, 442), "SYNTEZÁTOR OBSERVATOŘE: stress = exp(|f - 50.000| * k)  ──>  Při 49.942 Hz rozezní kovové FM alikvóty celé podkroví.", fill=235, font=f_b12)
    d.text((45, 472), "Sluch rozpozná mikroskopickou nerovnováhu kontinentální soustavy dříve než číselník na rozvodně.", fill=205, font=f_r11)
    save_plate(img, "art12_grid50_rano_waveform.png")

    # 13. Article 13: Markov chains Presidential Speech (2014 vs 2026)
    img, d = new_plate(
        "ONE-BUTTON PRESIDENTIAL SPEECH (2014): STAVOVÝ AUTOMAT MARKOVOVA ŘETĚZCE",
        "Přechodová matice P(w_{n+1} | w_n) generující syntakticky dokonalé státnické fráze s nulovým obsahem",
        "FIG-W46-13"
    )
    # Markov transition nodes
    m_nodes = [
        (45, 130, "[STAV: \"Občané,\"]"),
        (295, 95, "[\"pravda a láska\"]"),
        (295, 195, "[\"zodpovědná rozvaha\"]"),
        (575, 95, "[\"musí zvítězit\"]"),
        (575, 195, "[\"vyžaduje odvahu\"]"),
        (780, 145, "[\"nad lží.\"]")
    ]
    edges = [
        (0, 1, "p = 0.45"), (0, 2, "p = 0.55"),
        (1, 3, "p = 0.70"), (1, 4, "p = 0.30"),
        (2, 3, "p = 0.35"), (2, 4, "p = 0.65"),
        (3, 5, "p = 0.80"), (4, 5, "p = 0.90")
    ]
    for n1, n2, plabel in edges:
        x1, y1, _ = m_nodes[n1]
        x2, y2, _ = m_nodes[n2]
        d.line([x1 + 145, y1 + 22, x2, y2 + 22], fill=50, width=2)
        mx, my = (x1 + 145 + x2) // 2 - 20, (y1 + y2) // 2 + 5
        d.text((mx, my), plabel, fill=30, font=f_b12)

    for nx, ny, nlabel in m_nodes:
        d.rectangle([nx, ny, nx + 155, ny + 44], fill=245, outline=30, width=2)
        d.text((nx + 8, ny + 13), nlabel, fill=30, font=f_b12)

    # Comparison 2014 vs 2026
    d.rectangle([30, 275, 465, 510], fill=245, outline=30, width=2)
    d.rectangle([30, 275, 465, 308], fill=45)
    d.text((42, 284), "ROK 2014: PROCESSING SKICA (40 ŘÁDKŮ KÓDU)", fill=235, font=f_b12)
    d.text((42, 322), "• Vstup: Korpus novoročních projevů prezidentů", fill=30, font=f_r13)
    d.text((42, 348), "• Algoritmus: 1. řád Markovova řetězce (HashMap)", fill=30, font=f_r13)
    d.text((42, 374), "• Spotřeba: 0.5 W na starém CPU, 0 Kč rozpočet", fill=30, font=f_r13)
    d.text((42, 405), "• Reakce publika v r. 2014:", fill=30, font=f_b12)
    d.text((42, 428), "  Upřímný smích nad prázdnotou politického jazyka,", fill=30, font=f_r11)
    d.text((42, 448), "  který lze nahradit hodem statistickou kostkou.", fill=30, font=f_r11)

    d.rectangle([495, 275, W - 30, 510], fill=245, outline=30, width=2)
    d.rectangle([495, 275, W - 30, 308], fill=45)
    d.text((507, 284), "ROK 2026: KORPORÁTNÍ LLM HYSTERIE", fill=235, font=f_b12)
    d.text((507, 322), "• Princip: Stejný podmíněný pravděpodobnostní odhad", fill=30, font=f_r13)
    d.text((507, 348), "  následujícího tokenu P(t_k | t_1..t_{k-1})", fill=30, font=f_r13)
    d.text((507, 374), "• Spotřeba: Gigawattové datacentrum + miliardy USD", fill=30, font=f_r13)
    d.text((507, 405), "• Reakce korporátního světa v r. 2026:", fill=30, font=f_b12)
    d.text((507, 428), "  Náboženské uctívání syntaktické iluze, propouštění", fill=30, font=f_r11)
    d.text((507, 448), "  lidí a zaměňování statistického průměru za myšlení.", fill=30, font=f_r11)
    save_plate(img, "art13_markov_chain_matrix.png")

    # 14. Article 14: 900 contracts in 1 click (IAB TCF v2.2)
    img, d = new_plate(
        "ANATOMIE JEDNOHO KLIKNUTÍ: KASKÁDA 900 SMLUV A 148 AD-TECH DODAVATELŮ",
        "Jak tlačítko „Souhlasím se vším“ v liště IAB TCF v2.2 za 50 ms rozprodá digitální identitu v RTB aukci",
        "FIG-W46-14"
    )
    # Left: User click
    d.rectangle([30, 165, 235, 315], fill=40, outline=20, width=2)
    d.text((42, 180), "1 KLIK UŽIVATELE", fill=235, font=f_b14)
    d.text((42, 210), "[ Souhlasím se vším ]", fill=235, font=f_b12)
    d.text((42, 242), "Čas čtení: 0.8 s", fill=210, font=f_r11)
    d.text((42, 262), "Skutečný rozsah textu:", fill=210, font=f_r11)
    d.text((42, 282), "~420 normostran práv", fill=235, font=f_b12)

    # Middle: TC String
    d.rectangle([285, 145, 535, 335], fill=245, outline=30, width=2)
    d.rectangle([285, 145, 535, 178], fill=55)
    d.text((295, 154), "IAB TCF v2.2 TC STRING", fill=235, font=f_b12)
    d.text((295, 190), "CPzHq4APzHq4AAHABBENArCg...", fill=30, font=f_b12)
    d.text((295, 218), "• Rozsudek SD EU C-604/22:", fill=30, font=f_b12)
    d.text((295, 238), "  TC String JE osobní údaj!", fill=30, font=f_r11)
    d.text((295, 264), "• 11 účelů zpracování", fill=30, font=f_r11)
    d.text((295, 284), "• 6 právních rámců", fill=30, font=f_r11)
    d.text((295, 304), "• 148 TCF Vendorů", fill=30, font=f_b12)

    d.line([235, 240, 285, 240], fill=20, width=4)

    # Right: Fan-out to 900 contracts
    vendors = [
        "RTB Broker #001..#030 (USA / Delaware) — 180 smluv",
        "Data Management #031..#060 (Irsko / UK) — 180 smluv",
        "Cross-Device Graph #061..#090 (Singapur) — 180 smluv",
        "Geolokační profilování #091..#120 — 180 smluv",
        "Fingerprinting & Retargeting #121..#148 — 180 smluv"
    ]
    for i, vtxt in enumerate(vendors):
        vy = 95 + i * 62
        d.line([535, 240, 595, vy + 22], fill=40, width=2)
        d.rectangle([595, vy, W - 30, vy + 46], fill=245, outline=30, width=2)
        d.text((607, vy + 14), vtxt, fill=30, font=f_b12)

    d.rectangle([30, 415, W - 30, 512], fill=230, outline=30, width=2)
    d.text((45, 427), "MATEMATIKA PODVODU: 148 dodavatelů × ~6 smluvních rámců = ~900 právních vztahů uzavřených za 0.8 sekundy.", fill=30, font=f_b12)
    d.text((45, 455), "Obrana flotily: DNS sinkhole na boxC + uBlock Origin + odmítnutí TCF skriptů na síťové vrstvě.", fill=30, font=f_b12)
    d.text((45, 481), "Skutečný souhlas vyžaduje svobodnou vůli a informovanost, nikoliv kognitivní vyčerpání z 200 přepínačů.", fill=50, font=f_r11)
    save_plate(img, "art14_tcf_consent_fanout.png")

    # 15. Article 15: WantToCry Ransomware on Dell in DMZ & Linux Rescue
    img, d = new_plate(
        "FORENZNÍ ANATOMIE NOČNÍHO ÚTOKU WANT-TO-CRY A ZÁCHRANA DAT DELLU",
        "Zneužití portu TCP 445 (SMBv1 EternalBlue) v DMZ routeru a záchrana nezašifrovaných bloků přes Debian Live USB",
        "FIG-W46-15"
    )
    # Attack vector top row
    atk = [
        (30, 95, "1. CHYBA TOPOLOGIE (DMZ)", "Stanice Dell (Windows)\nvystavena v DMZ routeru\npřímo do veřejného internetu."),
        (265, 95, "2. PORT 445 (SMBv1)", "Automatický botnet skener\nodhaluje otevřený TCP 445\na posílá exploit EternalBlue."),
        (500, 95, "3. RANSOMWARE PAYLOAD", "Spuštění WantToCry:\nzašifrování prvních 4096 B\nsouborů + přípona .WantToCry."),
        (735, 95, "4. OKAMŽITÉ ODPOJENÍ", "Vytržení napájecího kabelu\nv 02:14 CET zastavuje proces\nuprostřed diskového stromu!")
    ]
    for i, (bx, by, bt, bb) in enumerate(atk):
        d.rectangle([bx, by, bx + 200, by + 130], fill=245, outline=30, width=2)
        d.rectangle([bx, by, bx + 200, by + 28], fill=40)
        d.text((bx + 8, by + 6), bt, fill=235, font=f_b12)
        for li, line in enumerate(bb.split("\n")):
            d.text((bx + 8, by + 36 + li * 20), line, fill=30, font=f_r11)
        if i < 3:
            d.line([bx + 200, by + 65, bx + 235, by + 65], fill=20, width=4)

    # Rescue operation bottom box
    d.rectangle([30, 250, W - 30, 510], fill=245, outline=30, width=2)
    d.rectangle([30, 250, W - 30, 284], fill=55)
    d.text((45, 259), "ZÁCHRANNÁ OPERACE Z THINKPADU T520 (DEBIAN 13 LIVE USB READ-ONLY MOUNT):", fill=235, font=f_b14)

    d.text((45, 300), "Struktura napadeného souboru (.WantToCry) vs. zachráněná data na NTFS oddílu:", fill=30, font=f_b12)
    # File byte diagram
    d.rectangle([45, 328, 305, 378], fill=40, outline=20, width=2)
    d.text((58, 345), "[0..4095 B]: AES/RSA Šifra", fill=235, font=f_b12)
    d.rectangle([305, 328, W - 45, 378], fill=225, outline=20, width=2)
    d.text((325, 345), "[4096 B .. EOF]: Původní nezašifrovaný datový proud (PCM audio, RAW bloky, texty)", fill=30, font=f_b12)

    d.text((45, 398), "• Krok 1: Nabootování čistého Debian 13 z USB flashky vytvořené na t520 (mount -o ro,noexec /dev/sda2 /mnt/dell)", fill=30, font=f_r13)
    d.text((45, 424), "• Krok 2: Kopie všech nedotčených adresářů (2009–2017) a vyříznutí nepoškozených payloadů na boxC:/mnt/kof17", fill=30, font=f_r13)
    d.text((45, 450), "• Krok 3: Zrušení DMZ na routeru Archer VR400, blokace SMB portů 135–139/445 a definitivní konec Windows v síti", fill=30, font=f_b12)
    d.text((45, 480), "Výsledek: 0 Kč zaplaceno vyděračům · Rodinný a zvukový archiv zachráněn na Linuxovém úložišti.", fill=50, font=f_b12)
    save_plate(img, "art15_wanttocry_dmz_forensics.png")

    print("All 13 bespoke W46 technical illustrations generated successfully.")

if __name__ == "__main__":
    build_all()

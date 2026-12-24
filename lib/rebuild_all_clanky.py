#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cleanly rebuilds all 16 standalone articles (00_perex + 01..15) in /home/kof/src/konzdat/clanky/:
- Assigns bespoke, content-accurate 1-bit technical illustrations (../../assets/...)
- Strips all leaked LaTeX tags from clanek.md, clanek.html, and clanek.txt
- Converts Markdown and LaTeX formatting into proper HTML tags in clanek.html
- Improves 2-column typesetting with a central vertical dividing line
- Recompiles clanek.pdf via XeLaTeX
"""

import os
import sys
import re
import glob
import subprocess
import html as html_mod

KONZDAT_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if KONZDAT_ROOT not in sys.path:
    sys.path.insert(0, KONZDAT_ROOT)

from lib.math_renderer import format_math_html, format_math_tex, SAFEFORMULA_LATEX_DEF
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")

ARTICLE_META = {
    "00_sedmidenni_kronika_flotily_a_metabolismus_casu": {
        "num": "PEREX",
        "title": "KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM",
        "subtitle": "Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny",
        "ill": "assets/plate_07_fleet_blueprint.png",
        "caption": "Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí, zvukovým mostem Axagon a přímou telemetrií bez korporátního cloudu."
    },
    "01_prazdne_znaky_a_steganografie_botu": {
        "num": "I",
        "title": "NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG",
        "subtitle": "Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti",
        "ill": "assets/art01_unicode_stego.png",
        "caption": "Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru."
    },
    "02_studentske_revoluce_statni_media": {
        "num": "II",
        "title": "STUDENTSKÉ ULICE, BITVA O VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE NEDĚLNÍ OBRAZOVKY",
        "subtitle": "Kavčí hory a Národní třída v listopadu 2026, paměť let 1968 a 1989, setrvačnost aparátu ANO a televizní rituál u rodičů",
        "ill": "assets/art02_vysilace_timeline.png",
        "caption": "Obr. 2: Vysílací věž na Kavčích horách vs. decentralizovaná P2P síťová topologie mladé generace (1968–1989–2026)."
    },
    "03_critical_engineering_manifesto_weise7": {
        "num": "III",
        "title": "MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA",
        "subtitle": "Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)",
        "ill": "assets/ce_logo_mono.png",
        "caption": "Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin)."
    },
    "04_zprava_z_eldaru_klokanek_nebezpecna_kniha": {
        "num": "IV",
        "title": "ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A ŠESTNÁCTÝ ROK NEBEZPEČNÉ KNIHY",
        "subtitle": "Kamera pro film Voda pro život ve Viole, Politika rozkladu na ČT a finální aktualizace Nebezpečné knihy Shaddacka a Klokánka",
        "ill": "assets/art04_eldar_topology.png",
        "caption": "Obr. 4: 16mm filmová cívka a otevřený samizdatový svazek – šestnáctý rok příprav Nebezpečné knihy Shaddacka a Klokánka na serveru Eldar.cz."
    },
    "05_pad_burzy_v_nyc_spekulanti": {
        "num": "V",
        "title": "PÁD BURZY V NEW YORKU: ŽIVÝ PŘENOS WALL STREET A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“",
        "subtitle": "Krvavá čísla na NYSE po prohře Donalda Trumpa, kaskádový výprodej komodit a nezlomná realita lidské práce",
        "ill": "assets/art05_nyse_crash_chart.png",
        "caption": "Obr. 5: Kaskádový pád indexů S&P 500 a NASDAQ na Wall Street oproti stabilnímu 50,000 Hz tepu fyzické sítě a pekařské pece."
    },
    "06_kuriozity_tydne_vyskov_zlodeji": {
        "num": "VI",
        "title": "SOUDNÍČKY A KURIOZITY TÝDNE: SLUŠNÍ ZLODĚJI VE VYŠKOVĚ A BIZAR ČESKÝCH ULIC",
        "subtitle": "Když lupiči poděkují policejní hlídce za přednost na přechodu a další panoptikální střípky z městských svodek",
        "ill": "assets/art06_soudnicky_vyskov.png",
        "caption": "Obr. 6: Noční přechod pro chodce ve Vyškově – slušní lupiči děkující neoznačené policejní hlídce za přednost."
    },
    "07_bob_dylan_u_papeze_bologna_1997": {
        "num": "VII",
        "title": "BOB DYLAN U PAPEŽE LVA XIV. VE VATIKÁNU (LISTOPAD 2026): DVA MUŽI ZE STŘEDOZÁPADU, ČERNÁ KAPUCE A STÍN BOLOGNĚ 1997",
        "subtitle": "Soukromá audience v Apoštolském paláci 4. listopadu 2026, růženec za Letopisy, protijaderný citát „Go Away You Bomb“ a devětadvacetiletý oblouk od Jana Pavla II.",
        "ill": "assets/art07_bologna_1997.png",
        "caption": "Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec)."
    },
    "08_slevovy_kartel_lidl_albert_penny": {
        "num": "VIII",
        "title": "SLEVOVÝ KARTEL ŘETĚZCŮ: LIDL, ALBERT, PENNY A DIGITÁLNÍ KLECE APLIKACÍ",
        "subtitle": "Algoritmická psychóza slevových letáků, umělé marže, sledování přes aplikace a obrana rodinným sešitem",
        "ill": "assets/art08_slevovy_kartel_graf.png",
        "caption": "Obr. 8: Třítýdenní kartelová rotace cen másla mezi řetězci Lidl, Albert a Penny Market a sledovací klec mobilních aplikací."
    },
    "09_kucharka_v_pascalu_heroutova_kamila": {
        "num": "IX",
        "title": "KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY",
        "subtitle": "Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu",
        "ill": "assets/plate_kucharka_kamila.png",
        "caption": "Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové."
    },
    "10_ceny_benzinu_rocni_graf_predikce_2027": {
        "num": "X",
        "title": "CENY BENZÍNU: ROČNÍ GEOPOLITICKÁ KŘIVKA, BLÍZKÝ VÝCHOD A PREDIKCE PRO ROK 2027",
        "subtitle": "Korelace cen Naturalu 95 s ropou Brent, ropovodem TAL-Plus a modelem zavedení emisních povolenek ETS 2",
        "ill": "assets/art10_benzin_2026_2027_graf.png",
        "caption": "Obr. 10: Roční cenová křivka benzínu Natural 95 (2025–2026), náběh ropovodu TAL-Plus a predikce pásma ETS 2 pro rok 2027."
    },
    "11_bombove_hrozby_ruzyne_a_prazsky_blackout": {
        "num": "XI",
        "title": "BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU",
        "subtitle": "Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli",
        "ill": "assets/art11_blackout_chodov_schema.png",
        "caption": "Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu."
    },
    "12_sonifikace_po_ranu_probouzeni_site": {
        "num": "XII",
        "title": "SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA",
        "subtitle": "Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál",
        "ill": "assets/art12_grid50_rano_waveform.png",
        "caption": "Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru."
    },
    "13_markovovy_retezce_prezidentsky_projev_a_legrace_roku_2014": {
        "num": "XIII",
        "title": "ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014",
        "subtitle": "O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z dadaistického gagu stalo stomiliardové korporátní náboženství",
        "ill": "assets/art13_markov_chain_matrix.png",
        "caption": "Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází."
    },
    "14_900_smluv_jednim_klikem_souhlas_s_podminkami_a_tcf": {
        "num": "XIV",
        "title": "900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU",
        "subtitle": "Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá",
        "ill": "assets/art14_tcf_consent_fanout.png",
        "caption": "Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB."
    },
    "15_anatomie_nocniho_utoku_ransomware_want_to_cry_a_zachrana_dellu": {
        "num": "XV",
        "title": "ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU",
        "subtitle": "Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13",
        "ill": "assets/art15_wanttocry_dmz_forensics.png",
        "caption": "Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live."
    },
    "16_slozitost_serveru_mezi_trema_uzly": {
        "num": "XVI",
        "title": "SLOŽITOST NA SERVERU MEZI TŘEMI UZLY: DRIFT KONFIGURACÍ, DEVĚT KOPIÍ JEDNOHO DOKUMENTU A POJISTKA V SSH",
        "subtitle": "Proč se tři počítače rozejdou za jediný týden: mrtvé adresy v /etc/hosts, aliasy mířící na telefon, devět kopií AGENTS.md, broadcast do mrtvé sítě Zyxelů a hodiny, které přepíšou rozpracovanou práci",
        "ill": "assets/art16_triple_node_config_drift.png",
        "caption": "Obr. 16: Tři uzly flotily, jejich adresy, devět kopií jednoho dokumentu a tři místa, kde se konfigurace rozchází."
    },
    "17_jak_bych_to_jeste_jen_nevzpomnel": {
        "num": "XVII",
        "title": "JAK BYCH TO JEŠTĚ JEN NEVZPOMNĚL: PALINDROMATICKÝ LINUX, REVERZIBILNÍ PROCESY A BABYLONSKÁ KNIHOVNA V RYTMU 1/36 DNE",
        "subtitle": "Co se stane s živým unixovým systémem při skoku o hodinu zpět nebo při plynulém chodu pozpátku: kauzální inverze v make, dekanová vlna 1.00.00 dh36, akustická předtucha v Račím kánonu a bijektivní procesy s nulovou entropií",
        "ill": "assets/art17_jak_bych_to_jeste_jen_nevzpomnel.png",
        "caption": "Obr. 17: Palindromatická dekanová vlna 1/36 dne (1.00.00 dh36 = 2400 s), bijektivní průchod šestibokou Babylonskou knihovnou a akustická inverze dozvuku (pre-echo) v bodě zrcadla."
    },
    "18_cvakani_v_podpeti_a_zachrana_kof17": {
        "num": "XVIII",
        "title": "ANATOMIE PODPĚTÍ: KDYŽ DISK ZTRATÍ PŮDU POD NOHAMA A HLAVY UVÍZNOU V TIKU",
        "subtitle": "O mechanickém strachu plotnového disku, třech desetinách voltu na tenkém USB kabelu, registru throttled=0x50000 v Raspberry Pi a tiché záchraně 916 gigabajtů paměti",
        "ill": "assets/plate_07_fleet_blueprint.png",
        "caption": "Obr. 18: Oscilogram napěťového propadu větve 5V při startovním proudu vřetene disku, detekce komparátoru hwmon1 a nouzové zaparkování magnetické hlavy."
    },
    "19_hlas_kasandry_a_diftongy_v_piperu": {
        "num": "XIX",
        "title": "ZROZENÍ KASANDRY: O JEDNIČKOVÝCH KÓDOVÝCH BODECH A FONETICE V KŘEMÍKU",
        "subtitle": "Proč neurální syntéza řeči padá na obyčejné dvojhlásce, jak funguje Piper ONNX na procesoru bez grafické karty, k čemu slouží difonové databáze MBROLA a proč Techné mluví v ženském rodě",
        "ill": "assets/plate_07_fleet_blueprint.png",
        "caption": "Obr. 19: Fonémový graf české řeči, mapování kódových bodů Unicode v architektuře Piper ONNX a akustická křivka syntézy Kasandra přes rozhraní PipeWire."
    },
    "20_pocitacove_uceni_na_bazine_a_prizrak_navi10": {
        "num": "XX",
        "title": "POČÍTAČOVÉ UČENÍ NA BAZINĚ: TRL, LORA A PŘÍZRAK ARCHITEKTURY NAVI 10",
        "subtitle": "O tom, jak jsme chtěli na vlastní grafické kartě trénovat jazykové modely, proč oficiální ROCm mlčí na čipu gfx1010, jak funguje SFTTrainer s desetinou paměti a kde končí hranice komerčního křemíku",
        "ill": "assets/plate_07_fleet_blueprint.png",
        "caption": "Obr. 20: Výpočetní graf Transformer Reinforcement Learning (TRL), matice nízkoúrovňové adaptace LoRA a architektura výpočetních jednotek AMD Navi 10 vs RDNA 2."
    },
    "21_mcp_bezpecnostni_perimetr_pro_huggingface": {
        "num": "XXI",
        "title": "MOST MEZI SVĚTY: NULOVĚ ZÁVISLÝ MCP SERVER PRO HUGGING FACE",
        "subtitle": "Jak postavit bezpečnostní bránu Model Context Protocol v čistém Pythonu se Server-Sent Events, která do světa pouští redakční doktríny a zdrojové texty, ale nepustí ani bajt soukromého klíče",
        "ill": "assets/art16_triple_node_config_drift.png",
        "caption": "Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom."
    },
    "22_lagrange_spirograph_a_depece_esa": {
        "num": "XXII",
        "title": "LAGRANGEŮV KINETICKÝ SPIROGRAF: MECHANICKÝ TEP SÍTĚ 50 HZ, ATMOSFÉRA A DEPEŠE PRO EVROPSKOU VESMÍRNOU AGENTURU",
        "subtitle": "O přeměně vertikálního V-plotru Drkota v astronomický orloj, racionální NURBS interpolaci, 100× dekanu a dopisu do řídicího střediska ESA v Darmstadtu",
        "ill": "assets/art22_lagrange_spirograph.png",
        "caption": "Obr. 22: Kontinuální kinetický spirograf o průměru 10 cm vykreslený na Drkotě s NURBS interpolací v taktu 100x dekanu (24 s/oběh). Vychylován 50Hz sítí, větrem, teplotou a trojtělesovými libračními body L1–L5."
    },
    "23_inspekce_zdravotnich_ukonu_bulovka": {
        "num": "XXIII",
        "title": "NOČNÍ PŘEPADOVÁ KONTROLA NA BULOVCE: ANATOMIE KÓDU 00999, AUDIT POJIŠŤOVEN A ANONYMNÍ ZPOVĚĎ LÉKAŘEK Z LIBNĚ",
        "subtitle": "O tom, co se stane, když revizní lékaři VZP a státní inspekce začnou porovnávat elektronické dekurzy s docházkovými pípačkami RFID na pavilonu 7, proč mladé sekundářky slouží 32 hodin v kuse a jak se virtuální body ze sazebníku mění v legální šikanu",
        "ill": "assets/art23_bulovka_inspekce.png",
        "caption": "Obr. 23: Srovnávací bilanční matice revizní zprávy VZP a Státního zdravotního dozoru: časové razítko příchodového terminálu RFID vs. signace dekurzů s kódy 00901, 00999 a 25211 na lůžkovém oddělení FN Bulovka."
    },
    "24_velka_mozaika_prelomu_kapital_pamet_a_gulas": {
        "num": "XXIV",
        "title": "VELKÁ MOZAIKA PŘELOMU: SÍLA BANK, RUSKÉ PETRODOLARY, REHABILITACE DŽUGAŠVILIHO, MICRO VS. MACRO A KOFŮV PĚTIHODINOVÝ GULÁŠ Z UZENÉHO JAZYKA",
        "subtitle": "Kritický rozbor politické moci bankovního kapitálu, 260 miliard eur v Euroclearu, otevírání a znovuzavírání archivů, rovnosti hlasů vs. elitářství a nedělním pomalém tažení uzeného jazyka s cibulí jedna ku jedné a smetanou",
        "ill": "assets/art24_global_mosaic_matrix.png",
        "caption": "Obr. 24: Srovnávací tripartitní matice: Bankovní hegemonie a Euroclear Brusel vs. Osa paměti (Jáchymov a archivy Memorialu) vs. Kofův litinový hrnec (pomalé 5hodinové tažení uzeného jazyka 1:1, micro vs. macro)."
    },
    "25_svodka_tisku_oresnik_kicad_a_maslove_inferno": {
        "num": "XXV",
        "title": "GLOBÁLNÍ SVODKA PŘELOMU: HYPERSONICKÝ OREŠNIK, KICAD APOLLO, MÁSLOVÉ INFERNO A CAMUSŮV COMBAT",
        "subtitle": "Panoramatický telegraf světových událostí: Od mezinárodních zatykačů v Haagu, kinetických hlavic v Dněpru a tajných archivů po 22 let svobodného FreeCADu, zloděje za novojičínským komínem a Gandalfovu útěchu v Kraji",
        "ill": "assets/art25_global_press_triptych.png",
        "caption": "Obr. 25: Globální triptych rozhraní: Hypersonická balistická trajektorie Orešniku vs. Obvodová deska Apolla v KiCadu vs. Sousedské hospodaření a klid v Kraji (49,998 Hz)."
    },
    "26_sanders_agi_apokalypsa_a_oligarchie_silicon_valley": {
        "num": "XXVI",
        "title": "APOKALYPSA PODLE BERNIEHO SANDERSE: KŘEMÍKOVÁ THEODICEA, BUNKRY V SILICON VALLEY A ABSURDITA HESLA »KONTAKTUJ SVÉHO SENÁTORA«",
        "subtitle": "Přelomové svědectví z amerického Senátu: Co se stane, když se senátor z Vermontu podívá do očí šéfům Big Techu stavícím umělého Boha za sedm bilionů dolarů, proč 3 nejbohatší lidé v USA vlastní víc než 165 milionů spoluobčanů a jak se z občanského odporu stal formulář s automatickou odpovědí generovanou tou samou neurální sítí",
        "ill": "assets/art26_sanders_agi_oligarchy.png",
        "caption": "Obr. 26: Tripartitní mocenský diagram AGI: Senátní pult Bernieho Sanderse (návrh 32hodinového týdne S.3832) vs. Křemíkový monolit Silicon Valley ($10T Capex a bunkry miliardářů) vs. Rozevírající se nůžky bohatství a bezradný formulář Form 404 »Kontaktuj svého senátora«."
    },
    "27_hitparada_pred_sto_lety_gramodesky_1926_charleston_a_selak": {
        "num": "XXVII",
        "title": "HITPARÁDA PŘED STO LETY: ŠELAKOVÉ ŠÍLENSTVÍ ROKU 1926, PÁLIVÝ CHARLESTON A ZVUKOVÁ REVOLUCE ELEKTRICKÉHO MIKROFONU",
        "subtitle": "Zpravodajský průzkum gramofonových salonů v Londýně, Paříži, Berlíně a na Václavském náměstí: Od hispánského megahitu Valencia přes step George Gershwina, intimní šepot nového kondenzátorového mikrofonu až po policejní varování před tancem Black Bottom a jehly za dvacet haléřů",
        "ill": "assets/art27_hitparada_gramodesky_1926.png",
        "caption": "Obr. 27: Šelaková gramofonová plotna 78 otáček za minutu (HMV B-5085 Jack Hylton: Valencia), těžká zvuková hlava s ocelovou jehlou a evropský žebříček prodejů podzimu 1926 pod patentem Western Electric."
    },
    "28_mise_v_pousti_2016_zbrojovka_brno_a_mystery_of_memory": {
        "num": "XXVIII",
        "title": "VÁLEČNÝ ŠROT V POUŠTI NOVÉHO MEXIKA, ZBROJOVKA BRNO A ZTRÁTA PAMĚTI: ZPRÁVA O MISI V SANTA FE ROKU 2016",
        "subtitle": "Jak Kryštof Pešek v červenci 2016 zachránil v bednách zapomenutý válečný stůl Friendly Fire, proč Woody Vašulka skládal umění z leteckého hliníku bombardérů B-52 a negativů plošných spojů, temný stín otce nuceně nasazeného ve Zbrojovce a existenciální paradox muže, který teoretizoval paměť strojů v okamžiku, kdy jeho vlastní biologická paměť začala tát",
        "ill": "assets/friendly_fire_16.png",
        "caption": "Obr. 28: Woody Vašulka: Table #3 (Friendly Fire), The Brotherhood (1998). Hliníkový stůl, pneumatické písty, padací clony, optické stolice a projekce armádního materiálu."
    },
    "29_prvni_snih_v_praze_26_listopadu_2026": {
        "num": "XXIX",
        "title": "PRVNÍ SNÍH V PRAZE: PATNÁCT DNÍ ZA SVATÝM MARTINEM, DEVĚTNAČTÁ HODINA A GENERÁTOR PRANOSTIK PRO 21. STOLETÍ",
        "subtitle": "Zápis o vločce, která 26. listopadu 2026 v sedm večer přistála na pražském chodníku, o koni s patnáctidenním zpožděním, o teplotě minus jedna a kmitočtu padesát celých jedenáct milliherzů a o generátoru v čistém C, který z čísla udělal větu.",
        "ill": "assets/art29_prvni_snih_20261126.png",
        "caption": "Obr. 29: První sníh na vinohradských střechách z okna podkroví, 26. 11. 2026 v 19:16 (1-bit Floyd-Steinberg Xerox, Syncthing DCIM)."
    },
    "30_prolomeni_riemannovy_hypotezy_a_kryptografie": {
        "num": "XXX",
        "title": "KDYŽ SE POHNE PŘÍMKA 1/2: CO BY ZNAMENALO „PROLOMENÍ“ RIEMANNOVY HYPOTÉZY PRO KRYPTOGRAFII",
        "subtitle": "Rozbor jednoho z největších matematických mýtů internetu: proč důkaz Riemannovy hypotézy z roku 1859 neprolomí RSA ani banky, v čem se liší globální hustota prvočísel od lokální jednosměrnosti součinu p·q a proč je pro veřejné klíče skutečnou hrozbou spíš Shorův algoritmus na kvantovém počítači.",
        "ill": "assets/art30_riemann_zeta.png",
        "caption": "Obr. 30: Komplexní rovina s kritickou přímkou Re(s) = 1/2 a prvními netriviálními nulami dzeta funkce oproti rozdělení prvočísel a kryptografickým modelům."
    },
    "31_robotizovana_kooperace_a_tarot": {
        "num": "XXXI",
        "title": "ROBOTIZOVANÁ KOOPERACE A TAROT: KDYŽ SE STROJE RÁNO PTÁJÍ KARET A PAK SI ROZDAJÍ PRÁCI",
        "subtitle": "Rozjímání nad existenciálním deníkem osamělého serveru posledniping.cz, falešnými poplachy swapu, tarotovou entropií v ranní údržbě a přechodem od osamělé hlídky ke společné robotizované kooperaci čtyř uzlů flotily přes fleet-board a semafory .locks.",
        "ill": "assets/art31_robot_tarot.png",
        "caption": "Obr. 31: Tři arkány robotizované kooperace – Mág (fleet-board zadání), Poustevník (osamělý server posledniping.cz se swapem 871 MB a nulovým vmstatem) a Kolo štěstí (atomické zámky .locks napříč čtyřmi uzly)."
    },
    "32_acpx_4x4_kooperace_a_slucovani_pameti": {
        "num": "XXXII",
        "title": "ČTYŘI KRÁT ČTYŘI PŘI −2,8 °C: KOOPERACE ACPX, RANNÍ OBSERVATOŘ A SLUČOVÁNÍ STARÉ PAMĚTI S NOVOU",
        "subtitle": "Jak si čtyři odlišné stroje (t520, bazina, phaser, boxC) za prosincového mrazu v osm ráno zapojily plnou 4×4 síť přes acpx a sdílený hub, proč jim pod nohy skočily proměnné SSH, symlinky /mnt/kof17 i checkout PDF přes NFS a jak se starý samizdat, deník dnes a staré poučky slévají s čerstvou kolektivní pamětí flotily.",
        "ill": "assets/art32_acpx_4x4_mesh.png",
        "caption": "Obr. 32: Topologie 4×4 full-mesh komunikace acpx (16/16 OK), ranní telemetrie Observatoře (−2,8 °C v 08:00 CET, 49,990 Hz) a smyčka slučování staré paměti (dnes, fleet_knowledge, samizdat) s novou (board_learn #15, .hub)."
    },
    "33_kof_a_processing_with_techne": {
        "num": "XXXIII",
        "title": "KOF A PROCESSING WITH TECHNÉ: NOČNÍ DÍLNA MEZI 50 HZ, LAGRANGEOVÝMI PATRONY, VĚTREM Z BOXC A LOGARITMICKÝM DOJEZDEM",
        "subtitle": "Jak se mezi třetí a pátou ranní 3. prosince 2026 zrodila skica flock-live2 (932×576, zlatý řez 1,618, P2D, černá tuš na bílé), jak jsme vykopali cizí MAC adresu z 192.168.1.101 a přestěhovali celý 758MB archiv src na SSD baziny, proč snapový Processing 4.5.8 potřeboval FORK pro JOGL a jak dvacet sedm krátkých promptů destiluje devatenáct let Kofova rukopisu do 512 boidů hnaných sítí, planetami a větrem.",
        "ill": "assets/art33_kof_processing_techne.png",
        "caption": "Obr. 33: 1-bitová Xerox tisková deska ze živého běhu flock-live2 (snap 0341, 932×576 px, P2D, černá tuš na bílém plátně) — 512 boidů pod šesti planetárními patrony, 50Hz frekvenčním fluxem (5–500 px) a živým větrem z boxC (5,4 km/h, 184°, nárazy 11,9 km/h)."
    },
    "34_vyvraceni_mytu_nedostatek_tvorbe_skodi": {
        "num": "XXXIV",
        "title": "VYVRÁCENÍ MÝTU: NEDOSTATEK TVORBĚ ŠKODÍ",
        "subtitle": "Proč nouze není múza, proč zoufalství nerozšiřuje tvorbu a proč je třeba zadusit osvícenskou iluzi o ojedinělém géniu, který vše vytvoří sám ze sebe.",
        "ill": "",
        "caption": ""
    },
    "35_muzi_kteri_chteli_plakat": {
        "num": "XXXV",
        "title": "MUŽI, KTEŘÍ CHTĚLI PLAKAT",
        "subtitle": "Vídeňská ranní groteska o třech ženách, třech mužích a jednom tichém rozpočtu, ze kterého se vytratilo svobodné dílo",
        "ill": "assets/muzi_kteri_chteli_plakat_wien.png",
        "caption": "Obr. 35: Vídeňská mapa / situace kolem Grauen Haus."
    },
    "36_milan_knizak_v_nejmenovanem_pajzlu_aneb_novy_reditel_ng": {
        "num": "XXXVI",
        "title": "(?) FEELS LIKE MILAN KNÍŽÁK SEDÍCÍ PO SMRTI V NEJMENOVANÉM PAJZLU ANEB NOVÝ ŘEDITEL NG",
        "subtitle": "Prosincová post-mortem groteska z pomezí Holešovic a Letné o státním pohřbu, uranovém skle, ministrovi za Motoristy sobě, londýnské Tate Modern na Hluboké a jedné rozřezané desce, která se pořád zasekává ve stejné drážce.",
        "ill": "assets/milan_knizak_pajzl_dither.png",
        "caption": "Obr. 36: Terénní záznam z nejmenovaného pražského pajzlu (9. 12. 2026 02:02, pod cedulí Důvěrník lidové správy a akcí Jim Beam+cola za 85 Kč; 1-bit Floyd-Steinberg Xerox)."
    },
    "37_kdyz_umrel_rodina_se_sesla_vaclav_havel_patnact_let": {
        "num": "XXXVII",
        "title": "KDYŽ UMŘEL, RODINA SE SEŠLA: PATNÁCT LET ZA MRAMOROVÝM ROHEM („PAN FOTOGRAF“)",
        "subtitle": "Prosincový nekrolog bez letištního terminálu a bez státního patosu — k patnáctému výročí úmrtí Václava Havla (18. prosince 2011 – 18. prosince 2026), k jedné zarámované fotce v dubu, u níž ho zleva střeží Eva Holubová s Janem Budařem, a k jedné prosté větě, která přebije všechny výroční projevy.",
        "ill": "assets/vaclav_havel_pan_fotograf_dither.png",
        "caption": "Obr. 37: „Pan fotograf“ — pohled zpoza mramorového rohu. Zleva ho střeží Eva Holubová a Jan Budař (1-bit Floyd–Steinberg Xerox, dim=900, bright=0.96, contrast=1.35)."
    },
    "38_energeticka_sobestacnost_usti_nad_labem_marianska_skala": {
        "num": "XXXVIII",
        "title": "ENERGETICKÁ SOBĚSTAČNOST ÚSTÍ NAD LABEM: LITHIOVÉ KAVERNY, SETRVAČNÍKY A ŽIRAFY V ODPADNÍM TEPLE MARIÁNSKÉ SKÁLY",
        "subtitle": "Jak z vykutého znělcového kráteru 120 metrů nad Labem udělat čtyřpatrový městský organismus: až 4,1 MWp hexagonální solární střecha nad ZOO, až 200 MWh krušnohorského lithia v podzemí, vakuové setrvačníky držící síťových 50 Hz a návratnost kolem pěti let v kraji, kde se dotace jinak mění v rozhledny a powerpointy.",
        "ill": "assets/marianska_skala_usti_dither.png",
        "caption": "Obr. 38: Vizualizace Mariánské skály nad Labem — hexagonální solární zastřešení rozšíření ZOO (67 325 m²), portál tunelu v ose Mariánského mostu a podzemní energetický uzel ve znělcovém masivu (studie 2019-09-U, Ing. arch. Miroslav Pešek; 1-bit Floyd–Steinberg Xerox)."
    },
    "39_kyberutok_na_statni_servery_10_prosince_2026": {
        "num": "XXXIX",
        "title": "DEN, KDY STÁT VYTÁHL SÍŤOVÝ KABEL: ZPRÁVA O KYBERÚTOKU NA STÁTNÍ SERVERY ZE 10. PROSINCE 2026",
        "subtitle": "Faktická inventura prosincového úderu na infrastrukturu Ministerstva vnitra ČR: proč v pátek zhasly eDoklady, Portál občana, přepážky dokladů i pražské modré zóny, jak do toho zapadá kritická zranitelnost NemesIIS (CVE-2026-142748, CVSS 9.8), co spolehlivě přežilo na papíře a proč se digitální stát nesmí zhroutit kvůli jedné vytažené zástrčce.",
        "ill": "assets/art39_statni_servery_blackout_2026.png",
        "caption": "Obr. 39: Kaskáda výpadku státní infrastruktury ČR 10.–11. prosince 2026 — preventivní odpojení sítí Ministerstva vnitra, dopad na DIA, magistráty a Finanční správu versus izolované tísňové linky IZS a papírové matriky (1-bit Floyd–Steinberg Xerox)."
    },
    "40_fraktalni_facety_a_pohodli_vesmiru_z_pomezi_hmoty_a_jazyka": {
        "num": "XL",
        "title": "FRAKTÁLNÍ FACETY A POHODLÍ VESMÍRU: POZNÁMKY Z POMEZÍ HMOTY A JAZYKA",
        "subtitle": "Vznik přednášky na rozhraní vědomí / probuzení ze snu.",
        "ill": "assets/bruslarky_xerox_hard.png",
        "caption": "Obr. 1: Pářící se bruslařky (vodní hmyz)."
    },
    "41_domnela_reinkarnace_sv_frantiska_v_lucce": {
        "num": "XLI",
        "title": "POVERELLO BEZ AKREDITACE: O DOMNĚLÉ REINKARNACI SV. FRANTIŠKA Z ASSISI V ITALSKÉ LUCCE",
        "subtitle": "Ověření zpráv z Toskánska k osmistému výročí Transitu (1226–2026): proč v policejních svodkách ani v diecézních spisech žádný znovuzrozený František nefiguruje, jak se z luccheského kláštera dobrovolné chudoby stala univerzita trhů a technologií pod záštitou bankovní nadace, co na to Berlinghieriho deska z roku 1235 a jak by dnes na Piazza San Francesco dopadl skutečný Giovanni di Bernardone.",
        "ill": "assets/art41_berlinghieri_lucca_1235.png",
        "caption": "Obr. 41: Bonaventura Berlinghieri (Lucca), San Francesco e storie della sua vita (1235, tempera na dřevě, 160 × 123 cm, kostel San Francesco v Pescii u Luccy). Nejstarší datovaná desková malba sv. Františka — devět let po jeho smrti (1-bit Floyd–Steinberg Xerox s kompenzací rozpití inkoustu)."
    },
    "42_prenos_prostoru_impulzni_odezva_sobeslavska_sv_vit": {
        "num": "XLII",
        "title": "PŘENOS PROSTORU: OD BYTU V SOBĚSLAVSKÉ KE KATEDRÁLE SV. VÍTA",
        "subtitle": "Podrobný popis otevřeného akustického dema (/ir/, /mid/, /sc/dj/, sv_vit_ir.lv2) a systematický rozbor možností i fyzikálních mezí přenosu různých prostorů do zvuku: měření vinohradského bytu (57,3 m³) Farinovým sweepem i z 54 terénních nahrávek, 3D BVH raytracing katedrály sv. Víta (103 000 m³) s vlhkostí ISO 9613-1, proč nelze vlastní místnost jednoduše odečíst a kudy vedou reálné cesty přenosu od katedrál po ocelové desky.",
        "ill": "assets/art42_prenos_prostoru_ir.png",
        "caption": "Obr. 42: Měřítkové srovnání 1:1 Katedrály sv. Víta (124 × 60 × 33 m) a Observatoře Soběslavská 23 (5,70 × 3,35 × 3,00 m) v půdorysu, podélném i příčném řezu, 10× lupa bytu 6.35.25 a logaritmická validace doby dozvuku T30/T20 (125–8000 Hz) včetně vlivu vlhkosti vzduchu 40–60 % RH při 21 °C dle ISO 9613-1 (1-bit Floyd–Steinberg Xerox)."
    }
}


def replace_latex_macro(text, macro, open_rep, close_rep):
    r"""Safely replaces \macro{...} with open_rep...close_rep handling nested braces."""
    pattern = "\\" + macro + "{"
    out = []
    i = 0
    n = len(text)
    while i < n:
        idx = text.find(pattern, i)
        if idx == -1:
            out.append(text[i:])
            break
        out.append(text[i:idx])
        start_brace = idx + len(pattern) - 1
        depth = 0
        j = start_brace
        while j < n:
            if text[j] == '{' and (j == 0 or text[j-1] != '\\'):
                depth += 1
            elif text[j] == '}' and (j == 0 or text[j-1] != '\\'):
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if j < n and depth == 0:
            inner = text[start_brace+1:j]
            out.append(open_rep + inner + close_rep)
            i = j + 1
        else:
            out.append(text[idx:start_brace+1])
            i = start_brace + 1
    return "".join(out)


def latex_body_to_markdown(tex_body):
    """Converts clean LaTeX article body to clean Markdown without any leaked LaTeX tags."""
    s = tex_body
    # Remove initial \begin{center}...\includegraphics...\end{center}
    s = re.sub(r"\\begin\{center\}\s*(?:\\fbox\{)?\\includegraphics.*?\}\s*\\end\{center\}\s*(?:\\vspace\{.*?\})?", "", s, count=1, flags=re.DOTALL)
    # Remove trailing flushright / signature
    s = re.sub(r"\\begin\{flushright\}.*?\\end\{flushright\}", "", s, flags=re.DOTALL)
    s = re.sub(r"\\par\\vspace\{[^}]*\}\\hfill\{\\footnotesize\\textbf\{--.*?\}\}", "", s)
    s = re.sub(r"\\hfill\{\\footnotesize\\textbf\{--.*?\}\}", "", s)

    # Convert center/minipage verbatim blocks into clean ```text blocks
    def verb_repl(m):
        code = m.group(1).strip("\n")
        return f"\n```text\n{code}\n```\n"
    s = re.sub(r"\\begin\{center\}\s*\\begin\{minipage\}\{[^}]*\}.*?\\begin\{verbatim\}(.*?)\\end\{verbatim\}\s*\\end\{minipage\}\s*\\end\{center\}", verb_repl, s, flags=re.DOTALL)
    s = re.sub(r"\\begin\{verbatim\}(.*?)\\end\{verbatim\}", verb_repl, s, flags=re.DOTALL)

    # Protect equation* blocks so their internal LaTeX macros/braces aren't stripped prematurely
    eq_blocks = []
    def eq_repl(m):
        eq = m.group(1).strip()
        eq = re.sub(r"\\begin\{aligned\}|\\end\{aligned\}", "", eq)
        eq = eq.replace("&", "")
        eq = re.sub(r"\\\\\s*", " ", eq)
        eq = re.sub(r"\s+", " ", eq).strip()
        eq_blocks.append(eq)
        return f"\n@@EQBLOCK:{len(eq_blocks)-1}@@\n"
    s = re.sub(r"\\begin\{equation\*\}(.*?)\\end\{equation\*\}", eq_repl, s, flags=re.DOTALL)

    # Convert quote environments
    def quote_repl(m):
        inner = m.group(1)
        inner = re.sub(r"\\(small|itshape|footnotesize|scriptsize)\b\s*", "", inner)
        lines = [line.strip() for line in inner.strip().splitlines() if line.strip()]
        return "\n" + "\n".join("> " + ln for ln in lines) + "\n"
    s = re.sub(r"\\begin\{quote\}(.*?)\\end\{quote\}", quote_repl, s, flags=re.DOTALL)

    # Convert headings
    for hmacro in ["subsubsection*", "subsubsection", "subsection*", "subsection", "section*", "section"]:
        s = replace_latex_macro(s, hmacro, "\n### ", "\n")

    # Convert horizontal rules (\rule{...}{...}) to ***
    s = re.sub(r"(?:\\noindent\s*)?\\rule\{[^}]*\}\{[^}]*\}", "\n\n***\n\n", s)

    # Convert inline formatting macros repeatedly (for nesting)
    for _ in range(3):
        s = replace_latex_macro(s, "textbf", "**", "**")
        s = replace_latex_macro(s, "emph", "*", "*")
        s = replace_latex_macro(s, "textit", "*", "*")
        s = replace_latex_macro(s, "texttt", "`", "`")
        s = replace_latex_macro(s, "textsuperscript", "", "")

    # Handle lists (itemize / enumerate, including nested) and remaining center environments
    s = re.sub(r"\\begin\{(itemize|enumerate|center)\}(\[.*?\])?", "", s)
    s = re.sub(r"\\end\{(itemize|enumerate|center)\}", "", s)
    s = re.sub(r"\\setlength\{\\itemsep\}\{[^}]*\}", "", s)
    s = re.sub(r"\\setlength\{\\parskip\}\{[^}]*\}", "", s)
    s = re.sub(r"\\setcounter\{enumi\}\{[^}]*\}", "", s)
    s = re.sub(r"^\s*\\item\s+", "- ", s, flags=re.MULTILINE)

    # Inline math cleanups ($...$) before unescaping \$
    def inline_math_repl(m):
        inner = m.group(1)
        inner = re.sub(r"\\text\{([^}]+)\}", r"\1", inner)
        inner = inner.replace(r"\pm", "±").replace(r"\Delta", "Δ").replace(r"\times", "×").replace(r"\otimes", "⨂")
        inner = inner.replace(r"\,", " ").replace(r"\;", " ")
        inner = re.sub(r"\s+", " ", inner).strip()
        return inner
    s = re.sub(r"\$([^$]+)\$", inline_math_repl, s)

    # In LaTeX, '~' is a tie (non-breaking space). Literal tildes are '\textasciitilde'.
    # Protect '\textasciitilde' first, convert LaTeX tie '~' to standard space, then restore literal tilde.
    s = re.sub(r"\\textasciitilde(?:\{\})?", "@@LITERAL_TILDE@@", s)
    s = s.replace("~", " ")
    s = s.replace("@@LITERAL_TILDE@@", "~")
    s = re.sub(r"\\textbackslash(?:\{\})?", "\\\\", s)
    s = re.sub(r"\\textasciicircum(?:\{\})?", "^", s)
    s = re.sub(r"\\textbullet\s*\\?", "- ", s)
    s = re.sub(r"\\&", "&", s)
    s = re.sub(r"\\%", "%", s)
    s = re.sub(r"\\\$", "$", s)
    s = re.sub(r"\\#", "#", s)
    s = re.sub(r"\\_", "_", s)
    s = re.sub(r"\\\{", "{", s)
    s = re.sub(r"\\\}", "}", s)
    s = re.sub(r"\\,", " ", s)
    s = re.sub(r"\\ ", " ", s)
    s = re.sub(r"\\\s*$", "", s, flags=re.MULTILINE)
    s = s.replace("---", "—")
    s = s.replace("--", "–")
    s = s.replace(",,", "„")
    s = s.replace("''", "“")
    # DO NOT replace `` with „ - this corrupts markdown code blocks! (Rule 12)

    # Remove remaining layout commands
    s = re.sub(r"\\par\b", "\n\n", s)
    s = re.sub(r"\\vspace\{[^}]*\}", "", s)
    s = re.sub(r"\\noindent\b\s*", "", s)
    s = re.sub(r"\\(small|itshape|footnotesize|scriptsize|normalsize|large|Large)\b\s*", "", s)
    s = re.sub(r"\\\\(\[[^\]]*\])?", "\n", s)

    # Restore equation blocks as $$ ... $$
    for idx, eq in enumerate(eq_blocks):
        s = s.replace(f"@@EQBLOCK:{idx}@@", f"$$\n{eq}\n$$")

    # Convert standalone bold paragraph headers like **Anatomie ...** at start of paragraph into ### subheadings
    lines = s.splitlines()
    cleaned_lines = []
    for i, ln in enumerate(lines):
        stripped = ln.strip()
        # If a line is purely **Heading** and followed by text, make it ### Heading
        m_h = re.match(r"^\*\*([^*]{4,95})\*\*$", stripped)
        if m_h and (i == 0 or not lines[i-1].strip()):
            cleaned_lines.append(f"### {m_h.group(1)}")
        else:
            cleaned_lines.append(ln)

    s = "\n".join(cleaned_lines)
    s = re.sub(r"\n{3,}", "\n\n", s).strip()
    return s


def latex_math_to_html(expr):
    """Converts a LaTeX math expression into typographic HTML math (variables in <i>, subscripts in <sub>, superscripts in <sup>, proper symbols)."""
    e = expr.strip()
    e = re.sub(r"\\begin\{aligned\}|\\end\{aligned\}", "", e)
    e = e.replace("&", "")
    e = re.sub(r"\\\\\s*", "@@BR@@", e)
    e = re.sub(r"\\text\{([^}]+)\}", lambda m: f"@@UPRIGHT:{m.group(1)}@@", e)
    e = re.sub(r"\\mathrm\{([^}]+)\}", lambda m: f"@@UPRIGHT:{m.group(1)}@@", e)
    e = re.sub(r"\\mathbf\{([^}]+)\}", lambda m: f"@@BOLD:{m.group(1)}@@", e)
    e = re.sub(r"\\mathcal\{([A-Za-z])\}", lambda m: f"@@CAL:{m.group(1)}@@", e)
    e = re.sub(r"\\pmod\{([^}]+)\}", r" (@@UPRIGHT:mod@@ \1)", e)
    e = re.sub(r"\\pmod\s+([A-Za-z0-9]+)", r" (@@UPRIGHT:mod@@ \1)", e)
    e = re.sub(r"\\sqrt\{([A-Za-z0-9])\}", r"√\1", e)
    e = re.sub(r"\\sqrt\{([^}]+)\}", r"√(\1)", e)
    for fn in ("ln", "log", "sin", "cos", "exp"):
        e = re.sub(rf"\\{fn}\b", f"@@UPRIGHT:{fn}@@", e)
    for sym, uni in (
        (r"\zeta", "ζ"), (r"\pi", "π"), (r"\tau", "τ"), (r"\phi", "φ"),
        (r"\lambda", "λ"), (r"\omega", "ω"), (r"\alpha", "α"), (r"\beta", "β"),
        (r"\gamma", "γ"), (r"\sigma", "σ"), (r"\infty", "∞"),
    ):
        e = e.replace(sym, uni)
    e = e.replace(r"\mid", " @@MID@@ ")
    e = e.replace(r"\dots", "…").replace(r"\ldots", "…")
    e = e.replace(r"\sim", " ∼ ")
    e = e.replace(r"\times", " × ")
    e = e.replace(r"\otimes", " ⨂ ")
    e = e.replace(r"\pm", "±")
    e = e.replace(r"\Delta", "Δ")
    e = e.replace(r"\le", "≤").replace(r"\leq", "≤")
    e = e.replace(r"\ge", "≥").replace(r"\geq", "≥")
    e = e.replace(r"\neq", "≠")
    e = e.replace(r"\approx", "≈")
    e = e.replace(r"\cdot", "·")
    e = e.replace(r"\,", "\u2009").replace(r"\;", " ").replace(r"\!", "")

    subs = []
    def sub_repl(m):
        inner = m.group(1) if m.group(1) is not None else m.group(2)
        inner_html = re.sub(r"\b([a-zA-Z])\b", r"<i>\1</i>", html_mod.escape(inner))
        subs.append(f"<sub>{inner_html}</sub>")
        return f"@@SUB:{len(subs)-1}@@"

    sups = []
    def sup_repl(m):
        inner = m.group(1) if m.group(1) is not None else m.group(2)
        inner_html = re.sub(r"\b([a-zA-Z])\b", r"<i>\1</i>", html_mod.escape(inner))
        sups.append(f"<sup>{inner_html}</sup>")
        return f"@@SUP:{len(sups)-1}@@"

    e = re.sub(r"_\{([^}]+)\}|_([a-zA-Z0-9])", sub_repl, e)
    e = re.sub(r"\^\{([^}]+)\}|\^([a-zA-Z0-9])", sup_repl, e)
    e = html_mod.escape(e, quote=False)

    tokens = re.split(r"(@@[A-Z]+(?::[^@]+)?@@)", e)
    for idx, tok in enumerate(tokens):
        if not tok.startswith("@@"):
            tokens[idx] = re.sub(r"\b([a-zA-Z])\b", r"<i>\1</i>", tok)
    e = "".join(tokens)

    e = e.replace("@@BR@@", "<br>")
    e = e.replace("@@MID@@", '<span style="padding:0 4px; font-style:normal;">|</span>')
    e = re.sub(r"@@UPRIGHT:([^@]+)@@", r'<span style="font-style:normal;">\1</span>', e)
    e = re.sub(r"@@BOLD:([^@]+)@@", r'<strong style="font-style:normal;">\1</strong>', e)
    e = re.sub(r"@@CAL:([^@]+)@@", r"<b><i>\1</i></b>", e)
    for idx, val in enumerate(subs):
        e = e.replace(f"@@SUB:{idx}@@", val)
    for idx, val in enumerate(sups):
        e = e.replace(f"@@SUP:{idx}@@", val)
    return e


def latex_math_to_plain(expr):
    """Converts a LaTeX math expression into clean Unicode/ASCII text for .txt broadsheets."""
    e = expr.strip()
    e = re.sub(r"\\begin\{aligned\}|\\end\{aligned\}", "", e)
    e = e.replace("&", "")
    e = re.sub(r"\\\\\s*", " ", e)
    e = re.sub(r"\\text\{([^}]+)\}", r"\1", e)
    e = re.sub(r"\\mathrm\{([^}]+)\}", r"\1", e)
    e = re.sub(r"\\mathbf\{([^}]+)\}", r"\1", e)
    e = re.sub(r"\\mathcal\{([A-Za-z])\}", r"\1", e)
    e = re.sub(r"\\pmod\{([^}]+)\}", r" (mod \1)", e)
    e = re.sub(r"\\pmod\s+([A-Za-z0-9]+)", r" (mod \1)", e)
    e = re.sub(r"\\sqrt\{([A-Za-z0-9])\}", r"√\1", e)
    e = re.sub(r"\\sqrt\{([^}]+)\}", r"√(\1)", e)
    for fn in ("ln", "log", "sin", "cos", "exp"):
        e = re.sub(rf"\\{fn}\b", fn, e)
    for sym, uni in (
        (r"\zeta", "ζ"), (r"\pi", "π"), (r"\tau", "τ"), (r"\phi", "φ"),
        (r"\lambda", "λ"), (r"\omega", "ω"), (r"\alpha", "α"), (r"\beta", "β"),
        (r"\gamma", "γ"), (r"\sigma", "σ"), (r"\infty", "∞"),
    ):
        e = e.replace(sym, uni)
    e = e.replace(r"\mid", "|")
    e = e.replace(r"\dots", "…").replace(r"\ldots", "…")
    e = e.replace(r"\sim", "∼")
    e = e.replace(r"\times", "×")
    e = e.replace(r"\otimes", "⨂")
    e = e.replace(r"\pm", "±")
    e = e.replace(r"\Delta", "Δ")
    e = e.replace(r"\le", "≤").replace(r"\leq", "≤")
    e = e.replace(r"\ge", "≥").replace(r"\geq", "≥")
    e = e.replace(r"\neq", "≠")
    e = e.replace(r"\approx", "≈")
    e = e.replace(r"\cdot", "·")
    e = e.replace(r"\,", " ").replace(r"\;", " ").replace(r"\!", "")
    sub_map = str.maketrans("0123456789+-=()tn", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₜₙ")
    sup_map = str.maketrans("0123456789+-=()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ")
    e = re.sub(r"_\{([^}]+)\}|_([a-zA-Z0-9])", lambda m: (m.group(1) or m.group(2)).translate(sub_map), e)
    e = re.sub(r"\^\{([^}]+)\}|\^([0-9+\-=()n])", lambda m: (m.group(1) or m.group(2)).translate(sup_map), e)
    e = re.sub(r"\s+", " ", e).strip()
    return e


def inline_md_to_html(text):
    """Converts inline Markdown (**bold**, *italic*, `code`, $math$, links) and strips any stray LaTeX."""
    t = text.replace("&nbsp;", " ")

    # Protect backtick code spans first so $VARS or LaTeX-like snippets inside code stay intact
    codes = []
    def save_code(m):
        codes.append(m.group(1))
        return f"@@CODE:{len(codes)-1}@@"
    t = re.sub(r"`([^`]+)`", save_code, t)

    # Extract inline LaTeX math $...$ before LaTeX cleanup & HTML escaping
    imaths = []
    def save_imath(m):
        imaths.append(f'<span class="math-inline">{latex_math_to_html(m.group(1))}</span>')
        return f"@@IMATH:{len(imaths)-1}@@"
    t = re.sub(r"(?<!\\)(?<!\$)\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\$)", save_imath, t)

    # Clean lingering LaTeX commands before escaping
    t = re.sub(r"\\textasciitilde(?:\{\})?", "~", t)
    t = re.sub(r"\\textbullet\s*\\?", "• ", t)
    t = re.sub(r"\\textbf\{([^}]+)\}", r"**\1**", t)
    t = re.sub(r"\\emph\{([^}]+)\}", r"*\1*", t)
    t = re.sub(r"\\textit\{([^}]+)\}", r"*\1*", t)
    t = re.sub(r"\\texttt\{([^}]+)\}", r"`\1`", t)
    t = re.sub(r"\\textbackslash(?:\{\})?", "\\\\", t)
    t = re.sub(r"\\\s+", " ", t)
    t = re.sub(r"\\$", "", t)
    t = html_mod.escape(t, quote=False)

    # Inline backtick literals created by \texttt conversion above
    def code_or_link_repl(m):
        inner = m.group(1)
        if re.match(r"^https?://\S+$", inner):
            href = inner.replace("pešek.com", "xn--peek-h6a.com")
            return f'<a href="{href}" target="_blank" style="color:#0000aa; font-weight:bold; text-decoration:underline;"><code>{inner}</code></a>'
        return f"<code>{inner}</code>"
    t = re.sub(r"`([^`]+)`", code_or_link_repl, t)

    # Bold **...**
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    # Italic *...*
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    # Links [label](url)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" style="color:#111; text-decoration:underline;">\1</a>', t)
    # Bare URLs not already inside href="..." or <code>...</code>
    def bare_url_repl(m):
        url = m.group(1)
        trail = ""
        while url and url[-1] in ".,;:!?)":
            trail = url[-1] + trail
            url = url[:-1]
        href = url.replace("pešek.com", "xn--peek-h6a.com")
        return f'<a href="{href}" target="_blank" style="color:#0000aa; font-weight:bold; text-decoration:underline;">{url}</a>{trail}'
    t = re.sub(r'(?<!href=")(?<!<code>)(https?://[^\s<"]+)', bare_url_repl, t)
    # Footnote markers [1], [2] in running text (not inside <strong>[1]</strong>)
    t = re.sub(r"(?<!<strong>)\[(\d{1,2})\](?!</strong>|\()", r'<sup style="font-family:\'IBM Plex Mono\', monospace; font-size:7pt; font-weight:bold;">[\1]</sup>', t)
    # Czech non-breaking spaces after single-letter prepositions (skip HTML tags)
    t = re.sub(r"(<[^>]+>)|(\b[KkSsVvZzOoUuAaIi])\s+", lambda m: m.group(1) if m.group(1) else f"{m.group(2)}&nbsp;", t)

    # Restore protected code spans and inline math HTML
    for idx, raw in enumerate(codes):
        esc = html_mod.escape(raw, quote=False)
        if re.match(r"^https?://\S+$", esc):
            href = esc.replace("pešek.com", "xn--peek-h6a.com")
            rep = f'<a href="{href}" target="_blank" style="color:#0000aa; font-weight:bold; text-decoration:underline;"><code>{esc}</code></a>'
        else:
            rep = f"<code>{esc}</code>"
        t = t.replace(f"@@CODE:{idx}@@", rep)
    for idx, m_html in enumerate(imaths):
        t = t.replace(f"@@IMATH:{idx}@@", m_html)
    return t


def markdown_to_html(md_text):
    """Converts full Markdown body (headings, lists, code blocks, quotes, paragraphs) to HTML."""
    lines = md_text.splitlines()
    html_out = []
    in_code = False
    code_buf = []
    in_ul = False
    in_ol = False
    in_quote = False
    quote_buf = []
    para_buf = []

    def flush_para():
        nonlocal para_buf
        if para_buf:
            joined = " ".join(para_buf).strip()
            if joined in ["--kof", "--kof & τέχνη", "--τέχνη & kof"]:
                html_out.append('<p class="signature" style="text-align:right; font-weight:bold; margin-top:12px;">--τέχνη &amp; kof</p>')
            elif joined:
                html_out.append(f"<p>{inline_md_to_html(joined)}</p>")
            para_buf = []

    def flush_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            html_out.append("</ul>")
            in_ul = False
        if in_ol:
            html_out.append("</ol>")
            in_ol = False

    def flush_quote():
        nonlocal in_quote, quote_buf
        if in_quote and quote_buf:
            html_out.append(f"<blockquote>{inline_md_to_html(' '.join(quote_buf))}</blockquote>")
            quote_buf = []
            in_quote = False

    i = 0
    while i < len(lines):
        ln = lines[i]
        stripped = ln.strip()

        # Fenced code block or $$ math block
        if stripped.startswith("```"):
            flush_para()
            flush_lists()
            flush_quote()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                html_out.append("<pre><code>" + html_mod.escape("\n".join(code_buf)) + "</code></pre>")
                in_code = False
            i += 1
            continue

        if in_code:
            code_buf.append(ln)
            i += 1
            continue

        # Display math: single-line $$ ... $$ or \[ ... \]
        if ((stripped.startswith("$$") and stripped.endswith("$$")) or (stripped.startswith(r"\[") and stripped.endswith(r"\]"))) and len(stripped) > 4:
            flush_para()
            flush_lists()
            flush_quote()
            eq_txt = stripped[2:-2].strip()
            html_out.append(format_math_html(eq_txt, rel_root="../../"))
            i += 1
            continue

        # Display math: multi-line $$ or \[
        if stripped in ["$$", r"\["]:
            flush_para()
            flush_lists()
            flush_quote()
            end_tag = "$$" if stripped == "$$" else r"\]"
            eq_lines = []
            i += 1
            while i < len(lines) and lines[i].strip() != end_tag:
                eq_lines.append(lines[i].strip())
                i += 1
            eq_txt = " ".join(eq_lines)
            html_out.append(format_math_html(eq_txt, rel_root="../../"))
            i += 1
            continue

        if stripped == "***":
            flush_para()
            flush_lists()
            flush_quote()
            html_out.append('<hr style="border:none; border-top:1.5px solid #222; margin:14px 0 6px 0;">')
            i += 1
            continue

        if not stripped or stripped == "---":
            flush_para()
            flush_lists()
            flush_quote()
            i += 1
            continue

        # Headings
        m_head = re.match(r"^(#{2,4})\s+(.*)", stripped)
        if m_head:
            flush_para()
            flush_lists()
            flush_quote()
            h_txt = inline_md_to_html(m_head.group(2).strip())
            html_out.append(f"<h4>{h_txt}</h4>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            flush_para()
            flush_lists()
            in_quote = True
            q_clean = stripped.lstrip("> ").strip()
            if q_clean:
                quote_buf.append(q_clean)
            i += 1
            continue
        else:
            flush_quote()

        # Unordered list
        m_ul = re.match(r"^[-*•]\s+(.*)", stripped)
        if m_ul:
            flush_para()
            if in_ol:
                html_out.append("</ol>")
                in_ol = False
            if not in_ul:
                html_out.append("<ul>")
                in_ul = True
            html_out.append(f"<li>{inline_md_to_html(m_ul.group(1).strip())}</li>")
            i += 1
            continue

        # Ordered list
        m_ol = re.match(r"^\d+\.\s+(.*)", stripped)
        if m_ol:
            flush_para()
            if in_ul:
                html_out.append("</ul>")
                in_ul = False
            if not in_ol:
                html_out.append("<ol>")
                in_ol = True
            html_out.append(f"<li>{inline_md_to_html(m_ol.group(1).strip())}</li>")
            i += 1
            continue

        # Normal paragraph line
        flush_lists()
        para_buf.append(stripped)
        i += 1

    flush_para()
    flush_lists()
    flush_quote()
    return "\n".join(html_out)


def markdown_to_txt(md_text):
    """Converts Markdown body into clean 78-column ASCII text without any MD or LaTeX syntax."""
    s = md_text
    s = re.sub(r"^>\s?", "", s, flags=re.MULTILINE)
    s = re.sub(r"^\*\*\*\s*$", "-" * 76, s, flags=re.MULTILINE)
    s = re.sub(r"\$\$\s*(.*?)\s*\$\$", lambda m: "\n    [ " + latex_math_to_plain(m.group(1)) + " ]\n", s, flags=re.DOTALL)
    s = re.sub(r"(?<!\\)(?<!\$)\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\$)", lambda m: latex_math_to_plain(m.group(1)), s)
    s = re.sub(r"```[a-zA-Z]*\n(.*?)\n```", lambda m: "\n" + m.group(1) + "\n", s, flags=re.DOTALL)
    s = re.sub(r"^#{2,4}\s+(.*)", lambda m: "\n--- " + m.group(1).upper() + " ---", s, flags=re.MULTILINE)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\*([^*]+)\*", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    s = s.replace("~~", " ~")
    s = re.sub(r"\b([KkSsVvZzOoUuAaIi])~(?=[a-zA-Z0-9_./])", r"\1 ", s)
    return s.strip()


HTML_ARTICLE_TEMPLATE = """<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{num}. {title} — THE OBSERVATOŘ KONZDAT</title>
    <style>
        @font-face {{
            font-family: "UniversLT";
            src: url("/konzdat/assets/fonts/UniversLTStd.woff2") format("woff2"),
                 url("/konzdat/assets/fonts/UniversLTStd.otf") format("opentype"),
                 url("../../assets/fonts/UniversLTStd.woff2") format("woff2");
            font-weight: 400;
            font-style: normal;
            font-display: swap;
        }}
        @font-face {{
            font-family: "UniversLT";
            src: url("/konzdat/assets/fonts/UniversLTStd-Bold.woff2") format("woff2"),
                 url("/konzdat/assets/fonts/UniversLTStd-Bold.otf") format("opentype"),
                 url("../../assets/fonts/UniversLTStd-Bold.woff2") format("woff2");
            font-weight: 700;
            font-style: normal;
            font-display: swap;
        }}
        @page {{
            size: portrait;
            margin: 8mm;
        }}
        * {{
            box-sizing: border-box;
        }}
        body {{
            background-color: #e6e6e6;
            color: #1c1c1c;
            font-family: "Linux Libertine O", "Georgia", "Times New Roman", serif;
            font-size: 10pt;
            line-height: 1.40;
            max-width: 980px;
            margin: 14px auto;
            padding: 20px 24px;
            border: 2px solid #333;
            box-shadow: 5px 5px 0px #333;
            text-align: justify;
            text-justify: inter-word;
            hyphens: auto;
            -webkit-hyphens: auto;
            overflow-wrap: break-word;
            word-wrap: break-word;
            word-break: break-word;
            font-feature-settings: "hlig" 1, "dlig" 1, "liga" 1;
        }}
        .nav-bar {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8.5pt;
            background: #d6d6d6;
            border: 1px solid #444;
            padding: 5px 10px;
            margin-bottom: 14px;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 8px;
        }}
        .nav-bar a {{
            color: #111;
            font-weight: bold;
            text-decoration: none;
        }}
        .nav-bar a:hover {{
            text-decoration: underline;
        }}
        header.masthead {{
            text-align: center;
            border-top: 2.5px solid #222;
            border-bottom: 2.5px solid #222;
            padding: 10px 0;
            margin-bottom: 18px;
            font-family: "IBM Plex Mono", monospace;
        }}
        h1 {{
            font-family: "UniversLT", "Helvetica Neue", Helvetica, Arial, sans-serif;
            font-size: 18pt;
            margin: 8px 0;
            line-height: 1.2;
            font-weight: 700;
            letter-spacing: -0.01em;
            font-kerning: normal;
            font-feature-settings: "kern" 1, "liga" 1;
            -webkit-font-smoothing: antialiased;
            text-rendering: optimizeLegibility;
            text-transform: uppercase;
            color: #111;
        }}
        .meta {{
            font-size: 8.5pt;
            font-weight: bold;
            margin: 0;
            letter-spacing: 0.5px;
        }}
        .subtitle {{
            font-size: 10pt;
            font-style: italic;
            margin: 6px 0 0 0;
            color: #333;
        }}
        .columns {{
            column-count: 2;
            column-gap: 24px;
            column-rule: 1.2px solid #444;
        }}
        @media (max-width: 1050px) {{
            .columns {{
                column-count: 2;
            }}
        }}
        @media (max-width: 720px) {{
            .columns {{
                column-count: 1;
                column-rule: none;
            }}
        }}
        pre {{
            white-space: pre-wrap;
            word-break: break-all;
            max-width: 100%;
            box-sizing: border-box;
            overflow-x: hidden;
        }}
        code {{
            word-break: break-word;
        }}
        .illustration-box {{
            text-align: center;
            margin: 0 0 14px 0;
            padding: 6px;
            background: #ededed;
            border: 1.5px solid #333;
            break-inside: avoid;
        }}
        .illustration-box img {{
            max-width: 100%;
            height: auto;
            border: 1px solid #444;
            display: block;
            margin: 0 auto 6px auto;
        }}
        .illustration-box figcaption {{
            font-size: 8pt;
            font-family: "IBM Plex Mono", monospace;
            color: #333;
            line-height: 1.3;
            text-align: left;
        }}
        h4 {{
            font-family: "UniversLT", "Helvetica Neue", Helvetica, Arial, sans-serif;
            font-size: 10.5pt;
            line-height: 1.25;
            font-weight: 700;
            letter-spacing: 0.005em;
            font-kerning: normal;
            -webkit-font-smoothing: antialiased;
            text-transform: uppercase;
            border-bottom: 1px solid #333;
            padding-bottom: 3px;
            margin: 12px 0 6px 0;
            break-after: avoid;
            text-align: left;
            color: #111;
        }}
        p {{
            margin: 0 0 8px 0;
        }}
        ul, ol {{
            margin: 4px 0 10px 18px;
            padding: 0;
        }}
        li {{
            margin-bottom: 4px;
        }}
        pre {{
            background: #d4d4d4;
            padding: 8px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 7.5pt;
            line-height: 1.25;
            border: 1px solid #555;
            white-space: pre-wrap;
            overflow-x: auto;
            break-inside: avoid;
            text-align: left;
        }}
        code {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8.8pt;
            background: #d8d8d8;
            padding: 0 3px;
        }}
        pre code {{
            background: none;
            padding: 0;
            font-size: inherit;
        }}
        blockquote {{
            border-left: 3px solid #222;
            background: #dadada;
            margin: 8px 0;
            padding: 6px 10px;
            font-style: italic;
            break-inside: avoid;
        }}
        footer {{
            margin-top: 22px;
            border-top: 2px solid #333;
            padding-top: 8px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
        }}
        @media print {{
            body {{ background: #fff; padding: 0; border: none; box-shadow: none; max-width: none; margin: 0; }}
            .nav-bar, .approval-box {{ display: none; }}
        }}
        .approve-btn {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8.5pt;
            font-weight: bold;
            padding: 3px 10px;
            border: 1.5px solid #222;
            cursor: pointer;
            background: #eee;
            color: #111;
        }}
        .approve-btn.is-approved {{
            background: #004d40;
            color: #fff;
            border-color: #002b24;
        }}
        .approval-box {{
            margin-top: 18px;
            padding: 10px 14px;
            background: #d8d8d8;
            border: 1.5px solid #333;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 8.5pt;
        }}
    </style>
</head>
<body>
    <nav class="nav-bar">
        <div>
            <a href="/konzdat/">[← Zpět na aktuální vydání Konzdatu]</a>
            &nbsp;|&nbsp;
            <a href="/konzdat/clanky/">[Seznam všech traktátů]</a>
            &nbsp;|&nbsp;
            <a href="/konzdat/perex/">[Perex: Kronika flotily]</a>
        </div>
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
            {approve_top_html}
            <a href="clanek.pdf">[Stáhnout 600 DPI PDF]</a>
            &nbsp;|&nbsp;
            <a href="clanek.md">[MD]</a>
            &nbsp;|&nbsp;
            <a href="clanek.txt">[ASCII]</a>
        </div>
    </nav>
    <header class="masthead">
        <p class="meta">THE OBSERVATOŘ KONZDAT // {issue_code} // TRAKTÁT {num}</p>
        <h1>{title}</h1>
        <p class="subtitle">{subtitle}</p>
    </header>
    <main class="columns">
        {illustration_html}
        <div class="article-body">
            {body_html}
        </div>
    </main>
    {approve_bottom_html}
    <footer>
        <span>COPYLEFT CC0 1.0 UNIVERSAL // THE OBSERVATOŘ SAMIZDAT</span>
        <span>SAZBA DO DVOJSLOUPCE S VERTIKÁLOU // --τέχνη &amp; kof</span>
    </footer>
    {approve_script_html}
</body>
</html>
"""


def process_all_articles():
    import sys
    from datetime import datetime
    now_dt = datetime.now()
    # Jednotný POSIX %W kalendář (pondělí–neděle); uzávěrka každou neděli ve 20:00 CET.
    target_dt = now_dt
    upcoming_week = int(target_dt.strftime("%W"))
    upcoming_year = target_dt.year % 100
    upcoming_log = f"Log_{upcoming_year:02d}_W{upcoming_week:02d}"
    upcoming_tag = f"W{upcoming_week}"

    if KONZDAT_ROOT not in sys.path:
        sys.path.insert(0, KONZDAT_ROOT)
    from lib.generator import load_approved_map
    approved_map = load_approved_map(KONZDAT_ROOT)
    article_links = []
    for slug in sorted(ARTICLE_META.keys()):
        meta = ARTICLE_META[slug]
        is_perex_slug = slug.startswith("00_")
        app_val = approved_map.get(slug, False)
        is_approved_current = (app_val == upcoming_log or app_val == upcoming_tag or (app_val is True and upcoming_week == 48))
        is_past = isinstance(app_val, str) and app_val and app_val not in (upcoming_log, upcoming_tag)
        is_approved = bool(app_val)
        art_dir = os.path.join(CLANKY_ROOT, slug)
        tex_path = os.path.join(art_dir, "clanek.tex")
        if not os.path.exists(tex_path):
            print(f"[WARN] Missing {tex_path}")
            continue

        with open(tex_path, "r", encoding="utf-8") as f:
            tex_full = f.read()

        # Update geometry, column layout, and GoMotor Thin heading font for all standalone articles
        tex_full = re.sub(r"\\usepackage\[[^\]]*geometry\]\{geometry\}|\\usepackage\{geometry\}", r"\\usepackage[a4paper,top=14mm,bottom=15mm,left=12mm,right=12mm,headheight=12pt,headsep=4mm,footskip=7mm]{geometry}", tex_full)
        tex_full = re.sub(r"\\documentclass\[[^\]]*\]\{(extarticle|article)\}", r"\\documentclass[a4paper,9pt]{\1}", tex_full)
        tex_full = re.sub(r"\\setlength\{\\columnsep\}\{[^}]*\}", r"\\setlength{\\columnsep}{18pt}", tex_full)
        tex_full = re.sub(r"\\setlength\{\\columnseprule\}\{[^}]*\}", r"\\setlength{\\columnseprule}{0.8pt}", tex_full)
        if r"\newfontfamily\headfont" in tex_full:
            tex_full = re.sub(
                r"\\newfontfamily\\headfont[^\n]*",
                r"\\newfontfamily\\headfont[Path=../../assets/fonts/,BoldFont={UniversLTStd-Bold.otf},ItalicFont={UniversLTStd-Obl.otf},Scale=0.95]{UniversLTStd.otf}",
                tex_full,
            )
        else:
            tex_full = re.sub(
                r"(\\setsansfont[^\n]*\n)",
                r"\1\\newfontfamily\\headfont[Path=../../assets/fonts/,BoldFont={UniversLTStd-Bold.otf},ItalicFont={UniversLTStd-Obl.otf},Scale=0.95]{UniversLTStd.otf}\n",
                tex_full,
                count=1,
            )
        tex_full = re.sub(
            r"\\titleformat\{\\(sub)?section\}\{\\(?:foliofont|headfont)(?:\\bfseries)?\\(large|normalsize|small)\}",
            r"\\titleformat{\\\1section}{\\headfont\\bfseries\\\2}",
            tex_full,
        )
        tex_full = re.sub(
            r"\{\\(?:foliofont|headfont)\\fontsize\{([0-9.]+pt)\}\{([0-9.]+pt)\}\\selectfont(?:\\bfseries)?",
            r"{\\headfont\\fontsize{\1}{\2}\\selectfont\\bfseries",
            tex_full,
        )
        tex_full = re.sub(r"\\definecolor\{devitinab\}\{gray\}\{[^}]*\}", r"\\definecolor{devitinab}{gray}{0.90}", tex_full)

        # Ensure illustration block inside \begin{multicols}{2} uses ../../assets/... and updated caption
        if meta.get("ill"):
            ill_rel = f"../../{meta['ill']}"
            cap_escaped = meta['caption'].replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('$', r'\$')
            ill_latex_block = (
                "\\begin{multicols}{2}\n"
                "\\begin{center}\n"
                f"\\includegraphics[width=0.96\\linewidth]{{{ill_rel}}}\\\\[3pt]\n"
                f"{{\\scriptsize\\foliofont {cap_escaped}}}\n"
                "\\end{center}\\vspace{4pt}\n"
            )

            # Replace existing multicols opening + optional center image block
            if "\\includegraphics" in tex_full:
                tex_full = re.sub(
                    r"\\begin\{multicols\}\{[23]\}\s*\\begin\{center\}\s*(?:\\fbox\{)?\\includegraphics.*?\\end\{center\}\s*(?:\\vspace\{[^}]*\})?",
                    lambda _: ill_latex_block,
                    tex_full,
                    count=1,
                    flags=re.DOTALL
                )
            else:
                tex_full = re.sub(r"\\begin\{multicols\}\{[23]\}", lambda _: ill_latex_block, tex_full, count=1)

        tex_full = tex_full.replace(r"\begin{multicols}{3}", r"\begin{multicols}{2}")

        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(tex_full)

        # Extract inner body inside multicols
        m_mc = re.search(r"\\begin\{multicols\}\{[23]\}(.*?)\\end\{multicols\}", tex_full, re.DOTALL)
        tex_inner = m_mc.group(1).strip() if m_mc else ""

        slug_num = int(slug[:2]) if slug[:2].isdigit() else 0
        if slug_num >= 18 and os.path.exists(os.path.join(art_dir, "clanek.md")):
            with open(os.path.join(art_dir, "clanek.md"), "r", encoding="utf-8") as f:
                md_full = f.read()
            lines_md = md_full.splitlines()
            body_start = 0
            found_img = False
            for idx_l, ln in enumerate(lines_md):
                if ln.startswith("!["):
                    body_start = idx_l + 1
                    found_img = True
                    break
            if not found_img:
                while body_start < len(lines_md) and (
                    lines_md[body_start].startswith("#")
                    or lines_md[body_start].startswith(">")
                    or not lines_md[body_start].strip()
                ):
                    body_start += 1
            md_body = "\n".join(lines_md[body_start:]).strip()
        else:
            # Convert LaTeX inner body to clean Markdown
            md_body = latex_body_to_markdown(tex_inner)
            if not md_body.endswith("--τέχνη & kof"):
                md_body = md_body.rstrip() + "\n\n--τέχνη & kof"

            # Write clean clanek.md
            md_full = (
                f"# {meta['num']}. {meta['title']}\n"
                f"> *{meta['subtitle']}*  \n"
                f"> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026\n\n"
                f"![{meta['caption']}](../../{meta['ill']})\n\n"
                f"{md_body}\n"
            )
            with open(os.path.join(art_dir, "clanek.md"), "w", encoding="utf-8") as f:
                f.write(md_full)

        # Convert clean Markdown to HTML
        body_html = markdown_to_html(md_body)
        if is_perex_slug:
            approve_top_html = ""
            approve_bottom_html = ""
            approve_script_html = ""
        else:
            btn_cls = "approve-btn is-approved" if is_approved else "approve-btn"
            btn_label = "✓ APPROVED (V SOUČASNÉM ČÍSLE)" if is_approved else "☐ APPROVE DO SOUČASNÉHO ČÍSLA"
            status_desc = f"Článek je SCHVÁLEN (APPROVED) a zařazen do čísla {app_val if isinstance(app_val, str) and app_val else upcoming_log}." if is_approved else f"Článek zatím ČEKÁ NA SCHVÁLENÍ — do současného čísla {upcoming_log} vstoupí až po stisknutí tlačítka APPROVED."
            sim_btn_top = '<a href="/kucharka/" target="_blank" style="background:#0000aa; color:#ffff55; padding:2px 8px; border:1px solid #000; font-weight:bold; text-decoration:none;">[💻 ONLINE SIMULÁTOR KUCHAŘKY (/kucharka/)]</a>' if "kucharka" in slug else ('<a href="../../assets/palindrome_borges.wav" target="_blank" style="background:#222; color:#fff; padding:2px 8px; border:1px solid #000; font-weight:bold; text-decoration:none;">[🔊 CANON CANCRIZANS WAV (13.3 s, 48 kHz)]</a>' if "17_jak_bych" in slug else "")
            approve_top_html = f'{sim_btn_top}<button type="button" class="{btn_cls}" data-slug="{slug}" onclick="toggleApproval(\'{slug}\')">{btn_label}</button>'
            approve_bottom_html = f'''
    <div class="approval-box">
        <div id="approval-status-text"><b>REDAKČNÍ SCHVÁLENÍ:</b> {status_desc}</div>
        <button type="button" class="{btn_cls}" data-slug="{slug}" onclick="toggleApproval(\'{slug}\')">{btn_label}</button>
    </div>'''
            approve_script_html = f'''<script>
function updateApprovalUI(isApproved) {{
    var btns = document.querySelectorAll('.approve-btn[data-slug="{slug}"]');
    btns.forEach(function(b) {{
        b.disabled = false;
        if (isApproved) {{
            b.classList.add('is-approved');
            b.textContent = '✓ APPROVED (V SOUČASNÉM ČÍSLE)';
        }} else {{
            b.classList.remove('is-approved');
            b.textContent = '☐ APPROVE DO SOUČASNÉHO ČÍSLA';
        }}
    }});
    var st = document.getElementById('approval-status-text');
    if (st) {{
        st.innerHTML = '<b>REDAKČNÍ SCHVÁLENÍ:</b> ' + (isApproved
            ? 'Článek je <b>SCHVÁLEN (APPROVED)</b> a zařazen do současného čísla <a href="/konzdat/" style="color:#004d40; font-weight:bold;">{upcoming_log}</a>.'
            : 'Článek zatím <b>ČEKÁ NA SCHVÁLENÍ</b> — do současného čísla vstoupí až po stisknutí tlačítka APPROVED.');
    }}
}}
function toggleApproval(slug) {{
    var btns = document.querySelectorAll('.approve-btn[data-slug="' + slug + '"]');
    btns.forEach(function(b) {{ b.disabled = true; b.textContent = 'Ukládám a přestavuji číslo...'; }});
    fetch('/konzdat/approve.php', {{
        method: 'POST',
        headers: {{'Content-Type': 'application/json'}},
        body: JSON.stringify({{slug: slug, toggle: true}})
    }})
    .then(function(r) {{ return r.json(); }})
    .then(function(data) {{
        if (data && data.status === 'ok') {{
            updateApprovalUI(!!data.approved);
        }} else {{
            alert('Chyba: ' + (data && data.message ? data.message : 'neznámá chyba'));
            btns.forEach(function(b) {{ b.disabled = false; }});
        }}
    }})
    .catch(function(err) {{
        alert('Chyba spojení: ' + err);
        btns.forEach(function(b) {{ b.disabled = false; }});
    }});
}}
fetch('/konzdat/approve.php?slug={slug}')
    .then(function(r) {{ return r.json(); }})
    .then(function(data) {{
        if (data && data.status === 'ok' && typeof data.approved !== 'undefined') {{
            updateApprovalUI(!!data.approved);
        }}
    }})
    .catch(function() {{}});
</script>'''

        if meta.get("ill"):
            illustration_html = (
                f'<figure class="illustration-box">\n'
                f'            <img src="../../{meta["ill"]}" alt="{meta["title"]}">\n'
                f'            <figcaption>{meta["caption"]}</figcaption>\n'
                f'        </figure>'
            )
        else:
            illustration_html = ""

        issue_code = (app_val if isinstance(app_val, str) and app_val else upcoming_log).upper()
        html_full = HTML_ARTICLE_TEMPLATE.format(
            num=meta["num"],
            title=meta["title"],
            subtitle=meta["subtitle"],
            issue_code=issue_code,
            illustration_html=illustration_html,
            body_html=body_html,
            approve_top_html=approve_top_html,
            approve_bottom_html=approve_bottom_html,
            approve_script_html=approve_script_html
        )
        with open(os.path.join(art_dir, "clanek.html"), "w", encoding="utf-8") as f:
            f.write(html_full)
        with open(os.path.join(art_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html_full)

        # Convert clean Markdown to ASCII txt
        txt_body = markdown_to_txt(md_body)
        txt_full = (
            f"{'='*78}\n"
            f"  THE OBSERVATOŘ KONZDAT // TRAKTÁT {meta['num']}\n"
            f"  {meta['title']}\n"
            f"  {meta['subtitle']}\n"
            f"{'='*78}\n\n"
            f"[Vyobrazení: {meta['caption']}]\n\n"
            f"{txt_body}\n"
        )
        with open(os.path.join(art_dir, "clanek.txt"), "w", encoding="utf-8") as f:
            f.write(txt_full)

        # Compile clanek.pdf via xelatex (if available)
        import shutil
        if shutil.which("xelatex"):
            cmd = ["xelatex", "-interaction=nonstopmode", f"-output-directory={art_dir}", tex_path]
            subprocess.run(cmd, cwd=art_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        # If this is 00_perex, also populate /home/kof/src/konzdat/perex/ for dedicated /konzdat/perex/ URL
        if slug.startswith("00_"):
            import shutil
            perex_dir = os.path.join(KONZDAT_ROOT, "perex")
            os.makedirs(perex_dir, exist_ok=True)
            perex_html = html_full.replace(f'src="../../{meta["ill"]}"', f'src="../{meta["ill"]}"')
            with open(os.path.join(perex_dir, "index.html"), "w", encoding="utf-8") as f:
                f.write(perex_html)
            with open(os.path.join(perex_dir, "clanek.html"), "w", encoding="utf-8") as f:
                f.write(perex_html)
            with open(os.path.join(perex_dir, "clanek.md"), "w", encoding="utf-8") as f:
                f.write(md_full.replace(f"](../../{meta['ill']})", f"](../{meta['ill']})"))
            with open(os.path.join(perex_dir, "clanek.txt"), "w", encoding="utf-8") as f:
                f.write(txt_full)
            pdf_src = os.path.join(art_dir, "clanek.pdf")
            if os.path.exists(pdf_src):
                shutil.copyfile(pdf_src, os.path.join(perex_dir, "clanek.pdf"))

        print(f"[OK] Rebuilt {slug} (MD, HTML, TXT, TEX, PDF)")
        article_links.append((meta["num"], meta["title"], meta["subtitle"], slug, is_approved_current, is_past, app_val))

    # Rebuild clanky/index.html
    cards = []
    app_curr_total = sum(1 for n, _, _, _, ap_c, _, _ in article_links if n != "PEREX" and ap_c)
    non_perex_total = sum(1 for n, _, _, _, _, _, _ in article_links if n != "PEREX")

    for num, title, subtitle, slug, is_approved_current, is_past, app_val in article_links:
        is_perex = (num == "PEREX")
        badge_style = "background:#a00; color:#fff;" if is_perex else "background:#222; color:#eee;"
        url_prefix = "/konzdat/perex/" if is_perex else f"{slug}/clanek.html"
        
        status_data = "perex" if is_perex else ("current" if is_approved_current else ("past" if is_past else "unapproved"))

        if is_perex:
            approve_btn_card = '<a href="/konzdat/perex/" class="fmt-btn html" style="font-weight:bold; border-color:#a00; color:#a00;">Stálá adresa: /konzdat/perex/ (mimo tisk čísla)</a>'
            delete_btn = ""
        else:
            if is_approved_current:
                b_cls = "fmt-btn approve-card-btn is-approved"
                b_txt = f"✓ APPROVED (V ČÍSLE {upcoming_tag})"
            elif is_past:
                b_cls = "fmt-btn approve-card-btn is-past"
                b_txt = f"✓ VYŠLO V {app_val}"
            else:
                b_cls = "fmt-btn approve-card-btn"
                b_txt = f"☐ APPROVE DO {upcoming_tag}"
            
            sim_card_btn = '<a href="/kucharka/" target="_blank" class="fmt-btn" style="background:#0000aa; color:#ffff55; font-weight:bold; border-color:#000;">💻 ONLINE SIMULÁTOR (/kucharka/)</a> ' if "kucharka" in slug else ""
            approve_btn_card = f'{sim_card_btn}<button type="button" class="{b_cls}" data-slug="{slug}" onclick="toggleCardApproval(\'{slug}\', this)">{b_txt}</button>'
            delete_btn = f'<button type="button" class="fmt-btn del-btn" style="color:#a00; border-color:#a00; font-weight:bold; margin-left:auto;" onclick="deleteArticle(\'{slug}\')">🗑 SMAZAT</button>'

        cards.append(f"""
        <li class="art-card" id="card-{slug}" data-status="{status_data}" style="{'border: 2px solid #a00; background: #ece4e4;' if is_perex else ''}">
            <div class="art-header">
                <span class="badge" style="{badge_style}">{num}</span>
                <a href="{url_prefix}" class="art-link">{title}</a>
            </div>
            <p class="art-desc">{subtitle}</p>
            <div class="formats">
                {approve_btn_card}
                <a href="{slug}/clanek.pdf" class="fmt-btn pdf">PDF (600 DPI)</a>
                <a href="{slug}/clanek.html" class="fmt-btn html">HTML</a>
                <a href="{slug}/clanek.md" class="fmt-btn md">Markdown</a>
                <a href="{slug}/clanek.txt" class="fmt-btn txt">ASCII</a>
                {delete_btn}
            </div>
        </li>
        """)

    index_html = f"""<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>REDAKČNÍ TRAKTÁTY // THE OBSERVATOŘ KONZDAT</title>
    <style>
        @font-face {{
            font-family: "UniversLT";
            src: url("/konzdat/assets/fonts/UniversLTStd.woff2") format("woff2"),
                 url("/konzdat/assets/fonts/UniversLTStd.otf") format("opentype");
            font-weight: 400;
            font-style: normal;
            font-display: swap;
        }}
        @font-face {{
            font-family: "UniversLT";
            src: url("/konzdat/assets/fonts/UniversLTStd-Bold.woff2") format("woff2"),
                 url("/konzdat/assets/fonts/UniversLTStd-Bold.otf") format("opentype");
            font-weight: 700;
            font-style: normal;
            font-display: swap;
        }}
        body {{
            background: #e6e6e6;
            color: #1c1c1c;
            font-family: "IBM Plex Mono", monospace;
            max-width: 940px;
            margin: 0 auto;
            padding: 28px 20px;
        }}
        header {{
            border-top: 3px solid #222;
            border-bottom: 2px solid #222;
            padding: 12px 0;
            text-align: center;
            margin-bottom: 20px;
        }}
        h1 {{
            font-family: "UniversLT", "Helvetica Neue", Helvetica, Arial, sans-serif;
            font-size: 20pt;
            line-height: 1.2;
            font-weight: 700;
            letter-spacing: -0.01em;
            font-kerning: normal;
            -webkit-font-smoothing: antialiased;
            margin: 0 0 6px 0;
            color: #111;
        }}
        .lead {{ font-size: 9pt; margin: 0; color: #333; }}
        .top-nav {{
            background: #d4d4d4;
            border: 1px solid #444;
            padding: 8px 12px;
            margin-bottom: 14px;
            font-size: 8.5pt;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }}
        .top-nav a {{ color: #111; font-weight: bold; text-decoration: none; }}
        .top-nav a:hover {{ text-decoration: underline; }}
        .filter-bar {{
            background: #ddd;
            border: 1px solid #666;
            padding: 8px 12px;
            margin-bottom: 18px;
            font-size: 8.5pt;
            display: flex;
            gap: 8px;
            align-items: center;
            flex-wrap: wrap;
        }}
        .filter-btn {{
            cursor: pointer;
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            padding: 3px 8px;
            border: 1px solid #555;
            background: #eee;
        }}
        .filter-btn.active {{
            background: #222;
            color: #fff;
            border-color: #000;
        }}
        ul.art-list {{ list-style: none; padding: 0; margin: 0; }}
        li.art-card {{
            background: #ededed;
            border: 1px solid #666;
            padding: 14px;
            margin-bottom: 12px;
            box-shadow: 2px 2px 0px #999;
            transition: opacity 0.3s ease;
        }}
        .art-header {{ display: flex; align-items: baseline; gap: 10px; }}
        .badge {{ font-size: 8.5pt; font-weight: bold; padding: 2px 6px; }}
        a.art-link {{
            font-family: "UniversLT", "Helvetica Neue", Helvetica, Arial, sans-serif;
            color: #111;
            font-weight: 700;
            font-size: 11pt;
            line-height: 1.3;
            font-kerning: normal;
            -webkit-font-smoothing: antialiased;
            text-decoration: none;
        }}
        a.art-link:hover {{ text-decoration: underline; }}
        p.art-desc {{
            font-family: "Linux Libertine O", Georgia, serif;
            font-style: italic;
            font-size: 10.5pt;
            margin: 6px 0 10px 0;
            color: #333;
        }}
        .formats {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
        .fmt-btn {{
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            padding: 3px 7px;
            text-decoration: none;
            border: 1px solid #444;
            color: #222;
            background: #eee;
            cursor: pointer;
        }}
        .fmt-btn.pdf {{ background: #222; color: #fff; border-color: #000; }}
        .fmt-btn:hover {{ background: #000; color: #fff; }}
        .approve-card-btn {{ font-weight: bold; border-width: 1.5px; }}
        .approve-card-btn.is-approved {{ background: #004d40; color: #fff; border-color: #002b24; }}
        .approve-card-btn.is-past {{ background: #555; color: #eee; border-color: #333; }}
        .del-btn:hover {{ background: #a00; color: #fff; }}
        footer {{
            margin-top: 28px;
            border-top: 2px solid #444;
            padding-top: 10px;
            text-align: center;
            font-size: 8.5pt;
        }}
    </style>
</head>
<body>
    <div class="top-nav">
        <a href="/konzdat/">[← Zpět na hlavní vydání {upcoming_log}]</a>
        <span>V ČÍSLE {upcoming_tag}: <b id="catalog-app-count" style="background:#004d40; color:#fff; padding:1px 6px;">{app_curr_total} / {non_perex_total} ČLÁNKŮ</b></span>
        <a href="/konzdat/clanky/cislo.php" style="background:#004d40; color:#fff; padding:3px 10px; text-decoration:none; font-weight:bold;">★ ZOBRAZIT POUZE ČLÁNKY V ČÍSLE {upcoming_tag} →</a>
        <a href="/konzdat/perex/">[Perex: /konzdat/perex/]</a>
    </div>

    <div class="filter-bar">
        <span>FILTR KATALOGU:</span>
        <button type="button" class="filter-btn active" onclick="filterCatalog('all', this)">Všechny traktáty ({non_perex_total})</button>
        <button type="button" class="filter-btn" style="background:#004d40; color:#fff; font-weight:bold;" onclick="filterCatalog('current', this)">★ Jen zařazené v {upcoming_tag} ({app_curr_total})</button>
        <button type="button" class="filter-btn" onclick="filterCatalog('unapproved', this)">☐ Nezařazené</button>
        <button type="button" class="filter-btn" onclick="filterCatalog('past', this)">Archiv starších čísel</button>
    </div>

    <header>
        <h1>THE OBSERVATOŘ KONZDAT // REDAKČNÍ TRAKTÁTY</h1>
        <p class="lead">KATALOG SAMOSTATNÝCH ČLÁNKŮ PRO VYDÁNÍ {upcoming_log} | ČLÁNKY SE MEZI ČÍSLY NEOPAKUJÍ</p>
    </header>

    <ul class="art-list" id="articles-list">
        {''.join(cards)}
    </ul>
    <footer>
        COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT // --τέχνη &amp; kof
    </footer>
    <script>
    var UPCOMING_ISSUE = "{upcoming_log}";
    var UPCOMING_TAG = "{upcoming_tag}";

    function filterCatalog(mode, btn) {{
        document.querySelectorAll('.filter-btn').forEach(function(b) {{ b.classList.remove('active'); }});
        if (btn) btn.classList.add('active');
        var cards = document.querySelectorAll('li.art-card');
        cards.forEach(function(c) {{
            var st = c.getAttribute('data-status');
            if (mode === 'all') {{
                c.style.display = '';
            }} else if (mode === 'current') {{
                c.style.display = (st === 'current') ? '' : 'none';
            }} else if (mode === 'unapproved') {{
                c.style.display = (st === 'unapproved') ? '' : 'none';
            }} else if (mode === 'past') {{
                c.style.display = (st === 'past') ? '' : 'none';
            }}
        }});
    }}

    function refreshCatalogButtons(map) {{
        var btns = document.querySelectorAll('.approve-card-btn');
        var currCnt = 0;
        btns.forEach(function(b) {{
            var slug = b.getAttribute('data-slug');
            var val = map ? map[slug] : false;
            b.disabled = false;
            b.classList.remove('is-approved', 'is-past');
            var card = document.getElementById('card-' + slug);
            if (val === UPCOMING_ISSUE || val === UPCOMING_TAG || val === true) {{
                currCnt++;
                b.classList.add('is-approved');
                b.textContent = '✓ APPROVED (V ČÍSLE ' + UPCOMING_TAG + ')';
                if (card) card.setAttribute('data-status', 'current');
            }} else if (typeof val === 'string' && val) {{
                b.classList.add('is-past');
                b.textContent = '✓ VYŠLO V ' + val;
                if (card) card.setAttribute('data-status', 'past');
            }} else {{
                b.textContent = '☐ APPROVE DO ' + UPCOMING_TAG;
                if (card) card.setAttribute('data-status', 'unapproved');
            }}
        }});
        var el = document.getElementById('catalog-app-count');
        if (el) el.textContent = currCnt + ' / ' + btns.length + ' ČLÁNKŮ';
    }}

    function toggleCardApproval(slug, btn) {{
        if (btn) {{ btn.disabled = true; btn.textContent = 'Ukládám...'; }}
        fetch('/konzdat/approve.php', {{
            method: 'POST',
            headers: {{'Content-Type': 'application/json'}},
            body: JSON.stringify({{slug: slug, toggle: true}})
        }})
        .then(function(r) {{ return r.json(); }})
        .then(function(data) {{
            if (data && data.status === 'ok' && data.map) {{
                refreshCatalogButtons(data.map);
            }} else {{
                alert('Chyba: ' + (data && data.message ? data.message : 'neznámá chyba'));
                if (btn) btn.disabled = false;
            }}
        }})
        .catch(function(err) {{
            alert('Chyba spojení: ' + err);
            if (btn) btn.disabled = false;
        }});
    }}

    function deleteArticle(slug) {{
        if (!confirm('VAROVÁNÍ: Opravdu chcete článek "' + slug + '" smazat a přesunout do koše (.trash)?')) return;
        fetch('/konzdat/delete_clanek.php', {{
            method: 'POST',
            headers: {{'Content-Type': 'application/json'}},
            body: JSON.stringify({{slug: slug}})
        }})
        .then(function(r) {{ return r.json(); }})
        .then(function(data) {{
            if (data && data.status === 'ok') {{
                var card = document.getElementById('card-' + slug);
                if (card) {{
                    card.style.opacity = '0';
                    setTimeout(function() {{ card.remove(); }}, 300);
                }}
                alert(data.message);
            }} else {{
                alert('Chyba: ' + (data && data.message ? data.message : 'neznámá chyba'));
            }}
        }})
        .catch(function(err) {{ alert('Chyba spojení: ' + err); }});
    }}

    fetch('/konzdat/approve.php')
        .then(function(r) {{ return r.json(); }})
        .then(function(data) {{
            if (data && data.status === 'ok' && data.map) {{
                refreshCatalogButtons(data.map);
            }}
        }})
        .catch(function() {{}});
    </script>
</body>
</html>
"""
    with open(os.path.join(CLANKY_ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    print("[OK] Rebuilt clanky/index.html")


if __name__ == "__main__":
    process_all_articles()

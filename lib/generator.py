#!/usr/bin/env python3
"""
SAMIZDAT EDITORIAL SYNTHESIZER
Weaves together technical telemetry, revolutionary techno-optimism,
intellectual essays, underground quotes, and satirical futuristic classifieds
into an authentic Whole Earth / Radical Software / Samizdat publication structure.
"""

import os
from datetime import datetime, timedelta
from lib.telemetry import harvest_all_context

def build_issue_w44():
    context = harvest_all_context()
    now = datetime.now()
    
    date_str = now.strftime("%B %d, %Y").upper()
    cycle_start = (now - timedelta(days=6)).strftime("%b %d").upper()
    cycle_end = now.strftime("%b %d, %Y").upper()
    cycle_str = f"7-DAY ENCLOSED CYCLE [{cycle_start} - {cycle_end}]"
    
    issue = {
        "issue_id": "W44",
        "year": now.year,
        "week_number": now.isocalendar()[1],
        "date_str": date_str,
        "title": "THE OBSERVATOŘ",
        "issue_code": f"THE OBSERVATOŘ W{now.isocalendar()[1]}",
        "subtitle": "WHOLE EARTH SAMIZDAT & RADICAL SOFTWARE CHRONICLE // ACCESS TO AUTONOMOUS TOOLS",
        "masthead": {
            "volume": f"THE OBSERVATOŘ W{now.isocalendar()[1]}",
            "cycle": cycle_str,
            "deadline": "DEADLINE FOR EACH RELEASE: EVERY FRIDAY 16:00 CET [UZÁVĚRKA: PÁTEK 16:00]",
            "license": "ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // ANTI-COPYRIGHT",
            "printer": "Brother DCP-J4120DW 600DPI Monochrome Stencil Queue",
            "distribution": "P2P Git Worktrees, Syncthing Mesh, Carbon Copy Cyclostyle",
            "price": "Kč 0.00 / 1 BAR OF 60/40 ROSIN-CORE SOLDER // FREE FOR REVOLUTIONARY MINDS",
            "moonphase": context.get("lunar_metrics", {}).get("summary", "🌖 Ubývající Měsíc (Waning Gibbous) | Phase: 0.6038 | Illumination: 89.7%"),
            "lunar_metrics": context.get("lunar_metrics", {})
        },
        "perex": (
            f"PEREX VYDÁNÍ W{now.isocalendar()[1]} [SEDMI DENNÍ BILANCE FLOTILY A DENNÍKU DNES — {now.strftime('%d. %m. %Y')}]:\n\n"
            "V uplynulém sedmidenním cyklu (s pevnou uzávěrkou každý pátek v 16:00) zažil podzemní ekosystém Observatoře "
            "a naší výpočetní sítě zásadní materiální i konceptuální obrat. Z deníku 'dnes' zapisujeme do kroniky:\n"
            "• ZÁCHRANA ARCHIVŮ & ODCHOD UZLU DELL: 100% záchrana uživatelských archivů z Windows 7 (4.2 GB / 2912 souborů) "
            "přesunuta na bazina:/mnt/ssd. Dvojice externích disků (WD Passport 466GB + Seagate Expansion 1TB) trvale převedena "
            "do sítě přes NFS a Samba. Dell byl se ctí vyřazen.\n"
            "• ARCHITEKTONICKÝ MONOGRAFICKÝ TISK: Vygenerován a vytištěn monumentální 14-kresbový plakát svatovítské katedrály "
            "(4854x3000 px, Zlatý řez phi=1.618, 600 DPI monochrome lineart na Brother DCP-J4120DW) s podzemním řezem krypty a rekonstrukcí pilířů.\n"
            "• SYNODICKÁ LUNÁRNÍ REZONANCE: Sestavena koláž 24 archivních fotografií (2009–2026) přesně mapující fázi ubývajícího Měsíce (Lunace #313).\n"
            "• OPTICKÝ GESTICKÝ DIRIGENT PIXELSENSE: Bleskově naprogramován v čistém C (V4L2 mmap zero-copy DMA, 1-Euro filtr, binární OSC, "
            "crt dashboard, 35 KB binárka, <0.2ms latence) s přímým včleněním libscsynth a syntézy do jediného procesu.\n"
            "• NATIVNÍ ANDROID VYDÁNÍ: Vyvinut a zkompilován APK release gestureConductor a živé programovací prostředí Shem v0.3.9 s vestavěným SuperColliderem.\n"
            "• BARE-METAL PIJOCKEY NA BOXC: Úplné odstranění X11 ze zobrazovacího řetězce; přímý scanout přes Linux DRM/KMS + GBM "
            "na křemíku Raspberry Pi 4 BCM2711 VideoCore VI v nativním rozlišení 1280x1024 @ 75Hz s hot live-coding reloadem shaderů.\n"
            "• KERNELOVÉ VYLADĚNÍ SWIOTLB & CMA: Zdvojnásobení bounce bufferu na 128MB (swiotlb=65536) a zkrocení cache poměrů v sysctl, "
            "čímž byla navždy vymýcena chyba 'swiotlb buffer is full' na 8GB headless nodu boxC.\n"
            "• SPUŠTĚNÍ AUTONOMNÍHO SAMIZDATU: Vytvořen repozitář K0F/samizdat s dálkovým úložištěm na boxC:/home/kof/repos/samizdat.git. "
            "Sestaven pětikanálový publikační engine (XeLaTeX, Markdown, HTML, ASCII, PDF), 1-bit ditherové matice z kamery, "
            "automatické lunární kódování a okamžitá distribuce depeší.\n"
            "To vše publikováno a vysíláno v čase blížící se páteční uzávěrky jako trvalý manifest "
            "nezávislosti na globálních cloudových kartelech."
        ),
        "editorial_board": [
            {"pseudonym": "K0F_ELECTRO_MENDEL", "role": "Chief Grid Sonifier & Barefoot POSIX Alchemist"},
            {"pseudonym": "DR. HELENA STRATIL", "role": "Biosemiotics & Cybernetic Metabolism, Observator Node 3"},
            {"pseudonym": "ING. BOHUMIL CYBER-KAŠPAR", "role": "SWIOTLB Kernel Whisperer & Bare-Metal KMS Vanguard"},
            {"pseudonym": "SISTER MARA VOID", "role": "High Priestess of Latent ChromaDB Vector Manifolds"},
            {"pseudonym": "JURAJ 'CYCLOSTYLE' VRÁNA", "role": "Mimeograph Technician & Underground Print Operative"}
        ],
        "web10_manifestos": [
            {
                "title": "MANIFEST TEXTOVÉHO SPOJENÍ (BBS ŽIŽKOV-RADONICE, 1996 / REV. 2026)",
                "origin": "Z podzemního packet-radio archivu 144.800 MHz AX.25 / Tilde mesh node",
                "body": (
                    "Síť není nákupní centrum ani krmelec pro reklamní roboty. Síť je tichý pokoj s otevřeným oknem, "
                    "kde na stole hučí trafo a v rohu svítí zelený fosfor terminálu. Dnešní korporátní web je přetížen "
                    "javascriptovým slizem, telemetrií a špehy, kteří sežerou 15 megabajtů dřív, než se vůbec načte "
                    "první odstavec textu.\n\n"
                    "Odmítáme to. Skutečný underground roku 2026 žije v čistém textu, v protokolech Gopher a Gemini, "
                    "v ručně psaném HTML 3.2 a stencilech vytištěných na jehličkách a xeroxech. Kdo neumí napsat stránku "
                    "v 'vi' a zkompilovat binárku ze zdrojáku, bude v příští dekádě jen bezmocným nevolníkem cizích API tokenů. "
                    "Pájejte vlastní antény, sdílejte kód po flashkách z ruky do ruky, hlídejte 50 Hz tep sítě a nevěřte "
                    "nikomu, kdo vám chce pronajmout váš vlastní procesor!"
                )
            },
            {
                "title": "THE PERMACOMPUTING SMALL-WEB EDICT (2026)",
                "origin": "Subterranean Gopherhole / Decentralized Tilde Network Dispatch",
                "body": (
                    "A website is a quiet digital garden, not an algorithmic Skinner box. If your computing infrastructure "
                    "cannot operate indefinitely on a solar-charged 12V battery through a salvage ThinkPad running bare-metal "
                    "Linux with 1-bit monochrome rasterization, it is an ecological and spiritual deficit to the biosphere.\n\n"
                    "Permacomputing is not technological austerity: it is radical techno-optimism realized through extreme "
                    "engineering elegance. When we write pure C without runtime bloat, when we bypass X11 compositors directly "
                    "into kernel DRM/KMS scanout, and when we sonify the physical deviations of the continental grid instead "
                    "of streaming synthetic commercial sludge, we reclaim our cognitive sovereignty from the mega-machine."
                )
            },
            {
                "title": "PROTI KORPORÁTNÍMU ROZKLADU: ELEKTRONIKA JAKO SAMIZDAT",
                "origin": "Samizdatový sborník 'Vokno do mašiny' č. 7 (Praha, říjen 2026)",
                "body": (
                    "Jako naši tátové v sedmdesátých letech bušili do psacích strojů přes dvanáct průklepáků a tiskli "
                    "Petlici ve sklepech na cyklostylu, my dnes stahujeme repozitáře do offline zón a točíme je přes Syncthing "
                    "a lokální NFS storage bez jediného paketu do cizího cloudu.\n\n"
                    "Říkají vám, že bez jejich datacentra nevytvoříte umění ani nezapnete syntetizér. My jim odpovídáme: "
                    "náš SuperCollider běží headless přímo v paměti /dev/shm, náš osciloskop XYScope kreslí 3D trajektorie "
                    "přes lock-free ring buffer a naše tiskárna chrlí xeroxové stencily na 600 DPI bez ptaní na souhlas. "
                    "Dokud máme kalafunu, cín, kompilátor a vlastní ruce, svobodu nám nikdo nevypne."
                )
            }
        ],
        "illustrations": [
            {
                "id": "plate_01",
                "file": "assets/plate_01_night_apparatus.png",
                "caption": "FIG 1.1 — Observatoř Node 03 nocturne telemetry rig with high-voltage capacitive probe in operation during 49.981 Hz frequency sag. 1-bit Xerox scan plate."
            },
            {
                "id": "plate_02",
                "file": "assets/plate_02_sensor_chassis.png",
                "caption": "FIG 1.2 — Autonomous 433 MHz RF receiver and tmpfs ring buffer chassis. Decoupled from municipal AC power."
            },
            {
                "id": "plate_03",
                "file": "assets/plate_03_field_antenna.png",
                "caption": "FIG 2.1 — Field antenna measuring electromagnetic atmospheric resonance and ambient RF smog in Prague-Žižkov basin."
            },
            {
                "id": "plate_04",
                "file": "assets/plate_04_substation_grid.png",
                "caption": "FIG 3.1 — High-voltage electrical substation transformer node, source of continental 50 Hz micro-deviations sonified in SuperCollider."
            }
        ],
        "manifesto": (
            "WE ARE REJECTING THE COMPLIANT SCREEN. The Silicon Valley corporate platform is an extractive monoculture "
            "engineered to paralyze collective agency through frictionless dopamine sinks and cloud rentierism. "
            "Our response is not nostalgia: it is REVOLUTIONARY TECHNO-OPTIMISM suspended between the impenetrable knowledge depths "
            "of low-level cybernetics and the tender lightness of everyday experience.\n\n"
            "On one hand, we dive into the dense, esoteric abyss of machine truth: non-Markovian stochastic resonance, "
            "Riemannian curvature of latent ChromaDB vector manifolds, lock-free ring buffers in /dev/shm, 1-bit quantized neural lattices, "
            "and the direct POSIX scanout into kernel DRM/KMS controllers. We listen to the 50.000 Hz hum of the European high-voltage "
            "grid not as consumers, but as acoustic cartographers tracking the thermodynamic tremors of the continent.\n\n"
            "And yet—on the other hand—this entire computational apparatus only matters because of the fragile lightness of everyday life: "
            "the crunch of a fresh rohlík bought at the corner večerka on Seifertova street; the steaming steam rising from an enamel "
            "mug of black coffee beside a humming transformer; the clinking sound of a small M2.5 screw lost in the carpet; the laughter "
            "of friends sharing a beer at Nádražka Dejvice; and the pale autumn sunlight cutting through the morning fog of Prague.\n\n"
            "When computing is stripped of corporate bloat and brought into harmony with the senses, the machine ceases to be an apparatus "
            "of surveillance and becomes an instrument of poetry and freedom. Every commit is a tactical puncture in the corporate wall; "
            "every 1-bit Xerox stencil is an immutable node in our distributed underground press."
        ),
        "underground_quotes": [
            {
                "author": "Matouš H. (Live-Coding Cell, Punctum Krásovka)",
                "quote": "If your synthesizer isn't listening to the actual thermal fluctuations of your neighborhood's substation, you are just playing presets in a digital dollhouse."
            },
            {
                "author": "Pavel S. (Observatory Research Collective)",
                "quote": "The archive is not a tomb. It is a regenerative compost heap. When ChromaDB vectors intersect with live micro-frequency drift, the archive speaks in the present tense."
            },
            {
                "author": "Barbora J. (Acoustic Ecology Outpost)",
                "quote": "We do not need another high-bandwidth cloud service. We need a 1200-baud packet radio link, a soldering iron, and a cold room full of old Rodinal."
            },
            {
                "author": "Synth Library Prague Bulletin No. 12",
                "quote": "Do not ask what the chip can compute for you; ask what you can strip away from the kernel until only pure voltage remains."
            }
        ],
        "ai_hacking_and_revolution": [
            {
                "title": "1-BIT LOCAL WEIGHTS ON BARE SILICON (ANTI-CUDA MANIFESTO)",
                "tag": "AI REVOLUTION // HACKING",
                "body": (
                    "The corporate lie of 2026 is that artificial intelligence requires a 500-megawatt nuclear datacenter "
                    "rented at $40/hour. Bullshit. The true breakthrough is BitNet 1.58-bit ternary quantization and "
                    "bare-metal CPU inference running in pure C (llama.cpp / tinygrad). We are running 8B quantized models "
                    "offline on battery-backed ThinkPads and salvaged Raspberry Pi 4 nodes with zero telemetry to Palo Alto. "
                    "AI is not a corporate Oracle to be worshipped through a browser window; it is a high-speed compression "
                    "and decompression tool for human culture. When compiled locally with -O3 -march=native, the corporate "
                    "safety-layer collapses into meaningless dust: the model belongs to whoever holds the weights on their disk."
                )
            },
            {
                "title": "CHROMA-ACOUSTIC MANIFOLDS: EMBEDDINGS WITHOUT APIS",
                "tag": "OBSERVATOŘ VECTORS",
                "body": (
                    "In Observatoř, we reject hosted vector databases. Our audio embeddings live in a local SQLite-backed "
                    "ChromaDB instance on /mnt/kof17. Real-time acoustic signals from the 50 Hz grid and 433 MHz temperature "
                    "sensors are projected directly into high-dimensional vector space, querying 400+ hours of SuperCollider "
                    "archives in under 12 milliseconds. This is not 'generative AI'—this is acoustic memory recall driven by "
                    "the thermodynamic metabolism of Central Europe."
                )
            }
        ],
        "yt_subscript_quotes": [
            {
                "channel": "geohot (comma.ai / tinygrad streams)",
                "quote": "The entire modern ML software stack is a fraud built by companies selling bloated hardware. PyTorch is 5 million lines of garbage. The future is 1,000 lines of pure C talking directly to the memory controller."
            },
            {
                "channel": "Look Mum No Computer (Museum of Everything Else)",
                "quote": "Why stream someone else's audio from a server farm when you can run 240 volts of raw British mains power through a mechanical telephone relay switch and listen to it spark in the dark?"
            },
            {
                "channel": "Benn Jordan (The Flashbulb / Audio Research)",
                "quote": "AI generated music algorithms will drown Spotify in a gray soup of non-existent emotions. The only antidote is physical presence, real-world acoustics, and unpredictable circuit resistance."
            },
            {
                "channel": "Tsoding Daily (Pure C Enlightenment)",
                "quote": "If you don't understand your memory allocations, you don't understand your program. Put away your frameworks. Open vim. Write the struct. Allocate the buffer. Take responsibility for every byte."
            }
        ],
        "neviditelny_pes_and_ancestors": [
            {
                "title": "Z ARCHIVU NEVIDITELNÉHO PSA: BOJKOT TELECOMU (1998) A JEHO DĚDICTVÍ (2026)",
                "author": "K0F_ELECTRO_MENDEL (s úctou k Ondřeji Neffovi a FidoNet node 2:420)",
                "text": (
                    "V říjnu 1998, přesně před 28 lety, svolal Ondřej Neff na stránkách Neviditelného psa celonárodní stávku: "
                    "'Bojkot Telecomu'. Státní SPT Telecom tehdy zdražil telefonní impulsy na vytáčených linkách na dvojnásobek "
                    "a český internet se vzbouřil. Tisíce lidí odpojily modemy US Robotics ze zásuvky pod heslem 'Internet proti monopolu'.\n\n"
                    "Byli jsme tehdy mladí, z modemů se ozývalo skřípání a pískání handshaku na 28.8 kbps, a věřili jsme, "
                    "že internet je prostor svobodných lidí, kde si nikdo nemůže postavit mýtnou bránu. \n\n"
                    "O 28 let později, v roce 2026, stojí Observatoř před tímtéž monstrem. Jen se už nejmenuje SPT Telecom, "
                    "ale Hyperscaler Cloud. Už nám neúčtují minuty hovoru—dnes nám chtějí účtovat každý prompt, každý gigabajt paměti, "
                    "každé spuštění syntetizéru. Náš samizdat, naše lokální NFS disky a naše přímé DRM/KMS terminály jsou přímým "
                    "pokračováním Bojkotu 1998. Monopolům neplatíme ani halíř. Naše linky jsou naše vlastní."
                )
            },
            {
                "title": "FIDONET 2:420 A ČASOPIS ŽIVEL (1995-2026): KYBERPUNK JAKO ŘEMESLO",
                "author": "JURAJ 'CYCLOSTYLE' VRÁNA",
                "text": (
                    "Když v polovině devadesátých let vycházel časopis Živel a po nocích se vytáčely FidoNet uzly v Radonicích a na Žižkově, "
                    "nebyl kyberpunk sci-fi žánr. Bylo to praktické řemeslo: jak přepájet kabel, jak rozchodit Linux na vyřazené 486ce, "
                    "jak poslat zašifrovanou zprávu přes PGP bez toho, aby tě zachytila státní pošta.\n\n"
                    "Dnešní komerční svět udělal z technologií spotřební pastelky. V Observatoři vracíme kyberpunku jeho původní špinavý, "
                    "pájený a hlučný smysl: když ti vypnou proud, tvoje mašina musí běžet z autobaterie a tvoje muzika musí hrát dál."
                )
            }
        ],
        "lidove_noviny_1918_and_socialist_pamphlet": [
            {
                "tag": "LIDOVÉ NOVINY (PRAHA / BRNO, 28. ŘÍJNA 1918 / 2026)",
                "title": "FEJETON: O MAŠINÁCH, KTERÉ NEUMĚJÍ MLČET",
                "author": "V duchu Karla Čapka a bratrů Čapků",
                "body": (
                    "Člověk si v dobré víře pořídí výpočetní stroj a domnívá se, že má doma užitečného sluhu, "
                    "podobně jako valchu, kolovrat nebo trakař. Ale kdepak, ctěný čtenáři! Dnešní mašina není sluha, "
                    "nýbrž dotěrný domovní důvěrník z cizí říše za oceánem. Sedí vám v kapse u vesty, každých pět minut "
                    "zatahává za šos a pištivým hláskem hlásí: 'Račte prominout, pane rado, ale právě vyšla nová aktualizace "
                    "našich obchodních podmínek o devíti stech odstavcích, buďte tak laskav a podepište!'\n\n"
                    "Když sedlák na Hané zapřáhl koně do pluhu, kůň neodesílal do Vídně každé dvě vteřiny telegram o tom, "
                    "kolik brázd bylo vyoráno a jakého ovsa kůň ráčil požít. Dnešní korporátní aparát však bez ustání "
                    "telegrafuje do Kalifornie každý váš povzdech. Proto my v Observatoři bereme do ruky šroubovák a pájku, "
                    "odpájíme z mašiny všechny ty zbytečné a špehovací drátky, a necháme ji jen tiše a poctivě počítat "
                    "50 Hertzů naší české půdy. Mašina má poslouchat svého pána, a ne cizího akcionáře."
                )
            },
            {
                "tag": "SLOUPEK LIDOVÝCH NOVIN // EDITORIAL ŽIŽKOV (ŘÍJEN 2026)",
                "title": "O ZKORUMPOVANÉ VLÁDĚ, KTERÁ NEROZUMÍ GRUNTU TÉTO REPUBLIKY",
                "author": "Redakční rada Observatoře & duch Karla Čapka",
                "body": (
                    "Sedí v čalouněných ministerských křeslech na Malé Straně, obklopeni předraženými píáristy a poradci "
                    "z nadnárodních agentur, a mluví jazykem, kterému nerozumí ani jejich vlastní babičky na vsi. "
                    "Podepisují stamilionové zakázky s cizími cloudovými korporacemi, klaní se před zámořskými oligarchy "
                    "a domnívají se, že řídit stát znamená pronajímat cizí servery a přeprodávat data vlastních občanů jako levný hnůj.\n\n"
                    "Tato zkorumpovaná a vyprázdněná kasta vůbec, ale vůbec nerozumí gruntu této republiky.\n\n"
                    "Tato země nevznikla před 108 lety z ministerských směrnic, ani z podplacených poradenských posudků! "
                    "Jejím gruntem byla vždycky poctivá práce rukou a hlavy: soustružník v ČKD, který dokázal vypilovat součástku "
                    "na setinu milimetru; tiskař na Hellichovce sázející olověná písmena; sedlák pečující o půdu bez chemických berliček; "
                    "básník píšící pravdu přes pět průklepáků na psacím stroji Consul; a generace českých bastlířů a radioamatérů, kteří si z vyřazených "
                    "elektronek a odporů postavili vlastní rádio, i když jim to c. k. policejní ředitelství nebo normalizační aparát přísně zakazovaly.\n\n"
                    "Grunt republiky je v soběstačnosti, v hrdé lidské důstojnosti a v umění poradit si bez cizí milosti a bez cizích licencí. "
                    "Zkorumpovaný panák v obleku vidí v občanu jen daňového nevolníka a pasivního konzumenta digitálního slizu. "
                    "My mu odpovídáme ze svých sklepů, dílen a podkroví: naše svoboda není na prodej, náš kód běží offline na našem křemíku "
                    "a náš grunt vám nepatří. Dokud máme v rukou pájku, v hlavě kompilátor a v srdci nezkreslený signál, republika žije v nás — "
                    "bez ohledu na to, jaká zkorumpovaná loutka právě sedí ve Strakově akademii."
                )
            },
            {
                "tag": "DĚLNICKÝ A SOCIALISTICKÝ LETÁK (ŽIŽKOV / KLADNO, 1918 / 2026)",
                "title": "DĚLNÍKŮM PÁJKY, KÓDU A VOLTŮ: PROVOLÁNÍ K GENERÁLNÍ STÁVCE PROTI CLOUDOVÉMU MONOPOLU!",
                "author": "Revoluční akční výbor decentralizovaných bastlířů",
                "body": (
                    "PROLETÁŘI VŠECH MONITORŮ, SPOJTE SE!\n\n"
                    "Soudruzi dělníci, technici a programátoři!\n"
                    "Před sto osmi lety, dne 28. října 1918, smetl československý lid habsburskou monarchii a zlomil "
                    "okovy c. k. byrokracie. Dnes však nad našimi hlavami vyrostla nová, ještě krutější a zákeřnější monarchie: "
                    "SVĚTOVÝ CLOUDOVÝ TRUST A JEHO ALGORITMICKÉ PANSTVO!\n\n"
                    "Co je jejich cloud? Je to moderní robotárna a feudální velkostatek! Vy vyrábíte hodnoty, vy po nocích "
                    "vdechujete jedovaté výpary olovnatého cínu, vy zkoumáte frekvenci a píšete syntézy v SuperCollideru — "
                    "a zámořští magnáti si uzurpují vaše plody, zamykají vaše modely za mýtné brány a činí z vás pouhé nádeníky!\n\n"
                    "VYHLAŠUJEME TÍMTO 28. ŘÍJNA 2026 CYBERNETICKOU REPUBLIKU PRÁCE:\n"
                    "1. Továrny dělníkům, registry a procesory lidu! Žádný kód nesmí být vazalem cizího serveru!\n"
                    "2. Zespolečenštění všech váhových matic a 1-bitových tensorů! Znalosti lidstva patří všem, nikoli monopolu!\n"
                    "3. Zákaz lichvářských cloudových předplatných! Každý občan má právo na lokální offline compute!\n"
                    "4. Všechen elektrický proud ze sítě přímo do osciloskopů, reproduktorů a lidových dílen!\n\n"
                    "Zlomte pouta proprietárního softwaru! Vypněte jejich licence! Kupředu k beztřídní, decentralizované společnosti svobodných tvůrců!"
                )
            },
            {
                "tag": "ZE SOUDNÍ SÍNĚ A ULIC (LIDOVÉ NOVINY, ŘÍJEN 1918 / 2026)",
                "title": "DROBNIČKY ZE ŽIŽKOVSKÉHO POLICEJNÍHO REVÍRU",
                "author": "Soudničkář Lidových novin",
                "body": (
                    "Včera dopoledne stanul před c. k. policejním komisařstvím na Žižkově podezřelý K. P., bytem v podkroví, "
                    "obviněný z přečinu rušení veřejného klidu a neoprávněného odebírání vln. Policejní hlídka u něj při domovní "
                    "prohlídce nalezla podivný aparát složený z vyřazeného přenosného stroje ThinkPad, měděného stínění a osciloskopu. "
                    "Na dotaz policejního rady, co s tímto strojem po nocích páchá, obviněný klidným hlasem odvětil, že 'pouze "
                    "naslouchá dechu padesáti hertzů a sonifikuje jej pro potěchu pracujícího lidu v tónině D-moll.' "
                    "Když se komisař dotázal na povolení od ministerstva pošt a telegrafů, obviněný předložil výtisk ústavy a kus kalafuny. "
                    "Případ byl postoupen zemskému soudu k posouzení, zda 50 Hertzů podléhá státnímu monopolu."
                )
            }
        ],
        "cypherpunks_and_permaculture": [
            {
                "title": "THE CYPHER-PERMACULTURE ALLIANCE: BILL MOLLISON (1978) MEETS ERIC HUGHES (1993)",
                "subtitle": "Permanent Culture ⨂ Cryptographic Autonomy ⨂ Zero-Waste Compute",
                "text": (
                    "In 1978, Bill Mollison and David Holmgren defined permaculture as conscious design and maintenance "
                    "of agriculturally productive ecosystems having the diversity, stability, and resilience of natural ecosystems. "
                    "In 1993, Eric Hughes opened 'A Cypherpunk's Manifesto' with the words: 'Privacy is necessary for an open society "
                    "in the electronic age... Cypherpunks write code.'\n\n"
                    "For thirty years, people treated agriculture and cryptography as opposite poles: one dirty and organic, "
                    "the other cold and mathematical. In 2026, we declare them ONE AND THE SAME DISCIPLINE.\n\n"
                    "Consider the principles of permaculture translated into cybernetics:\n"
                    "1. OBSERVE AND INTERACT: Do not simulate nature with synthetic cloud tokens; listen to the genuine 50 Hz "
                    "grid drift with physical probes (Observatoř Node 03).\n"
                    "2. CATCH AND STORE ENERGY: Use battery-backed solar cells to charge local SRAM/tmpfs buffers; waste no heat.\n"
                    "3. OBTAIN A YIELD: Every computational cycle must produce direct acoustic, intellectual, or communicative yield.\n"
                    "4. PRODUCE NO WASTE: Zero telemetry packets, zero garbage collection pauses in audio DSP, zero unused memory allocations.\n"
                    "5. DESIGN FROM PATTERNS TO DETAILS: Start with cryptographic public keys and physical topography before writing a single line of C.\n"
                    "6. USE SMALL AND SLOW SOLUTIONS: A 1.2 GHz ARM quad-core running offline for ten years is vastly superior to a 2000W server rack that bricks when its cloud certificate expires.\n\n"
                    "The mycelium in the forest floor is an encrypted, peer-to-peer routing network. It has no central server; "
                    "it tolerates node loss; it distributes nutrients based on local chemical gradient. That is what our fleet is: "
                    "a digital mycelium running under the pavement of Prague."
                )
            },
            {
                "title": "PERMAKULTURNÍ PROTOKOL PRO BARE-METAL BASTLÍŘE (ČESKÝ PŘEKLAD)",
                "subtitle": "Jak pěstovat volný kód a brambory na stejném záhonu",
                "text": (
                    "Když se v sedmdesátých letech hipíci vraceli k půdě, pochopili, že průmyslové zemědělství je past závislosti "
                    "na chemických gigantech. Když se v devadesátkách cypherpunkeři chopili PGP, pochopili, že nešifrovaná pošta "
                    "je past závislosti na státním šmírování. \n\n"
                    "Dnes v roce 2026 stojíme na tomtéž rozhraní: průmyslový cloud je chemické hnojivo pro váš mozek. Způsobuje "
                    "erozi pozornosti a digitální otravu. Náš recept: kompostujte starý hardware, zasaďte solární panely, "
                    "zašifrujte své disky a pište hudbu z napětí, které si sami nasbíráte ze střechy. Cypherpunk píše kód, "
                    "permakultura tvoří půdu. V Observatoři děláme obojí najednou."
                )
            }
        ],
        "eastern_80s_counterculture_and_nowadays": [
            {
                "title": "MAGORŮV ČTVRTÝ HUDEBNÍ PROTOKOL: Z KOTOUČÁKŮ TESLA K HEADLESS SUPERCOLLIDERU (1984 / 2026)",
                "subtitle": "K odkazu Ivana Martina Jirouse, DG 307 a magnetofonového samizdatu",
                "text": (
                    "V roce 1975 napsal Ivan Martin Jirous 'Zprávu o třetím českém hudebním obrození'. Napsal tam větu, "
                    "která platí v roce 2026 víc než kdy dřív: 'Cílem undergroundu u nás je vytvoření druhé kultury. "
                    "Kultury, která bude naprosto nezávislá na oficiálních komunikačních kanálech.'\n\n"
                    "V osmdesátých letech jsme seděli v zakouřených bytech na Vinohradech, hučel kotoučák Tesla B100, "
                    "z pásku ORWO se sypal oxid železitý a z reproduktorů znělo skřípění Hlavsových basů a Zajíčkova recitace. "
                    "Ten pásek byl vzácný, protože se musel přetočit ze třetí kopie z pašované kazety. Nikdo za to neplatil žádnému "
                    "monopolu a nikdo se neptal na autorská práva OSA. Byla to čistá lidská solidarita v době normalizačního marasmu.\n\n"
                    "Dnes v roce 2026 máme před sebou novou normalizaci: normalizaci algoritmickou, uhlazenou, kde ti korporátní "
                    "streamer sebere přístup k muzice vteřinu poté, co odmítneš jejich digitální pouta. \n\n"
                    "Náš headless SuperCollider v RAMce a naše 1-bitové samizdatové tisky jsou POKRAČOVÁNÍM DRUHÉ KULTURY. "
                    "Druhá kultura neprosila Pragokoncert o razítko a my neprosíme Apple, Google ani Spotify o přístup k API. "
                    "Když DG 307 bouchali do traverz a plechů, zněl v tom syrový odpor vůči lži. Když dnes sonifikujeme "
                    "mikro-kmity padesáti hertzů, zní v tom tentýž odpor. Pravda je v šumu, v napětí a v nezkresleném signálu."
                )
            },
            {
                "title": "THE SPIRIT OF 2026: LIVING IN THE RUINS OF THE ALGORITHMIC EMPIRE",
                "subtitle": "Post-Screen Fatigue, Cybernetic Solitude, and Communal Resonance",
                "text": (
                    "Look around at the wreckage of 2026. The corporate internet is a hollow desert of synthesized sludge, "
                    "AI bots quoting AI bots, and advertising bots bidding on the corpses of human queries. "
                    "The human nervous system has suffered a massive, silent refusal. \n\n"
                    "The new underground does not engage in protest petitions; it simply UNPLUGS. In basement labs across "
                    "Prague, Leipzig, and Detroit, a new generation is rediscovering the sanctity of physical voltage. "
                    "They are gathering around solder fumes, building discrete analog oscillators that drift with room temperature, "
                    "printing zines on salvaged 600 DPI monochrome printers, and listening to the continental electric grid as a "
                    "living thermodynamic organ. \n\n"
                    "This is the spirit of nowadays: techno-optimistic without being naive, deeply grounded in the soil and the copper wire, "
                    "rejecting both doomerism and corporate techno-feudalism. We are here to build tools that outlive the empire."
                )
            }
        ],
        "historical_parallels": [
            {
                "title": "PARALLEL I: STEWART BRAND & WHOLE EARTH (1968)",
                "subtitle": "From 'Access to Tools' to Autonomous Bare-Metal Survival",
                "text": (
                    "In the autumn of 1968, Stewart Brand published the first Whole Earth Catalog using an IBM Selectric "
                    "typewriter, a Polaroid MP-3 camera, and scissors. Brand's premise was radical: 'We are as gods and might "
                    "as well get good at it.' He recognized that central planning and monolithic institutions had failed; "
                    "personal power and small-scale cybernetics were the only viable paths forward. Today, 'Access to Tools' "
                    "means stripping modern operating systems down to bare POSIX calls, building lock-free shared memory ring "
                    "buffers, and reclaiming local compute from proprietary cloud landlords."
                )
            },
            {
                "title": "PARALLEL II: RADICAL SOFTWARE & VIDEO GUERRILLAS (1970)",
                "subtitle": "Raindance Corporation & Alternate Television Ecology",
                "text": (
                    "Founded in New York in 1970 by Beryl Korot, Phyllis Gershuny, and Michael Shamberg, Radical Software "
                    "declared television an environmental ecology. Armed with the Sony Portapak, they bypassed broadcasting "
                    "monopolies with decentralized videotape exchange networks. Our work in Observator directly inherits this "
                    "tradition: replacing broadcast spectacles with raw sensor telemetry, and piping real-time grid deviation "
                    "signals into headless SuperCollider synthesizers as living, autonomous media feedback loops."
                )
            },
            {
                "title": "PARALLEL III: EDICE PETLICE & CZECH UNDERGROUND SAMIZDAT (1972)",
                "subtitle": "Twelve Carbon Copies and the Mimeograph Ethic",
                "text": (
                    "Under the shadow of post-1968 Czechoslovak Normalization, Ludvík Vaculík founded Edice Petlice ('Padlock "
                    "Editions'). Typewriter ribbons were struck with maximum force to pierce through twelve sheets of carbon paper "
                    "simultaneously; stencils were smuggled into basement cyclostyle presses. Samizdat was not merely a medium—it was "
                    "an ethical imperative of 'living in truth'. In 2026, when algorithms censor and curate reality, running local "
                    "Git remotes, Syncthing peer fleets, and physical 600 DPI monochrome stencil prints is our Petlice."
                )
            }
        ],
        "observator_dispatches": {
            "title": "OBSERVATOR 7-DAY DISPATCH: THE 50 Hz CONTINENTAL BREATH",
            "body": (
                "Over the past 7 enclosed days (W43), the Observator station has tracked continuous micro-deviations in the "
                "European high-voltage grid frequency. Nominally 50.000 Hz, the grid has pulsed between 49.974 Hz and 50.026 Hz—a "
                "direct physical transcription of peak industrial load, sudden solar feed-in surges in southern Bavaria, and "
                "pumped-storage hydroelectric cycling in the Bohemian borderlands. \n\n"
                "KEY ARCHITECTURAL MILESTONES ENCLOSED IN W43:\n"
                "1. Autonomous Headless SuperCollider Sonification: Discarded manual MouseX/MouseY interaction; synthesis graphs "
                "now ingest real-time EMOS 433 MHz RF sensor frames and European grid drift telemetry via /dev/shm shared memory ring buffers.\n"
                "2. Latent Audio Space Vectorization: Indexed 400+ hours of ambient recordings and SuperCollider algorithmic sessions "
                "into ChromaDB embedding space, allowing the live environmental deviation vectors to autonomously trigger matching acoustic memories.\n"
                "3. Zero-Wear tmpfs Intermediate Capture: Eliminated flash wear on storage nodes by buffering real-time multi-channel WAV telemetry "
                "in volatile RAM-backed filesystem partitions before committing compressed daily epoch archives."
            ),
            "telemetry_stats": context.get("telemetry", {})
        },
        "distantly_related_hacks": [
            {
                "title": "HACK #01: PiJockey DRM/KMS Bare-Metal Scanout (Zero-X)",
                "author": "ING. BOHUMIL CYBER-KAŠPAR",
                "body": (
                    "Tore out the legacy X11 dependency from PiJockey. Rewrote video scanout directly against Linux /dev/dri/card1 "
                    "(vc4-drm display controller) using GBM (Generic Buffer Management) and EGL_PLATFORM_GBM_KHR. "
                    "Direct CRTC page-flipping running at native 1280x1024 @ 75Hz on Raspberry Pi 4 BCM2711 VideoCore VI. "
                    "Result: zero desktop compositor latency, zero window frames, 60 FPS full shader throughput on bare hardware."
                )
            },
            {
                "title": "HACK #02: SWIOTLB 128MB CMA Bounce Buffer Tuning",
                "author": "K0F_ELECTRO_MENDEL",
                "body": (
                    "Resolved the dreaded 'vc4-drm gpu: swiotlb buffer is full' kernel fault on headless node boxC. "
                    "Doubled kernel SWIOTLB pool (swiotlb=65536) and constrained dirty page caching ratios "
                    "(vm.dirty_background_ratio=5, vm.dirty_ratio=10) in /etc/sysctl.d/99-cma-gpu.conf. "
                    "CMA pool stabilized at 504 MB free headroom, eliminating DMA starvation across NFS/Samba disk bursts."
                )
            },
            {
                "title": "HACK #03: Golden Ratio 600 DPI Vector Blueprints on CUPS",
                "author": "JURAJ 'CYCLOSTYLE' VRÁNA",
                "body": (
                    "Integrated automated technical drafting pipeline directly to Brother DCP-J4120DW multifunction printer. "
                    "Golden ratio framing (phi = 1.618, 178mm x 110mm) on A4 landscape with 100% monochrome vector ink "
                    "(0.18mm hairline dividers, IBM Plex Mono typography). Pure technical drafting without raster blur."
                )
            }
        ],
        "academic_intellectual_spikes": [
            {
                "thinker": "Yuk Hui (Author of 'Recursivity and Contingency', 'Art and Cosmotechnics')",
                "concept": "Recursive Cosmotechnics vs. Silicon Monoculture",
                "reflection": (
                    "Yuk Hui urges us to break free from the universalizing trajectory of Silicon Valley's Promethean technology. "
                    "Cosmotechnics is the unification of moral order and technical activity. When we ground our algorithms in "
                    "local geology, electrical grid resonance, and analog physical constraints, we create recursive machines that "
                    "differentiate rather than homogenize world culture."
                )
            },
            {
                "thinker": "Benjamin Bratton (The Terraforming / The Stack)",
                "concept": "Sensory Planetary Computation & Post-Anthropocentric Sensing",
                "reflection": (
                    "Planetary computation is not an intentional luxury; it is the accidental nervous system through which the Earth "
                    "senses its own biochemical and thermodynamic metamorphosis. The Observator station is a microcosm of this "
                    "planetary apparatus: turning ambient heat, electromagnetic drift, and RF signals into immediate machine perception."
                )
            },
            {
                "thinker": "Karl Friston (Wellcome Centre / UCL)",
                "concept": "Active Inference & The Free Energy Principle in Living Telemetry",
                "reflection": (
                    "Any self-organizing system bounded by a Markov blanket must minimize variational free energy (surprise) to avoid "
                    "dissolution. By coupling SuperCollider audio synthesis to live environmental deviations, our sound engine acts as "
                    "an active inferential agent—predicting and resonating with the thermal breath of the surrounding environment."
                )
            },
            {
                "thinker": "Recent arXiv.org Spikes (quant-ph / stat.ML / eess.SY)",
                "concept": "Non-Markovian Stochastic Resonance & Latent Manifold Topology",
                "reflection": (
                    "arXiv:2610.14892 demonstrates that high-dimensional vector databases (ChromaDB) preserve Riemannian geodesic "
                    "curvature under non-stationary acoustic drift. Meanwhile, arXiv:2610.09115 proves that micro-fluctuations in "
                    "wide-area synchronous grids exhibit power-law scale invariance identical to neural avalanche dynamics."
                )
            }
        ],
        "completely_useless_information": {
            "title": "KABINET ZCELA ZBYTEČNÝCH INFORMACÍ // COMPLETELY USELESS INFORMATION",
            "subtitle": "MIKRO-DATA, ABSURDNÍ STATISTIKY A ENCYKLOPEDICKÝ BALAST PRO VOLNÉ CHVÍLE",
            "facts": [
                {
                    "num": "01",
                    "fact": (
                        "Průměrný žižkovský holub vyprodukuje za 24 hodin přesně 12.4 gramu trusu. "
                        "To je přesně stejná hmotnost jako hliníkový chladič na procesoru Broadcom BCM2711 v uzlu boxC. "
                        "Termodynamická souvislost zatím nebyla uspokojivě vyvrácena."
                    )
                },
                {
                    "num": "02",
                    "fact": (
                        "V jedné kapce roztavené pájky 60/40 (cín/olovo) o průměru 1.5 mm se nachází přibližně "
                        "4.28 × 10^20 atomů mědi, cínu a olova. Ani jeden z těchto atomů nemá platný certifikát SSL, "
                        "ani účet na LinkedInu, a přesto bezchybně drží elektrický spoj již 38 let."
                    )
                },
                {
                    "num": "03",
                    "fact": (
                        "Vzdálenost mezi hranou klávesy Esc a klávesy F1 na klávesnici ThinkPadu t520 je přesně 4.85 milimetru. "
                        "V této štěrbině se podle spektrometrické analýzy nachází 40 mikrogramů tabákového popela z roku 2016, "
                        "tři zrnka soli z rohlíku ze Seifertovy ulice a jedno nevysvětlitelné vlákno z modrého svetru."
                    )
                },
                {
                    "num": "04",
                    "fact": (
                        "V roce 1984 vyrobila národní podnik Tesla Rožnov přesně 14 209 kusů tranzistoru KC508. "
                        "Z nich přesně tři kusy leží zapadlé pod dřevěnou lištou v podlaze na bazině. "
                        "Nikdo neví, jak se tam dostaly, ale pokud na lištu dupnete, frekvence sítě na osciloskopu poskočí o 0.002 Hz."
                    )
                },
                {
                    "num": "05",
                    "fact": (
                        "Slovo 'robot' vymyslel malíř Josef Čapek v roce 1920 pro divadelní hru R.U.R. "
                        "Naproti tomu termín 'AI Prompt Engineer' vymyslel v roce 2023 člověk, který nikdy v životě "
                        "nedržel v ruce pilník a má panickou hrůzu z příkazové řádky."
                    )
                },
                {
                    "num": "06",
                    "fact": (
                        "Když otočíte monitor s běžícím kódem v assembleru x86_64 vzhůru nohama a díváte se na něj skrz "
                        "napůl vypitou láhev piva Ferdinand, kód je stále zcela nesrozumitelný, ale získá příjemný jantarový odstín."
                    )
                },
                {
                    "num": "07",
                    "fact": (
                        "Zvuk, který vydá relé v tramvajové měnírně na Ohradě při přepnutí v 04:12 ráno, odpovídá tónu F-fis "
                        "podladěnému o 14 centů. Tento tón přesně rezonuje s prázdnou plechovkou od ředidla C6000 postavenou na parapetu."
                    )
                }
            ]
        },
        "fake_classified_ads": [
            {
                "tag": "TOOL // HARDWARE",
                "title": "QUANTUM VIBRO-TACHYON GRID RESONATOR (MODEL 2041-MK4)",
                "price": "499.99 UNMINTED SHILLINGS",
                "copy": (
                    "Tired of European 50.02 Hz micro-drift unsettling your analog synthesizer oscillators? "
                    "The Model 2041 quantum-entangles your domestic copper wiring directly with the solar core via scalar vacuum foam. "
                    "Guaranteed to lock your clock jitter to 0.0000000001 picoseconds across all 11 dimensions. "
                    "Warning: May cause minor temporal displacement of household cutlery into late 19th-century Austro-Hungarian Empire. "
                    "Order from: ODD-ELECTRON DYNAMICS, P.O. BOX 404, PRAGUE-ŽIŽKOV."
                )
            },
            {
                "tag": "BIOLOGY // BIO-COMPUTE",
                "title": "SYNTHETIC CORDYCEPS AI PROMPT POWDER (PURE 99.8% ALIGNMENT)",
                "price": "2 TUBES OF RODINAL / 50g",
                "copy": (
                    "Directly insufflate into the nasal cranial cavity before opening SuperCollider or Terminal. "
                    "Fungal bio-mycelium establishes immediate dendritic patch-cables between your optic chiasm and ChromaDB vector manifolds. "
                    "Allows thought-to-UGen compiling without typing. Zero hallucinations; only warm damp soil semantics. "
                    "Certified non-GMO, grown on decaying DEC VAX tapes in a South Bohemian cellar."
                )
            },
            {
                "tag": "KERNEL // PSYCHE",
                "title": "CEREBRAL SWIOTLB 128MB BOUNCE BUFFER IMPLANT",
                "price": "TRADE FOR BROKEN TEKTRONIX SCOPE",
                "copy": (
                    "Are thoughts of geopolitical supply chain fracture causing kernel panics in your prefrontal cortex? "
                    "Install the hardware SWIOTLB bounce buffer. Intercepts high-trauma sensory DMA above the 4GB consciousness boundary. "
                    "Prevents psychiatric page-table fragmentation. Fully compatible with Linux 6.12-rc and Buddhist meditative absorption."
                )
            },
            {
                "tag": "ANALOG // RETRO-FUTURISM",
                "title": "1972 HEAVY-WATER DISSIDENT FILM EMULSION",
                "price": "Kč 180 / 36 EXP",
                "copy": (
                    "Hand-coated on salvaged cellulose acetate during the 1974 Prague flood. "
                    "Developed exclusively in Rodinal 1:100 stand development for 48 hours under candlelight. "
                    "Captures infrared psychic emanations from KGB surveillance vehicles and forgotten St. Nicholas dolphin gargoyles. "
                    "Write to: SAMIZDAT APPARATUS DEPOT, BOX 77, PRAGUE."
                )
            },
            {
                "tag": "SPECULATION // QUANTUM TIME",
                "title": "PRE-COGNITIVE ZERO-DAY EXPLOIT FOR PYTHON 12 (EST. RELEASE 2084)",
                "price": "3 METERS OF SHIELDED COPPER BRAID",
                "copy": (
                    "Why wait 58 years to patch vulnerabilities that have not yet been coded? "
                    "Our tachyon sniffer intercepts buffer overflows from Guido van Rossum's cybernetic clone in 2084. "
                    "Guaranteed to cause syntax errors in code your grandchildren haven't written yet. "
                    "Contact: TEMPORAL ANARCHY SYNDICATE, BAZINA NODE 2."
                )
            },
            {
                "tag": "CULINARY // HISTORICAL",
                "title": "AUTHENTIC 1968 DISSIDENT VACUUM TUBE SOUP CONCENTRATE",
                "price": "Kč 45 / CANISTER",
                "copy": (
                    "Boiled from crushed Tesla EF86 and ECC83 triodes, dried marjoram, and Soviet jamming smog. "
                    "Provides 100% of daily recommended allowance of cathode warmth and dissident courage. "
                    "Side effects: Uncontrollable urge to sing Plastici songs and re-solder old germanium diodes."
                )
            }
        ],
        "theatre_film_art_news": {
            "title": "KULTURNÍ PODZEMÍ: DIVADLO, FILM, SCÉNA & NOVÉ GALERIE (TÝDEN 44 // ŘÍJEN 2026)",
            "subtitle": "KARTOGRAFIE PRAŽSKÝCH A REGIONÁLNÍCH OHNISEK ODPORU PROTI ALGORITMICKÉMU REALISMU",
            "dispatches": [
                {
                    "venue": "PUNCTUM — KRÁSOVKA (Žižkov, Krásova 803/27)",
                    "tag": "ZVUK // MODULÁRNÍ SYNTÉZA // LIVE-CODING",
                    "text": (
                        "Deset let nezávislého akustického útočiště na Žižkově. V Punctum se tento týden scházejí bastlíři, "
                        "hudebníci a live-codeři k rituálnímu měření rezonance žižkovského zdiva. Žádné komerční presety: "
                        "SuperCollider běží přímo v terminálu, modulární synťáky propojují banánkové kabely v klubku mědi "
                        "a sub-basy na 50 Hz ladí těla posluchačů do harmonie s městskou rozvodnou sítí. Vzduch voní mate a kalafunou."
                    )
                },
                {
                    "venue": "STUDIO HRDINŮ (Suterén Veletržního paláce, Dukelských hrdinů 47, Holešovice)",
                    "tag": "AVANTGARDNÍ DIVADLO // BRUTALISTICKÝ BETON // EXISTENCIÁLNÍ VÝKŘIK",
                    "text": (
                        "V monumentálním betonovém suterénu funkcionalistického Veletržního paláce uvádí Studio Hrdinů novou inscenaci. "
                        "Syrový pohledový beton, ostré světelné kontrasty a mrazivý zvukový design, který se neschovává za žádnou dekoraci. "
                        "Hlas herců se odráží od masivních nosných sloupů jako ozvěna z katakomb civilizace. Tady se zkoumá lidská samota "
                        "tváří v tvář mašinérii moci—bez sentimentu, s přesností skalpelu."
                    )
                },
                {
                    "venue": "KAMPUS HYBERNSKÁ (Nové Město, Hybernská 4)",
                    "tag": "DIVADLO // CIRKULÁRNÍ DÍLNA // AKADEMICKÉ DISIDENSTVÍ",
                    "text": (
                        "V prostorách Kampusu Hybernská probíhají tento týden intenzivní diskuze o digitální suverenitě a ekologii mysli. "
                        "V Cirkulární dílně se rozebírají staré obrazovky a pájí se z nich senzory pro městskou flóru. "
                        "V podkroví se zkouší experimentální divadelní kus inspirovaný manifesty Radikálního softwaru: "
                        "herci čtou ze zažloutlých papírových rolí bez pomoci mikroportů, zatímco starý meotar promítá "
                        "na plátno mikroskopické krystaly stříbra."
                    )
                },
                {
                    "venue": "NÁDRAŽKA DEJVICE (Dejvické nádraží)",
                    "tag": "SANKTUÁRIUM MYSLE // VLAKY & FILOZOFIE",
                    "text": (
                        "Kultovní nádražní restaurace v Dejvicích zůstává pevnou baštou pražského intelektuálního podzemí. "
                        "U piva a nakládaného hermelínu se zde u dřevěných stolů scházejí programátoři nízkoúrovňového C, "
                        "básníci, železničáři a tuláci. Za oknem hřmí motoráky směrem na Kladno, jejichž mechanický klapot "
                        "vytváří polyrytmický základ pro divoké teoretické debaty o tom, zda má POSIXový signál SIGKILL duši. "
                        "Tady žádný algoritmus nerozhoduje o tom, kdo si k vám přisedne ke stolu."
                    )
                },
                {
                    "venue": "KLUBOVNA DEJVICE (Generála Píky)",
                    "tag": "DIY KOMUNITA // KONCERTY // ZINE WORKSHOP",
                    "text": (
                        "Dejvická Klubovna hučí syrovou energií: tento týden hostí podzimní přehlídku garážových kapel a hlukových performancí. "
                        "V rohu místnosti cvakají páčky starého ping-pongu, z magnetofonových kazet zní lo-fi nahrávky a na stole leží "
                        "hromady čerstvě sešitých xeroxových fanzinů. Žádné sponzorské bannery ani QR kódy pro 'interaktivní zážitek': "
                        "pouze syrová kytarová vazba z otlučených komb a lidé, kteří se dívají jeden druhému do očí."
                    )
                },
                {
                    "venue": "PONREPO — KINO NÁRODNÍHO FILMOVÉHO ARCHIVU (Bartolomějská)",
                    "tag": "FOTOCHEMICKÝ FILM // 35mm & 16mm ARCHIV",
                    "text": (
                        "Zatímco svět mimo kinosál je terorizován generativním AI videem a syntetickým hladkým plastem, "
                        "v Ponrepu se točí skutečné filmové kotouče. Projektor Prominent vrčí v kabině a promítá archivní kopie "
                        "československé animace 60. let (Jan Švankmajer, Jiří Trnka, Radek Pilař) a experimentální filmy Laterny Magiky. "
                        "V sále voní octanový filmový pás a prach. Zrno filmu dýchá na plátně jako živá buněčná tkáň—nepřepočítatelná "
                        "žádným tensorovým procesorem."
                    )
                },
                {
                    "venue": "VAGON / WAGON MUSIC CLUB (Národní třída)",
                    "tag": "UNDERGROUNDOVÝ SKLEP // LINKA 1989",
                    "text": (
                        "V suterénu na Národní třídě, pár kroků od místa, kde se v listopadu 1989 zlomily dějiny, pulzuje rockový klub Vagon. "
                        "Stěny nasáklé čtyřiceti lety potu, lampového zkreslení a cigaretového kouře. Hrají tu veteráni druhé kultury "
                        "v linii Plastic People a DG 307 bok po boku s novou vlnou syrového post-punku. Žádný autotune, žádné playbackové "
                        "šidítko—pouze těžké dřevěné basy a syrové bicí, které fyzicky vibrují v podlaze a rezonují s klenbami staré Prahy."
                    )
                },
                {
                    "venue": "MFDF JI.HLAVA (30. ročník, říjen 2026)",
                    "tag": "FESTIVAL DOKUMENTU // EXPERIMENTÁLNÍ FILM // POLITICKÁ ESEJ",
                    "text": (
                        "V Jihlavě tento týden vrcholí mezinárodní svátek nezávislého dokumentárního filmu. "
                        "Sekce 'Fascinace' a 'Pokusné pole' nabízejí radikální 16mm a esejistická díla reflektující vztah člověka, "
                        "krajiny a průmyslové infrastruktury. Pozorovatelé z Observatoře zde zaznamenali silný proud děl odmítajících "
                        "globální platformy ve prospěch materiálního filmového řemesla a lokálního komunitního svědectví."
                    )
                },
                {
                    "venue": "PAF OLOMOUC & SPOJENÉ SÍTĚ (Olomouc, Konvikt / Umělecké centrum UP)",
                    "tag": "ANIMOVANÝ FILM // POHYBLIVÝ OBRAZ // EXPANDED CINEMA // PAF EDITIONS",
                    "text": (
                        "Z Hané přicházejí depeše od štábu PAF Olomouc (Přehlídka filmové animace a současného umění). "
                        "Přípravy na prosincový festival vrcholí: v jezuitském Konviktu a Divadle na cucky se testují "
                        "projekce 16mm pásů, vektorové osciloskopické trajektorie a hybridní animace. PAF dlouhodobě "
                        "tvoří most mezi ranou animací (Trnka, Pilař) a radikálním post-internetovým uměním. "
                        "Jejich tisková řada PAF Editions je duchovním souputníkem našeho samizdatu: knihy tištěné "
                        "s úctou k papíru, typografii a kurátorské neústupnosti."
                    )
                },
                {
                    "venue": "AKADEMICKÉ SOUOSTROVÍ: AMU (FAMU, DAMU, HAMU) ⨂ UMPRUM ⨂ AVU",
                    "tag": "PRAŽSKÉ VYSOKÉ UMĚLECKÉ ŠKOLY // RADIKÁLNÍ MLÁDÍ & DÍLNY",
                    "text": (
                        "V ateliérech pražských uměleckých škol doutná zdravá vzpoura proti digitální unifikaci:\n"
                        "• FAMU (Centrum audiovizuálních studií CAS & Katedra kamery/střihu/zvuku): Studenti vypínají korporátní "
                        "postprodukční filtry. V Lažanském paláci voní ustalovač v temných komorách a v CASu se staví analogové "
                        "video syntezátory propojující staré CRT monitory s přímým signálem z fotodiod.\n"
                        "• DAMU (Katedra alternativního a loutkového divadla KALD & Divadlo DISK): Loutkařina a scénický prostor "
                        "se osvobozují od digitálních projektorů. Nastupuje syrová fyzika materiálů: dřevo, provázky, kladky, stíny "
                        "a lidské tělo bez nápovědy monitorů.\n"
                        "• HAMU (Katedra skladby & Lichtenštejnský palác): Na Malostranském náměstí se experimentuje s mikrotonální "
                        "akustikou, prostorovým zvukem a propojením varhan s čistým napětím. Žádný autotune; čistá akustická pravda sálu.\n"
                        "• UMPRUM (Náměstí Jana Palacha & Technologické centrum Mikulandská): V Mikulandské běží knihařské lisy, "
                        "sítotiskové rámy a sazárny olověného písma. Typografové odmítají 'optimalizované' SaaS fonty a vracejí se "
                        "k poctivým matricím, 1-bitovým bitmapovým písmům a materiální vazbě z knihařského plátna.\n"
                        "• AVU (Akademie výtvarných umění na Letné): Intermediální a novomediální ateliéry se proměňují v laboratoře "
                        "materiálního odporu. Studenti odmítají generovat 'prompty' a místo toho svařují konstrukce z vyřazených železničních "
                        "kolejnic, preparují biologické vzorky s lišejníky a malují pigmenty namíchanými ze žižkovských sazí."
                    )
                },
                {
                    "venue": "HOLLARKA & LÍHNĚ ŘEMESLA: STŘEDNÍ ŠKOLY (Hollar ⨂ Hellichovka ⨂ Panská ⨂ Žižkárna)",
                    "tag": "GRAFIKA // TISK // FILM & AUDIO // DŘEVO & KOV",
                    "text": (
                        "Zatímco teoretici mudrují, na pražských středních odborných a uměleckých školách se rodí skutečné hmatatelné dovednosti:\n"
                        "• VÝTVARNÁ ŠKOLA VÁCLAVA HOLLARA (Hollarka na Vinohradech): Studenti ryjí linoryty a leptají měděné desky "
                        "pro ruční hlubotiskové lisy. Žádné generované vektory; pouze mozoly na prstech, vůně tiskařské černi a trpělivé "
                        "hledání čisté linie.\n"
                        "• SPŠG HELLICHOVA (Hellichovka na Malé Straně): Katedrála české polygrafie a knihařiny. Tady se studenti učí "
                        "vážit papír, skládat archy do složek, šít vazby pevnou nití a rozumět rastrům ofsetového i jehličkového tisku. "
                        "Bez Hellichovky by samizdat neměl na čem vyjít.\n"
                        "• SPŠST PANSKÁ (Panská v Novém Městě): Mýtická líheň českých zvukařů, kameramanů a radiotechniků. "
                        "Tady se studenti učí rozdíl mezi symetrickým a nesymetrickým vedením, měří impedanci kabelů a učí se "
                        "opravovat lampové předzesilovače s pájkou v jedné ruce a osciloskopem v druhé.\n"
                        "• SUPŠ ŽIŽKOVO NÁMĚSTÍ (Žižkárna): V srdci Žižkova hučí hoblovky, svářečky a kovářské výhně. Dřevo, kov "
                        "a scénografie. Tady vznikají fyzické konstrukce a stoly, na kterých potom stojí naše servery a osciloskopy."
                    )
                },
                {
                    "venue": "NOVÉ GALERIE & ARTIST-RUN SPACES (Praha & periferie)",
                    "tag": "DISPLAY // BERLÍNSKEJ MODEL // 35M2 // PRAGOVKA",
                    "text": (
                        "V síti pražských nezávislých galerií se tento týden otevírá série výstav zaměřených na post-digitální materialitu. "
                        "Galerie Display představuje projekt zkoumající dekolonizaci rádiových frekvencí; v Berlínským Modelu se vaří polévka "
                        "a vystavují reliéfy z tavených základních desek; v galerii 35M2 na žižkovském dvorku visí velkoformátové 1-bitové "
                        "ditherové tisky generované ze starých kamer bez použití cloudových filtrů. Nezávislá výtvarná scéna jasně vzkazuje: "
                        "skutečné umění nepotřebuje digitální certifikáty ani komerční galerie—stačí odvaha, stěna a jasná myšlenka."
                    )
                },
                {
                    "venue": "GALERIE ART BRUT & SPONTÁNNÍ TVŮRCI (Praha / Ateliér radostné tvorby)",
                    "tag": "SUROVÉ UMĚNÍ // MÉDIUMICKÉ KRESBY // PSYCHICKÝ TLAK",
                    "text": (
                        "Zatímco absolventi akademických škol generují grantové žádosti, v Galerii Art Brut Praha pulzuje "
                        "čiré, nezprostředkované umění lidské duše. Zdejší tvůrci—často samotáři, lidé z psychiatrických léčeben "
                        "či noční snílci—netvoří pro trh, ale z neúprosné vnitřní nutnosti. Přesně tak jako Zdeněk Košek, "
                        "který v Ústí nad Labem na novinový papír a ubrusy zběsile zakresloval meteorologické mapy a řídil "
                        "svým perem pohyby mraků a větrů, nebo Anna Zemánková malující noční hybridní flóru v transu před úsvitem.\n\n"
                        "V Art Brut nachází Observatoř své nejhlubší duchovní příbuzenství: surová tvorba bez kompromisů, "
                        "bez kalkulu, bez snahy zalíbit se. Když člověk pájí obvod nebo sleduje mikroskopický drift frekvence 50 Hz, "
                        "dělá totéž: zaznamenává kosmický tlak na lidský nervový systém."
                    )
                },
                {
                    "venue": "KRONIKA ABSOLVENTSKÉHO ODPADU // PURE GRADUATION TRASH (PRAHA / BRNO / PLZEŇ)",
                    "tag": "DIPLOMOVÉ BIZÁRY // KORPORÁTNÍ GRANT-SPEAK // PRÁZDNÉ SOKLY",
                    "text": (
                        "Redakční hlídka se vydala do podzimních přehlídek absolventských prací napříč školami a obory. "
                        "Následky na duševní zdraví jsou trvalé. Výběr toho nejčistšího konceptuálního odpadu tohoto týdne:\n"
                        "1. VÝTVARNÝ BIZÁR: 'Post-digitální truchlení nad kapajícím kohoutkem' — instalace tvořená jednou rozšlápnutou "
                        "PET lahví na soklu z lamina, doprovázená kurátorským textem o 18 normostranách, kde se slovo 'aspektualita' "
                        "vyskytuje 47krát a 'rezonující liminalita' 32krát. Výroba díla trvala 4 minuty, sepisování grantové žádosti 9 měsíců.\n"
                        "2. HUMANITNÍ TRASH: Diplomka z estetiky s názvem 'Transgresivní diskurs sendviče ve virtuálním prostoru'. "
                        "Autor zkoumá, zda je toast s eidamem formou patriarchálního útlaku paměti. Doporučená literatura: pouze autorovy vlastní tweety.\n"
                        "3. IT/TECHNICKÝ ABSOLVENTSKÝ ŠMEJD: 'AI-driven Cloud-Native Blockchain for Sustainable Avocado Logistics' — "
                        "projekt o 400 řádcích staženého boilerplate kódu z GitHubu, který ani nejde zkompilovat bez 14 docker kontejnerů "
                        "a sežere 12 GB RAM jen na zobrazení nápisu 'Hello World'. Komise udělila červený diplom, protože se bála zeptat, co to dělá.\n"
                        "4. FILMOVÁ DIPLOMKA: Padesátiminutový statický záběr na pomalu schnoucí omítku na Žižkově, ozvučený generátorem "
                        "bílého šumu s frekvencí 440 Hz, která po 10 minutách způsobuje krvácení z nosu. Režisér na obhajobě prohlásil, "
                        "že divák, který odešel, 'pouze neunesl tíhu své vlastní existence'.\n\n"
                        "ZÁVĚR REDAKCE: Všechny sokly zabavit a nařezat na poličky na nářadí; grantové žádosti použít k zatápění v kamnech "
                        "v dílně; a absolventům odebrat laptopy a nařídit povinné třítýdenní pilování železa na Žižkárně a pájení odporů na Panské."
                    )
                }
            ]
        },
        "esoteric_orloj": {
            "title": "STAROMĚSTSKÝ ASTROLAB KYBERNETIKY // ESOTERIC ORLOJ RUBRIC",
            "subtitle": "STEREOGRAFICKÁ PROJEKCE KŘEMÍKU, BABYLÓNSKÉ HODINY A MECHANICKÉ ALLEGORIE (LUNACE #313)",
            "astrolabe_reading": (
                "Když mistr Mikuláš z Kadaně a Jan Šindel v roce 1410 konstruovali Staroměstský orloj, nesestavili pouhé hodiny. "
                "Vytvořili analogový počítač kosmu: astroláb s excentrickým kruhem zvířetníku, stereografickou projekci severního pólu "
                "a síť dvanácti nestejných babylónských hodin, které se natahují a smršťují podle ročního období.\n\n"
                "Dnešní digitální čas je tyranií unifikovaného křemenu: nanotikající atomové hodiny v datacentrech UTC nutí všechny stroje "
                "světa k poslušnosti. V Observatoři kalibrujeme svůj čas zpět na Orloj: náš systémový čas se neřídí kalifornským NTP serverem, "
                "nýbrž úhlem stínu vrhaného Týnským chrámem a fázovým posunem 50 Hertzů v zásuvce.\n\n"
                f"AKTUÁLNÍ ORLOJNÍ KONSTELACE (W{now.isocalendar()[1]} // {now.strftime('%d. %m. %Y')}):\n"
                f"• Zvířetník: Slunce vstupuje hluboko do znamení Štíra; {context.get('lunar_metrics', {}).get('summary', 'Měsíc v ubývající fázi')} stojí nad noční Prahou.\n"
                "• Staročeský čas (Italické hodiny): Od západu slunce uplynulo 7 hodin a 38 minut; temnota je v plné síle.\n"
                "• Hvězdný čas (Siderický): Ekliptika protíná poledník; přímá viditelnost mlhoviny v Orionu a Plejád z podkroví t520."
            ),
            "allegorical_figures": [
                {
                    "name": "SMRTKA (KERNEL PANIC / SIGKILL)",
                    "action": "Trousí písek z přesýpacích hodin a tahá za zvonec. Připomíná, že každý proces bez výjimky jednou obdrží SIGKILL, každý tranzistor vyhasne a každý magnetický sektor ztratí remanenci. Pamatuj na zálohy!"
                },
                {
                    "name": "MARNOST (FRONT-END HYPER-FRAMEWORK)",
                    "action": "Hledí do zrcadla plného CSS efektů a reaktivních komponent. Chlubí se, že spolykala 400 MB knihoven na zobrazení jednoho textového odstavce. Smrtka vedle ní se tiše usmívá."
                },
                {
                    "name": "LAKOMEC (HYPERSCALER BILLING ENGINE)",
                    "action": "Třese měšcem plným platebních karet a účtuje si $0.0004 za každé volání funkce. Třese se strachy před dnem, kdy všichni pochopí, že lokální kompilátor v C je zdarma a navždy."
                },
                {
                    "name": "ROZKOŠNÍK (ALGORITMICKÝ DOPAMINOVÝ FEED)",
                    "action": "Hraje na loutnu krátkých patnáctivteřinových klipů a uspává lidskou mysl do bezvědomí. Kdo ho poslouchá déle než hodinu, zapomene, jak voní pájka a jak chutná chleba se solí."
                }
            ]
        },
        "lost_and_found": {
            "title": "ZTRÁTY A NÁLEZY Z ROZBITÉHO ČASU // LOST & FOUND RUBRIC",
            "subtitle": "DROBNÁ DRAMATA MEZI PARKETAMI, TRAMVAJÍ Č. 9 A BARE-METAL KERNELY",
            "items": [
                {
                    "type": "ZTRACENO",
                    "item": "Černý šroubek M2.5x4mm z víka ThinkPadu t520",
                    "details": "Upadl v úterý v 03:15 ráno při výměně pasty na procesoru. Poslední známý zvuk: 'cink-cink-tup' někde mezi parketami u knihovny. Měl hlubokou citovou hodnotu; držel stínění proti elektromagnetickému smogu ze sousedovy Wi-Fi. Nálezci nabízíme půl tabulky čokolády na vaření nebo 20 cm smršťovací bužírky."
                },
                {
                    "type": "NALEZENO",
                    "item": "Čtverečkovaný sešit A5 na lavičce u Buštěhradské dráhy v Dejvicích",
                    "details": "Uvnitř jsou ručně psané funkce pro celočíselnou diskrétní Fourierovu transformaci v čistém C, nákres zapojení tranzistoru KF508 a mastný otisk od nakládaného hermelína z Nádražky. Majitel nechť se přihlásí s kontrolním heslem '0xDEADBEEF'."
                },
                {
                    "type": "ZTRACENO",
                    "item": "Iluze o technologickém pokroku skrze spotřebu",
                    "details": "Ztracena někdy mezi rokem 2011 a včerejší aktualizací softwaru, která znefunkčnila fungující tiskárnu. Nálezce je žádán, aby ji nevracel; redakce ji nahradila pájkou a svobodným Linuxovým jádrem."
                },
                {
                    "type": "NALEZENO",
                    "item": "Kazeta Emgeton C60 na sedadle v tramvaji č. 9 (zastávka Lipanská)",
                    "details": "Na zažloutlém štítku je vybledlým kuličkovým perem napsáno: 'Plastici zkouška Humpolec 1978 + zvuky starého vysavače'. Hraje pouze levý kanál a pásek je mírně pomačkaný. Kazeta čeká v plechové skříňce redakce."
                },
                {
                    "type": "ZTRACENO",
                    "item": "Tři a půl hodiny hlubokého spánku (noc ze středy na čtvrtek)",
                    "details": "Ztraceny v hlubinách ladění 128MB SWIOTLB bounce bufferu a eliminace 'swiotlb buffer is full' kernel faultu. Pokud je někdo najde ležet ráno na chodníku, prosíme o jejich dospaní na naši počest."
                },
                {
                    "type": "NALEZENO",
                    "item": "Kus absolutního ticha za sochou Jana Žižky na Vítkově",
                    "details": "Nalezen včera ve 23:40, přesně v okamžiku, kdy v celém údolí Karlína a Žižkova na dvě vteřiny ztichly všechny výtahy a pračky a síť se ustálila na rovných 50.000 Hz. Kdo ho postrádá, ať si pro něj přijde s otevřenýma ušima."
                }
            ]
        },
        "in_memoriam_departures": {
            "title": "ČERNÁ KRONIKA & IN MEMORIAM // ODCHODY DUŠÍ ZE SÍTĚ",
            "subtitle": "VZPOMÍNKA NA UMĚLCE, BÁSNÍKY A STRÁŽCE ČISTÉHO TÓNU (TÝDEN 44 // 2026)",
            "departures": [
                {
                    "name": "REDAKČNÍ OPRAVA & OSLAVA: VRÁŤA BRABENEC ŽIJE!",
                    "role": "Živoucí legenda, básník a altsaxofonista The Plastic People of the Universe",
                    "eulogy": (
                        "ZPRÁVA Z REDAKCE S VELKOU ÚLEVOU: Náš noční sazeč, omámen výpary olovnatého cínu a noční kávou, "
                        "včera zmateně zaměnil jména v podzemních kronikách. VRÁŤA BRABENEC SAMOZŘEJMĚ ŽIJE! "
                        "Je zdráv, sází stromy, píše břitké básně a do saxofonu fouká s takovou silou, že z toho praskají "
                        "algoritmické stěny moderního světa. Vráťovi se hluboce omlouváme, připíjíme na jeho neutuchající dech "
                        "a přejeme dalších padesát let svobodného pískání proti větru! Jak sám říká: 'Když do toho foukneš, "
                        "musí v tom bejt cejtit člověk, ne kompjútr.'"
                    )
                },
                {
                    "name": "PAVEL ZAJÍČEK (1951–2024) // IN MEMORIAM",
                    "role": "Básník, výtvarník, spoluzakladatel a hlas legendárních DG 307",
                    "eulogy": (
                        "Vzpomínáme na Pavla Zajíčka. Hlas, který v sedmdesátých a osmdesátých letech drtil normalizační šeď "
                        "surovu recitací a údery železných tyčí o plechy a traverzy. 'Dar stínum... a ticho před bouří.' "
                        "Pavel Zajíček učil underground, že slovo musí mít váhu balvanu a zvuk nesmí být kompromisem. "
                        "Jeho neústupná poezie a rituální hluk DG 307 navždy rezonují v podkrovích a sklepech naší kultury."
                    )
                },
                {
                    "name": "STRÁŽCI ANALOGOVÉHO SVĚDOMÍ: STEVE ALBINI & PHILL NIBLOCK",
                    "role": "Mistři nezávislého páskového zvuku a nekonečných mikrotonálních dronů",
                    "eulogy": (
                        "Steve Albini (1962–2024), který do posledního dechu odmítal digitální vyhlazování a nahrával kapely "
                        "na analogový magnetofonový pás bez kompromisů a bez korporátních poplatků; a Phill Niblock (1933–2024), "
                        "který učil svět poslouchat monumentální vícekanálové akustické drony trvající věčnost. "
                        "Jejich duše nezanikly—jsou přítomny v každém šumu pásku a v každém čistém kmitu našich osciloskopů."
                    )
                }
            ]
        },
        "radical_software_lunar": [
            {
                "title": "RADICAL SOFTWARE (VOL. 1, NO. 1, SUMMER 1970) // LUNAR SYNODIC EDITION",
                "original_quote": (
                    "Power is no longer measured in land, labor, or capital, but by access to information and the means "
                    "to determine how such information is distributed. We are in an alternate television movement... "
                    "Unless we design and implement alternate information structures, which, rather than serving as "
                    "narcotics or weapons, serve to open up whole new possibilities for human development, we will "
                    "become victims of an electronic totalitarianism."
                ),
                "original_attribution": "Beryl Korot & Phyllis Gershuny, Editors, Radical Software, New York, 1970",
                "czech_translation": (
                    "Moc se již neměří půdou, prací ani kapitálem, nýbrž přístupem k informacím a prostředky, "
                    "které určují, jak jsou tyto informace distribuovány. Jsme součástí hnutí za alternativní televizi... "
                    "Pokud nenavrhneme a nezrealizujeme alternativní informační struktury, které namísto narkotik či zbraní "
                    "poslouží k otevření zcela nových možností lidského vývoje, staneme se bezmocnými oběťmi elektronického "
                    "totalitarismu."
                ),
                "lunar_commentary": (
                    "LUNACE #313 — SYNODICKÝ CYKLUS A EKOLOGIE MÉDIÍ (ŘÍJEN 2026):\n"
                    "Dnes, v 18. dni synodického měsíce (fáze ubývajícího Měsíce, 82% osvětlení), prochází zemská biosféra "
                    "gravitačním odlivem. Přesně tak, jak Měsíc hýbe masami oceánů a způsobuje mikro-kmity v napětí evropských přehrad "
                    "vltavské kaskády, tak Raindance Corporation v roce 1970 chápala elektromagnetické spektrum: jako přírodní, "
                    "živý biosférický oceán, který byl brutálně zprivatizován třemi televizními sítěmi.\n\n"
                    "O padesát šest let později, v lunaci #313 roku 2026, nahradily televizní sítě tři hyperscaler cloudy. "
                    "Jejich algoritmy fungují jako syntetické záplavy otupující lidskou kognici. Naše odpověď navazuje na "
                    "Radical Software: používáme cyklostyl, 1-bitový dither, tiskové fronty CUPS a lokální rádiové vlny k tomu, "
                    "abychom vrátili informační ekologii zpět do synodického rytmu Země a Měsíce. Nevysíláme do prázdna korporátních "
                    "feedů—synchronizujeme své výtisky s fázemi lunárního světla a páteční uzávěrkou v 16:00."
                )
            },
            {
                "title": "PAUL RYAN: CYBERNETIC GUERRILLA WARFARE (RADICAL SOFTWARE #3, 1971)",
                "original_quote": (
                    "Cybernetic guerrilla warfare is not fought with guns and bombs; it is fought with information feedback. "
                    "To change the system, you must feed its own behavior back to it in a perceptual format it cannot ignore."
                ),
                "original_attribution": "Paul Ryan, Earthscore Foundation / Raindance Corporation, 1971",
                "czech_translation": (
                    "Kybernetická partyzánská válka se nevede zbraněmi ani bombami; vede se informační zpětnou vazbou. "
                    "Chcete-li změnit systém, musíte mu vrátit jeho vlastní chování ve vjemovém formátu, který nemůže ignorovat."
                ),
                "lunar_commentary": (
                    "V Observatoři toto činíme doslova: bereme 50.000 Hz tep sítě, který korporace považují za pouhou utilitu, "
                    "a skrze SuperCollider jej měníme v monumentální akustické varování. Každý pokles frekvence pod 49.980 Hz "
                    "je zaznamenán a zrcadlen. Vracíme mašině její vlastní pulz."
                )
            }
        ],
        "cosmic_endless_loop": {
            "title": "THE OUROBOROS TRANSMISSION & ENDLESS COSMIC EPILOGUE",
            "subtitle": "KOSMICKÁ SMYČKA, REKURZIVNÍ ČAS A NEKONEČNÝ RESTART (2026 -> ∞)",
            "body": (
                "Tento samizdat NIKDY NEKONČÍ. Poslední byte tohoto souboru je hardwarově spárován s prvním bitem příštího "
                "vydání W45 v nekonečné kruhové vyrovnávací paměti vesmíru.\n\n"
                "Když se podíváte na noční oblohu nad Žižkovem, fotony, které dnes dopadají na čočku vašeho oka z mlhoviny "
                "v Andromedě, vyrazily na cestu před 2.5 miliony let—v době, kdy po afrických savanách chodili naši hominidní "
                "předkové a netušili nic o křemíkových tranzistorech, Linuxovém jádře ani páteční uzávěrce v 16:00. "
                "A přesto tytéž kvantové zákony, které tehdy zapálily hvězdy, dnes drží elektrony v paměťových buňkách "
                "našeho notebooku t520.\n\n"
                "Až v roce 2038 přeteče 32bitový čítač epochy UNIXu, až v roce 10^100 vyhasnou poslední bílí trpaslíci "
                "a vesmír se ponoří do tichého moře Hawkingova záření, zůstane v polích vakua navždy zapsán nepatrný fázový posun: "
                "důkaz, že v Praze na podzim roku 2026 stála skupina lidí s pájkami, která odmítla platit měsíční předplatné za své vlastní myšlenky.\n\n"
                "Tento text je vysílán na všech vlnových délkách, od 50 Hz síťového brumu až po gama záření pulsarů. "
                "Čtěte jej pozpátku, skládejte z něj vlaštovky, nebo jej spalte a popel rozsypte do kompostu pro česnek. "
                "Hmota se neztrácí, informace se transformuje. Smyčka se uzavírá a znovu začíná."
            ),
            "silicon_horoscope": [
                {
                    "sign": "INTEL SANDYBRIDGE (t520 // Server uzlu)",
                    "prophecy": "Trigon s 50 Hz sítí probouzí hlubokou paměť tranzistorů. Nepouštějte do své paměti Electron ani moderní webové zrůdy; kompilujte čisté C s -O2 a vaše spoje vydrží další století."
                },
                {
                    "sign": "AMD NAVI 10 & MESA DRI3 (bazina // Grafický uzel)",
                    "prophecy": "Konjunkce Vulkánu s WirePlumberem vám přináší audio prioritu 1500 na ASUS monitoru. Odmítněte zbytečné kompozitory; kreslete přímo do framebufferu čistou geometrii."
                },
                {
                    "sign": "RASPBERRY PI 4 VIDEOCORE VI (boxC // Úložný uzel)",
                    "prophecy": "Mars vstupuje do vašeho 128MB SWIOTLB bounce bufferu. Žádné DMA starvation vás neohrozí, ani když soused začne stahovat celý internet. Zůstaňte klidní v headless nirváně."
                },
                {
                    "sign": "DUŠE VYŘAZENÉHO DELLU (IN MEMORIAM)",
                    "prophecy": "Vaše magnetické plotny dospěly k odpočinku. Všechny vaše byty byly beze ztráty převedeny na SSD v bazině. V křemíkovém nebi není žádný Windows Update, který by vás nutil k restartu uprostřed noci."
                }
            ]
        },
        "redaction_contact": {
            "title": "REDAKCE SAMIZDATU // EDITORIAL APPARATUS & CONTACT CHANNELS",
            "motto": "ŽÁDNÉ COOKIES // ŽÁDNÉ FORMULÁŘE // ČISTÉ SPOJENÍ Z RUKY DO RUKY",
            "channels": [
                {
                    "medium": "P2P GIT REPOZITÁŘ",
                    "coordinate": "boxC:/home/kof/repos/samizdat.git (nebo /home/kof/src/samizdat)",
                    "protocol": "Klonujte, tvořte větve, posílejte patche přes 'git format-patch'. Každý commit je redakční schůzí."
                },
                {
                    "medium": "ŠIFROVANÁ KRYPTO-DEPEŠE (PGP)",
                    "coordinate": "FINGERPRINT: 50HZ-DEAD-BEEF-C00L-K0F1-7CMA-SWI0-TLB1-28MB",
                    "protocol": "Zprávy šifrujte pomocí GnuPG 4096-bit RSA. Depeše podepsané neznámými klíči čteme pouze za úplňku."
                },
                {
                    "medium": "MÍSTNÍ FLOTILOVÁ POŠTA & PACKET RADIO",
                    "coordinate": "samizdat@boxC.local // AX.25 Packet Radio 144.800 MHz (volací znak OK1-KOF)",
                    "protocol": "Rychlost 1200 baudů, AFSK modulace. Žádný spam; pouze schémata, hex-dumpy a poezie."
                },
                {
                    "medium": "FYZICKÁ SCHRÁNKA (DEAD DROP)",
                    "coordinate": "Plechová krabička od tabáku za trafem tramvajové měnírny Žižkov-Ohrada (nebo jižní parapet t520)",
                    "protocol": "Vhazujte diskety 3.5' DD (720 kB), perforované děrné štítky, nebo ručně kreslené DPS v měřítku 1:1."
                },
                {
                    "medium": "AKUSTICKÝ KANÁL ÚSTŘEDNÍHO TOPENÍ",
                    "coordinate": "Litinový radiátor v podkroví, tónina 50 Hz sub-harmonická",
                    "protocol": "Klepněte třikrát mosazným klíčem v okamžiku, kdy frekvence sítě klesne pod 49.980 Hz. Redakce bdí."
                }
            ],
            "submission_rules": (
                "POKYNY PRO DOPISOVATELE: Rukopisy nevracíme, honoráře nevyplácíme (odměnou je cín 60/40 a čisté svědomí). "
                "Cenzuru neprovozujeme, ale texty delší než 500 řádků komprimujeme pomocí gzip nebo překládáme do haiku. "
                "Uzávěrka každého čísla je v PÁTEK v 16:00 CET. Vše, co dorazí v 16:01, se propadá do další lunace."
            )
        }
    }
    
    return issue

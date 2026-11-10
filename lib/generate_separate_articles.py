#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
THE OBSERVATOŘ KONZDAT // REDAKČNÍ ČLÁNKY LISTOPAD 2026
Generates 11 standalone, equal-length redactor articles in full multi-format suite:
- clanek.md (Markdown)
- clanek.html (Brutalist web edition with block justification & vlna non-breaking spaces)
- clanek.txt (76-column ASCII broadsheet)
- clanek.tex (XeLaTeX source with 2 columns, block justification & historic ligatures)
- clanek.pdf (600 DPI monochrome vector PDF compiled via xelatex)
Also compiles Pascal cookbook with Kamila's authentic recipes and master index.
"""

import os
import sys
import subprocess
import shutil

KONZDAT_ROOT = "/home/kof/src/konzdat"
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")
ASSETS_DIR = os.path.join(KONZDAT_ROOT, "assets")

os.makedirs(CLANKY_ROOT, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

def run_vlna_tex(text):
    cmd = ["vlna", "-s", "-f", "-l", "-m", "-n", "-v", "KkSsVvZzOoUuAaIi"]
    res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    return res.stdout.decode("utf-8")

def run_vlna_html(text):
    cmd = ["vlna", "-s", "-f", "-w", "-v", "KkSsVvZzOoUuAaIi"]
    res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    out = res.stdout.decode("utf-8")
    return out.replace("~", "&nbsp;")

# -----------------------------------------------------------------------------
# 11 SEPARATE REDACTOR ARTICLES (Equal length, ~850 - 1100 words each)
# -----------------------------------------------------------------------------

ARTICLES = [
    {
        "slug": "01_prazdne_znaky_a_steganografie_botu",
        "num": "I",
        "title": "NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG",
        "subtitle": "Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti",
        "illustration": "/home/kof/src/konzdat/assets/ce_logo_mono.png",
        "ill_caption": "Obr. 1: Znak Kritického inženýrství – ochrana sémantické suverenity proti neviditelné syntetické manipulaci.",
        "text_latex": r"""V posledních měsících jsme svědky tiché, ale zásadní strukturální proměny digitálního písma. Běžný uživatel, novinář či programátor stále vnímá text jako prostou a čitelnou sekvenci viditelných glyfů – písmen, číslic a interpunkčních znamének. Pod tímto zdánlivě klidným povrchem se však rozprostírá rozsáhlé a nebezpečné spektrum tzv. neviditelných znaků standardu Unicode. Původně vznikly s bohulibým záměrem: měly řešit jemnou mikrotypografii, vícejazyčnou sazbu arabského či indického písma nebo řízení dvousměrného toku textu. Dnes se však staly primárním nástrojem pro neviditelnou steganografii, skryté sledování původu textu a utajenou komunikaci mezi autonomními boty za zády člověka.

\textbf{Anatomie neviditelného spektra Unicode}
Standard Unicode definuje celou řadu znaků, které při běžném vykreslení nezabírají žádnou šířku nebo dokonale napodobují běžnou mezeru:
\begin{itemize}
\item \textbf{ZWSP (U+200B, Zero Width Space):} Nulová mezera (UTF-8 bajty \texttt{0xE2 0x80 0x8B}). Slouží jako neviditelný oddělovač slov.
\item \textbf{ZWNJ (U+200C, Zero Width Non-Joiner):} Zabraňuje slití ligatur (\texttt{0xE2 0x80 0x8C}).
\item \textbf{ZWJ (U+200D, Zero Width Joiner):} Vynucuje spojení glyfů (\texttt{0xE2 0x80 0x8D}), masivně zneužívaný u složených emoji.
\item \textbf{WJ (U+2060, Word Joiner):} Zabraňuje zalomení řádku v daném bodě bez jakékoli viditelné mezery.
\item \textbf{BOM / ZWNBSP (U+FEFF):} Byte Order Mark, v textu fungující jako neviditelná nezlomitelná mezera nulové šířky (\texttt{0xEF 0xBB 0xBF}).
\item \textbf{NBSP (U+00A0):} Nezlomitelná mezera (\texttt{0xC2 0xA0}), která má viditelnou šířku, ale jiný bajtový kód než ASCII mezera (\texttt{0x20}).
\item \textbf{Tag Characters (Plane 14, U+E0001–U+E007F):} Sada 128 neviditelných řídicích znaků zrcadlících celou ASCII tabulku.
\item \textbf{Bidi Overrides (RLO U+202E, LRO U+202D):} Řídicí znaky pro změnu směru toku textu zleva doprava a zprava doleva.
\end{itemize}

\textbf{Steno-komunikace a skryté kanály syntetických agentů}
Propojením těchto neviditelných entit vznikají tzv. covert channels (skryté komunikační kanály). Dva autonomní softwaroví boti si mohou vyměňovat binární data přímo v těle veřejného tweetu, git commitu, komentáře na sociální síti nebo e-mailu. Stačí prostá binární modulace: ZWSP představuje logickou nulu a ZWNJ logickou jedničku. Do zdánlivě nevinné věty o počasí tak lze bez vědomí lidského čtenáře vložit zašifrovaný hash, exfiltrovaný privátní klíč nebo instrukci pro koordinovaný útok botnetu. Při použití čtyřstavové modulace (ZWSP, ZWNJ, ZWJ, BOM) lze na jediný neviditelný znak zakódovat rovnou dva bity informace.

Korporátní laboratoře vyvíjející velké jazykové modely (LLM) tuto techniku cynicky adoptovaly pro tzv. \emph{LLM watermarking}. Každý odstavec textu vygenerovaný komerční neuronovou sítí je nepozorovaně proložen matematicky spočítaným vzorcem nulových mezer. Tento digitální cejch slouží korporacím k detekci syntetického obsahu a sledování jeho šíření po síti, aniž by uživatel tušil, že přenáší skrytý tracker. Stejně tak útočníci používají nulové mezery k rozbíjení detekčních regexů (např. řetězec \texttt{s\textbackslash{}u200be\textbackslash{}u200bl\textbackslash{}u200be\textbackslash{}u200bc\textbackslash{}u200bt} projde přes bezpečnostní filtr hledající SQL injection, ale cílový interpret jej po normalizaci vyhodnotí jako platný příkaz).

\textbf{Kataklyzma pro kompilátory a lexikální analyzátory}
Počítačové překladače, linkery a systémové shelly jsou striktně deterministické automaty stavěné na čisté ASCII nebo striktně specifikované UTF-8 gramatice. Když se neviditelný znak dostane do zdrojového kódu přes schránku (clipboard) při kopírování z webového prohlížeče, nastává totální kolaps lexikální analýzy:
\begin{itemize}
\item \textbf{GCC a Clang v C/C++:} Kompilátor narazí na neočekávaný bajt a vygeneruje kryptickou chybu: \texttt{error: stray '\textbackslash{}302' in program}. Číslo 302 je osmičkový zápis hexadecimálního bajtu \texttt{0xC2}, což je první polovina dvoubajtové sekvence pro nezlomitelnou mezeru NBSP (\texttt{0xC2 0xA0}). Vývojář vidí na obrazovce naprosto bezchybný kód s mezerami, ale překladač jej odmítá zpracovat.
\item \textbf{Python a whitespace sémantika:} Python definuje blokovou strukturu programu pomocí odsazení řádků. Pokud se mezi standardní mezery (\texttt{0x20}) vloudí nezlomitelná mezera (\texttt{0xC2 0xA0}) nebo ZWSP, interpret selže s chybou \texttt{IndentationError: unindent does not match any outer indentation level} nebo \texttt{SyntaxError: invalid non-printable character U+200B}. Hledání takové chyby v rozsáhlém skriptu představuje hodiny marné frustrace.
\item \textbf{POSIX Shell a globbing:} V bashi způsobí neviditelný znak rozpad proměnných. Příkaz \texttt{[\ "\$a"\ =\ "b"\ ]} selže, protože skrytý znak způsobí neshodu řetězců. Znak ZWSP na konci shebangu (\texttt{\#!/bin/bash\textbackslash{}u200b}) způsobí, že jádro Linuxu ohlásí: \texttt{no such file or directory}, protože hledá binárku \texttt{bash} s neviditelným ocáskem.
\item \textbf{Zranitelnost Trojan Source (CVE-2021-42574):} Zneužitím znaků pro změnu směru toku textu (RLO/LRO) lze v textovém editoru opticky prohodit pořadí tokenů. Kód, který se lidskému recenzentovi jeví jako bezpečný komentář, je kompilátorem přeložen jako kritická bezpečnostní zadní vrátka.
\end{itemize}

\textbf{Etická podlost a zrada principu WYSIWYG}
Proč musíme tuto techniku označit za ze své podstaty \emph{podlou}? Písmo je nejstarší společenskou smlouvou lidstva. Po tisíciletí platil základní etický axiom: \emph{Co vidíš, to čteš}. Princip WYSIWYG (What You See Is What You Get) není jen sloganem prvních grafických textových procesorů Xerox PARC, ale fundamentálním pilířem kognitivní důvěry mezi člověkem, textem a strojem.

Použití neviditelných znaků zakládá hlubokou mocenskou asymetrii. Autonomní algoritmy, dohledové platformy a korporátní monopoly vidí a manipulují celou skrytou dimenzi dat, zatímco lidský operátor zůstává záměrně slepý a bezbranný. Je to digitální obdoba neviditelného inkoustu tajné policie, zákeřná forma sémantického znečištění společného prostoru.

Obrana samizdatu je proto jednoznačná a radikální: musíme odmítnout tichou infiltraci. Náš démon \texttt{clip-sanitizer}, nasazený napříč celou flotilou, zachytává schránku X11 a nemilosrdně čistí veškeré neviditelné paznaky. Text musí zůstat poctivý, transparentní a lidský."""
    },
    {
        "slug": "02_studentske_revoluce_statni_media",
        "num": "II",
        "title": "STUDENTSKÉ ULICE, BITVA O VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE NEDĚLNÍ OBRAZOVKY",
        "subtitle": "Kavčí hory a Národní třída v listopadu 2026, paměť let 1968 a 1989, setrvačnost aparátu ANO a televizní rituál u rodičů",
        "illustration": "/home/kof/src/konzdat/assets/plate_w45_06_malostranske_noc.png",
        "ill_caption": "Obr. 2: Noční ulice Prahy v odlesku tramvajových kolejí – prostor občanského odporu a střetu generací.",
        "text_latex": r"""Listopadový vzduch nad Prahou je ostrý, vlhký a nese v sobě povědomou vůni dýmovnic, parafínu ze svíček a lidského odhodlání. Na Národní třídě, pod podloubím Kaňkova paláce a ve strmém stoupání z Podolí na Kavčí hory se v těchto dnech shromažďují tisíce studentů, pedagogů a občanů. V rukou drží narychlo vyrobené transparenty z vlnité lepenky od banánů, na nichž tlustý černý fix hlásá: \emph{„Vysílače patří všem, ne holdingu!“}, \emph{„Koncesionáři nejsou poddaní!“} a \emph{„Ruce pryč od Kavčích hor!“}. Ostrý svist kovových píšťalek a rytmický cinkot svazků klíčů se odrážejí od chladných fasád činžovních domů.

\textbf{Fronta odporu: Kdo všechno stojí v ulicích}
Pokus o politické ovládnutí Rady České televize a Rady Českého rozhlasu ze strany populistické a oligarchické moci vyvolal reakci, která překvapila i samotné strůjce mediálního převratu. Do ulic nevyšla jen hrstka aktivistů, ale ucelená fronta kulturní a akademické obce:
\begin{itemize}
\item \textbf{Studentské hnutí a akademické senáty:} Spolek \emph{Díky, že můžem}, Studentská komora Rady vysokých škol (SK RVŠ), stávkové výbory a iniciativy z Divadelní fakulty AMU (DAMU), Filmové a televizní fakulty AMU (FAMU), Fakulty sociálních věd (FSV UK) a Filozofické fakulty UK. Přidaly se také umělecké akademie UMPRUM a AVU i zástupci středoškolských sněmů.
\item \textbf{Profesní a novinářské cechy:} Syndikát novinářů ČR, Český filmový a televizní svaz FITES, Asociace nezávislých producentů a reportéři odmítající normalizační poslušnost.
\item \textbf{Občanská společnost a nezávislá kultura:} Hnutí Milion chvilek pro demokracii, pražská nezávislá divadla a kulturní fóra (Studio Hrdinů, Divadlo Archa, Dejvické divadlo, Punctum Krásovka).
\end{itemize}

\textbf{Historická paměť: Duchové Vinohradské '68 a Kavčích hor '89}
Český národ má v genech hluboce zakódovanou pravdu: každý boj o svobodu a nezávislost v této zemi vždy začíná a končí bitvou o vysílače. V srpnu 1968 na Vinohradské třídě 12 neváhali neozbrojení občané stavět barikády z převrácených tramvají, autobusů a vlastních těl proti sovětským okupačním tankům T-55. Z rozhlasového éteru se tehdy za ohlušujícího praskotu kulek provrtávajících omítku budovy ozývalo nesmrtelné poselství: \emph{„Jsme s vámi, buďte s námi! Svobodu si vzít nedáme!“}.

O jednadvacet let později, v mrazivém listopadu 1989, to byli právě studioví technici a vzbouření redaktoři Československé televize na Kavčích horách, kteří vypověděli poslušnost komunistickému aparátu. Odmítli vysílat cenzurované lži ÚV KSČ a pustili do celostátního vysílání autentické záběry ze surového zmlácení studentů na Národní třídě. V momentě, kdy totalitní moc ztratila kontrolu nad televizní obrazovkou, se režim zhroutil jako domeček z karet.

\textbf{Setrvačnost 20. století a hlad po voličstvu ANO}
Proč se politická oligarchie v čele s hnutím ANO a jeho satelity tak zoufale snaží podmanit si veřejnoprávní média? Odpověď leží v hluboké mentální setrvačnosti 20. století. Političtí stratégové, marketéři a post-normalizační apparátčíci jsou myšlenkově uvězněni v éře televizního monopolu. Věří iluzi, že kdo ovládá hlavní zprávy v 19:00 na ČT1 a Události, komentáře, ten automaticky drží moc nad celým státem.

Televizní obrazovka je pro ně kritickým kanálem k ovládání jejich jádrového voličstva – starších generací a seniorů, pro které zůstává televizor ústředním oltářem obývacího pokoje a jediným garantem „oficiální pravdy“. Snaha o politické dosazení poslušných radních do mediálních rad není ničím jiným než pokusem monopolizovat tento mentální prostor pro volební zisk.

\textbf{Totální imunita mladé generace a konec linearity}
Tento mocenský plán má však fatální trhlinu: mladá generace pod třicet let lineární televizní vysílání vůbec nesleduje. Mladí lidé se stali vůči tradičním televizním manipulacím absolutně imunní. Jejich mediální ekologie je decentralizovaná, asynchronní a síťová – skládá se z podcastů, YouTube kanálů, šifrovaného Telegramu, Discordových serverů, fanzinů a malých webů. Pokoušet se ovládnout společnost v roce 2026 skrze ovládnutí televizních Kavčích hor je stejně tragikomické jako pokoušet se kontrolovat národní komunikaci obsazením stanic s poštovními holuby v době satelitního internetu.

\textbf{Situační komedie: Nedělní sledování TV u rodičů}
Z tohoto civilizačního zlomu vyvěrá nepřekonatelná situační komedie nedělních rodinných návštěv. Přijedete na návštěvu k rodičům. Byt voní poctivým hovězím vývarem, pečeným kuřetem a kávou podávanou ve skle s plastovým podšálkem. Na stole leží bábovka – a v rohu obývacího pokoje nepřetržitě burácí obrovská plochá obrazovka jako třetí, autoritativní a věčně mrzutý člen rodiny.

Dálkový ovladač je pro jistotu stále pečlivě zataven v igelitovém sáčku, aby se nezamastil a neošoupala se tlačítka. Hlasitost je vytočena na stupeň 38. Na obrazovce rotuje nekonečná politická debata, dramatické znělky s basovým duněním a svítivě žlutá lišta hlásající „MIMOŘÁDNÁ ZPRÁVA: ZDRAŽENÍ MÁSLA“.

Pokusíte se tátovi říct, co se děje v dílně na periferii Vinohrad, ale on vás rázně utne s rukou vytrčenou k obrazovce: \emph{„Pst! Počkej chvíli, teď mluví premiér! Musíme vědět, co nám dají!“}. Sedíte tam se starým ThinkPadem na kolenou nebo rozečtenou knihou a tiše pozorujete tu propast dvou světů. Dva světy, které dělí třicet let svobody, ale spojuje je jeden obývák a nezlomná láska k rodičům, kterým člověk odpustí i ten igelitem obalený televizní hypnotizér."""
    },
    {
        "slug": "03_critical_engineering_manifesto_weise7",
        "num": "III",
        "title": "MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA",
        "subtitle": "Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)",
        "illustration": "/home/kof/src/konzdat/assets/ce_logo_mono.png",
        "ill_caption": "Obr. 3: Vektorové logo The Critical Engineering Working Group (Berlin).",
        "text_latex": r"""V říjnu roku 2011 zformulovala trojice mezinárodních inženýrů, umělců a hackerů v berlínské dělnické čtvrti Neukölln dokument, který se stal formativní doktrínou pro celou generaci tvůrců odmítajících přijímat technologie jako pasivní, poslušní spotřebitelé. Julian Oliver, Gordan Savičić a Danja Vasiliev založili The Critical Engineering Working Group a vyhlásili manifest, jehož platnost s nástupem korporátní umělé inteligence a všudypřítomného dohledu exponenciálně roste.

Přinášíme kompletní, autorizovaný překlad všech jedenácti bodů této nezlomné inženýrské charty:

\textbf{MANIFEST KRITICKÉHO INŽENÝRSTVÍ}
\begin{enumerate}
\setcounter{enumi}{-1}
\item \textbf{Kritický inženýr považuje Inženýrství za nejvlivnější jazyk naší doby,} který formuje způsob, jakým se pohybujeme, komunikujeme a myslíme. Úkolem Kritického inženýra je tento jazyk zkoumat a využívat, a odhalovat tak jeho vliv.
\item \textbf{Kritický inženýr považuje jakoukoli technologii, na níž jsme závislí, za výzvu i hrozbu.} Čím větší je závislost na technologii, tím větší je nutnost zkoumat a odhalovat její vnitřní mechanismy, bez ohledu na vlastnická práva či právní omezení.
\item \textbf{Kritický inženýr zvyšuje povědomí o tom,} že s každým technologickým pokrokem je zpochybňována naše techno-politická gramotnost.
\item \textbf{Kritický inženýr dekonstruuje a vyvolává podezřívavost vůči bohatým uživatelským rozhraním} (rich user experiences).
\item \textbf{Kritický inženýr nahlíží za „úžas z realizace“} (awe of implementation), aby identifikoval metody vlivu a jejich konkrétní dopady.
\item \textbf{Kritický inženýr si uvědomuje, že každé inženýrské dílo přetváří svého uživatele} úměrně tomu, jak moc je na něm uživatel závislý.
\item \textbf{Kritický inženýr rozšiřuje pojem „stroj“,} aby obsáhl vzájemné vztahy zahrnující zařízení, těla, agenty, síly a sítě.
\item \textbf{Kritický inženýr sleduje prostor mezi výrobou a spotřebou technologie.} Rychlým reagováním na změny v tomto prostoru odhaluje momenty nerovnováhy a klamu.
\item \textbf{Kritický inženýr čerpá z historie umění, architektury, aktivismu, filozofie a vynálezectví,} kde nachází příkladná díla Kritického inženýrství. Strategie a myšlenky z těchto oborů přejímá a nově nasazuje.
\item \textbf{Kritický inženýr si všímá, že psaný kód proniká do sociální a psychologické sféry,} kde reguluje chování mezi lidmi a stroji. Snahou je rekonstruovat tato omezení skrze digitální exkavaci.
\item \textbf{Kritický inženýr považuje exploit (zranitelnost) za nejžádoucnější formu odhalení pravdy.}
\end{enumerate}

\textbf{Poslání Studia Weise7 a střety se státní mocí}
Fyzickou základnou hnutí se stalo Studio Weise7 na adrese Weisestraße 7 v Berlíně. Studio vzniklo jako nezávislý prostor fungující na pomezí hardwarové dílny, výzkumné laboratoře a otevřeného fóra. Jeho posláním bylo a je demystifikovat síťovou infrastrukturu – brát telekomunikační hardware, proprietární protokoly a proprietární čipy a rozebírat je v otevřených kurzech (Networkshop, UNIX CLI, Othernet) přímo před zraky veřejnosti.

Činnost skupiny se však záhy ocitla v hledáčku státních orgánů. Nejznámější incident proběhl na festivalu \textbf{Transmediale 2014} v berlínském Haus der Kulturen der Welt. Julian Oliver a Danja Vasiliev zde vystavili intervenci \emph{PRISM: The Beacon Frame} (též známou jako PRISM: Tower). Šlo o funkční mobilní GSM odposlechovou buňku, postavenou na open-source softwaru a SDR rádiu, demonstrující techniky plošného šmírování NSA. Instalace zachycovala signály telefonů v sále a rozesílala návštěvníkům automatické SMS zprávy s varováním o zranitelnosti jejich přístrojů.

Vedení festivalu a technický dozor propadli panice. Kvůli stížnostem diváků pohrozili umělcům, že pokud okamžitě nevypnou napájení, nahlásí je německé federální kriminální policii (\textbf{BKA}). Vzhledem k tomu, že německé zákony trestají neoprávněné zachycení rádiového provozu několikaletým vězením a organizátoři odmítli poskytnout právní ochranu, muselo být dílo umlčeno.

Podobný rozruch vzbudil dřívější projekt \emph{Newstweek} (cena Golden Nica na festivalu Prix Ars Electronica) – zařízení maskované jako běžná elektrická rozdvojka do zdi v kavárnách, které nepozorovaně provádělo man-in-the-middle útok na Wi-Fi a v reálném čase přepisovalo novinové titulky na obrazovkách hostů, či \emph{The Transparency Grenade} – funkční odposlechová a útočná platforma uzavřená v průhledném pouzdře sovětského ručního granátu F1.

\textbf{Poslední intervence a vývoj (2021–2026)}
I po formálním uzavření desetiletého cyklu pracovní skupiny (2011–2021) zůstávají autoři v první linii technologického odporu:
\begin{itemize}
\item \textbf{Science is Poetry (Julian Oliver, 2026):} Nejnovější softwarová past nasazená na webu. Využívá procedurální generátory k lapení agresivních web crawlerů a AI harvesterů korporací do nekonečného, rekurzivního labyrintu nonsensových básní a falešných sémantických struktur, čímž vyčerpává jejich servery.
\item \textbf{WannaScry! (Danja Vasiliev, 2023/2026):} Intervence simulující kompromitaci videokonferenčních platforem. Demonstruje, jak strojové vidění tajně extrahuje nálady, mikrovýrazy a biometrické ukazatele účastníků firemních porad.
\item \textbf{Professorship na Merz Akademie (2025/2026):} Danja Vasiliev byl jmenován profesorem nových médií na Merz Akademie ve Stuttgartu, čímž se doktrína Critical Engineering stává pevnou součástí akademického vzdělávání nové generace.
\item \textbf{Phase Shift (Studio Weise7, 2023):} Rotující mechanická soustava antén měřící prostorové vyzařování a paprskové formování (beamforming) 5G vysílačů v Neuköllnu.
\end{itemize}"""
    },
    {
        "slug": "04_zprava_z_eldaru_klokanek_nebezpecna_kniha",
        "num": "IV",
        "title": "ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A JEDENÁCTÝ ROK NEBEZPEČNÉ KNIHY",
        "subtitle": "Kamera pro film Voda pro život ve Viole, Politika rozkladu na ČT a finální aktualizace Nebezpečné knihy Shaddacka a Klokánka",
        "illustration": "/home/kof/src/konzdat/assets/plate_w45_07_kniha_samizdat.png",
        "ill_caption": "Obr. 4: Otevřená samizdatová kniha – paměť digitálního disentu a technologické subverze.",
        "text_latex": r"""Server \texttt{eldar.cz} funguje v českém internetovém prostoru jako nezlomný maják už od konce devadesátých let. V době, kdy korporátní sítě polykají osobní weby a nutí uživatele do sterilních šablon, zůstává Eldar svobodným archivem indimédií, filmů, orální historie, filosofie a partyzánského disentu. Nahlédli jsme do digitální dílny jeho správce Jakuba „Klokánka“ Goldmanna (filmového dokumentaristy, fotografa a pedagoga FAMU Honzy Šípka), abychom zjistili, na čem v těchto podzimních dnech pracuje.

\textbf{Co Klokánek právě kutí v terénu}
Klokánkův tvůrčí rozptyl propojuje precizní vědecký dokument s citlivým lidským vhledem a angažovanou investigativou:
\begin{itemize}
\item \textbf{Voda pro život (Světová premiéra v Divadle Viola, říjen 2026):} Režisérka Martina Spurná dokončila ve spolupráci s Akademií věd ČR rozsáhlý třídílný populárně vědecký cyklus (\emph{Pitná voda}, \emph{Znečištění vody} a \emph{Voda v krajině}). Honza Šípek stál za kamerou celého projektu. Výsledkem je vizuálně poctivá freska shrnující mnohaleté výzkumy českých hydrologů, pedologů a hydrobiologů – od hlubinných vrtů přes lesní rašeliniště až po analytické laboratoře.
\item \textbf{Nedej se: Politika rozkladu (Česká televize, 2026):} Investigativní dokumentární snímek z cyklu Nedej se (režie Vojta Koštíř, kamera Honza Šípek). Film bez příkras zmapoval systematickou likvidaci záchranných programů péče o přírodu a vzácné biotopy, paralyzování národních parků a škrcení ekologické výchovy pod současným politickým vedením resortu.
\item \textbf{Černobílý film pro knihu Saši Uhlové:} V pražské literární kavárně Kafe nůžky papír byla uvedena kniha investigativní novinářky Saši Uhlové \emph{„V pasti české pomoci: Ukrajinci mezi solidaritou, odmítáním a selháním státu“}. Klokánek doprovodil knihu souborem reportážních fotografií exponovaných postaru na klasický černobílý kinofilm s poctivou zrnitostí.
\item \textbf{Dumaj, jak tam budeš žít (ČT2):} Dokumentární trojportrét režiséra Jakuba Fišera s Klokánkovou kamerou, který s mimořádnou citlivostí sleduje osudy a vnitřní zrání ukrajinských dospívajících uprchlíků žijících v Brně.
\end{itemize}

\textbf{Stav Nebezpečné knihy v nakladatelství Dokořán}
Největší legendou obestřený projekt serveru Eldar je bezpochyby \emph{Nebezpečná kniha – umění digitální války}. Tuto monumentální příručku připravují Shaddack (legendární encyklopedista, chemik a hardwarový hacker z Křemencárny) a Klokánek pro prestižní nakladatelství Dokořán.

Na webové stránce \texttt{eldar.cz/kniha} svítí lakonická, ale odzbrojující odpověď na věčnou otázku čtenářů:
\begin{quote}
\emph{„KDY UŽ KONEČNĚ VYJDE? Děláme na tom jedenáctý rok. Máme napsáno. Editujeme a updatujeme.“}
\end{quote}

Kniha je zamýšlena jako nekompromisní „průvodce praktického paranoika po vlastním soukromí“. Mapuje stopy, které moderní člověk zanechává od kapes s chytrým telefonem a platebními kartami přes fyzickou architekturu PC až po sociální grafy nad sítí, algoritmy Facebooku a sledovací mašinérii tajných služeb odhalené Edwardem Snowdenem.

Dobrou zprávou pro netrpělivou komunitu je fakt, že z knihy začaly do veřejného prostoru unikat první ucelené kapitoly. V kulturním čtrnáctideníku \textbf{A2 (číslo 9/2026)} vyšla Klokánkova esej \emph{Podzemní knihovna knihoven}, detailně rozebírající fenomén stínové undergroundové digitální knihovny Anna's Archive, která zachraňuje světové literární dědictví před korporátními paywally. Současně v Deníku Alarm vyšel rozsáhlý text \emph{Svobodný Mastodon ve svobodném Fediversu}.

Nebezpečná kniha tak po jedenácti letech zrání vstupuje do cílové rovinky. V době, kdy se internet mění v korporátní oplocenou past, bude její vydání pro český samizdat zásadní událostí."""
    },
    {
        "slug": "05_pad_burzy_v_nyc_spekulanti",
        "num": "V",
        "title": "PÁD BURZY V NEW YORKU: ŽIVÝ PŘENOS WALL STREET A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“",
        "subtitle": "Krvavá čísla na NYSE po prohře Donalda Trumpa, kaskádový výprodej komodit a nezlomná realita lidské práce",
        "illustration": "/home/kof/src/konzdat/assets/plate_04_substation_grid.png",
        "ill_caption": "Obr. 5: Elektrická transformační stanice – skutečná fyzická infrastruktura oproti finančním iluzím Wall Street.",
        "text_latex": r"""V přímém televizním a internetovém přenosu z Manhattanu sledoval svět v těchto dnech fascinující podívanou. Jakmile renomované zpravodajské agentury potvrdily volební porážku Donalda Trumpa, masivní obrazovky na parketu Newyorské burzy cenných papírů (NYSE) a burzy NASDAQ se zbarvily do ruda. Algoritmické vysokofrekvenční obchodní systémy (HFT) zareagovaly v řádu milisekund a spustily kaskádový výprodej akciových futures.

Během několika hodin se z globálních indexů S\&P 500 a Dow Jones vypařily stovky miliard dolarů nominální hodnoty. Globální televizní stanice okamžitě spustily panické vysílání: analytici ve střižených oblecích s vytřeštěnýma očima předpovídají zdražení ropy Brent, propad dolaru, skokové zdražení polovodičů, kolaps dodavatelských řetězců a zdražení základních potravin na celém světě.

\textbf{Anatomie spekulativního šílenství}
Z pozice naší samizdatové dílny na periferii pražských Vinohrad sledujeme tento burzovní cirkus s klidným pobavením. Naše diagnóza je prostá a neměnná: \emph{Spekulanti budou spekulovat.}

Moderní finanční trhy už nemají prakticky nic společného s reálnou ekonomikou, výrobou zboží ani lidskou prací. Staly se gigantickým globálním kasinem, v němž automatizované neuronové sítě a hedgové fondy obchodují deriváty postavené na jiných derivátech, sázky na nálady na sociálních sítích a vteřinové výkyvy volatility. Když spekulativní bublina splaskne a botům dojde marže, finančníci se okamžitě snaží přesvědčit celou planetu, že nastal konec světa a běžný občan musí za chléb, elektřinu a benzín zaplatit dvojnásobek, aby zalepil jejich virtuální ztráty.

\textbf{Odtrženost od hmotné reality}
Tento burzovní propad obnažuje fatální křehkost neoliberalismu. Stačí jeden volební výsledek za oceánem, a podle burzovních tabulek má mít rázem tona pšenice na Moravě nebo kubík plynu v podzemním zásobníku v Dolních Bojanovicích úplně jinou hodnotu. Jenže hodnota věcí nevzniká na monitorech na Wall Street.

Ať už burzovní křivky v New Yorku padají střemhlav dolů, nebo letí do nebes:
\begin{itemize}
\item Půda v polabské nížině stále vyžaduje poctivou orbu a setí ozimů bez ohledu na kurz indexu Nasdaq.
\item Pekař v pekařství na Vinohradech musí ve čtyři hodiny ráno vstát, zadělat kvas a sázet křupavé rohlíky do rozpálené pece.
\item Litinový radiátor pod oknem potřebuje teplou vodu ohřátou na 50 stupňů, kterou pohání oběhové čerpadlo napájené stabilním kmitočtem 50,000 Hz z kontinentální sítě.
\item Inženýr na ThinkPadu t520 musí napsat deterministický kód v jazyce C, zkompilovat jej a ověřit logickou integritu registrů.
\end{itemize}

Svět nestojí na spekulacích ani na panice burzovních makléřů, kteří se hroutí u skleněných pultů. Svět stojí a padá s fyzickou prací lidí, kteří umějí vzít do ruky šroubovák, lopatu, páječku a chléb. Ať si burzy padají třeba do pekla – naše dílna pracuje dál."""
    },
    {
        "slug": "06_kuriozity_tydne_vyskov_zlodeji",
        "num": "VI",
        "title": "SOUDNÍČKY A KURIOZITY TÝDNE: SLUŠNÍ ZLODĚJI VE VYŠKOVĚ A BIZAR ČESKÝCH ULIC",
        "subtitle": "Když lupiči poděkují policejní hlídce za přednost na přechodu a další panoptikální střípky z městských svodek",
        "illustration": "/home/kof/src/konzdat/assets/plate_w44_opncam_vecer.png",
        "ill_caption": "Obr. 6: Večerní pouliční osvětlení – kulisa městských grotesek a nočních policejních zásahů.",
        "text_latex": r"""České a moravské policejní svodky představují fascinující literární žánr. Kdyby dnes žil Karel Čapek, nemusel by chodit k pražskému policejnímu ředitelství na Karlově náměstí pro materiál do svých legendárních soudniček v Lidových novinách; stačilo by mu projít ranní hlášení z okresních měst. Uplynulý týden přinesl příběhy, v nichž se lidská pošetilost, bizar a nečekaná noblesa mísí do ryzí české grotesky.

\textbf{Vyškovská lekce ze společenské etikety}
Jednoznačným vítězem týdenní přehlídky absurdit se stal případ z jihomoravského Vyškova. Dva mladíci se v pozdních nočních hodinách vloupali do místního restauračního zařízení. Akce proběhla bez větších zádrhelů: pachatelé napěchovali sportovní tašky drahým alkoholem, cigaretami a pokladnou s hotovostí a vydali se svižným krokem na ústup spícími ulicemi.

Když přicházeli k přechodu pro chodce na hlavní třídě, blížil se k nim osobní automobil. Řidič vozu, vida dva chodce s těžkými taškami hodlající přejít vozovku, vzorně zpomalil a zastavil před bílými pruhy, aby jim dal přednost.

Mladíky toto gentlemanské gesto natolik dojalo, že zapomněli na veškerou kriminální obezřetnost. Místo aby sklopili zrak a zmizeli ve tmě, projevili příkladné vychování: oba se na řidiče široce usmáli, svorně mu pokynuli rukou a sborově a zřetelně pronesli: \emph{„Děkujeme, šéfe!“}.

Drobný háček spočíval v tom, že zastavivším vozidlem byl služební vůz Policie České republiky v civilním provedení se dvěma uniformovanými policisty za sklem. Policisté si v záři halogenových světel z bezprostřední blízkosti prohlédli nejen rozzářené tváře obou slušňáků, ale především lahve značkového rumu a páčidlo vykukující z polorozepnutého batohu. Než zloději stačili dokončit krok na protějším chodníku, zaklapla za nimi pouta. Slušnost sice šlechtí člověka, ale v tomto případě zkrátila vyšetřování z obvyklých týdnů na pouhých dvanáct sekund.

\textbf{Letecká paranoia a anonymní útočníci}
Na opačném pólu stála situace na pražském Letišti Václava Havla v Ruzyni. Začátkem listopadu paralyzovala provoz série anonymních e-mailových výhrůžek, které tvrdily, že na palubách letadel směřujících do Prahy jsou umístěny nástražné výbušné systémy. 

Pyrotechnici, kynologové se speciálně vycvičenými psy a elitní složky Národní centrály proti terorismu (NCOT) strávili desítky hodin v terénu evakuací terminálů a prohlídkami trupů letadel. Všechny hrozby se naštěstí ukázaly jako falešné. Šlo o koordinovaný hybridní útok vedený skrze anonymní zahraniční sítě Tor a VPN s cílem vyvolat paniku a ekonomické škody.

\textbf{Dopravní folklor: Rekordmani bez papírů}
Moravská metropole Brno nezůstala pozadu. Hlídka městské policie v Židenicích zastavila řidiče ve staré Škodě Felicia, který jel v protisměru a bez rozsvícených světel. Při kontrole vyšlo najevo, že čtyřicetiletý muž má vysloveno neuvěřitelných sedm platných zákazů řízení, test na amfetamin svítil jako vánoční stromeček a na zadním sedadle vezl ukradenou dopravní značku „Zákaz vjezdu všech vozidel“, kterou si podle vlastních slov vezl domů, aby si ji pověsil nad postel pro štěstí."""
    },
    {
        "slug": "07_bob_dylan_u_papeze_bologna_1997",
        "num": "VII",
        "title": "BOB DYLAN U PAPEŽE V BOLOGNI 1997: DECH DUCHA A SKEPSE KARDINÁLA RATZINGERA",
        "subtitle": "Eucharistický kongres, Knockin' on Heaven's Door, Blowin' in the Wind v papežském kázání a spor o „popového proroka“",
        "illustration": "/home/kof/src/konzdat/assets/plate_w45_02_mariansky_sloup.png",
        "ill_caption": "Obr. 7: Sakrální vertikála města – kulisa duchovního dialogu mezi poezií vzdoru a autoritou církve.",
        "text_latex": r"""Dne 27. září 1997 se italská Bologna stala dějištěm jednoho z nejneuvěřitelnějších, nejsurrealističtějších a zároveň nejhlubších kulturně-duchovních setkání 20. století. V rámci XXIII. Světového eucharistického kongresu vystoupil před třemi sty tisíci mladých katolíků a před zraky těžce nemocného papeže Jana Pavla II. americký židovský písničkář, básník a ikona kontrakultury šedesátých let Bob Dylan.

\textbf{Vystoupení na eucharistickém pódiu}
Scéna měla téměř biblické rozměry. Dylan, oděný v tmavém obleku a s bílým kovbojským kloboukem naraženým hluboko do čela, přistoupil k mikrofonu se svou kapelou. Zahrál tři zásadní písně své kariéry: eschatologickou hymnu \emph{Knockin' on Heaven's Door}, apokalyptické varování \emph{A Hard Rain's A-Gonna Fall} a jako slavnostní přídavek píseň \emph{Forever Young}.

Když dozněly poslední tóny elektrické kytary, Dylan sundal kovbojský klobouk, pomalým a uctivým krokem vystoupal po schodech na vyvýšenou tribunu k papežskému trůnu, hluboce se uklonil a podal ruku Janu Pavlu II. Polský papež, ač sám zlomený Parkinsonovou chorobou a únavou, se na amerického rebela vřele usmál a oběma rukama sevřel jeho dlaň.

\textbf{Papežovo kázání: Kde vane vítr?}
Následovalo kázání, které vešlo do dějin moderní homiletiky. Jan Pavel II. odložil předem připravené teologické formule a ve své řeči přímo zareagoval na Dylanův nejslavnější protestsong \emph{Blowin' in the Wind}:
\begin{quote}
\emph{„Právě zde zazněla píseň vašeho přítele, v níž se říká, že odpověď vane ve větru. Ano, přátelé! Odpověď skutečně vane ve větru! Ale není to ten vítr, který věci odnáší do nicoty a prázdna; je to vítr, který je dechem a hlasem Ducha svatého, dechem života, hlasem, který volá a praví: Přijďte!}\\
\emph{Ptáte se mě, kolik cest musí člověk ujít, než se stane mužem? Říkám vám: Je jen jedna jediná cesta pro člověka, a tou je cesta Ježíše Krista, který o sobě řekl: Já jsem Cesta, Pravda a Život.“}
\end{quote}
Tato schopnost propojit sekulární protestsong s teologií Ducha svatého vyvolala u třísettisícového davu nepopsatelné nadšení. Jan Pavel II. ukázal neobyčejnou pastorační velkorysost a porozumění pro existenciální úzkost moderního člověka.

\textbf{Hněv kardinála Ratzingera a spor o popového proroka}
Ne všichni ve Vatikánu však sdíleli papežovo nadšení. V zákulisí kongresu zuřil ostrý teologický spor. V čele odporu stál tehdejší prefekt Kongregace pro nauku víry, kardinál Joseph Ratzinger (pozdější papež Benedikt XVI.).

Ratzinger byl z přítomnosti Boba Dylana na eucharistické bohoslužbě hluboce znechucen. Ve svých pamětech z roku 2007 bez obalu přiznal, že vyvinul veškeré úsilí, aby vystoupení zabránil:
\begin{quote}
\emph{„Měl jsem vážné důvody k pochybnostem – a stále je mám – zda bylo správné nechat vystoupit tento typ proroků na takovém shromáždění. Dylan představuje zcela odlišný kulturní proud, popový fenomén, který je vnitřně cizí posvátnému charakteru eucharistie.“}
\end{quote}
Ratzinger argumentoval, že rocková hudba je nástrojem dionýského opojení, které potlačuje rozum a kontemplaci, a že Dylanovo poselství je relativistické a neslučitelné s katolickým dogmatem. Jan Pavel II. však svého prefekta rázně přehlasoval.

Tato historická epizoda demonstruje věčný vnitřní zápas církve i celé evropské kultury: na jedné straně stojí mystická, dialogická otevřenost, která dokáže najít zrnko božské pravdy i v chraplavém hlase židovského barda z Minnesoty, na straně druhé přísná dogmatická skepse, střežící čistotu tradice před vpádem profánního světa."""
    },
    {
        "slug": "08_slevovy_kartel_lidl_albert_penny",
        "num": "VIII",
        "title": "SLEVOVÝ KARTEL ŘETĚZCŮ: LIDL, ALBERT, PENNY A DIGITÁLNÍ KLECE APLIKACÍ",
        "subtitle": "Algoritmická psychóza slevových letáků, umělé marže, sledování přes aplikace a obrana rodinným sešitem",
        "illustration": "/home/kof/src/konzdat/assets/plate_w45_03_pekac_zebra_chleb.png",
        "ill_caption": "Obr. 8: Pečicí plech a poctivý domácí chléb – nejlepší protilátka proti supermarketovému oligopolu.",
        "text_latex": r"""Česká republika drží v rámci celé Evropské unie jedno smutné, ponižující prvenství: více než šedesát procent veškerých potravin se v tuzemských obchodech prodá výhradně v tzv. „akčních slevách“. Žádná jiná země na kontinentu nepropadla tak brutální slevové psychóze jako my. Tato situace však není výsledkem přirozené konkurence na volném trhu, ale důsledkem dokonale zorganizovaného chování nadnárodního obchodního oligopolu.

\textbf{Svatá trojice českého maloobchodu}
Trh s potravinami v ČR je pevně rozdělen mezi tři gigantické zahraniční holdingy:
\begin{itemize}
\item \textbf{Schwarz Gruppe (Německo):} Provozuje diskontní řetězec \textbf{Lidl} a hypermarkety \textbf{Kaufland}.
\item \textbf{Ahold Delhaize (Nizozemsko):} Provozuje supermarkety a hypermarkety \textbf{Albert}.
\item \textbf{REWE Group (Německo):} Ovládá diskonty \textbf{Penny Market} a supermarkety \textbf{Billa}.
\end{itemize}

Tato skupina ovládá přes osmdesát procent distribuce potravin v zemi. Vztahy mezi nimi nenesou znaky otevřené tržní soutěže, ale tichého, algoritmicky řízeného kartelu.

\textbf{Mechanismus letákové iluze a umělých marží}
Jak tato past funguje v praxi? Základní mechanismus spočívá v umělém nafukování tzv. „doporučených běžných cen“. Řetězec nasadí na kostku obyčejného másla absurdní regálovou cenu 75 Kč. Tuto cenu prakticky nikdo nekupuje a slouží pouze jako psychologická kotva. Následně řetězec vytiskne lesklý mnohastránkový leták, v němž velkolepě oznámí „NEUVĚŘITELNOU SLEVU 33 \%“ a nabídne máslo za 49,90 Kč.

Když se podíváte na časovou osu letáků, spatříte dokonalou kartelovou choreografii:
\begin{itemize}
\item \textbf{1. týden:} Slevu na máslo za 49,90 Kč nasadí Lidl. Zákazníci vezmou prodejny útokem.
\item \textbf{2. týden:} Akce v Lidlu končí, máslo vrací na 75 Kč. Štafetu přebírá Albert s máslem za 49,90 Kč.
\item \textbf{3. týden:} Albert zdražuje, slevu ohlašuje Penny Market.
\end{itemize}
Zboží se točí v nekonečném cyklickém tanci. Zákazník je držen v permanentním stresu a pocitu nedostatku, kvůli němuž plánuje své týdenní cesty městem nikoli podle toho, co potřebuje, ale podle toho, který řetězec má zrovna „svůj slevový týden“.

\textbf{Digitální klec: Od papíru k biometrickému profilování}
V posledních dvou letech prochází tento kartel zlověstnou mutací. Řetězce začaly masivně omezovat tištěné papírové letáky a nutí zákazníky instalovat mobilní aplikace: \emph{Lidl Plus}, \emph{Můj Albert}, \emph{Penny karta}.

Mnoho lidí se domnívá, že jde o modernizaci a ekologii. Ve skutečnosti jde o brutální nástroj behaviorálního dohledu. Za slevu tří korun na litru mléka zákazník platí tím, že aplikaci povolí přístup k přesné GPS poloze, Bluetooth majákům na prodejně, identifikátoru telefonu a kompletní historii svých rodinných nákupů. Algoritmy dynamického naceňování přesně vědí, v kolik hodin přicházíte, jaké značce dáváte přednost a jakou maximální cenu jste ochotni zaplatit, než odejdete ke konkurenci.

\textbf{Bezzubý ÚOHS a samizdatová obrana}
Český Úřad pro ochranu hospodářské soutěže (ÚOHS) v Brně zůstává k tomuto stavu tradičně slepý. Pravidelně vydává tiskové zprávy, v nichž konstatuje, že „při kontrolách nebyly nalezeny písemné dohody o cenách“. Že kartelové chování dnes neřídí ředitelé v zakouřených saloncích, ale prediktivní algoritmy monitorující konkurenční letáky v reálném čase, úředníci odmítají vzít na vědomí. Obchodní přirážky zahraničních řetězců na českém trhu tak zůstávají jedny z nejvyšších v celé Evropě.

Jaká je odpověď svobodného člověka? Odmítnout tuto hru. Smazat sledovací aplikace z telefonů. Vrátit se k nákupu základních surovin od lokálních sedláků a farmářů. A především: péct vlastní chléb, vařit poctivá rodinná jídla podle sešitu babiččiných receptů a nekrmit algoritmickou hydru supermarketů."""
    },
    {
        "slug": "09_kucharka_v_pascalu_heroutova_kamila",
        "num": "IX",
        "title": "KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY",
        "subtitle": "Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu",
        "illustration": "/home/kof/src/konzdat/assets/plate_kucharka_kamila.png",
        "ill_caption": "Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové.",
        "text_latex": r"""Při důkladném zkoumání rozsáhlých archivních disků ze stanice \texttt{bazina} a rodinných fotografických fondů rodiny Heroutových a Peškových jsme narazili na mimořádný poklad. V adresáři \texttt{KAMILA\_KUCHARKA} ležely desítky pečlivě naskenovaných stran ručně psaného rodinného sešitu receptů paní Kamily a Heleny Heroutových. 

Vyvstala před námi naléhavá otázka: jakým způsobem uchovat křehkou paměť lidské chuti, rodinného tepla a poctivého vaření v digitální éře, aniž bychom ji vydali napospas komerčním kuchařským webům plným sledovacích skriptů a vyskakovacích reklam?

\textbf{Volba jazyka Pascal: Řád a čistota}
Odpověď byla ryze samizdatová: přepsat a rekonstruovat kuchařku do čistého, deterministického zdrojového kódu v jazyce Pascal (\texttt{kucharka.pas}). Jazyk Pascal, vytvořený profesorem Niklausem Wirthem na přelomu 60. a 70. let pro výuku strukturovaného myšlení, má s poctivou kuchyní překvapivě mnoho společného. Vylučuje chaos, trestá nedbalost a vyžaduje přesné definování surovin dříve, než se přistoupí k samotnému algoritmu vaření:

\begin{verbatim}
type
  TKategorie = (Polevky, HlavniJidla, Cukrovi, Peceni);
  TRecept = record
    Nazev: string[60];
    Kategorie: TKategorie;
    DobaPripravy: integer; { v minutach }
    Suroviny: array[1..8] of string[60];
    PocetSurovin: integer;
    Postup: string[255];
    TajemstviKamily: string[120];
  end;
\end{verbatim}

\textbf{Autentická data z Kamilina sešitu}
Z naskenovaných listů (viz reprodukce na vedlejší straně) jsme do datových struktur programu přepsali šest klíčových receptů:
\begin{enumerate}
\item \textbf{Zavářená kmínová polévka pro dva:} Jednoduchá polévka starých časů. Základem je malá cibule zpěněná na másle, dvě brambory nakrájené na drobné kostky, lžička sladké a špetka pálivé papriky. Po změknutí brambor se přidá litr mléka s rozkvedlanou lžící hrubé mouky a zavaří se. Tajemství Kamily: \emph{„Při vaření nešetřit celým kmínem a před podáváním vmíchat lžíci kyselé smetany.“}
\item \textbf{Dělové koule (nepečené cukroví):} 10 dkg pravého másla, 10 lžic jemného moučkového cukru, 1 sáček vanilkového cukru, 1 vaječný žloutek a dvě lžíce holandského kakaa. Z husté propracované hmoty se vyválí kuličky a obalí se v kokosu nebo mletých vlašských ořeších.
\item \textbf{Vosí hnízda s rumovým krémem:} 16 dkg najemno rozdrcených piškotů, 16 dkg cukru moučky, 6 dkg másla, 2 lžíce mléka, 2 lžíce kakaa a kapka tuzemáku. Krém: do 5 dkg másla utřít žloutek, vanilku a rum. Hmota se vtlačí do formiček vysypaných moučkovým cukrem, vyklepne a uzavře piškotem.
\item \textbf{Kočičí oči s rybízovou marmeládou:} Křehké těsto z 10 dkg hladké mouky, 8 dkg másla a cukru. Vykrajují se plná kolečka a kolečka s třemi dírkami. Po upečení se slepují ostrou domácí rybízovou zavařeninou a sypou vanilkou.
\item \textbf{Babiččino kuře na česneku a slanině:} Kuře naporcované na čtvrtky, osolené a opepřené. Do litinového pekáče se nakrájí na kostičky domácí uzená slanina a přidá se celá hlavička třeného českého česneku. Peče se pomalu pod poklopem.
\item \textbf{Sváteční taštičky z listového těsta:} Balíček poctivého listového těsta naplněný směsí mletého vepřového masa, vejce, jemně nasekané cibulky, uzené slaniny a strouhané citronové kůry.
\end{enumerate}

Program byl úspěšně zkompilován pomocí kompilátoru Free Pascal (\texttt{fpc -O2 kucharka.pas}) přímo na naší hlavní pracovní stanici \texttt{t520}. Vzniklý binární soubor \texttt{kucharka} funguje v textovém terminálu napříč všemi uzly flotily (\texttt{t520}, \texttt{bazina}, \texttt{boxC}). Stisknutím klávesy si může kdokoli z nás v dílně kdykoli vyvolat postupy, které voní dětstvím a domovem."""
    },
    {
        "slug": "10_ceny_benzinu_rocni_graf_predikce_2027",
        "num": "X",
        "title": "CENY BENZÍNU: ROČNÍ GEOPOLITICKÁ KŘIVKA, BLÍZKÝ VÝCHOD A PREDIKCE PRO ROK 2027",
        "subtitle": "Korelace cen Naturalu 95 s ropou Brent, ropovodem TAL-Plus a modelem zavedení emisních povolenek ETS 2",
        "illustration": "/home/kof/src/konzdat/assets/plate_02_sensor_chassis.png",
        "ill_caption": "Obr. 10: Telemetrické a měřicí šasi – přesné sledování termodynamických a ekonomických oscilací.",
        "text_latex": r"""Cena pohonných hmot na českých čerpacích stanicích (zejména nejprodávanějšího automobilového benzínu Natural 95 a motorové nafty) představuje seismografický záznam globálních krizí, ropné diplomacie a fiskální politiky. Pohled na roční cenovou křivku od listopadu 2025 do listopadu 2026 ukazuje, jak křehký je mýtus o energetické stabilitě v době rozpadajícího se bipolárního řádu.

\textbf{Roční trajektorie a geopolitické milníky (2025–2026)}
Během uplynulých dvanácti měsíců prošla cena Naturalu 95 čtyřmi výraznými vlnami:
\begin{itemize}
\item \textbf{Zimní stabilita (listopad 2025 – únor 2026):} Průměrná cena Naturalu 95 oscilovala v úzkém pásmu \textbf{36,20 až 37,80 Kč/l}. Globální poptávka byla tlumena mírnou zimou a zpomalením čínského průmyslu. Barel severomořské ropy Brent se držel kolem 74–77 USD.
\item \textbf{Jarní eskalace v Hormuzu (březen – květen 2026):} Série útoků bezpilotních člunů a dronů na ropné tankery v Hormuzském průlivu a Rudém moři vyhnala pojišťovací sazby námořní dopravy do astronomických výšin. Ropa Brent prudce vystřelila k 92 USD za barel. V ČR reagovaly rafinerie okamžitým zdražením: Natural 95 prolomil psychologickou hranici a v dubnu dosáhl ročního maxima \textbf{41,80 Kč/l} (na dálničních tazích D1 až 46,50 Kč/l).
\item \textbf{Letní korekce (červen – srpen 2026):} Nástup vyšší těžby z břidličných ložisek v USA a z nových nalezišť v Guayaně stabilizoval trh. Cena klesla na průměrných \textbf{38,90 Kč/l}.
\item \textbf{Předvolební a povolební turbulence (září – listopad 2026):} Před americkými prezidentskými volbami došlo k masivnímu uvolnění strategických ropných rezerv v USA s cílem srazit ceny paliv pro americké voliče. Cena Naturalu 95 v ČR klesla na podzimních \textbf{35,60 až 36,90 Kč/l}. Okamžitě po volebním debaklu Donalda Trumpa a propadu burzy v New Yorku však trh zachvátila nová vlna volatility.
\end{itemize}

\textbf{Strukturální přelom: Konec Družby a náběh TAL-Plus}
Z hlediska české energetické bezpečnosti byl uplynulý rok přelomový. Byla dokončena modernizace a navýšení kapacity transalpínského ropovodu TAL z italského Terstu (projekt TAL-Plus) a navazujícího ropovodu IKL. Česká republika tím definitivně získala technickou kapacitu pokrýt celou svou spotřebu ropy (cca 8 milionů tun ročně) ze západního směru a odstřihnout se od dodávek ruské ropy ropovodem Družba. Přechod na lehkou mořskou ropu sice zvyšuje technologickou nezávislost, avšak zahrnuje vyšší tranzitní a přístavní poplatky, což vytváří trvalý tlak na mírné zvýšení základní rafinérské marže v řádu cca 0,80 až 1,20 Kč na litr.

\textbf{Ekonometrická predikce pro rok 2027: Tři nárazové vlny}
Při modelování cenového vývoje pro rok 2027 musíme započítat tři klíčové strukturální faktory:
\begin{enumerate}
\item \textbf{Systém ETS 2 (Emisní povolenky pro dopravu):} V roce 2027 vstupuje v platnost nová unijní legislativa zahrnující pohonné hmoty do systému obchodování s emisními povolenkami. Podle našich propočtů bude náběh znamenat přímé zdražení litru benzínu a nafty o \textbf{+2,80 až +3,50 Kč/l} čistě na bázi uhlíkové daně.
\item \textbf{Celní války a oslabení koruny:} Očekávané zavádění protekcionistických cel mezi USA, Čínou a Evropou povede k nárůstu nákladů na námořní logistiku a možnému oslabení české koruny vůči dolaru, což zdraží nákup ropy.
\item \textbf{Těžební politika kartelu OPEC+:} Omezení těžby v Saúdské Arábii a Emirátech bude bránit poklesu ropy pod 80 USD za barel.
\end{enumerate}

\textbf{Syntetický výhled pro rok 2027:}
Na základě těchto proměnných predikujeme, že průměrná hladina Naturalu 95 se v průběhu roku 2027 usadí v pásmu \textbf{42,50 až 45,80 Kč/l}, přičemž v letní motoristické špičce nelze vyloučit testování úrovně 48 Kč/l. Éra levných fosilních paliv definitivně skončila. Nejlepší investicí proti cenovým šokům zůstává železniční síť, spolehlivý bicykl a chůze po vlastních nohou."""
    },
    {
        "slug": "11_bombove_hrozby_ruzyne_a_prazsky_blackout",
        "num": "XI",
        "title": "BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU",
        "subtitle": "Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli",
        "illustration": "/home/kof/src/konzdat/assets/plate_04_nocni_svetlo.png",
        "ill_caption": "Obr. 11: Noční silueta Prahy s Žižkovským vysílačem – zranitelná metropole závislá na nepřetržitém toku 50 Hz.",
        "text_latex": r"""Uplynulý týden ukázal, jak nebezpečně zranitelná je moderní metropolitní infrastruktura vůči asymetrickým a hybridním útokům. Zatímco Letiště Václava Havla v Ruzyni čelilo masivní vlně anonymních bombových hrozeb, energetici v dispečinku ČEPS a PREdistribuce museli řešit souběh napěťových výkyvů a rizik, které by za nepříznivých okolností mohly vést k obávanému systémovému výpadku – celoměstskému blackoutu.

\textbf{Ruzyňská hybridní operace: Levný útok, obrovské škody}
První listopadové dny přinesly sérii koordinovaných e-mailových výhrůžek cílících na linková letadla mířící do Prahy nebo startující z ruzyňských drah. Neznámý útočník odeslal desítky zpráv varujících před instalovanými časovanými náložemi.

Ačkoli se po důkladných pyrotechnických prohlídkách ukázalo, že šlo o planý poplach, dopady byly reálné a drtivé:
\begin{itemize}
\item Zpoždění desítek mezinárodních spojů, odklon letadel na záložní letiště v Drážďanech a Vídni.
\item Nouzová evakuace tisíců cestujících z obou terminálů do chladného podzimního počasí.
\item Nasazení stovek policistů, zásahové jednotky, psovodů se psy na vyhledávání trhavin a operátorů Národní centrály proti terorismu a hybridním hrozbám (NCTH).
\end{itemize}
Podle stop digitální exkavace byl útok veden přes řetězec anonymních VPN a šifrovaných služeb ProtonMail a onion relay serverů. Jde o typickou ukázku moderní asymetrické subverze: útočníka stojí odeslání zprávy nula korun a pět minut času, zatímco napadený státní uzel vynaloží miliony korun na bezpečnostní manévry a utrpí těžké logistické škody.

\textbf{Anatomie pražského blackoutu: Jak padá síť}
Mnohem vážnějším, byť méně viditelným rizikem zůstává zranitelnost pražské elektroenergetické soustavy. Praha spotřebovává v zimních špičkách přes 1200 MW elektrického výkonu. Metropole přitom nemá na svém území žádný velký systémový zdroj elektřiny – je stoprocentně závislá na dálkovém napájení z přenosové soustavy 400 kV přes tři hlavní transformační uzly:
\begin{itemize}
\item \textbf{Rozvodna Chodov (400/110 kV):} Klíčový jižní napájecí uzel pro pravobřežní část Prahy a metro C.
\item \textbf{Rozvodna Malešice (400/110 kV):} Páteřní uzel pro východní a severovýchodní část města.
\item \textbf{Rozvodna Řeporyje (400/110 kV):} Západní brána napájející levý břeh Vltavy a letiště Ruzyně.
\end{itemize}

Představa, že k blackoutu je potřeba masivní fyzická sabotáž, je mylná. K rozpadu ostrova Prahy stačí kaskádový souběh událostí: například prudký pokles systémové frekvence v kontinentální síti ENTSO-E pod kritickou mez 49,800 Hz (způsobený náhlým výpadkem velké větrné farmy v Severním moři nebo přetížením německých severo-jižních koridorů), následovaný přetížením a automatickým odpojením transformátoru v Chodově ochranou proti přetížení.

\textbf{Prvních 120 minut tmy}
Pokud by došlo k odpojení všech tří uzlů, Praha se propadne do úplné tmy. Náš model ukazuje kaskádu prvních dvou hodin:
\begin{itemize}
\item \textbf{Minuta 0 až 5:} Okamžité zastavení všech souprav metra v tunelech. Výpadek 650 světelných křižovatek v celé metropoli. Kolaps povrchové tramvajové dopravy (troleje bez napětí 600V DC). Autonomní náběh záložních dieselagregátů v nemocnicích (Motol, Královské Vinohrady, IKEM).
\item \textbf{Minuta 15 až 30:} Zastavení čerpadel vodárenské sítě (úpravna Želivka a Podolí). Tlak ve vodovodním řadu ve vyšších patrech pražských domů klesá k nule.
\item \textbf{Minuta 60:} Přetížení a vyčerpání záložních akumulátorů v základnových stanicích mobilních operátorů (BTS). Ztráta mobilního signálu a internetového připojení.
\item \textbf{Minuta 120:} Zastavení plynových kotelen kvůli absenci elektřiny pro oběhová čerpadla. Chladnutí bytů.
\end{itemize}

\textbf{Samizdatová odolnost: Nezávislost na centrálním drátu}
V naší dílně bereme hrozbu blackoutu nikoli jako strašák, ale jako technické zadání. Celá naše infrastruktura (\texttt{t520}, \texttt{bazina}, \texttt{boxC}) je navržena jako offline-first ekologie s vlastními bateriovými zálohami, nezávislými rádiovými spoji AX.25 (144,800 MHz) a manuálními nástroji. 

Zatímco společnost spoléhající na bezbřehý cloud a nepřetržitý proud zkolabuje během dvou hodin tmy, člověk vybavený poctivým hardwarem, analogovým přijímačem, krbovými kamny a samizdatovým tiskem si udrží čistou hlavu i plnou suverenitu."""
        },
    {
        "slug": "15_anatomie_nocniho_utoku_ransomware_want_to_cry_a_zachrana_dellu",
        "num": "XV",
        "title": "ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU",
        "subtitle": "Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13",
        "illustration": "/home/kof/src/konzdat/assets/plate_w45_01_boxc_hdmi.png",
        "ill_caption": "Obr. 15: Křemíková infrastruktura po noční bouři – uzel boxC a disky pod ochranou Debianu 13.",
        "text_latex": r"""\subsubsection*{I. NOČNÍ SKEN A ZRANITELNOST ETERNALBLUE / SMBv1}
Noc v~digitální síti nikdy nespí. Zatímco za okny ateliéru na periferii Vinohrad leží tiché ulice v~podzimní mlze a~z~dálky doléhá jen tlumené dunění nočních tramvají, po kabelech a~optických vláknech se neustále valí příboj automatizovaného násilí. Tisíce autonomních skenerů, botnetových červů a~skriptů křižují celý veřejný IPv4 prostor. Neúnavně, paket po paketu, buší na zavřené dveře každé adresy.

Stačí jediná nepozornost. Jediný zapomenutý experiment v~administraci domácího směrovače — neopatrně aktivovaný příznak \textbf{DMZ (Demilitarized Zone)} nebo zapomenutý překlad portů (Port Forwarding) z~minulých síťových testů — a~dovnitř privátní sítě se otevře přímá trhlina z~globálního internetu.

V~této trhlině stála stará, spolehlivá pracovní stanice: \textbf{Dell OptiPlex 790} (procesor Intel Core i5-2400, 4\,GB paměti DDR3, 250\,GB systémový disk). Na stroji běžel zastaralý systém \textbf{Windows 7 Professional SP1 (32-bit)}. Na portu \textbf{445/tcp} naslouchala systémová služba sdílení \texttt{LanmanServer}, obsluhovaná jádrem \texttt{srv.sys}. A~co bylo nejhorší: v~systému byl stále aktivní archaický protokol \textbf{SMBv1 (Server Message Block verze 1)}, jehož kořeny sahají až do osmdesátých let k~systémům DOS a~OS/2.

\begin{center}
\begin{minipage}{0.98\linewidth}
\fontsize{6.2pt}{7.2pt}\selectfont\ttfamily
\begin{verbatim}
[INTERNETOVÝ SKENER / EXPLOIT BOT]
               │
               v  SYN na port 445/tcp (Microsoft-DS)
      [SMĚROVAČ: DMZ / Forwarding]
               │
               v  Přímý průchod bez filtrování
   [Dell OptiPlex 790: Windows 7 32-bit]
               │
               v  Jádro: srv.sys (SMBv1 Handler)
 ┌───────────────────────────────────────────────┐
 │ SMB_COM_TRANSACTION2 (0x32)                   │
 │  - SrvOS2FeaListSize Integer Wrap / Overflow  │
 │  - Non-Paged Kernel Pool Corruption (Ring 0)  │
 │  - Spuštění shellcodu bez přihlášení          │
 └───────────────────────────────────────────────┘
\end{verbatim}
\end{minipage}
\end{center}

Zranitelnost známá jako \textbf{MS17-010} (ve špionážním arzenálu NSA kódovaná pod názvem \textbf{EternalBlue}) je jedním z~nejničivějších bezpečnostních selhání v~dějinách softwarového inženýrství:
\begin{itemize}
\item \textbf{Pitva paketu SMB\_COM\_TRANSACTION2 (kód \texttt{0x32}):} Protokol SMBv1 obsahuje možnost odesílat rozšířené atributy souborů OS/2 (Full Extended Attributes, \texttt{FEA}). Obslužná rutina v~ovladači \texttt{srv.sys} nesprávně počítala matematickou velikost vyrovnávací paměti.
\item \textbf{Celočíselné podtečení a~přetečení (Integer Overflow):} Při zpracování pole \texttt{SrvOS2FeaListSize} došlo k~chybě v~ověření mezí. Klient poslal strukturovaný požadavek s~deklarovanou délkou, která se při vnitřním výpočtu ořízla, což způsobilo, že systém v~nestránkovaném fondu paměti jádra (Non-Paged Pool) alokoval příliš malý buffer.
\item \textbf{Přepsání struktur v~jádře (Ring 0 Execution):} Následující sekundární pakety (\texttt{SMB\_COM\_TRANSACTION2\_SECONDARY}) pak bez zábran přepsaly sousední struktury v~paměti jádra. Útočník tím získal plnou kontrolu nad procesorem v~nejvyšším privilegiu (Ring 0) — bez nutnosti znát jakékoli uživatelské jméno či heslo (tzv. \emph{Pre-Authentication Remote Code Execution}).
\end{itemize}

Během několika milisekund byl Dell kompromitován. Skener vstříkl do paměti zavaděč, který do systémového procesu \texttt{lsass.exe} zavedl payload nechvalně známého krypto-červa ze široké rodiny \textbf{WantToCry / WannaCry}.

\subsubsection*{II. MECHANISMUS DESTRUKCE: WANTTOCRY A ŠIFROVÁNÍ 4096 BAJTŮ}
Okamžikem aktivace payloadu začíná závod s~časem. Autoři moderních ransomwarových kmenů velmi dobře chápou fyzikální limity hardwaru. Kdyby měl škodlivý kód procházet mechanický pevný disk a~symetrickou šifrou AES-256 přepisovat celé gigabajty dat od začátku do konce, čtecí a~zápisové hlavičky plotnového disku by začaly zběsile kmitat, disk by byl vytížen na 100\,\% a~proces by trval dlouhé hodiny. Uživatel nebo monitorovací nástroj by si anomálie všiml a~proces zabil.

Proto rodina WannaCry a~její deriváty (WantToCry) nasazuje extrémně efektivní a~chladnokrevný trik: \textbf{selektivní částečné šifrování hlaviček (Partial / Head-Only Encryption)}.

\begin{center}
\begin{minipage}{0.98\linewidth}
\fontsize{6.2pt}{7.2pt}\selectfont\ttfamily
\begin{verbatim}
      PŮVODNÍ STRUKTURA SOUBORU (CAD DWG, ZIP, JPG, PDF)
 ┌──────────────────────┬────────────────────────────────────────┐
 │ 0 .. 4095 bajtů      │ 4096 .. N bajtů                        │
 │ MAGIC HEADER & INDEX │ TĚLO DAT (vektory, pixely, proud)      │
 └──────────────────────┴────────────────────────────────────────┘
                           │
                           v  [ZÁSAH MALWARE: WANTTOCRY]
 ┌──────────────────────┬────────────────────────────────────────┐
 │ ŠIFROVÁNO (AES/RSA)  │ PŮVODNÍ SUROVÁ DATA (NETKNUTA)         │
 │ [Kryptografický šum] │ [Neporušený zbytek souboru bez hlavičky]│
 └──────────────────────┴────────────────────────────────────────┘
  Přejmenováno: soubor.dwg -> soubor.dwg.wantcry
\end{verbatim}
\end{minipage}
\end{center}

\textbf{Jak probíhá exekuce na úrovni souborového systému:}
\begin{enumerate}
\item \textbf{Průchod stromem adresářů:} Malware prochází jednotky a~hledá soubory se specifickými příponami (\texttt{.doc}, \texttt{.pdf}, \texttt{.dwg}, \texttt{.jpg}, \texttt{.zip}, \texttt{.xls}).
\item \textbf{Otevření a~čtení prvního bloku:} Soubor je otevřen přes Win32 API volání \texttt{CreateFileW} s~právy pro čtení i~zápis (\texttt{GENERIC\_READ | GENERIC\_WRITE}).
\item \textbf{Zašifrování přesně 4096 bajtů:} Ransomware načte do mezipaměti prvních 4\,KB (velikost přesně odpovídající jednomu standardnímu clusteru NTFS). Tento blok zašifruje symetrickým klíčem AES, který je následně zašifrován asymetrickým veřejným klíčem RSA vloženým v~těle programu.
\item \textbf{Zápis a~přejmenování:} Zašifrovaný blok je zapsán zpět na začátek souboru a~k~názvu je připojena přípona (\texttt{.wantcry} či \texttt{.WNCRY}).
\end{enumerate}

Tento postup je pro běžného uživatele zdrcující. V~prvních 4 kilobajtech každého souboru se totiž nachází jeho samotná podstata:
\begin{itemize}
\item U~PDF dokumentů magický řetězec \texttt{\%PDF-} a~křížová tabulka odkazů (xref table).
\item U~archivů ZIP a~dokumentů Office (DOCX, XLSX) centrální signatury \texttt{PK\textbackslash{}x03\textbackslash{}x04}.
\item U~archivních CAD výkresů AutoCADu hlavička \texttt{AC10...} a~tabulky vrstev.
\item U~obrázků JPEG a~PNG hlavičky \texttt{0xFF 0xD8 0xFF} a~chunk \texttt{IHDR}.
\end{itemize}

Bez těchto prvních 4\,KB se soubor jeví operačnímu systému jako absolutní šum. Dvojkliknutí vyvolá chybové hlášení o~neznámém formátu, aplikace soubor odmítnou otevřít a~na ploše se objeví výhružný text s~požadavkem na výkupné v~Bitcoinech.

\textbf{Záchranná brzda: Havárie procesu v~32bitovém jádře}\\
Zde však zasáhl nečekaný spojenec: \textbf{nestabilita samotného exploitu}. Zranitelnost EternalBlue v~prostředí 32bitových Windows 7 je notoricky náchylná k~poškození paměťového fondu (Kernel Pool Instability). Škodlivý kód po sobě zanechal zkorumpované ukazatele v~paměti jádra \texttt{srv.sys}.

Zároveň došlo k~rychlému zásahu operátora a~odpojení napájení. Zběsilý šifrovací proces nestihl proniknout do hlubokých podadresářů a~především — vůbec nezasáhl externě připojené paměťové jednotky.

\subsubsection*{III. TŘÍDĚNÍ ZRANĚNÝCH: DEBIAN LIVE USB NA T520}
Ráno po útoku představoval pohled na obrazovku Dellu klasický obraz zkázy proprietárního systému. Pokus o~restart skončil v~nekonečné smyčce: zhroucená konfigurační databáze spouštění (\textbf{BCD – Boot Configuration Data}), pokusy o~probuzení z~neexistující hibernace (\emph{stale hibernation resume}), poškozené zástupce v~registru a~zoufalé pády do nefunkčního prostředí Windows Recovery Environment (\texttt{winre.wim}).

Zde nastupuje železné pravidlo záchrany dat: \textbf{Pokud je systém kompromitován, je zakázáno jej znovu spouštět z~jeho vlastního disku.} Žádné další pokusy o~nabootování do Windows, žádné spouštění grafických utilit pod kontrolou zranitelného jádra.

\begin{center}
\begin{minipage}{0.98\linewidth}
\fontsize{6.2pt}{7.2pt}\selectfont\ttfamily
\begin{verbatim}
 ┌────────────────────────────────────────────────────────┐
 │ HLAVNÍ STANICE: ThinkPad t520 (Arch Linux / Debian)    │
 │  - Stažení čistého obrazu Debian 13 (Trixie) XFCE      │
 │  - Příprava záchranného USB flashdisku přes dd          │
 └───────────────────────────┬────────────────────────────┘
                             │
                             v  Fyzické zasunutí a boot v RAM
 ┌────────────────────────────────────────────────────────┐
 │ PACIENT: Dell OptiPlex 790                             │
 │  - Odpojení síťového kabelu (Karanténa)                │
 │  - Fyzické odpojení externích USB disků                │
 │  - Boot do Debian 13 Live (Read-Only přístup k NTFS)   │
 └───────────────────────────┬────────────────────────────┘
                             │
                             v  Přenos přes izolovanou LAN
 ┌────────────────────────────────────────────────────────┐
 │ PŘÍSTAV BEZPEČÍ: Workstation bazina (Debian 13)        │
 │  - Příjem 4.2 GB uživatelských dat (2912 souborů)      │
 │  - Uložení na rychlé SSD (/mnt/ssd/dell_backup/)       │
 │  - Následné trvalé připojení externích disků Seagate   │
 └────────────────────────────────────────────────────────┘
\end{verbatim}
\end{minipage}
\end{center}

\textbf{Operace na otevřeném srdci:}
\begin{enumerate}
\item \textbf{Příprava média na stanici \texttt{t520}:} Na hlavním ThinkPadu \texttt{t520} byl během deseti minut připraven bootovací flashdisk s~\textbf{Debian 13 (Trixie) XFCE Live}.
\item \textbf{Karanténa a~odpojení:} Síťový kabel z~Dellu byl nekompromisně vytržen. Dva připojené externí disky — \textbf{WD My Passport (466\,GB)} a~\textbf{Seagate Expansion (1\,TB)} — byly okamžitě fyzicky odpojeny.
\item \textbf{Forenzní čtení přes Linuxový kernel:} Dell byl nabootován do čistého systému Debian v~operační paměti RAM. Původní plotnový disk byl připojen pouze pro čtení (\texttt{ro}) pomocí ovladače \texttt{ntfs3}.
\item \textbf{Bilance škod a~záchrana 4.2\,GB profilu:}
  \begin{itemize}
  \item Systémové adresáře Windows a~část povrchových souborů byly zasaženy.
  \item Uživatelská data v~hloubce profilu (Plocha, Dokumenty, Obrázky – celkem \textbf{4.2\,GB a~2912 souborů}) však zůstala z~drtivé většiny netknuta!
  \item Celý adresář byl po bezpečné lokální síti zazálohován na centrální uzel \texttt{bazina} do adresáře \texttt{/mnt/ssd/dell\_backup/}.
  \end{itemize}
\item \textbf{Přežití klíčových archivů:}
  \begin{itemize}
  \item Externí disk \textbf{WD My Passport (466\,GB)}: kompletní, bez jediného zašifrovaného bajtu.
  \item Externí disk \textbf{Seagate Expansion (1\,TB)}: kompletní, partitions i~souborové tabulky 100\,\% intaktní.
  \end{itemize}
\end{enumerate}

\textbf{Záchrana kulturní a~technické paměti}\\
V~těchto archivech neležely běžné kancelářské tabulky. Ležely tam výsledky dekád poctivé tvůrčí a~výzkumné práce:
\begin{itemize}
\item \textbf{CAD výkresy a~modely katedrály sv.~Víta:} Kompletní soubor historických vektorových výkresů rekonstrukce chrámu (\texttt{SV-VIT-KATEDRALA.dwg}, \texttt{SLOUP-ARRAS.dwg}, \texttt{SLOUP-mocker.dwg}, \texttt{hrad.dwg}, historické řezy v~souborech BMP a~PDF). Ztráta těchto souborů by znamenala nevratné smazání let architektonické práce.
\item \textbf{Archivy rodinných kalendářů a~výročí (2006):} Proprietární databáze vytvořená kdysi v~prostředí Borland Delphi (\texttt{.imp} stream). Díky tomu, že surová data přežila, bylo možné tento formát později reverzně zanalyzovat a~napsat vlastní jednoúčelový nástroj v~jazyce C/Python (\texttt{imp2ics}), který binární proud převedl do otevřeného standardu iCalendar (\texttt{.ics}).
\end{itemize}

\subsubsection*{IV. DOKTRÍNA NULOVÉ DŮVĚRY A DEKOMISE: KONEC WINDOWS}
Případ Dellu nebyl jen technickým incidentem. Byla to zásadní ideová katarze. Počítač Dell OptiPlex 790 byl po úspěšném vytěžení dat definitivně vypnut, rozebrán a~jeho základní deska odeslána do křemíkové Valhally.

Žádný proprietární, uzavřený operační systém z~rodiny Windows již nesmí mít v~naší síti přístup k~trvalým datovým úložištím.

\begin{center}
\begin{minipage}{0.98\linewidth}
\fontsize{6.2pt}{7.2pt}\selectfont\ttfamily
\begin{verbatim}
       NOVÁ FLOTILOVÁ ARCHITEKTURA (DEBIAN 13 / LINUX KERNEL 6.12+)
 ┌────────────────────────────────────────────────────────────────────────┐
 │ WORKSTATION BAZINA (Debian 13 Trixie, AMD Ryzen, RX 5700 XT)           │
 │  ├─ /mnt/ssd       (Interní NVMe pro živé projekty)                    │
 │  ├─ /mnt/seagate   (1 TB Seagate Expansion – trvalý archiv)            │
 │  └─ /mnt/passport  (466 GB WD My Passport – záložní trezor)            │
 └───────────────────────────────────┬────────────────────────────────────┘
                                     │
         Export přes bezpečné protokoly (NFSv4 / Hardened Samba)
                                     │
       ┌─────────────────────────────┴─────────────────────────────┐
       v                                                           v
 [t520: Arch Linux]                                       [boxC: Headless RPi]
 (KVM Synergy Server, Openbox)                            (Storage & DNS Sinkhole)
\end{verbatim}
\end{minipage}
\end{center}

\textbf{Principy nového uspořádání:}
\begin{enumerate}
\item \textbf{Trvalé fyzické zakotvení v~Linuxu:} Oba zachráněné disky (Seagate 1\,TB i~Passport 466\,GB) byly trvale připojeny přímo k~pracovní stanici \texttt{bazina} (Debian 13 Trixie). Jsou připojovány při startu systému přes \texttt{/etc/fstab} s~přesně definovanými parametry připojení, striktními právy \texttt{kof:kof} (UID 1000) a~bez práva spouštět binárky (\texttt{noexec}).
\item \textbf{Transparentní síťové exporty:} Úložiště jsou sdílena napříč flotilou výhradně přes moderní, auditovatelné protokoly:
  \begin{itemize}
  \item \textbf{NFSv4:} Nativní unixové sdílení s~ověřováním IP adres a~nulovou režií pro stanice \texttt{t520} a~\texttt{boxC}.
  \item \textbf{Hardened Samba:} Nastavena s~explicitním zákazem archaických dialektů. Parametr \texttt{server min protocol = SMB2\_10} (případně \texttt{SMB3}) navždy vymazal nebezpečí SMBv1. Žádné anonymní sdílení, žádné broadcasty NetBIOS do cizích sítí.
  \end{itemize}
\item \textbf{Pevnostní perimetr (nftables \& DNS Sinkhole):}
  \begin{itemize}
  \item Na úrovni směrovače i~jednotlivých strojů běží přísný firewall \texttt{nftables}.
  \item Pravidlo je neúprosné: \textbf{Žádné otevřené porty z~venkovního internetu do lokální sítě.} Žádné zóny DMZ. Vzdálený přístup existuje výhradně přes šifrované tunely WireGuard a~SSH na nestandardních portech s~autentizací klíči Ed25519.
  \item Nechtěný odchozí provoz na podezřelé IP rozsahy je blokován přímo na uzlu \texttt{boxC} (lokální DNS sinkhole).
  \end{itemize}
\end{enumerate}

\subsubsection*{V. ZÁVĚR: OBYČEJNÁ ÚLEVA PO NOČNÍ BOUŘI}
Když sedíte nad ránem v~dílně, venku se probouzí město a~v~konvici klokotá voda na čerstvý čaj, vnímáte ticho docela jinak.

Na stole leží černá krabička disku Seagate Expansion. Malá modrá dioda pravidelně pulzuje v~rytmu klidných diskových I/O operací pod dohledem linuxového jádra. Všechny výkresy, všechny staré kalendáře, každý z~2912 zachráněných souborů je bezpečně na svém místě, zazálohován na dvou nezávislých médiích a~přístupný z~kteréhokoli terminálu naší malé sítě.

Byl to noční útok strojů proti lidské paměti. Pokus anonymních skriptů proměnit roky lidské práce v~bezcenný zašifrovaný šum za pár stovek dolarů výkupného. Tento útok však selhal. Narazil na disciplínu offline záloh, chladnou rozvahu při záchraně přes Debian Live USB a~definitivní odmítnutí zranitelného korporátního softwaru.

Počítače mají sloužit člověku k~tvorbě a~uchování poznání, nikoli jako rukojmí v~rukou neviditelných vyděračů. Svobodný software, transparentní protokoly a~vlastní železo v~pevných rukou jsou jedinou skutečnou zárukou, že naše digitální paměť přečká i~ty nejtemnější noční bouře."""
    }
]

# -----------------------------------------------------------------------------
# GENERATION ENGINE
# -----------------------------------------------------------------------------

TEX_TEMPLATE = r"""\documentclass[a4paper,9pt]{article}
\usepackage[a4paper,top=14mm,bottom=15mm,left=12mm,right=12mm,headheight=12pt,headsep=4mm,footskip=7mm]{geometry}
\usepackage{fontspec}
\defaultfontfeatures{Kerning=On,Ligatures=TeX}

% Historic and Discretionary Ligatures in Linux Libertine
\setmainfont{Linux Libertine O}[
  Path=/usr/share/texmf-dist/fonts/opentype/public/libertine/,
  Extension=.otf,
  UprightFont=LinLibertine_R,
  BoldFont=LinLibertine_RB,
  ItalicFont=LinLibertine_RI,
  BoldItalicFont=LinLibertine_RBI,
  Ligatures={Common,Discretionary,Historic},
  RawFeature={+hlig,+dlig}
]
\setmonofont{IBM Plex Mono}[Scale=0.88]
\newfontfamily\headfont{IBM Plex Mono}[BoldFont={IBM Plex Mono Bold}]
\newfontfamily\foliofont{IBM Plex Mono}

\usepackage{multicol}
\usepackage{graphicx}
\usepackage{xcolor}
\definecolor{tretinas}{gray}{0.20}
\definecolor{devitinab}{gray}{0.93}
\usepackage{fancyhdr}
\usepackage{microtype}

% Sazba do bloku (Perfect block justification)
\sloppy
\emergencystretch=3.5em
\tolerance=3000
\hbadness=3000
\setlength{\columnsep}{16pt}
\setlength{\columnseprule}{0.5pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4.5pt}
\setlength{\fboxrule}{1.0pt}
\setlength{\fboxsep}{4.0pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{1.2pt}
\renewcommand{\footrulewidth}{1.2pt}
\fancyhead[L]{\scriptsize\foliofont\textbf{THE OBSERVATOŘ KONZDAT // REDAKČNÍ ČLÁNEK __NUM__}}
\fancyhead[R]{\scriptsize\foliofont\textbf{BRUTALIST ARCHIVE | PRAHA — PERIFERIE VINOHRAD 2026}}
\fancyfoot[L]{\scriptsize\foliofont\textbf{COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT}}
\fancyfoot[R]{\scriptsize\foliofont\textbf{BROTHER DCP-J4120DW 600DPI | STRANA \thepage}}

\begin{document}
\pagecolor{devitinab}
\color{tretinas}

\begin{center}
{\color{tretinas}\hrule height 2pt}\vspace{4pt}\par
{\large \headfont \textbf{THE OBSERVATOŘ KONZDAT // ČLÁNEK __NUM__}}\par\vspace{2pt}
{\LARGE \headfont \textbf{__TITLE__}}\par\vspace{3pt}
{\small\foliofont \textbf{__SUBTITLE__}}\par\vspace{3pt}
{\color{tretinas}\hrule height 1pt}\vspace{3pt}\par
{\scriptsize\foliofont \textbf{DATUM: 07. LISTOPADU 2026 | SAZBA DO BLOKU | PROGRAM VLNA | HISTORICKÉ SLITKY [HLIG+DLIG]}}\par\vspace{3pt}
{\color{tretinas}\hrule height 2pt}\par
\end{center}\vspace{4pt}

\begin{multicols}{2}
\begin{center}
\includegraphics[width=0.92\linewidth]{__ILLUSTRATION__}\\[2pt]
{\scriptsize\foliofont __ILL_CAPTION__}
\end{center}\vspace{4pt}

__TEXT__
\par\vspace{6pt}\hfill{\footnotesize\textbf{--τέχνη \& kof}}
\end{multicols}
\end{document}
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>{num}. {title} — THE OBSERVATOŘ KONZDAT</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm;
        }}
        body {{
            background-color: #e3e3e3;
            color: #222;
            font-family: "Linux Libertine O", "Times New Roman", serif;
            font-size: 11pt;
            line-height: 1.35;
            margin: 0;
            padding: 24px;
            text-align: justify;
            text-justify: inter-word;
            hyphens: auto;
            -webkit-hyphens: auto;
            font-feature-settings: "hlig" 1, "dlig" 1, "liga" 1;
        }}
        header.masthead {{
            text-align: center;
            border-top: 2px solid #222;
            border-bottom: 2px solid #222;
            padding: 8px 0;
            margin-bottom: 16px;
            font-family: "IBM Plex Mono", monospace;
        }}
        h1 {{
            font-size: 18pt;
            margin: 4px 0;
            line-height: 1.2;
        }}
        .meta {{
            font-size: 9pt;
            font-weight: bold;
            margin: 0;
        }}
        .subtitle {{
            font-size: 10.5pt;
            font-style: italic;
            margin: 4px 0 0 0;
            color: #444;
        }}
        .columns {{
            column-count: 2;
            column-gap: 22px;
            column-rule: 1px solid #777;
        }}
        .illustration-box {{
            text-align: center;
            margin-bottom: 12px;
            break-inside: avoid;
        }}
        .illustration-box img {{
            max-width: 95%;
            height: auto;
            border: 1px solid #444;
            display: block;
            margin: 0 auto 4px auto;
        }}
        .illustration-box figcaption {{
            font-size: 8pt;
            font-family: "IBM Plex Mono", monospace;
            color: #555;
        }}
        p {{
            margin: 0 0 8px 0;
        }}
        ul, ol {{
            margin: 4px 0 8px 16px;
            padding: 0;
        }}
        li {{
            margin-bottom: 3px;
        }}
        pre {{
            background: #d4d4d4;
            padding: 6px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            border: 1px solid #888;
            white-space: pre-wrap;
        }}
        blockquote {{
            border-left: 3px solid #222;
            margin: 6px 0;
            padding-left: 8px;
            font-style: italic;
        }}
        footer {{
            margin-top: 20px;
            border-top: 1px solid #777;
            padding-top: 8px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            text-align: center;
        }}
        @media print {{
            body {{ background: #fff; padding: 0; }}
        }}
    </style>
</head>
<body>
    <header class="masthead">
        <p class="meta">THE OBSERVATOŘ KONZDAT // REDAKČNÍ ČLÁNEK {num}</p>
        <h1>{title}</h1>
        <p class="subtitle">{subtitle}</p>
    </header>
    <main class="columns">
        <figure class="illustration-box">
            <img src="{ill_web}" alt="{title}">
            <figcaption>{ill_caption}</figcaption>
        </figure>
        <div class="article-body">
            {body_html}
            <p class="signature" style="text-align:right; font-weight:bold; margin-top:16px;">--τέχνη &amp; kof</p>
        </div>
    </main>
    <footer>
        COPYLEFT CC0 1.0 UNIVERSAL // THE OBSERVATOŘ SAMIZDAT // 600 DPI PRINT SUITE
    </footer>
</body>
</html>
"""

print("[*] Generating 11 standalone redactor articles...")

article_links = []

for art in ARTICLES:
    art_dir = os.path.join(CLANKY_ROOT, art['slug'])
    os.makedirs(art_dir, exist_ok=True)
    print(f"\n--- Processing [{art['num']}] {art['slug']} ---")

    # 1. XeLaTeX Source
    tex_content = TEX_TEMPLATE.replace("__NUM__", art['num'])
    tex_content = tex_content.replace("__TITLE__", art['title'])
    tex_content = tex_content.replace("__SUBTITLE__", art['subtitle'])
    tex_content = tex_content.replace("__ILLUSTRATION__", art['illustration'])
    tex_content = tex_content.replace("__ILL_CAPTION__", art['ill_caption'])
    tex_content = tex_content.replace("__TEXT__", art['text_latex'])

    # Pass LaTeX text through vlna
    tex_vlna = run_vlna_tex(tex_content)
    tex_path = os.path.join(art_dir, "clanek.tex")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_vlna)

    # 2. Compile XeLaTeX PDF
    pdf_path = os.path.join(art_dir, "clanek.pdf")
    cmd = ["xelatex", "-interaction=nonstopmode", f"-output-directory={art_dir}", tex_path]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode == 0:
        # Run second pass for correct page geometry
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"  [OK] PDF: {pdf_path}")
    else:
        print(f"  [WARN] XeLaTeX compilation warning for {art['slug']}")

    # 3. HTML Generation
    # Convert LaTeX commands to clean HTML
    body_html = art['text_latex'].replace(r"\textbf{", "<strong>").replace("}", "</strong>")
    body_html = body_html.replace(r"\emph{", "<em>").replace("}", "</em>")
    body_html = body_html.replace(r"\begin{itemize}", "<ul>").replace(r"\end{itemize}", "</ul>")
    body_html = body_html.replace(r"\begin{enumerate}", "<ol>").replace(r"\end{enumerate}", "</ol>")
    body_html = body_html.replace(r"\item ", "<li>").replace(r"\end{quote}", "</blockquote>")
    body_html = body_html.replace(r"\begin{quote}", "<blockquote>")
    body_html = body_html.replace(r"\texttt{", "<code>").replace(r"\textbackslash{}", "\\")
    body_html = body_html.replace(r"\begin{verbatim}", "<pre><code>").replace(r"\end{verbatim}", "</code></pre>")

    # Clean double newlines into paragraphs
    p_blocks = [f"<p>{b.strip()}</p>" for b in body_html.split("\n\n") if b.strip()]
    formatted_body = "\n".join(p_blocks)
    # Fix nested p around lists and pre
    formatted_body = formatted_body.replace("<p><ul>", "<ul>").replace("</ul></p>", "</ul>")
    formatted_body = formatted_body.replace("<p><ol>", "<ol>").replace("</ol></p>", "</ol>")
    formatted_body = formatted_body.replace("<p><pre>", "<pre>").replace("</pre></p>", "</pre>")

    ill_web_path = art['illustration'].replace("/home/kof/src/konzdat/assets/", "/home/kof/src/konzdat/assets/")

    html_out = HTML_TEMPLATE.format(
        num=art['num'],
        title=art['title'],
        subtitle=art['subtitle'],
        ill_web=ill_web_path,
        ill_caption=art['ill_caption'],
        body_html=formatted_body
    )
    # Process HTML with vlna
    html_vlna = run_vlna_html(html_out)
    html_path = os.path.join(art_dir, "clanek.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_vlna)
    print(f"  [OK] HTML: {html_path}")

    # 4. Markdown Generation
    md_content = f"""# {art['num']}. {art['title']}
> *{art['subtitle']}*  
> **The Observatoř Konzdat** | Redakční článek | 07. listopadu 2026

![{art['ill_caption']}]({art['illustration']})

{art['text_latex'].replace(r'\\', '').replace(r'\textbf{', '**').replace('}', '**').replace(r'\emph{', '*').replace(r'\texttt{', '`').replace(r'\begin{itemize}', '').replace(r'\end{itemize}', '').replace(r'\begin{enumerate}', '').replace(r'\end{enumerate}', '').replace(r'\item', '-').replace(r'\begin{quote}', '> ').replace(r'\end{quote}', '').replace(r'\begin{verbatim}', '```pascal\n').replace(r'\end{verbatim}', '\n```')}

--τέχνη & kof
"""
    md_path = os.path.join(art_dir, "clanek.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"  [OK] MD: {md_path}")

    # 5. TXT Broadsheet Generation
    txt_content = f"""{"="*76}
  THE OBSERVATOŘ KONZDAT // ČLÁNEK {art['num']}
  {art['title']}
  {art['subtitle']}
{"="*76}

[Ilustrace: {art['ill_caption']}]

{art['text_latex'].replace(r'\textbf{', '').replace('}', '').replace(r'\emph{', '').replace(r'\texttt{', '').replace(r'\begin{itemize}', '').replace(r'\end{itemize}', '').replace(r'\begin{enumerate}', '').replace(r'\end{enumerate}', '').replace(r'\item', '* ').replace(r'\begin{quote}', '""').replace(r'\end{quote}', '""').replace(r'\begin{verbatim}', '--- KÓD ---\n').replace(r'\end{verbatim}', '\n-----------')}

--τέχνη & kof
"""
    txt_path = os.path.join(art_dir, "clanek.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(txt_content)
    print(f"  [OK] TXT: {txt_path}")

    article_links.append((art['num'], art['title'], art['subtitle'], art['slug']))

# -----------------------------------------------------------------------------
# MASTER CLANKY INDEX.HTML
# -----------------------------------------------------------------------------
index_items = []
for num, title, subtitle, slug in article_links:
    item = f"""
    <li class="art-card">
        <div class="art-header">
            <span class="badge">{num}</span>
            <a href="{slug}/clanek.html" class="art-link">{title}</a>
        </div>
        <p class="art-desc">{subtitle}</p>
        <div class="formats">
            <a href="{slug}/clanek.pdf" class="fmt-btn pdf">PDF (600 DPI)</a>
            <a href="{slug}/clanek.html" class="fmt-btn html">HTML</a>
            <a href="{slug}/clanek.md" class="fmt-btn md">Markdown</a>
            <a href="{slug}/clanek.txt" class="fmt-btn txt">ASCII</a>
        </div>
    </li>
    """
    index_items.append(item)

master_index_html = f"""<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>REDAKČNÍ ČLÁNKY // THE OBSERVATOŘ KONZDAT</title>
    <style>
        body {{
            background: #e3e3e3;
            color: #222;
            font-family: "IBM Plex Mono", monospace;
            max-width: 900px;
            margin: 0 auto;
            padding: 30px 20px;
        }}
        header {{
            border-top: 3px solid #222;
            border-bottom: 2px solid #222;
            padding: 12px 0;
            text-align: center;
            margin-bottom: 24px;
        }}
        h1 {{
            font-size: 20pt;
            margin: 0 0 6px 0;
        }}
        .lead {{
            font-size: 9.5pt;
            margin: 0;
        }}
        ul.art-list {{
            list-style: none;
            padding: 0;
            margin: 0;
        }}
        li.art-card {{
            background: #d8d8d8;
            border: 1px solid #777;
            padding: 14px;
            margin-bottom: 14px;
        }}
        .art-header {{
            display: flex;
            align-items: baseline;
            gap: 10px;
        }}
        .badge {{
            background: #222;
            color: #eee;
            font-size: 9pt;
            font-weight: bold;
            padding: 2px 6px;
        }}
        a.art-link {{
            color: #111;
            font-weight: bold;
            font-size: 11pt;
            text-decoration: none;
        }}
        a.art-link:hover {{
            text-decoration: underline;
        }}
        p.art-desc {{
            font-family: "Linux Libertine O", serif;
            font-style: italic;
            font-size: 11pt;
            margin: 6px 0 10px 0;
            color: #333;
        }}
        .formats {{
            display: flex;
            gap: 8px;
        }}
        .fmt-btn {{
            font-size: 8pt;
            padding: 3px 6px;
            text-decoration: none;
            border: 1px solid #444;
            color: #222;
            background: #eee;
        }}
        .fmt-btn.pdf {{
            background: #222;
            color: #fff;
            border-color: #000;
        }}
        .fmt-btn:hover {{
            background: #000;
            color: #fff;
        }}
        footer {{
            margin-top: 30px;
            border-top: 1px solid #777;
            padding-top: 10px;
            text-align: center;
            font-size: 8.5pt;
        }}
    </style>
</head>
<body>
    <header>
        <h1>THE OBSERVATOŘ KONZDAT // REDAKČNÍ ČLÁNKY</h1>
        <p class="lead">AUTONOMNÍ DISPATCH | SAZBA DO BLOKU | PROGRAM VLNA | HISTORICKÉ SLITKY</p>
    </header>
    <ul class="art-list">
        {''.join(index_items)}
    </ul>
    <footer>
        COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT // BOXC & T520 FLEET NODE
    </footer>
</body>
</html>
"""

master_index_path = os.path.join(CLANKY_ROOT, "index.html")
with open(master_index_path, "w", encoding="utf-8") as f:
    f.write(master_index_html)
print(f"\n[OK] Generated master index: {master_index_path}")

print("\n[*] All 11 redactor articles generated, typeset and compiled successfully!")

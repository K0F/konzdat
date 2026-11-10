# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W46 (2026)
### O ZTRACENÉM ČASE, ATOMECH SÍTĚ A MATICÍCH SMLUV // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W46 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 🌑 Nov (New Moon) | Phase: 0.0369 | Illumination: 1.3%        ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako přímá, faktická a necenzurovaná kronika naší flotily, svobodné dílny a lidského úsilí. Číslo Log_26_W46 otevírá nový sedmidenní cyklus mohutným blokem patnácti samostatných redakčních traktátů — od zrady neviditelného spektra Unicode přes boj o veřejnoprávní vysílače, rekonstrukci rodinné kuchařky v Pascalu a ranní termodynamiku sítě až po kritiku statistických iluzí Markovových řetězců, právní pitvu 900 smluv z reklamních aukcí dohledu a noční záchranu disků Dellu před ransomwarem Want to Cry. Žádný balast, žádný korporátní cloud, jen čisté železo a lidská práce.

— Redakce The Observatoř Konzdat.

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W46

> Kompletní soubor patnácti samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT I] NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*

![Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.](../../../../assets/art01_unicode_stego.png)
*Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.*

V posledních měsících jsme svědky tiché, ale zásadní strukturální proměny digitálního písma. Běžný uživatel, novinář či programátor stále vnímá text jako prostou a čitelnou sekvenci viditelných glyfů – písmen, číslic a interpunkčních znamének. Pod tímto zdánlivě klidným povrchem se však rozprostírá rozsáhlé a nebezpečné spektrum tzv. neviditelných znaků standardu Unicode. Původně vznikly s bohulibým záměrem: měly řešit jemnou mikrotypografii, vícejazyčnou sazbu arabského či indického písma nebo řízení dvousměrného toku textu. Dnes se však staly primárním nástrojem pro neviditelnou steganografii, skryté sledování původu textu a utajenou komunikaci mezi autonomními boty za zády člověka.

### Anatomie neviditelného spektra Unicode
Standard Unicode definuje celou řadu znaků, které při běžném vykreslení nezabírají žádnou šířku nebo dokonale napodobují běžnou mezeru:
- **ZWSP (U+200B, Zero Width Space):** Nulová mezera (UTF-8 bajty `0xE2 0x80 0x8B`). Slouží jako neviditelný oddělovač slov.
- **ZWNJ (U+200C, Zero Width Non-Joiner):** Zabraňuje slití ligatur (`0xE2 0x80 0x8C`).
- **ZWJ (U+200D, Zero Width Joiner):** Vynucuje spojení glyfů (`0xE2 0x80 0x8D`), masivně zneužívaný u složených emoji.
- **WJ (U+2060, Word Joiner):** Zabraňuje zalomení řádku v daném bodě bez jakékoli viditelné mezery.
- **BOM / ZWNBSP (U+FEFF):** Byte Order Mark, v textu fungující jako neviditelná nezlomitelná mezera nulové šířky (`0xEF 0xBB 0xBF`).
- **NBSP (U+00A0):** Nezlomitelná mezera (`0xC2 0xA0`), která má viditelnou šířku, ale jiný bajtový kód než ASCII mezera (`0x20`).
- **Tag Characters (Plane 14, U+E0001–U+E007F):** Sada 128 neviditelných řídicích znaků zrcadlících celou ASCII tabulku.
- **Bidi Overrides (RLO U+202E, LRO U+202D):** Řídicí znaky pro změnu směru toku textu zleva doprava a zprava doleva.

### Steno-komunikace a skryté kanály syntetických agentů
Propojením těchto neviditelných entit vznikají tzv. covert channels (skryté komunikační kanály). Dva autonomní softwaroví boti si mohou vyměňovat binární data přímo v těle veřejného tweetu, git commitu, komentáře na sociální síti nebo e-mailu. Stačí prostá binární modulace: ZWSP představuje logickou nulu a ZWNJ logickou jedničku. Do zdánlivě nevinné věty o počasí tak lze bez vědomí lidského čtenáře vložit zašifrovaný hash, exfiltrovaný privátní klíč nebo instrukci pro koordinovaný útok botnetu. Při použití čtyřstavové modulace (ZWSP, ZWNJ, ZWJ, BOM) lze na jediný neviditelný znak zakódovat rovnou dva bity informace.

Korporátní laboratoře vyvíjející velké jazykové modely (LLM) tuto techniku cynicky adoptovaly pro tzv. *LLM watermarking*. Každý odstavec textu vygenerovaný komerční neuronovou sítí je nepozorovaně proložen matematicky spočítaným vzorcem nulových mezer. Tento digitální cejch slouží korporacím k detekci syntetického obsahu a sledování jeho šíření po síti, aniž by uživatel tušil, že přenáší skrytý tracker. Stejně tak útočníci používají nulové mezery k rozbíjení detekčních regexů (např. řetězec `s\u200be\u200bl\u200be\u200bc\u200bt` projde přes bezpečnostní filtr hledající SQL injection, ale cílový interpret jej po normalizaci vyhodnotí jako platný příkaz).

### Kataklyzma pro kompilátory a lexikální analyzátory
Počítačové překladače, linkery a systémové shelly jsou striktně deterministické automaty stavěné na čisté ASCII nebo striktně specifikované UTF-8 gramatice. Když se neviditelný znak dostane do zdrojového kódu přes schránku (clipboard) při kopírování z webového prohlížeče, nastává totální kolaps lexikální analýzy:
- **GCC a Clang v C/C++:** Kompilátor narazí na neočekávaný bajt a vygeneruje kryptickou chybu: `error: stray '\302' in program`. Číslo 302 je osmičkový zápis hexadecimálního bajtu `0xC2`, což je první polovina dvoubajtové sekvence pro nezlomitelnou mezeru NBSP (`0xC2 0xA0`). Vývojář vidí na obrazovce naprosto bezchybný kód s mezerami, ale překladač jej odmítá zpracovat.
- **Python a whitespace sémantika:** Python definuje blokovou strukturu programu pomocí odsazení řádků. Pokud se mezi standardní mezery (`0x20`) vloudí nezlomitelná mezera (`0xC2 0xA0`) nebo ZWSP, interpret selže s chybou `IndentationError: unindent does not match any outer indentation level` nebo `SyntaxError: invalid non-printable character U+200B`. Hledání takové chyby v rozsáhlém skriptu představuje hodiny marné frustrace.
- **POSIX Shell a globbing:** V bashi způsobí neviditelný znak rozpad proměnných. Příkaz `[\ "$a"\ =\ "b"\ ]` selže, protože skrytý znak způsobí neshodu řetězců. Znak ZWSP na konci shebangu (`#!/bin/bash\u200b`) způsobí, že jádro Linuxu ohlásí: `no such file or directory`, protože hledá binárku `bash` s neviditelným ocáskem.
- **Zranitelnost Trojan Source (CVE-2021-42574):** Zneužitím znaků pro změnu směru toku textu (RLO/LRO) lze v textovém editoru opticky prohodit pořadí tokenů. Kód, který se lidskému recenzentovi jeví jako bezpečný komentář, je kompilátorem přeložen jako kritická bezpečnostní zadní vrátka.

### Etická podlost a zrada principu WYSIWYG
Proč musíme tuto techniku označit za ze své podstaty *podlou*? Písmo je nejstarší společenskou smlouvou lidstva. Po tisíciletí platil základní etický axiom: *Co vidíš, to čteš*. Princip WYSIWYG (What You See Is What You Get) není jen sloganem prvních grafických textových procesorů Xerox PARC, ale fundamentálním pilířem kognitivní důvěry mezi člověkem, textem a strojem.

Použití neviditelných znaků zakládá hlubokou mocenskou asymetrii. Autonomní algoritmy, dohledové platformy a korporátní monopoly vidí a manipulují celou skrytou dimenzi dat, zatímco lidský operátor zůstává záměrně slepý a bezbranný. Je to digitální obdoba neviditelného inkoustu tajné policie, zákeřná forma sémantického znečištění společného prostoru.

Obrana samizdatu je proto jednoznačná a radikální: musíme odmítnout tichou infiltraci. Náš démon `clip-sanitizer`, nasazený napříč celou flotilou, zachytává schránku X11 a nemilosrdně čistí veškeré neviditelné paznaky. Text musí zůstat poctivý, transparentní a lidský.

--τέχνη & kof

---

### [TRAKTÁT II] STUDENTSKÉ ULICE, BITVA O VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE NEDĚLNÍ OBRAZOVKY
> *Kavčí hory a Národní třída v listopadu 2026, paměť let 1968 a 1989, setrvačnost aparátu ANO a televizní rituál u rodičů*

![Obr. 2: Vysílací věž na Kavčích horách vs. decentralizovaná P2P síťová topologie mladé generace (1968–1989–2026).](../../../../assets/art02_vysilace_timeline.png)
*Obr. 2: Vysílací věž na Kavčích horách vs. decentralizovaná P2P síťová topologie mladé generace (1968–1989–2026).*

Listopadový vzduch nad Prahou je ostrý, vlhký a nese v sobě povědomou vůni dýmovnic, parafínu ze svíček a lidského odhodlání. Na Národní třídě, pod podloubím Kaňkova paláce a ve strmém stoupání z Podolí na Kavčí hory se v těchto dnech shromažďují tisíce studentů, pedagogů a občanů. V rukou drží narychlo vyrobené transparenty z vlnité lepenky od banánů, na nichž tlustý černý fix hlásá: *„Vysílače patří všem, ne holdingu!“*, *„Koncesionáři nejsou poddaní!“* a *„Ruce pryč od Kavčích hor!“*. Ostrý svist kovových píšťalek a rytmický cinkot svazků klíčů se odrážejí od chladných fasád činžovních domů.

### Fronta odporu: Kdo všechno stojí v ulicích
Pokus o politické ovládnutí Rady České televize a Rady Českého rozhlasu ze strany populistické a oligarchické moci vyvolal reakci, která překvapila i samotné strůjce mediálního převratu. Do ulic nevyšla jen hrstka aktivistů, ale ucelená fronta kulturní a akademické obce:
- **Studentské hnutí a akademické senáty:** Spolek *Díky, že můžem*, Studentská komora Rady vysokých škol (SK RVŠ), stávkové výbory a iniciativy z Divadelní fakulty AMU (DAMU), Filmové a televizní fakulty AMU (FAMU), Fakulty sociálních věd (FSV UK) a Filozofické fakulty UK. Přidaly se také umělecké akademie UMPRUM a AVU i zástupci středoškolských sněmů.
- **Profesní a novinářské cechy:** Syndikát novinářů ČR, Český filmový a televizní svaz FITES, Asociace nezávislých producentů a reportéři odmítající normalizační poslušnost.
- **Občanská společnost a nezávislá kultura:** Hnutí Milion chvilek pro demokracii, pražská nezávislá divadla a kulturní fóra (Studio Hrdinů, Divadlo Archa, Dejvické divadlo, Punctum Krásovka).

### Historická paměť: Duchové Vinohradské '68 a Kavčích hor '89
Český národ má v genech hluboce zakódovanou pravdu: každý boj o svobodu a nezávislost v této zemi vždy začíná a končí bitvou o vysílače. V srpnu 1968 na Vinohradské třídě 12 neváhali neozbrojení občané stavět barikády z převrácených tramvají, autobusů a vlastních těl proti sovětským okupačním tankům T-55. Z rozhlasového éteru se tehdy za ohlušujícího praskotu kulek provrtávajících omítku budovy ozývalo nesmrtelné poselství: *„Jsme s vámi, buďte s námi! Svobodu si vzít nedáme!“*.

O jednadvacet let později, v mrazivém listopadu 1989, to byli právě studioví technici a vzbouření redaktoři Československé televize na Kavčích horách, kteří vypověděli poslušnost komunistickému aparátu. Odmítli vysílat cenzurované lži ÚV KSČ a pustili do celostátního vysílání autentické záběry ze surového zmlácení studentů na Národní třídě. V momentě, kdy totalitní moc ztratila kontrolu nad televizní obrazovkou, se režim zhroutil jako domeček z karet.

### Setrvačnost 20. století a hlad po voličstvu ANO
Proč se politická oligarchie v čele s hnutím ANO a jeho satelity tak zoufale snaží podmanit si veřejnoprávní média? Odpověď leží v hluboké mentální setrvačnosti 20. století. Političtí stratégové, marketéři a post-normalizační apparátčíci jsou myšlenkově uvězněni v éře televizního monopolu. Věří iluzi, že kdo ovládá hlavní zprávy v 19:00 na ČT1 a Události, komentáře, ten automaticky drží moc nad celým státem.

Televizní obrazovka je pro ně kritickým kanálem k ovládání jejich jádrového voličstva – starších generací a seniorů, pro které zůstává televizor ústředním oltářem obývacího pokoje a jediným garantem „oficiální pravdy“. Snaha o politické dosazení poslušných radních do mediálních rad není ničím jiným než pokusem monopolizovat tento mentální prostor pro volební zisk.

### Totální imunita mladé generace a konec linearity
Tento mocenský plán má však fatální trhlinu: mladá generace pod třicet let lineární televizní vysílání vůbec nesleduje. Mladí lidé se stali vůči tradičním televizním manipulacím absolutně imunní. Jejich mediální ekologie je decentralizovaná, asynchronní a síťová – skládá se z podcastů, YouTube kanálů, šifrovaného Telegramu, Discordových serverů, fanzinů a malých webů. Pokoušet se ovládnout společnost v roce 2026 skrze ovládnutí televizních Kavčích hor je stejně tragikomické jako pokoušet se kontrolovat národní komunikaci obsazením stanic s poštovními holuby v době satelitního internetu.

### Situační komedie: Nedělní sledování TV u rodičů
Z tohoto civilizačního zlomu vyvěrá nepřekonatelná situační komedie nedělních rodinných návštěv. Přijedete na návštěvu k rodičům. Byt voní poctivým hovězím vývarem, pečeným kuřetem a kávou podávanou ve skle s plastovým podšálkem. Na stole leží bábovka – a v rohu obývacího pokoje nepřetržitě burácí obrovská plochá obrazovka jako třetí, autoritativní a věčně mrzutý člen rodiny.

Dálkový ovladač je pro jistotu stále pečlivě zataven v igelitovém sáčku, aby se nezamastil a neošoupala se tlačítka. Hlasitost je vytočena na stupeň 38. Na obrazovce rotuje nekonečná politická debata, dramatické znělky s basovým duněním a svítivě žlutá lišta hlásající „MIMOŘÁDNÁ ZPRÁVA: ZDRAŽENÍ MÁSLA“.

Pokusíte se tátovi říct, co se děje v dílně na Žižkově, ale on vás rázně utne s rukou vytrčenou k obrazovce: *„Pst! Počkej chvíli, teď mluví premiér! Musíme vědět, co nám dají!“*. Sedíte tam se starým ThinkPadem na kolenou nebo rozečtenou knihou a tiše pozorujete tu propast dvou světů. Dva světy, které dělí třicet let svobody, ale spojuje je jeden obývák a nezlomná láska k rodičům, kterým člověk odpustí i ten igelitem obalený televizní hypnotizér.

--τέχνη & kof

---

### [TRAKTÁT III] MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA
> *Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)*

![Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).](../../../../assets/ce_logo_mono.png)
*Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).*

V říjnu roku 2011 zformulovala trojice mezinárodních inženýrů, umělců a hackerů v berlínské dělnické čtvrti Neukölln dokument, který se stal formativní doktrínou pro celou generaci tvůrců odmítajících přijímat technologie jako pasivní, poslušní spotřebitelé. Julian Oliver, Gordan Savičić a Danja Vasiliev založili The Critical Engineering Working Group a vyhlásili manifest, jehož platnost s nástupem korporátní umělé inteligence a všudypřítomného dohledu exponenciálně roste.

Přinášíme kompletní, autorizovaný překlad všech jedenácti bodů této nezlomné inženýrské charty:

### MANIFEST KRITICKÉHO INŽENÝRSTVÍ
- **Kritický inženýr považuje Inženýrství za nejvlivnější jazyk naší doby,** který formuje způsob, jakým se pohybujeme, komunikujeme a myslíme. Úkolem Kritického inženýra je tento jazyk zkoumat a využívat, a odhalovat tak jeho vliv.
- **Kritický inženýr považuje jakoukoli technologii, na níž jsme závislí, za výzvu i hrozbu.** Čím větší je závislost na technologii, tím větší je nutnost zkoumat a odhalovat její vnitřní mechanismy, bez ohledu na vlastnická práva či právní omezení.
- **Kritický inženýr zvyšuje povědomí o tom,** že s každým technologickým pokrokem je zpochybňována naše techno-politická gramotnost.
- **Kritický inženýr dekonstruuje a vyvolává podezřívavost vůči bohatým uživatelským rozhraním** (rich user experiences).
- **Kritický inženýr nahlíží za „úžas z realizace“** (awe of implementation), aby identifikoval metody vlivu a jejich konkrétní dopady.
- **Kritický inženýr si uvědomuje, že každé inženýrské dílo přetváří svého uživatele** úměrně tomu, jak moc je na něm uživatel závislý.
- **Kritický inženýr rozšiřuje pojem „stroj“,** aby obsáhl vzájemné vztahy zahrnující zařízení, těla, agenty, síly a sítě.
- **Kritický inženýr sleduje prostor mezi výrobou a spotřebou technologie.** Rychlým reagováním na změny v tomto prostoru odhaluje momenty nerovnováhy a klamu.
- **Kritický inženýr čerpá z historie umění, architektury, aktivismu, filozofie a vynálezectví,** kde nachází příkladná díla Kritického inženýrství. Strategie a myšlenky z těchto oborů přejímá a nově nasazuje.
- **Kritický inženýr si všímá, že psaný kód proniká do sociální a psychologické sféry,** kde reguluje chování mezi lidmi a stroji. Snahou je rekonstruovat tato omezení skrze digitální exkavaci.
- **Kritický inženýr považuje exploit (zranitelnost) za nejžádoucnější formu odhalení pravdy.**

### Poslání Studia Weise7 a střety se státní mocí
Fyzickou základnou hnutí se stalo Studio Weise7 na adrese Weisestraße 7 v Berlíně. Studio vzniklo jako nezávislý prostor fungující na pomezí hardwarové dílny, výzkumné laboratoře a otevřeného fóra. Jeho posláním bylo a je demystifikovat síťovou infrastrukturu – brát telekomunikační hardware, proprietární protokoly a proprietární čipy a rozebírat je v otevřených kurzech (Networkshop, UNIX CLI, Othernet) přímo před zraky veřejnosti.

Činnost skupiny se však záhy ocitla v hledáčku státních orgánů. Nejznámější incident proběhl na festivalu **Transmediale 2014** v berlínském Haus der Kulturen der Welt. Julian Oliver a Danja Vasiliev zde vystavili intervenci *PRISM: The Beacon Frame* (též známou jako PRISM: Tower). Šlo o funkční mobilní GSM odposlechovou buňku, postavenou na open-source softwaru a SDR rádiu, demonstrující techniky plošného šmírování NSA. Instalace zachycovala signály telefonů v sále a rozesílala návštěvníkům automatické SMS zprávy s varováním o zranitelnosti jejich přístrojů.

Vedení festivalu a technický dozor propadli panice. Kvůli stížnostem diváků pohrozili umělcům, že pokud okamžitě nevypnou napájení, nahlásí je německé federální kriminální policii (**BKA**). Vzhledem k tomu, že německé zákony trestají neoprávněné zachycení rádiového provozu několikaletým vězením a organizátoři odmítli poskytnout právní ochranu, muselo být dílo umlčeno.

Podobný rozruch vzbudil dřívější projekt *Newstweek* (cena Golden Nica na festivalu Prix Ars Electronica) – zařízení maskované jako běžná elektrická rozdvojka do zdi v kavárnách, které nepozorovaně provádělo man-in-the-middle útok na Wi-Fi a v reálném čase přepisovalo novinové titulky na obrazovkách hostů, či *The Transparency Grenade* – funkční odposlechová a útočná platforma uzavřená v průhledném pouzdře sovětského ručního granátu F1.

### Poslední intervence a vývoj (2021–2026)
I po formálním uzavření desetiletého cyklu pracovní skupiny (2011–2021) zůstávají autoři v první linii technologického odporu:
- **Science is Poetry (Julian Oliver, 2026):** Nejnovější softwarová past nasazená na webu. Využívá procedurální generátory k lapení agresivních web crawlerů a AI harvesterů korporací do nekonečného, rekurzivního labyrintu nonsensových básní a falešných sémantických struktur, čímž vyčerpává jejich servery.
- **WannaScry! (Danja Vasiliev, 2023/2026):** Intervence simulující kompromitaci videokonferenčních platforem. Demonstruje, jak strojové vidění tajně extrahuje nálady, mikrovýrazy a biometrické ukazatele účastníků firemních porad.
- **Professorship na Merz Akademie (2025/2026):** Danja Vasiliev byl jmenován profesorem nových médií na Merz Akademie ve Stuttgartu, čímž se doktrína Critical Engineering stává pevnou součástí akademického vzdělávání nové generace.
- **Phase Shift (Studio Weise7, 2023):** Rotující mechanická soustava antén měřící prostorové vyzařování a paprskové formování (beamforming) 5G vysílačů v Neuköllnu.

--τέχνη & kof

---

### [TRAKTÁT IV] ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A JEDENÁCTÝ ROK NEBEZPEČNÉ KNIHY
> *Kamera pro film Voda pro život ve Viole, Politika rozkladu na ČT a finální aktualizace Nebezpečné knihy Shaddacka a Klokánka*

![Obr. 4: 16mm filmová cívka a otevřený samizdatový svazek – jedenáctý rok příprav Nebezpečné knihy na serveru Eldar.cz.](../../../../assets/art04_eldar_topology.png)
*Obr. 4: 16mm filmová cívka a otevřený samizdatový svazek – jedenáctý rok příprav Nebezpečné knihy na serveru Eldar.cz.*

Server `eldar.cz` funguje v českém internetovém prostoru jako nezlomný maják už od konce devadesátých let. V době, kdy korporátní sítě polykají osobní weby a nutí uživatele do sterilních šablon, zůstává Eldar svobodným archivem indimédií, filmů, orální historie, filosofie a partyzánského disentu. Nahlédli jsme do digitální dílny jeho správce Jakuba „Klokánka“ Goldmanna (filmového dokumentaristy, fotografa a pedagoga FAMU Honzy Šípka), abychom zjistili, na čem v těchto podzimních dnech pracuje.

### Co Klokánek právě kutí v terénu
Klokánkův tvůrčí rozptyl propojuje precizní vědecký dokument s citlivým lidským vhledem a angažovanou investigativou:
- **Voda pro život (Světová premiéra v Divadle Viola, říjen 2026):** Režisérka Martina Spurná dokončila ve spolupráci s Akademií věd ČR rozsáhlý třídílný populárně vědecký cyklus (*Pitná voda*, *Znečištění vody* a *Voda v krajině*). Honza Šípek stál za kamerou celého projektu. Výsledkem je vizuálně poctivá freska shrnující mnohaleté výzkumy českých hydrologů, pedologů a hydrobiologů – od hlubinných vrtů přes lesní rašeliniště až po analytické laboratoře.
- **Nedej se: Politika rozkladu (Česká televize, 2026):** Investigativní dokumentární snímek z cyklu Nedej se (režie Vojta Koštíř, kamera Honza Šípek). Film bez příkras zmapoval systematickou likvidaci záchranných programů péče o přírodu a vzácné biotopy, paralyzování národních parků a škrcení ekologické výchovy pod současným politickým vedením resortu.
- **Černobílý film pro knihu Saši Uhlové:** V pražské literární kavárně Kafe nůžky papír byla uvedena kniha investigativní novinářky Saši Uhlové *„V pasti české pomoci: Ukrajinci mezi solidaritou, odmítáním a selháním státu“*. Klokánek doprovodil knihu souborem reportážních fotografií exponovaných postaru na klasický černobílý kinofilm s poctivou zrnitostí.
- **Dumaj, jak tam budeš žít (ČT2):** Dokumentární trojportrét režiséra Jakuba Fišera s Klokánkovou kamerou, který s mimořádnou citlivostí sleduje osudy a vnitřní zrání ukrajinských dospívajících uprchlíků žijících v Brně.

### Stav Nebezpečné knihy v nakladatelství Dokořán
Největší legendou obestřený projekt serveru Eldar je bezpochyby *Nebezpečná kniha – umění digitální války*. Tuto monumentální příručku připravují Shaddack (legendární encyklopedista, chemik a hardwarový hacker z Křemencárny) a Klokánek pro prestižní nakladatelství Dokořán.

Na webové stránce `eldar.cz/kniha` svítí lakonická, ale odzbrojující odpověď na věčnou otázku čtenářů:

> *„KDY UŽ KONEČNĚ VYJDE? Děláme na tom jedenáctý rok. Máme napsáno. Editujeme a updatujeme.“*

Kniha je zamýšlena jako nekompromisní „průvodce praktického paranoika po vlastním soukromí“. Mapuje stopy, které moderní člověk zanechává od kapes s chytrým telefonem a platebními kartami přes fyzickou architekturu PC až po sociální grafy nad sítí, algoritmy Facebooku a sledovací mašinérii tajných služeb odhalené Edwardem Snowdenem.

Dobrou zprávou pro netrpělivou komunitu je fakt, že z knihy začaly do veřejného prostoru unikat první ucelené kapitoly. V kulturním čtrnáctideníku **A2 (číslo 9/2026)** vyšla Klokánkova esej *Podzemní knihovna knihoven*, detailně rozebírající fenomén stínové undergroundové digitální knihovny Anna's Archive, která zachraňuje světové literární dědictví před korporátními paywally. Současně v Deníku Alarm vyšel rozsáhlý text *Svobodný Mastodon ve svobodném Fediversu*.

Nebezpečná kniha tak po jedenácti letech zrání vstupuje do cílové rovinky. V době, kdy se internet mění v korporátní oplocenou past, bude její vydání pro český samizdat zásadní událostí.

--τέχνη & kof

---

### [TRAKTÁT V] PÁD BURZY V NEW YORKU: ŽIVÝ PŘENOS WALL STREET A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“
> *Krvavá čísla na NYSE po prohře Donalda Trumpa, kaskádový výprodej komodit a nezlomná realita lidské práce*

![Obr. 5: Kaskádový pád indexů S&P 500 a NASDAQ na Wall Street oproti stabilnímu 50,000 Hz tepu fyzické sítě a pekařské pece.](../../../../assets/art05_nyse_crash_chart.png)
*Obr. 5: Kaskádový pád indexů S&P 500 a NASDAQ na Wall Street oproti stabilnímu 50,000 Hz tepu fyzické sítě a pekařské pece.*

V přímém televizním a internetovém přenosu z Manhattanu sledoval svět v těchto dnech fascinující podívanou. Jakmile renomované zpravodajské agentury potvrdily volební porážku Donalda Trumpa, masivní obrazovky na parketu Newyorské burzy cenných papírů (NYSE) a burzy NASDAQ se zbarvily do ruda. Algoritmické vysokofrekvenční obchodní systémy (HFT) zareagovaly v řádu milisekund a spustily kaskádový výprodej akciových futures.

Během několika hodin se z globálních indexů S&P 500 a Dow Jones vypařily stovky miliard dolarů nominální hodnoty. Globální televizní stanice okamžitě spustily panické vysílání: analytici ve střižených oblecích s vytřeštěnýma očima předpovídají zdražení ropy Brent, propad dolaru, skokové zdražení polovodičů, kolaps dodavatelských řetězců a zdražení základních potravin na celém světě.

### Anatomie spekulativního šílenství
Z pozice naší samizdatové dílny na pražském Žižkově sledujeme tento burzovní cirkus s klidným pobavením. Naše diagnóza je prostá a neměnná: *Spekulanti budou spekulovat.*

Moderní finanční trhy už nemají prakticky nic společného s reálnou ekonomikou, výrobou zboží ani lidskou prací. Staly se gigantickým globálním kasinem, v němž automatizované neuronové sítě a hedgové fondy obchodují deriváty postavené na jiných derivátech, sázky na nálady na sociálních sítích a vteřinové výkyvy volatility. Když spekulativní bublina splaskne a botům dojde marže, finančníci se okamžitě snaží přesvědčit celou planetu, že nastal konec světa a běžný občan musí za chléb, elektřinu a benzín zaplatit dvojnásobek, aby zalepil jejich virtuální ztráty.

### Odtrženost od hmotné reality
Tento burzovní propad obnažuje fatální křehkost neoliberalismu. Stačí jeden volební výsledek za oceánem, a podle burzovních tabulek má mít rázem tona pšenice na Moravě nebo kubík plynu v podzemním zásobníku v Dolních Bojanovicích úplně jinou hodnotu. Jenže hodnota věcí nevzniká na monitorech na Wall Street.

Ať už burzovní křivky v New Yorku padají střemhlav dolů, nebo letí do nebes:
- Půda v polabské nížině stále vyžaduje poctivou orbu a setí ozimů bez ohledu na kurz indexu Nasdaq.
- Pekař v pekařství na Seifertově ulici musí ve čtyři hodiny ráno vstát, zadělat kvas a sázet křupavé rohlíky do rozpálené pece.
- Litinový radiátor pod oknem potřebuje teplou vodu ohřátou na 50 stupňů, kterou pohání oběhové čerpadlo napájené stabilním kmitočtem 50,000 Hz z kontinentální sítě.
- Inženýr na ThinkPadu t520 musí napsat deterministický kód v jazyce C, zkompilovat jej a ověřit logickou integritu registrů.

Svět nestojí na spekulacích ani na panice burzovních makléřů, kteří se hroutí u skleněných pultů. Svět stojí a padá s fyzickou prací lidí, kteří umějí vzít do ruky šroubovák, lopatu, páječku a chléb. Ať si burzy padají třeba do pekla – naše dílna pracuje dál.

--τέχνη & kof

---

### [TRAKTÁT VI] SOUDNÍČKY A KURIOZITY TÝDNE: SLUŠNÍ ZLODĚJI VE VYŠKOVĚ A BIZAR ČESKÝCH ULIC
> *Když lupiči poděkují policejní hlídce za přednost na přechodu a další panoptikální střípky z městských svodek*

![Obr. 6: Noční přechod pro chodce ve Vyškově – slušní lupiči děkující neoznačené policejní hlídce za přednost.](../../../../assets/art06_soudnicky_vyskov.png)
*Obr. 6: Noční přechod pro chodce ve Vyškově – slušní lupiči děkující neoznačené policejní hlídce za přednost.*

České a moravské policejní svodky představují fascinující literární žánr. Kdyby dnes žil Karel Čapek, nemusel by chodit k pražskému policejnímu ředitelství na Karlově náměstí pro materiál do svých legendárních soudniček v Lidových novinách; stačilo by mu projít ranní hlášení z okresních měst. Uplynulý týden přinesl příběhy, v nichž se lidská pošetilost, bizar a nečekaná noblesa mísí do ryzí české grotesky.

### Vyškovská lekce ze společenské etikety
Jednoznačným vítězem týdenní přehlídky absurdit se stal případ z jihomoravského Vyškova. Dva mladíci se v pozdních nočních hodinách vloupali do místního restauračního zařízení. Akce proběhla bez větších zádrhelů: pachatelé napěchovali sportovní tašky drahým alkoholem, cigaretami a pokladnou s hotovostí a vydali se svižným krokem na ústup spícími ulicemi.

Když přicházeli k přechodu pro chodce na hlavní třídě, blížil se k nim osobní automobil. Řidič vozu, vida dva chodce s těžkými taškami hodlající přejít vozovku, vzorně zpomalil a zastavil před bílými pruhy, aby jim dal přednost.

Mladíky toto gentlemanské gesto natolik dojalo, že zapomněli na veškerou kriminální obezřetnost. Místo aby sklopili zrak a zmizeli ve tmě, projevili příkladné vychování: oba se na řidiče široce usmáli, svorně mu pokynuli rukou a sborově a zřetelně pronesli: *„Děkujeme, šéfe!“*.

Drobný háček spočíval v tom, že zastavivším vozidlem byl služební vůz Policie České republiky v civilním provedení se dvěma uniformovanými policisty za sklem. Policisté si v záři halogenových světel z bezprostřední blízkosti prohlédli nejen rozzářené tváře obou slušňáků, ale především lahve značkového rumu a páčidlo vykukující z polorozepnutého batohu. Než zloději stačili dokončit krok na protějším chodníku, zaklapla za nimi pouta. Slušnost sice šlechtí člověka, ale v tomto případě zkrátila vyšetřování z obvyklých týdnů na pouhých dvanáct sekund.

### Letecká paranoia a anonymní útočníci
Na opačném pólu stála situace na pražském Letišti Václava Havla v Ruzyni. Začátkem listopadu paralyzovala provoz série anonymních e-mailových výhrůžek, které tvrdily, že na palubách letadel směřujících do Prahy jsou umístěny nástražné výbušné systémy. 

Pyrotechnici, kynologové se speciálně vycvičenými psy a elitní složky Národní centrály proti terorismu (NCOT) strávili desítky hodin v terénu evakuací terminálů a prohlídkami trupů letadel. Všechny hrozby se naštěstí ukázaly jako falešné. Šlo o koordinovaný hybridní útok vedený skrze anonymní zahraniční sítě Tor a VPN s cílem vyvolat paniku a ekonomické škody.

### Dopravní folklor: Rekordmani bez papírů
Moravská metropole Brno nezůstala pozadu. Hlídka městské policie v Židenicích zastavila řidiče ve staré Škodě Felicia, který jel v protisměru a bez rozsvícených světel. Při kontrole vyšlo najevo, že čtyřicetiletý muž má vysloveno neuvěřitelných sedm platných zákazů řízení, test na amfetamin svítil jako vánoční stromeček a na zadním sedadle vezl ukradenou dopravní značku „Zákaz vjezdu všech vozidel“, kterou si podle vlastních slov vezl domů, aby si ji pověsil nad postel pro štěstí.

--τέχνη & kof

---

### [TRAKTÁT VII] BOB DYLAN U PAPEŽE LVA XIV. VE VATIKÁNU (LISTOPAD 2026): DVA MUŽI ZE STŘEDOZÁPADU, ČERNÁ KAPUCE A STÍN BOLOGNĚ 1997
> *Soukromá audience v Apoštolském paláci 4. listopadu 2026, růženec za Letopisy, protijaderný citát „Go Away You Bomb“ a devětadvacetiletý oblouk od Jana Pavla II.*

![Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec).](../../../../assets/art07_bologna_1997.png)
*Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec).*

Ve středu 4. listopadu 2026, uprostřed italské zastávky podzimního turné *Rough and Rowdy Ways*, se v mramorových sálech vatikánského Apoštolského paláce odehrálo setkání, jehož fotografie okamžitě obletěla svět jako tichý, surrealistický rébus naší doby. Pětaosmdesátiletý americký písničkář, básník a nositel Nobelovy ceny za literaturu Bob Dylan předstoupil k soukromé audienci před současného papeže **Lva XIV.** (vlastním jménem Robert Francis Prevost, zvoleného v konkláve 8. května 2025 po odchodu papeže Františka jako vůbec prvního amerického pontifika v dějinách katolické církve).

### Černá kapuce proti bílé klerice v Apoštolském paláci
Vizuální kontrast obou postav na oficiálních snímcích Vatikánských médií nemohl být výmluvnější. Na jedné straně papež Lev XIV. v tradiční sněhobílé papežské klerice a solideu, s mírným, soustředěným úsměvem augustiniánského řeholníka. Proti němu Bob Dylan navlečený v těžkém černém kabátě, černých rukavicích a černé mikině s kapucí vytaženou hluboko do čela, připomínající středověkého potulného mnicha, tuláka z nákladního vlaku nebo postavu z Bergmanovy *Sedmé pečeti*, která si přišla do Vatikánu zahrát šachy o osud světa.

Žádné televizní kamery v přímém přenosu, žádné stadionové pódium — jen tiché podání rukou v knihovně Apoštolského paláce, kam si stárnoucí trubadúr odskočil mezi koncerty v Římě a Bologni.

### Dva Robertové z amerického Středozápadu
Za zdánlivou bizarností okamžiku se však skrývala hluboká lidská i geografická spřízněnost. Proti sobě stáli dva muži z amerického Středozápadu nesoucí od narození totéž občanské křestní jméno: **Robert Allen Zimmerman** z drsného hornického městečka Hibbing v Minnesotě (narozen 1941) a **Robert Francis Prevost** z dělnického jižního předměstí Chicaga v Illinois (narozen 1955), syn knihovnice a pedagoga, jenž strávil desetiletí jako misionář a biskup mezi chudými v peruánském Chiclayu.

Setkání, které pomohl zprostředkovat vatikánský teolog kultury a jezuita P. Antonio Spadaro, vyvrcholilo symbolickou výměnou darů:
- **Papežův dar:** Lev XIV. předal Dylanovi posvěcený papežský růženec — hmatatelný rytmický nástroj tiché modlitby.
- **Dylanův dar:** Písničkář věnoval papeži vlastnoručně podepsaný výtisk svých pamětí *Chronicles: Volume One* (*Letopisy*), kroniku svého mládí v zamrzlé Minnesotě a nočním Greenwich Village počátku šedesátých let.

### Protijaderné proroctví: „Go Away You Bomb“ (1963–2026)
Listopadová audience nebyla náhodným diplomatickým rozmarem. Už v červenci 2026 vyvolal papež Lev XIV. ve světové veřejnosti rozruch, když v předmluvě k vatikánské publikaci o odzbrojení a míru přímo citoval verše z Dylanova zapomenutého, nevydaného protijaderného rukopisu z roku 1963 *„Go Away You Bomb“*, napsaného pro folkloristku Izzy Youngovou:

> *„Nenávidím bombu, která ničí lidstvo, nenávidím všechnu tu zvrácenou šílenost, která nutí člověka stavět podzemní kryt místo domova... Odprejskni, ty bombo, rozpusť se v dešti!“*

V roce 2026, kdy svět znovu balancuje na hraně jaderného vydírání a zbrojní horečky, vytáhl první americký papež z archivu šedesát tři let starý papír dvacetiletého kluka z Minnesoty a učinil z něj součást papežského magisteria.

### Devětadvacetiletý oblouk: Od Bologně 1997 k Vatikánu 2026
Soukromé setkání s Lvem XIV. tak uzavírá fascinující devětadvacetiletý oblouk. Když Dylan 27. září 1997 vystoupil na XXIII. Světovém eucharistickém kongresu v Bologni před třemi sty tisíci mladých katolíků a těžce nemocným papežem Janem Pavlem II., zahrál tehdy *Knockin' on Heaven's Door*, *A Hard Rain's A-Gonna Fall* a *Forever Young*. Jan Pavel II. tehdy v památné homilii navázal na *Blowin' in the Wind* slovy, že odpověď skutečně vane ve větru — v dechu a hlasu Ducha svatého.

Tehdejší prefekt Kongregace pro nauku víry, kardinál Joseph Ratzinger (pozdější Benedikt XVI.), naproti tomu ve svých pamětech neskrýval odpor a pochyboval, zda bylo správné vpustit „popového proroka“ do posvátného prostoru eucharistického shromáždění.

O devětadvacet let později, v mlhavém římském listopadu 2026, už nebylo třeba stadionových aparatur ani teologických půtek. Dva krajané ze Středozápadu — jeden v bílé klerice a druhý v černé kapuci — si v tichu Apoštolského paláce podali ruce. V době syntetického algoritmického hluku působilo toto setkání jako tiché svědectví, že poctivá lidská píseň a modlitba vyvěrají ze stejného pramene.

--τέχνη & kof

---

### [TRAKTÁT VIII] SLEVOVÝ KARTEL ŘETĚZCŮ: LIDL, ALBERT, PENNY A DIGITÁLNÍ KLECE APLIKACÍ
> *Algoritmická psychóza slevových letáků, umělé marže, sledování přes aplikace a obrana rodinným sešitem*

![Obr. 8: Třítýdenní kartelová rotace cen másla mezi řetězci Lidl, Albert a Penny Market a sledovací klec mobilních aplikací.](../../../../assets/art08_slevovy_kartel_graf.png)
*Obr. 8: Třítýdenní kartelová rotace cen másla mezi řetězci Lidl, Albert a Penny Market a sledovací klec mobilních aplikací.*

Česká republika drží v rámci celé Evropské unie jedno smutné, ponižující prvenství: více než šedesát procent veškerých potravin se v tuzemských obchodech prodá výhradně v tzv. „akčních slevách“. Žádná jiná země na kontinentu nepropadla tak brutální slevové psychóze jako my. Tato situace však není výsledkem přirozené konkurence na volném trhu, ale důsledkem dokonale zorganizovaného chování nadnárodního obchodního oligopolu.

### Svatá trojice českého maloobchodu
Trh s potravinami v ČR je pevně rozdělen mezi tři gigantické zahraniční holdingy:
- **Schwarz Gruppe (Německo):** Provozuje diskontní řetězec **Lidl** a hypermarkety **Kaufland**.
- **Ahold Delhaize (Nizozemsko):** Provozuje supermarkety a hypermarkety **Albert**.
- **REWE Group (Německo):** Ovládá diskonty **Penny Market** a supermarkety **Billa**.

Tato skupina ovládá přes osmdesát procent distribuce potravin v zemi. Vztahy mezi nimi nenesou znaky otevřené tržní soutěže, ale tichého, algoritmicky řízeného kartelu.

### Mechanismus letákové iluze a umělých marží
Jak tato past funguje v praxi? Základní mechanismus spočívá v umělém nafukování tzv. „doporučených běžných cen“. Řetězec nasadí na kostku obyčejného másla absurdní regálovou cenu 75 Kč. Tuto cenu prakticky nikdo nekupuje a slouží pouze jako psychologická kotva. Následně řetězec vytiskne lesklý mnohastránkový leták, v němž velkolepě oznámí „NEUVĚŘITELNOU SLEVU 33 %“ a nabídne máslo za 49,90 Kč.

Když se podíváte na časovou osu letáků, spatříte dokonalou kartelovou choreografii:
- **1. týden:** Slevu na máslo za 49,90 Kč nasadí Lidl. Zákazníci vezmou prodejny útokem.
- **2. týden:** Akce v Lidlu končí, máslo vrací na 75 Kč. Štafetu přebírá Albert s máslem za 49,90 Kč.
- **3. týden:** Albert zdražuje, slevu ohlašuje Penny Market.

Zboží se točí v nekonečném cyklickém tanci. Zákazník je držen v permanentním stresu a pocitu nedostatku, kvůli němuž plánuje své týdenní cesty městem nikoli podle toho, co potřebuje, ale podle toho, který řetězec má zrovna „svůj slevový týden“.

### Digitální klec: Od papíru k biometrickému profilování
V posledních dvou letech prochází tento kartel zlověstnou mutací. Řetězce začaly masivně omezovat tištěné papírové letáky a nutí zákazníky instalovat mobilní aplikace: *Lidl Plus*, *Můj Albert*, *Penny karta*.

Mnoho lidí se domnívá, že jde o modernizaci a ekologii. Ve skutečnosti jde o brutální nástroj behaviorálního dohledu. Za slevu tří korun na litru mléka zákazník platí tím, že aplikaci povolí přístup k přesné GPS poloze, Bluetooth majákům na prodejně, identifikátoru telefonu a kompletní historii svých rodinných nákupů. Algoritmy dynamického naceňování přesně vědí, v kolik hodin přicházíte, jaké značce dáváte přednost a jakou maximální cenu jste ochotni zaplatit, než odejdete ke konkurenci.

### Bezzubý ÚOHS a samizdatová obrana
Český Úřad pro ochranu hospodářské soutěže (ÚOHS) v Brně zůstává k tomuto stavu tradičně slepý. Pravidelně vydává tiskové zprávy, v nichž konstatuje, že „při kontrolách nebyly nalezeny písemné dohody o cenách“. Že kartelové chování dnes neřídí ředitelé v zakouřených saloncích, ale prediktivní algoritmy monitorující konkurenční letáky v reálném čase, úředníci odmítají vzít na vědomí. Obchodní přirážky zahraničních řetězců na českém trhu tak zůstávají jedny z nejvyšších v celé Evropě.

Jaká je odpověď svobodného člověka? Odmítnout tuto hru. Smazat sledovací aplikace z telefonů. Vrátit se k nákupu základních surovin od lokálních sedláků a farmářů. A především: péct vlastní chléb, vařit poctivá rodinná jídla podle sešitu babiččiných receptů a nekrmit algoritmickou hydru supermarketů.

--τέχνη & kof

---

### [TRAKTÁT IX] KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠEK: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Pešek a Heleny Heroutové.](../../../../assets/plate_kucharka_kamila.png)
*Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Pešek a Heleny Heroutové.*

Při hloubkové archeologii archivních disků stanice `bazina` (svazek `/mnt/seagate/MIREK DATA/` a zálohy DOSovských kódů v `/mnt/data/archive/kof/dos/p/V/`) jsme učinili objev mimořádného významu: rodinná kuchařka nebyla pouhým pasivním sešitem kulinářských receptů, ale po generace živým, vyvíjeným a provozovaným softwarovým systémem, který propojoval programátorskou exaktnost se starostí o teplo domova a společný stůl.

### 1. Nález v Dejvicích a Bohnicích: Software-salon ALTÁN
V archivních souborech jednotky Turbo Pascalu (`POMUCKY.BAK`) jsme nalezli původní stopu zakladatelky:

```text
const rec : array[1..3] of string =
  ('S PRIPOMINKAMI SE OBRACEJTE:',
   '  Ing. B. Mikulecky, CSc., Ing. H. Heroutova',
   '  Software-salon ALTAN, Vaclavkova 2, Praha 6');
```

Ing. Helena Heroutová patřila k průkopnické generaci českých softwarových inženýrek, které v 80. a 90. letech tvořily procedurální knihovny pro Turbo Pascal a DOS v Dejvicích. Na přelomu tisíciletí se koncept rodinné kuchařky přetavil do 32bitové aplikace `KUCHARKA.EXE` v Delphi 4 (nalezené v `/mnt/seagate/MIREK DATA/Kucharka 2/`).

### 2. 510 zapsaných večeří a obědů: Kronika 1998–2021
Společně s binárkou ležely v archivu databázové soubory `JIDLA.TXT` a `JIDLA-bohnice.TXT`. Jde o gastronomickou kroniku čítající 510 autentických záznamů rozložených přes více než dvě dekády:
- **3. srpna 1998:** Zahájení zápisů v Bohnicích večeří: *„PIZZA“*.
- **4. srpna 1998:** *„Špenát, uzené maso, bramborový knedlík [večeře]“*.
- **6. září 1998:** Záznam z dětství: *„Kuře, nudle, ananas (KRYŠTOF) [oběd]“*.
- **13. září 1998:** Sváteční stůl: *„Maso – uzený jazyk, brambory [oslava]“*.
- **2019–2021:** Záznamy s typizací surovin: *„MASO-kuřecí, SMETANA, RÝŽE, kuřecí-srdce“*, *„FAZOLKY, BRAMBOR, SMETANOVÁ OMÁČKA, NIVA“*, *„SÝR SMAŽENÝ, BRAMBOR, TATARSKÁ OMÁČKA“*.

### 3. Jádro algoritmu: „Vařit podle surovin“
Při reverzním inženýrství formuláře `TForm1` a událostí `DoporucODblClick` a `DoporucDDblClick` v `KUCHARKA.EXE` vyšlo najevo, v čem spočívala skutečná síla programu:
- **Vaření podle surovin:** Kuchař zadal, co má ve špajzu a lednici (*brambory, maso, smetana, vejce, špenát*). Algoritmus prohledal databázi a ohodnotil recepty podle počtu shodných surovin.
- **Dávno nevařeno (`DoporucD`):** Program spočítal čas od posledního navaření pokrmu a nabídl jídla, která rodina dlouho neměla, aby se jídelníček netočil v kruhu.
- **Oblíbená jídla (`DoporucO`):** Frekvenční analýza vyhodnocovala stálice rodiny (smažený sýr 32×, milánské špagety 29×, domácí lečo 27×, rizoto 25×, řízek 24×, sekaná 23×, bramborák 22×).

### 4. Obnovený Free Pascal: kucharka.pas (2026)
V duchu naší offline-first doktríny jsme obě větve paměti sjednotili do moderního zdrojového kódu `kucharka.pas`, zkompilovaného pomocí Free Pascalu (`fpc -O2`) do binárky `kucharka`.

Program v terminálu spojuje:
- **Plné recepty z ručního sešitu Kamily Pešek** s gramážemi a postupy: Zavářená kmínová polévka pro dva, Dělové koule, Vosí hnízda s rumovým krémem, Kočičí oči s rybízovou marmeládou, Kuře na česneku a slanině, Sváteční taštičky s vepřovým masem, Zapečené fleky se špenátem a Kuřecí srdíčka na smetaně s rýží.
- **Algoritmus Vařit podle surovin:** Interaktivní dotaz na zásoby ve špajzu s okamžitým vyčíslením shody ingrediencí.
- **Doporučení Dávno nevařeno a Železnou statistiku oblíbených jídel.**

Software dokazuje, že rodinné programátorské řemeslo nevzniklo ve vzduchoprázdnu korporací, nýbrž u teplého sporáku v Dejvicích a Bohnicích, z lásky k lidem a dobrému jídlu.

--τέχνη & kof

---

### [TRAKTÁT X] CENY BENZÍNU: ROČNÍ GEOPOLITICKÁ KŘIVKA, BLÍZKÝ VÝCHOD A PREDIKCE PRO ROK 2027
> *Korelace cen Naturalu 95 s ropou Brent, ropovodem TAL-Plus a modelem zavedení emisních povolenek ETS 2*

![Obr. 10: Roční cenová křivka benzínu Natural 95 (2025–2026), náběh ropovodu TAL-Plus a predikce pásma ETS 2 pro rok 2027.](../../../../assets/art10_benzin_2026_2027_graf.png)
*Obr. 10: Roční cenová křivka benzínu Natural 95 (2025–2026), náběh ropovodu TAL-Plus a predikce pásma ETS 2 pro rok 2027.*

Cena pohonných hmot na českých čerpacích stanicích (zejména nejprodávanějšího automobilového benzínu Natural 95 a motorové nafty) představuje seismografický záznam globálních krizí, ropné diplomacie a fiskální politiky. Pohled na roční cenovou křivku od listopadu 2025 do listopadu 2026 ukazuje, jak křehký je mýtus o energetické stabilitě v době rozpadajícího se bipolárního řádu.

### Roční trajektorie a geopolitické milníky (2025–2026)
Během uplynulých dvanácti měsíců prošla cena Naturalu 95 čtyřmi výraznými vlnami:
- **Zimní stabilita (listopad 2025 – únor 2026):** Průměrná cena Naturalu 95 oscilovala v úzkém pásmu **36,20 až 37,80 Kč/l**. Globální poptávka byla tlumena mírnou zimou a zpomalením čínského průmyslu. Barel severomořské ropy Brent se držel kolem 74–77 USD.
- **Jarní eskalace v Hormuzu (březen – květen 2026):** Série útoků bezpilotních člunů a dronů na ropné tankery v Hormuzském průlivu a Rudém moři vyhnala pojišťovací sazby námořní dopravy do astronomických výšin. Ropa Brent prudce vystřelila k 92 USD za barel. V ČR reagovaly rafinerie okamžitým zdražením: Natural 95 prolomil psychologickou hranici a v dubnu dosáhl ročního maxima **41,80 Kč/l** (na dálničních tazích D1 až 46,50 Kč/l).
- **Letní korekce (červen – srpen 2026):** Nástup vyšší těžby z břidličných ložisek v USA a z nových nalezišť v Guayaně stabilizoval trh. Cena klesla na průměrných **38,90 Kč/l**.
- **Předvolební a povolební turbulence (září – listopad 2026):** Před americkými prezidentskými volbami došlo k masivnímu uvolnění strategických ropných rezerv v USA s cílem srazit ceny paliv pro americké voliče. Cena Naturalu 95 v ČR klesla na podzimních **35,60 až 36,90 Kč/l**. Okamžitě po volebním debaklu Donalda Trumpa a propadu burzy v New Yorku však trh zachvátila nová vlna volatility.

### Strukturální přelom: Konec Družby a náběh TAL-Plus
Z hlediska české energetické bezpečnosti byl uplynulý rok přelomový. Byla dokončena modernizace a navýšení kapacity transalpínského ropovodu TAL z italského Terstu (projekt TAL-Plus) a navazujícího ropovodu IKL. Česká republika tím definitivně získala technickou kapacitu pokrýt celou svou spotřebu ropy (cca 8 milionů tun ročně) ze západního směru a odstřihnout se od dodávek ruské ropy ropovodem Družba. Přechod na lehkou mořskou ropu sice zvyšuje technologickou nezávislost, avšak zahrnuje vyšší tranzitní a přístavní poplatky, což vytváří trvalý tlak na mírné zvýšení základní rafinérské marže v řádu cca 0,80 až 1,20 Kč na litr.

### Ekonometrická predikce pro rok 2027: Tři nárazové vlny
Při modelování cenového vývoje pro rok 2027 musíme započítat tři klíčové strukturální faktory:
- **Systém ETS 2 (Emisní povolenky pro dopravu):** V roce 2027 vstupuje v platnost nová unijní legislativa zahrnující pohonné hmoty do systému obchodování s emisními povolenkami. Podle našich propočtů bude náběh znamenat přímé zdražení litru benzínu a nafty o **+2,80 až +3,50 Kč/l** čistě na bázi uhlíkové daně.
- **Celní války a oslabení koruny:** Očekávané zavádění protekcionistických cel mezi USA, Čínou a Evropou povede k nárůstu nákladů na námořní logistiku a možnému oslabení české koruny vůči dolaru, což zdraží nákup ropy.
- **Těžební politika kartelu OPEC+:** Omezení těžby v Saúdské Arábii a Emirátech bude bránit poklesu ropy pod 80 USD za barel.

### Syntetický výhled pro rok 2027:
Na základě těchto proměnných predikujeme, že průměrná hladina Naturalu 95 se v průběhu roku 2027 usadí v pásmu **42,50 až 45,80 Kč/l**, přičemž v letní motoristické špičce nelze vyloučit testování úrovně 48 Kč/l. Éra levných fosilních paliv definitivně skončila. Nejlepší investicí proti cenovým šokům zůstává železniční síť, spolehlivý bicykl a chůze po vlastních nohou.

--τέχνη & kof

---

### [TRAKTÁT XI] BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU
> *Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli*

![Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu.](../../../../assets/art11_blackout_chodov_schema.png)
*Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu.*

Uplynulý týden ukázal, jak nebezpečně zranitelná je moderní metropolitní infrastruktura vůči asymetrickým a hybridním útokům. Zatímco Letiště Václava Havla v Ruzyni čelilo masivní vlně anonymních bombových hrozeb, energetici v dispečinku ČEPS a PREdistribuce museli řešit souběh napěťových výkyvů a rizik, které by za nepříznivých okolností mohly vést k obávanému systémovému výpadku – celoměstskému blackoutu.

### Ruzyňská hybridní operace: Levný útok, obrovské škody
První listopadové dny přinesly sérii koordinovaných e-mailových výhrůžek cílících na linková letadla mířící do Prahy nebo startující z ruzyňských drah. Neznámý útočník odeslal desítky zpráv varujících před instalovanými časovanými náložemi.

Ačkoli se po důkladných pyrotechnických prohlídkách ukázalo, že šlo o planý poplach, dopady byly reálné a drtivé:
- Zpoždění desítek mezinárodních spojů, odklon letadel na záložní letiště v Drážďanech a Vídni.
- Nouzová evakuace tisíců cestujících z obou terminálů do chladného podzimního počasí.
- Nasazení stovek policistů, zásahové jednotky, psovodů se psy na vyhledávání trhavin a operátorů Národní centrály proti terorismu a hybridním hrozbám (NCTH).

Podle stop digitální exkavace byl útok veden přes řetězec anonymních VPN a šifrovaných služeb ProtonMail a onion relay serverů. Jde o typickou ukázku moderní asymetrické subverze: útočníka stojí odeslání zprávy nula korun a pět minut času, zatímco napadený státní uzel vynaloží miliony korun na bezpečnostní manévry a utrpí těžké logistické škody.

### Anatomie pražského blackoutu: Jak padá síť
Mnohem vážnějším, byť méně viditelným rizikem zůstává zranitelnost pražské elektroenergetické soustavy. Praha spotřebovává v zimních špičkách přes 1200 MW elektrického výkonu. Metropole přitom nemá na svém území žádný velký systémový zdroj elektřiny – je stoprocentně závislá na dálkovém napájení z přenosové soustavy 400 kV přes tři hlavní transformační uzly:
- **Rozvodna Chodov (400/110 kV):** Klíčový jižní napájecí uzel pro pravobřežní část Prahy a metro C.
- **Rozvodna Malešice (400/110 kV):** Páteřní uzel pro východní a severovýchodní část města.
- **Rozvodna Řeporyje (400/110 kV):** Západní brána napájející levý břeh Vltavy a letiště Ruzyně.

Představa, že k blackoutu je potřeba masivní fyzická sabotáž, je mylná. K rozpadu ostrova Prahy stačí kaskádový souběh událostí: například prudký pokles systémové frekvence v kontinentální síti ENTSO-E pod kritickou mez 49,800 Hz (způsobený náhlým výpadkem velké větrné farmy v Severním moři nebo přetížením německých severo-jižních koridorů), následovaný přetížením a automatickým odpojením transformátoru v Chodově ochranou proti přetížení.

### Prvních 120 minut tmy
Pokud by došlo k odpojení všech tří uzlů, Praha se propadne do úplné tmy. Náš model ukazuje kaskádu prvních dvou hodin:
- **Minuta 0 až 5:** Okamžité zastavení všech souprav metra v tunelech. Výpadek 650 světelných křižovatek v celé metropoli. Kolaps povrchové tramvajové dopravy (troleje bez napětí 600V DC). Autonomní náběh záložních dieselagregátů v nemocnicích (Motol, Královské Vinohrady, IKEM).
- **Minuta 15 až 30:** Zastavení čerpadel vodárenské sítě (úpravna Želivka a Podolí). Tlak ve vodovodním řadu ve vyšších patrech pražských domů klesá k nule.
- **Minuta 60:** Přetížení a vyčerpání záložních akumulátorů v základnových stanicích mobilních operátorů (BTS). Ztráta mobilního signálu a internetového připojení.
- **Minuta 120:** Zastavení plynových kotelen kvůli absenci elektřiny pro oběhová čerpadla. Chladnutí bytů.

### Samizdatová odolnost: Nezávislost na centrálním drátu
V naší dílně bereme hrozbu blackoutu nikoli jako strašák, ale jako technické zadání. Celá naše infrastruktura (`t520`, `bazina`, `boxC`) je navržena jako offline-first ekologie s vlastními bateriovými zálohami, nezávislými rádiovými spoji AX.25 (144,800 MHz) a manuálními nástroji. 

Zatímco společnost spoléhající na bezbřehý cloud a nepřetržitý proud zkolabuje během dvou hodin tmy, člověk vybavený poctivým hardwarem, analogovým přijímačem, krbovými kamny a samizdatovým tiskem si udrží čistou hlavu i plnou suverenitu.

--τέχνη & kof

---

### [TRAKTÁT XII] SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál*

![Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.](../../../../assets/art12_grid50_rano_waveform.png)
*Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.*

Pátá hodina ranní v Praze na Žižkově. Okno do vnitrobloku je pootevřené na škvíru, dovnitř se vkrádá sychravý listopadový vzduch a pach chladnoucího kouře z komínů starých činžáků. V rohu stolu chladne plecháček s černou kávou bez cukru. Na stole nebzučí žádný komerční chytrý telefon naprogramovaný na syntetický dopaminový budík. Místo toho se v terminálu ThinkPadu `t520` rozbíhá bezhlavý zvukový server `scsynth`.

Na vstupní zvukovou kartu není připojen mikrofon snímající hluk ulice, nýbrž jednoduchá pasivní induktivní cívka – vyřazené vinutí relé z telefonní ústředny položené v těsné blízkosti stěnového vedení 230 V. Do sluchátek AKG začíná proudit živá sonifikace kontinentální energetické soustavy.

### 1. Noční spánek a mrtvé pásmo sítě (03:30–04:45)
Během hluboké noci je elektrická síť téměř nehybná. Spotřeba spí, těžké synchronní alternátory uhelných a jaderných bloků se točí v líném setrvačném vakuu a frekvence v celoevropské soustavě ENTSO-E nepatrně plave v pásmu ± 10 mHz kolem nominálních 50,000 Hz.

V logaritmickém mapování SuperCollideru zní tato noční hodina jako hluboký, meditativní proud. Nelineární heterodyn vytváří zázněje s periodou desítek sekund – je to pomalý, organický dech krajiny. Sluch zachytává čistý sinusový tón bez vyšších harmonických, prostorově zakotvený přesně uprostřed stereofonní báze.

### 2. Zátěžový ráz mezi pátou a šestou: Město se probouzí
V 05:15 nastává zlom. Na Žižkově, v Karlíně i v průmyslových předměstích se rozsvěcují první okna. Pekaři v pekárnách na Seifertově ulici zapínají masivní elektrické rotační pece. V měnírnách Dopravního podniku na Olšanské cvakají usměrňovače pro ranní výjezd prvních tramvají linek 9 a 26. Sto tisíc lidí najednou zapíná rychlovarné konvice a průtokové ohřívače.

Tento simultánní nápor spotřeby způsobí okamžitý deficit kinetické energie v soustavě. Frekvence sítě prudce padá: z 50,012 Hz přes 49,980 Hz až k hranici 49,940 Hz. Pokles o pouhých 60 mHz představuje pro přenosovou soustavu gigantický dynamický náraz o výkonu tisíců megawattů.

### 3. Akustika exponenciálního stresu
Zatímco lidské ucho by 49,940 Hz sluchem od 50,000 Hz nerozeznalo, náš exponenciální syntezátor reaguje jako seismograf:
- **Zrychlení heterodynu:** Zázněj mezi virtuálním krystalem 50,000 Hz a živou sítí se díky mocninné funkci roztočí z nočního klidu do rytmického staccata 6 až 8 úderů za sekundu. Zvuk začíná mechanicky pulzovat.
- **Expanze FM spektra:** Modulační index nosného tónu roste exponenciálně s druhou mocninou odchylky. Původně kulatý basový drone se tříští do ostrých bronzových a kovových postranních pásem – jako když se pod napětím chvějí vysokonapěťové keramické izolátory.
- **Subharmonické zahlcení (tanh saturace):** Protože jde o zápornou odchylku (Δ f < 0), aktivuje se spodní rezonátor. Zvuk se zahltí subbasovým vrčením a přebuzením, které fyzicky vibruje na membránách sluchátek. Město se opřelo do sítě a my to slyšíme v celé syrovosti.

O několik minut později zareagují řídicí systémy: vodní přečerpávací elektrárna Dlouhé Stráně a vltavská kaskáda roztáčejí Francisovy turbíny, primární regulace začíná pumpovat megawatty zpět a frekvence stoupá. Disonance ustupuje, zvuk se vyhlazuje.

### 4. Ranní cybernetický rituál proti iluzi cloudu
Většina moderní společnosti začíná den konzumací iluze: kontrolou notifikací, sociálních sítí a zpráv o abstraktní politice, servírovaných datacentry, která spotřebovávají gigawatty energie daleko za obzorem.

Sedět v šeru za svítání u měřicího stolu s běžícím SuperColliderem a poslouchat reálné chvění 50 Hz sítě je hlubokým uzemněním. Není to hudba pro zábavu ani dekorativní ambient. Je to termodynamická pravda v reálném čase. Poslech okamžitého energetického metabolismu lidského společenství v celé jeho zranitelnosti a síle. Než vyjdeme do ulic a nastoupíme do první ranní tramvaje, víme přesně, kolik uhlí a vody stálo její rozjetí.

--τέχνη & kof

---

### [TRAKTÁT XIII] ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z dadaistického gagu stalo stomiliardové korporátní náboženství*

![Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.](../../../../assets/art13_markov_chain_matrix.png)
*Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.*

### I. NÁLEZ V ARCHIVU: JEDEN STISK KLÁVESY

V hlubinách archivu našich neuronových experimentů (`MarkovSpeech.pde`, přímý potomek skic `markovChainGenerator.pde` a `markovsTTS.pde` z let 2014–2016) leží zakonzervovaný drobný program. Nese lakonický záhlavní nápis:

`ONE-BUTTON PRESIDENTIAL SPEECH [NEURAL LLM PRECURSOR]`

Černá plocha plátna, monochromatické žluté písmo a jediné interakční pravidlo: stiskni mezerník. S každým stiskem tlačítka se z terminálu začne linout proud státnické řeči:

> „Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a práce. Pravda a láska musí zvítězit nad lží a nenávistí v této chvíli, kdy hospodářská síla a technologická tvořivost tvoří budoucnost...“

Čtete to a v hlavě se vám okamžitě rozeznívá známý tón. Slyšíte slavnostní fanfáry z Libuše, vidíte červený koberec ve Španělském sále Pražského hradu a vážnou tvář prezidenta republiky pronášejícího novoroční poselství. Má to neotřesitelnou vážnost, má to bezchybnou českou gramatiku, správné pády i dokonalou rétorickou kadenci syntézy Masaryka, Havla, Klause a Zemana.

Má to všechno — kromě jediné věci: nemá to ani stopový atom skutečného myšlenkového obsahu.

### II. ANATOMIE STUPIDNÍHO ALGORITMU

Když ruský matematik Andrej Andrejevič Markov v roce 1906 počítal střídání samohlásek a souhlásek v Puškinově *Evženu Oněginovi*, zkoumal řetězce náhodných proměnných s naprostou absencí paměti:

$$
P(X_{t+1} = x \mid X_t = x_t, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t)
$$

Markovův řetězec 1. řádu je výpočetně téměř urážlivě primitivní. Nemá žádné skryté stavy, žádnou sémantickou mapu světa, žádné povědomí o tom, co je stát, občan či inflace. Je to pouhá dvourozměrná tabulka — vážená matice přechodů mezi sousedními slovy.

Pokud se generátor nachází ve stavu `historické`, s pravděpodobností 70 % skočí na slovo `křižovatce`. Když dorazí na `křižovatce`, hodí kostkou a vybere buď tečku, nebo spojku `kde`, anebo odbočí na vedlejší rétorickou větev o `společenském smíru`.

Je to kulička kutálející se po nakloněné desce s hřebíky. Algoritmus je slepý, hluchý a v nejhlubším smyslu slova stupidní. Je to statistická mapa lokálního sousedství, která produkuje syntaktickou plausibilitu: text, který na povrchu „dává smysl“, ale uvnitř nenese žádné sdělení.

### III. LEGRACE ROKU 2014: SMÍCH NAD DUTOSTÍ MOCI

Proč jsme z toho měli před deseti lety takovou neskonalou legraci? Proč se nad těmito Processingovými skicami v dílnách, ateliérech akademií a po žižkovských hospodách řvali smíchy lidé od výtvarného umění po teoretickou fyziku?

Ten smích pramenil z okamžitého a nemilosrdného odhalení:

**1. Smáli jsme se politikům, nikoli počítači:** Vtip nespočíval v tom, jak je ten kód chytrý. Vtip byl v tom, jak primitivní je jazyk politické moci. Náš stostránkový korpus prezidentských projevů odhalil, že státníci na tribunách nemyslí o nic hlouběji než náš čtyřicetiřádkový skript v Javě. Celý ten majestátní aparát státu operoval v nízkoentropickém kruhu třiceti vyprázdněných frází. Politik nepromýšlí ontologii národa; provádí náhodnou procházku grafem bezpečných spojení. Jakmile řekne „stojíme na...“, pud sebezáchovy mu nedovolí říct nic jiného než „křižovatce“.

**2. Dadaistická tradice a patafyzický automat:** V roce 2014 jsme vnímali Markovovy generátory v přímé linii Tristana Tzary (stříhání novinových článků z klobouku), Raymonda Queneaua a skupiny Oulipo (*Sto tisíc miliard básní*). Byl to mechanický vtip. Patafyzický aparát, který zhmotnil absurditu byrokracie do jednoho kliknutí tlačítka. Každý věděl, že jde o trik, zrcadlo nastavené společenskému divadlu.

Nikoho by tenkrát ani v nejdivočejším deliriu nenapadlo tvrdit, že ten Processingový sketch „myslí“, nebo že v něm dřímá zárodek obecné inteligence. Byla to veselá, osvobozující a drzá technická satira.

### IV. KOCOVINA ROKU 2026: Z GROTESKY NÁBOŽENSTVÍ

A pak se stalo něco nepochopitelného. Uplynula dekáda — a globální technosféra ztratila smysl pro humor.

Vezměte tentýž naprosto stupidní princip pravděpodobnostního přechodu mezi slovy:

$$
w_{t+1} \sim \mathcal{P}(W \mid w_1, w_2, \dots, w_t)
$$

Místo matice o rozměru 50 × 50 slov ji nafoukněte do matice o stovkách miliard parametrů. Místo jednoho projevu do ní nasypte celý digitalizovaný internet bez autorských práv. Místo jednoho ThinkPadu zapojte tisíce vodou chlazených grafických procesorů napájených z vlastních elektráren. A na výstupu dostanete... přesně totéž.

Dnešní Large Language Models (LLM) nejsou ontologicky ničím jiným než monumentálně předimenzovanými, vysokorozměrnými Markovovými aproximátory. Jsou to gigantické stochastické papoušky, které generují text, jenž má dokonalou gramatickou strukturu, uhlazenou korporátní dikci a působí dojmem hlubokého smyslu — ale uvnitř stále neobsahuje ani zrnko tělesné zkušenosti, morální odpovědnosti nebo skutečného poznání.

Jenže zatímco v roce 2014 byl „One-Button Presidential Speech“ otevřeným vtipem, v roce 2026 před tímto principem klečí generální ředitelé nadnárodních korporací, vládní zmocněnci a zástupy fascinovaných uživatelů, kteří v prázdné pravděpodobnostní mapě hledají orákulum.

Z dadaistického gagu se stala nová teologie. A to je skutečná tragikomedie naší doby: když zapomenete, jak funguje triviální algoritmus přechodu stavů, začnete kukačkové hodiny považovat za živého boha.

### V. ZÁCHRANA KRITICKÉHO ROZUMU

Proto se v naší dílně ke skriptu `MarkovSpeech.pde` stále vracíme. Ne jako k muzeálnímu kousku, ale jako k očistné lázni kritického inženýrství:

**1. Průhlednost proti mýtu:** Kód, který má 180 řádků a běží offline na starém notebooku bez kapky cloudu, nelze obestřít korporátní mystikou. Vidíte každou váhu, každý přechod, každé cinknutí kuličky mezi uzly sítě.

**2. Hranice mezi formou a obsahem:** Připomíná nám základní lidskou pravdu — to, že něco zní vznešeně, gramaticky správně a plynule, ještě neznamená, že je v tom přítomna pravda. Jazyk zbavený lidského těla, potu, chyb a politické odvahy je pouhým šumem v Markovově korytě.

Až budete příště poslouchat slavnostní projev politika — ať už z televizní obrazovky, nebo vygenerovaný nejnovějším komerčním cloudovým modelem za miliardy dolarů — vzpomeňte si na žluté okno Processingu z roku 2014.

Stačí stisknout jedno tlačítko. Kulička se rozběhne po hřebících. Spoluobčané stojí na křižovatce. A za tím vším je jen tiché, prázdné a nekonečně směšné cvakání mechanických relé.

--τέχνη & kof

---

### [TRAKTÁT XIV] 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá*

![Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.](../../../../assets/art14_tcf_consent_fanout.png)
*Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.*

### I. RANNÍ OPTICKÝ KLAM: ZELENÉ TLAČÍTKO

Stojíte v ranní sychravé mlze na tramvajové zastávce na Seifertově ulici. V jedné ruce držíte horký plecháček s kávou, druhou rukou v kapse vytáhnete telefon, abyste se podívali, kdy jede tramvaj, nebo si přečetli zprávu.

Než se vám však načte jediná věta, displej ztmavne a přes celou obrazovku se rozlije obrovské vyskakovací okno:

> „Vážíme si vašeho soukromí. My a naši partneři používáme cookies a další technologie k personalizaci obsahu a analýze provozu.“

V dolní části okna svítí velké, oblé, uklidňující a přátelsky **zelené tlačítko**: **„Rozumím a přijímám vše“**. Hned vedle něj — nebo ještě lépe schovaný kdesi v rohu jako nevýrazný šedý text — se krčí odkaz: *„Nastavení partnerů a oprávněný zájem“*.

Spěcháte. Tramvaj už drnčí na kolejích. Prst automaticky klepne na zelené tlačítko. Zabere to přesně dvě desetiny sekundy. Načte se článek. Máte pocit, že jste povolili webu uložit malé textové razítko.

Ve skutečnosti jste však během těch dvou desetin sekundy **právně podepsali mnohostrannou syndikovanou smlouvu o sdílení dat s 900 nezávislými korporacemi, datovými brokery a sledovacími agenturami po celém světě**.

### II. ANATOMIE NEVIDITELNÉHO TRHU: TC STRING

Jak je technicky možné uzavřít stovky smluv jedním kliknutím? Za tímto mechanismem nestojí jednotliví programátoři webu, ale největší mezinárodní kartel digitální reklamy: **IAB Europe** (Interactive Advertising Bureau).

Když v roce 2018 vstoupilo v platnost nařízení GDPR, reklamní průmysl propadl panice. Základní axiom GDPR totiž zní: *„Osobní údaje lze zpracovávat pouze na základě svobodného, konkrétního, informovaného a jednoznačného souhlasu.“* Kdyby se lidé museli u každého reklamního brokeru zvlášť rozhodnout, 99 % lidí by řeklo ne — a stomiliardový byznys sledovacího kapitalismu by zkolaboval.

Proto IAB Europe vymyslelo systém jménem **TCF (Transparency and Consent Framework)**:
- **CMP (Consent Management Platform):** Lišta na webu je software pronajatý od platforem jako Didomi, OneTrust či Cookiebot.
- **TC String (kryptografická digitální známka):** CMP vygeneruje binární, base64 kódovaný řetězec znaků (např. `CPz8...AAAEAA.YAAAAAAAA`). Tento řetězec obsahuje soupis toho, kterému z 900 partnerů dáváte bianco šek na čtení zařízení.
- **Real-Time Bidding (RTB):** TC String je v milisekundách odeslán do celosvětové aukční sítě RTB. Než prohlížeč vykreslí první titulek, proběhne blesková aukce: IP adresa, typ telefonu, rozlišení, GPS a historie jsou odvysílány stovkám firem přihazujícím haléře.

Mezi těmito 900 partnery jsou Criteo, LiveRamp, PubMatic, The Trade Desk, Outbrain, Google, Amazon a desítky neprůhledných datových brokerů.

### III. KOGNITIVNÍ PAST: ÚNAVA A DARK PATTERNS

Jak je možné, že lidé takové šílenství potvrzují? Odpovědí je vyvolaná psychologická patologie zvaná **Consent Fatigue (únava ze souhlasu)** a nasazení **Dark Patterns (klamavých rozhraní)**:
- **Barevná asymetrie:** Tlačítko pro schválení je velké, zářivě zelené pod palec. Tlačítko pro odmítnutí chybí nebo je maskováno jako šedý text.
- **Asymetrie námahy (Friction):** K souhlasu stačí **1 kliknutí** (0.2 s). K odmítnutí musíte otevřít Nastavení a 900× ručně kliknout na přepínač, nebo pátrat po skrytém odkazu.
- **Podvod jménem „Oprávněný zájem“:** Reklamní systémy tvrdí, že sledovat vás za účelem profilování je jejich „oprávněným zájmem“, který platí automaticky, pokud proti němu nevznesete aktivní námitku u každého zvlášť.

Člověk v dešti nemá čas studovat 80 stránek textu. Klikne na zelenou. Reklamní lobby pak před soudy mává statistikami: *„85 % uživatelů nám dává nadšený souhlas!“*

### IV. ZÁSAH SOUDNÍHO DVORA EU (BŘEZEN 2024)

Tento podvod však narazil na odpor nezávislých aktivistů (NOYB Maxe Schremse) a evropských regulátorů.

Dne **7. března 2024 vynesl Soudní dvůr EU (CJEU, věc C-604/22)** přelomový rozsudek:
- **TC String je osobní údaj:** Kódovaný řetězec zachycující preference je ve spojení s IP adresou plnohodnotným osobním údajem chráněným GDPR.
- **IAB Europe je společný správce (Joint Controller):** IAB léta tvrdila, že je jen tvůrcem standardu. Soud to smetl: IAB nese plnou právní odpovědnost za nezákonné zpracování dat společně se všemi 900 vendory.
- **Fikce souhlasu padá:** Souhlas vynucený nepřehlednou spletí stovek firem a temnými vzorci **není a nikdy nebyl platným souhlasem podle práva**.

Zákon o digitálních službách (**DSA, čl. 25**) od roku 2024 navíc přímo zakazuje klamavá rozhraní. Tlačítko pro odmítnutí musí mít stejnou velikost a barvu jako tlačítko pro přijetí.

### V. PROČ TO STÁLE STRAŠÍ A CO SE CHYSTÁ?

Důvodem je tzv. **Compliance Lag** a setrvačnost kapitálu:
- **Pomalost vymáhání:** Národní úřady (včetně ÚOOÚ) jsou personálně poddimenzované a velká média hrají o čas.
- **Vyděračská finta „Pay or Okay“:** Vydavatelé přešli k nátlaku: *„Buď zaplatíte 79 Kč měsíčně, nebo musíte souhlasit s předáním dat našim partnerům.“* EDPB však v dubnu 2024 vydal stanovisko, že u velkých platforem a médií je i tento model v rozporu s GDPR.

### Co se neúprosně chystá v letech 2026–2027?
- **Povinnost respektovat signály prohlížeče (GPC):** Připravuje se evropské ukotvení standardu *Global Privacy Control*. Pokud máte v prohlížeči nastaveno „Nesledovat“, web nesmí žádné okno vůbec zobrazit a musí vás automaticky považovat za odmítnuté.
- **Pád sledovacího RTB:** Reklamní trh bude donucen vrátit se ke **kontextové reklamě** (čtete o autech, vidíte reklamu na pneumatiky bez sledování identity).

### VI. LIDSKÁ SEBEOBRANA NA VLASTNÍM ŽELEZE

Zatímco se právníci v Bruselu přetahují o odstavce, my v naší dílně nečekáme:
- **Lokální DNS sinkhole (Pi-hole / AdGuard na uzlu `boxC`):** Žádný požadavek na sledovací domény z TCF seznamu se z našich počítačů nedostane ven. Domény končí v černé díře `0.0.0.0`.
- **uBlock Origin:** Žádný kód CMP platformy se v prohlížeči nespustí.
- **Návrat k malému webu (Small-Web):** Čisté statické HTML bez cizích skriptů.

Až příště uvidíte na displeji zářivě zelené tlačítko, vzpomeňte si: v té malé zelené ploše je zabalen digitální biřic, který vás chce prodat devíti stovkám překupníků. Neklikejte. Odmítněte, zablokujte — anebo ten komerční web prostě zavřete.

--τέχνη & kof

---

### [TRAKTÁT XV] ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU
> *Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13*

![Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live.](../../../../assets/art15_wanttocry_dmz_forensics.png)
*Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live.*

### I. NOČNÍ SKEN A ZRANITELNOST ETERNALBLUE / SMBv1

Noc v digitální síti nikdy nespí. Zatímco za okny žižkovského ateliéru leží tiché ulice v podzimní mlze a z dálky doléhá jen tlumené dunění nočních tramvají, po kabelech a optických vláknech se neustále valí příboj automatizovaného násilí. Tisíce autonomních skenerů, botnetových červů a skriptů křižují celý veřejný IPv4 prostor. Neúnavně, paket po paketu, buší na zavřené dveře každé adresy.

Stačí jediná nepozornost. Jediný zapomenutý experiment v administraci domácího směrovače — neopatrně aktivovaný příznak **DMZ (Demilitarized Zone)** nebo zapomenutý překlad portů (Port Forwarding) z minulých síťových testů — a dovnitř privátní sítě se otevře přímá trhlina z globálního internetu.

V této trhlině stála stará, spolehlivá pracovní stanice: **Dell OptiPlex 790** (procesor Intel Core i5-2400, 4 GB paměti DDR3, 250 GB systémový disk). Na stroji běžel zastaralý systém **Windows 7 Professional SP1 (32-bit)**. Na portu **445/tcp** naslouchala systémová služba sdílení `LanmanServer`, obsluhovaná jádrem `srv.sys`. A co bylo nejhorší: v systému byl stále aktivní archaický protokol **SMBv1 (Server Message Block verze 1)**, jehož kořeny sahají až do osmdesátých let k systémům DOS a OS/2.

```text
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
```

Zranitelnost známá jako **MS17-010** (ve špionážním arzenálu NSA kódovaná pod názvem **EternalBlue**) je jedním z nejničivějších bezpečnostních selhání v dějinách softwarového inženýrství:
- **Pitva paketu SMB_COM_TRANSACTION2 (kód `0x32`):** Protokol SMBv1 obsahuje možnost odesílat rozšířené atributy souborů OS/2 (Full Extended Attributes, `FEA`). Obslužná rutina v ovladači `srv.sys` nesprávně počítala matematickou velikost vyrovnávací paměti.
- **Celočíselné podtečení a přetečení (Integer Overflow):** Při zpracování pole `SrvOS2FeaListSize` došlo k chybě v ověření mezí. Klient poslal strukturovaný požadavek s deklarovanou délkou, která se při vnitřním výpočtu ořízla, což způsobilo, že systém v nestránkovaném fondu paměti jádra (Non-Paged Pool) alokoval příliš malý buffer.
- **Přepsání struktur v jádře (Ring 0 Execution):** Následující sekundární pakety (`SMB_COM_TRANSACTION2_SECONDARY`) pak bez zábran přepsaly sousední struktury v paměti jádra. Útočník tím získal plnou kontrolu nad procesorem v nejvyšším privilegiu (Ring 0) — bez nutnosti znát jakékoli uživatelské jméno či heslo (tzv. *Pre-Authentication Remote Code Execution*).

Během několika milisekund byl Dell kompromitován. Skener vstříkl do paměti zavaděč, který do systémového procesu `lsass.exe` zavedl payload nechvalně známého krypto-červa ze široké rodiny **WantToCry / WannaCry**.

### II. MECHANISMUS DESTRUKCE: WANTTOCRY A ŠIFROVÁNÍ 4096 BAJTŮ

Okamžikem aktivace payloadu začíná závod s časem. Autoři moderních ransomwarových kmenů velmi dobře chápou fyzikální limity hardwaru. Kdyby měl škodlivý kód procházet mechanický pevný disk a symetrickou šifrou AES-256 přepisovat celé gigabajty dat od začátku do konce, čtecí a zápisové hlavičky plotnového disku by začaly zběsile kmitat, disk by byl vytížen na 100 % a proces by trval dlouhé hodiny. Uživatel nebo monitorovací nástroj by si anomálie všiml a proces zabil.

Proto rodina WannaCry a její deriváty (WantToCry) nasazuje extrémně efektivní a chladnokrevný trik: **selektivní částečné šifrování hlaviček (Partial / Head-Only Encryption)**.

```text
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
```

### Jak probíhá exekuce na úrovni souborového systému:
- **Průchod stromem adresářů:** Malware prochází jednotky a hledá soubory se specifickými příponami (`.doc`, `.pdf`, `.dwg`, `.jpg`, `.zip`, `.xls`).
- **Otevření a čtení prvního bloku:** Soubor je otevřen přes Win32 API volání `CreateFileW` s právy pro čtení i zápis (`GENERIC_READ | GENERIC_WRITE`).
- **Zašifrování přesně 4096 bajtů:** Ransomware načte do mezipaměti prvních 4 KB (velikost přesně odpovídající jednomu standardnímu clusteru NTFS). Tento blok zašifruje symetrickým klíčem AES, který je následně zašifrován asymetrickým veřejným klíčem RSA vloženým v těle programu.
- **Zápis a přejmenování:** Zašifrovaný blok je zapsán zpět na začátek souboru a k názvu je připojena přípona (`.wantcry` či `.WNCRY`).

Tento postup je pro běžného uživatele zdrcující. V prvních 4 kilobajtech každého souboru se totiž nachází jeho samotná podstata:
- U PDF dokumentů magický řetězec `%PDF-` a křížová tabulka odkazů (xref table).
- U archivů ZIP a dokumentů Office (DOCX, XLSX) centrální signatury `PK\x03\x04`.
- U archivních CAD výkresů AutoCADu hlavička `AC10...` a tabulky vrstev.
- U obrázků JPEG a PNG hlavičky `0xFF 0xD8 0xFF` a chunk `IHDR`.

Bez těchto prvních 4 KB se soubor jeví operačnímu systému jako absolutní šum. Dvojkliknutí vyvolá chybové hlášení o neznámém formátu, aplikace soubor odmítnou otevřít a na ploše se objeví výhružný text s požadavkem na výkupné v Bitcoinech.

### Záchranná brzda: Havárie procesu v 32bitovém jádře

Zde však zasáhl nečekaný spojenec: **nestabilita samotného exploitu**. Zranitelnost EternalBlue v prostředí 32bitových Windows 7 je notoricky náchylná k poškození paměťového fondu (Kernel Pool Instability). Škodlivý kód po sobě zanechal zkorumpované ukazatele v paměti jádra `srv.sys`.

Zároveň došlo k rychlému zásahu operátora a odpojení napájení. Zběsilý šifrovací proces nestihl proniknout do hlubokých podadresářů a především — vůbec nezasáhl externě připojené paměťové jednotky.

### III. TŘÍDĚNÍ ZRANĚNÝCH: DEBIAN LIVE USB NA T520

Ráno po útoku představoval pohled na obrazovku Dellu klasický obraz zkázy proprietárního systému. Pokus o restart skončil v nekonečné smyčce: zhroucená konfigurační databáze spouštění (**BCD – Boot Configuration Data**), pokusy o probuzení z neexistující hibernace (*stale hibernation resume*), poškozené zástupce v registru a zoufalé pády do nefunkčního prostředí Windows Recovery Environment (`winre.wim`).

Zde nastupuje železné pravidlo záchrany dat: **Pokud je systém kompromitován, je zakázáno jej znovu spouštět z jeho vlastního disku.** Žádné další pokusy o nabootování do Windows, žádné spouštění grafických utilit pod kontrolou zranitelného jádra.

```text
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
```

### Operace na otevřeném srdci:
- **Příprava média na stanici `t520`:** Na hlavním ThinkPadu `t520` byl během deseti minut připraven bootovací flashdisk s **Debian 13 (Trixie) XFCE Live**.
- **Karanténa a odpojení:** Síťový kabel z Dellu byl nekompromisně vytržen. Dva připojené externí disky — **WD My Passport (466 GB)** a **Seagate Expansion (1 TB)** — byly okamžitě fyzicky odpojeny.
- **Forenzní čtení přes Linuxový kernel:** Dell byl nabootován do čistého systému Debian v operační paměti RAM. Původní plotnový disk byl připojen pouze pro čtení (`ro`) pomocí ovladače `ntfs3`.
- **Bilance škod a záchrana 4.2 GB profilu:**
- Systémové adresáře Windows a část povrchových souborů byly zasaženy.
- Uživatelská data v hloubce profilu (Plocha, Dokumenty, Obrázky – celkem **4.2 GB a 2912 souborů**) však zůstala z drtivé většiny netknuta!
- Celý adresář byl po bezpečné lokální síti zazálohován na centrální uzel `bazina` do adresáře `/mnt/ssd/dell_backup/`.
- **Přežití klíčových archivů:**
- Externí disk **WD My Passport (466 GB)**: kompletní, bez jediného zašifrovaného bajtu.
- Externí disk **Seagate Expansion (1 TB)**: kompletní, partitions i souborové tabulky 100 % intaktní.
  

### Záchrana kulturní a technické paměti

V těchto archivech neležely běžné kancelářské tabulky. Ležely tam výsledky dekád poctivé tvůrčí a výzkumné práce:
- **CAD výkresy a modely katedrály sv. Víta:** Kompletní soubor historických vektorových výkresů rekonstrukce chrámu (`SV-VIT-KATEDRALA.dwg`, `SLOUP-ARRAS.dwg`, `SLOUP-mocker.dwg`, `hrad.dwg`, historické řezy v souborech BMP a PDF). Ztráta těchto souborů by znamenala nevratné smazání let architektonické práce.
- **Archivy rodinných kalendářů a výročí (2006):** Proprietární databáze vytvořená kdysi v prostředí Borland Delphi (`.imp` stream). Díky tomu, že surová data přežila, bylo možné tento formát později reverzně zanalyzovat a napsat vlastní jednoúčelový nástroj v jazyce C/Python (`imp2ics`), který binární proud převedl do otevřeného standardu iCalendar (`.ics`).

### IV. DOKTRÍNA NULOVÉ DŮVĚRY A DEKOMISE: KONEC WINDOWS

Případ Dellu nebyl jen technickým incidentem. Byla to zásadní ideová katarze. Počítač Dell OptiPlex 790 byl po úspěšném vytěžení dat definitivně vypnut, rozebrán a jeho základní deska odeslána do křemíkové Valhally.

Žádný proprietární, uzavřený operační systém z rodiny Windows již nesmí mít v naší síti přístup k trvalým datovým úložištím.

```text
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
```

### Principy nového uspořádání:
- **Trvalé fyzické zakotvení v Linuxu:** Oba zachráněné disky (Seagate 1 TB i Passport 466 GB) byly trvale připojeny přímo k pracovní stanici `bazina` (Debian 13 Trixie). Jsou připojovány při startu systému přes `/etc/fstab` s přesně definovanými parametry připojení, striktními právy `kof:kof` (UID 1000) a bez práva spouštět binárky (`noexec`).
- **Transparentní síťové exporty:** Úložiště jsou sdílena napříč flotilou výhradně přes moderní, auditovatelné protokoly:
- **NFSv4:** Nativní unixové sdílení s ověřováním IP adres a nulovou režií pro stanice `t520` a `boxC`.
- **Hardened Samba:** Nastavena s explicitním zákazem archaických dialektů. Parametr `server min protocol = SMB2_10` (případně `SMB3`) navždy vymazal nebezpečí SMBv1. Žádné anonymní sdílení, žádné broadcasty NetBIOS do cizích sítí.
- **Pevnostní perimetr (nftables & DNS Sinkhole):**
- Na úrovni směrovače i jednotlivých strojů běží přísný firewall `nftables`.
- Pravidlo je neúprosné: **Žádné otevřené porty z venkovního internetu do lokální sítě.** Žádné zóny DMZ. Vzdálený přístup existuje výhradně přes šifrované tunely WireGuard a SSH na nestandardních portech s autentizací klíči Ed25519.
- Nechtěný odchozí provoz na podezřelé IP rozsahy je blokován přímo na uzlu `boxC` (lokální DNS sinkhole).
  

### V. ZÁVĚR: OBYČEJNÁ ÚLEVA PO NOČNÍ BOUŘI

Když sedíte nad ránem v dílně, venku se probouzí město a v konvici klokotá voda na čerstvý čaj, vnímáte ticho docela jinak.

Na stole leží černá krabička disku Seagate Expansion. Malá modrá dioda pravidelně pulzuje v rytmu klidných diskových I/O operací pod dohledem linuxového jádra. Všechny výkresy, všechny staré kalendáře, každý z 2912 zachráněných souborů je bezpečně na svém místě, zazálohován na dvou nezávislých médiích a přístupný z kteréhokoli terminálu naší malé sítě.

Byl to noční útok strojů proti lidské paměti. Pokus anonymních skriptů proměnit roky lidské práce v bezcenný zašifrovaný šum za pár stovek dolarů výkupného. Tento útok však selhal. Narazil na disciplínu offline záloh, chladnou rozvahu při záchraně přes Debian Live USB a definitivní odmítnutí zranitelného korporátního softwaru.

Počítače mají sloužit člověku k tvorbě a uchování poznání, nikoli jako rukojmí v rukou neviditelných vyděračů. Svobodný software, transparentní protokoly a vlastní železo v pevných rukou jsou jedinou skutečnou zárukou, že naše digitální paměť přečká i ty nejtemnější noční bouře.

--τέχνη & kof

---

## HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ

### Kof // Žižkovské podkroví // Čtyři obrazovky a kmitočet 50 Hz
*Prostředí: ThinkPad t520, Android 14 v podstavci pod ním s myší a schránkou ze Synergy, bezhlavý SuperCollider na tmpfs*

Ranní probuzení před pátou hodinou má své nezaměnitelné kouzlo: v ulici je ještě tma, lampy vrhají dlouhé žluté stíny a v reproduktorech tiše hučí rozptylové pole transformátoru. Mezi pátou a šestou hodinou kmitočet sítě zakolísá k 49.982 Hz, jak v továrnách nabíhají pece a na trati se rozjíždějí první elektrické soupravy. V SuperCollideru máme otevřený lock-free buffer v /dev/shm a posloucháme tento metabolismus v přímém přenosu.

Pod centrální ThinkPad t520 jsme usadili telefon s Androidem 14 jako čtvrtou obrazovku flotily. Klient Input Leaf v Termuxu poslouchá na lokální síti 192.168.1.103; myš plynule sjíždí z dolního okraje monitoru t520 přímo na dotykový displej telefonu, texty z X11 schránky tečou do zpráv a není třeba sahat po žádném cloudu. Když nástroje poslouchají člověka, práce přestává bolet.

### Pavel // Vápencový horizont // Barrandienské lomy a gigabitové kabely
*Prostředí: Ordovická břidlice, nový gigabitový switch TP-Link, odpojený starý Zyxel na polici čestných veteránů*

Starý dánský router Zyxel odešel do výslužby s plnými poctami. Sloužil věrně tolik let, kolik trvá jedna celá lidská dekáda. Přepojili jsme celou flotilu na gigabitový TP-Link Archer VR400 (192.168.1.0/24) a na boxC zprovoznili centrální VPN bránu. Pod starou Prahou leží stamiliony let vápence a trilobitů; nad nimi nyní pulzuje stabilní gigabit s minimálním jitterem.

Když člověk vidí, jak se moderní svět hroutí pod tíhou předplatných a rozpadajících se cloudových služeb, je uklidňující vědět, že naše lokální síť je nezávislá na rozmarech zámořských serveroven. Máme vlastní čas Stratum 1, vlastní DNS i vlastní archiv.

### Bára // Temná komora a litinová pánev // Botičský meandr
*Prostředí: Vývojka Rodinal, vektorová sazba loga FCZ pro Lili, vůně kuřecího řízku z pánve*

V podkroví jsme strávili hodiny nad novým náčrtem loga pro Lili. Přepočítali jsme křivky písmen f, c a z do přesné azurové a korálové palety, vysázeli reprezentativní manuál a odměnou nám byl poctivý domácí kuřecí řízek smažený na staré litinové pánvi. Žádné byrokratické faktury ani korporátní schvalovací procesy.

V temné komoře mezitím schne čerstvý tiskový arch. Každý řádek vysázený písmem IBM Plex Mono má v sobě váhu olova starých tiskařských dílen. Digitalizace nemusí znamenat ztrátu tělesnosti; stačí nezapomenout, že za každým písmenem stojí ruka, která ho napsala.

### Lucia // Rezonanční světlík // Punctum Krásovka
*Prostředí: Světlík činžáku jako pasivní filtr, mikrofonní kapsle na skle, zachycení ranního náběhu 50Hz sítě*

V 5:15 ráno má město zvláštní zvuk. Než se probudí automobilová doprava a ulice zaplaví lidský hluk, slyšíte v činžáku jen jemné vibrace topných trubek a hluboké, těžké zaúpění transformátoru ve dvoře. To je moment, kdy se zapínají první pekárny na Žižkově a topná tělesa v bytech.

Pustili jsme tento signál přes analogový pásmový filtr na Krásovce. Není to šum — je to hudba kolektivního těla. Město dýchá jako jediný obrovský organismus, a když se naučíte naslouchat jeho mikrozvukům, přestanete se v něm cítit sami.

### Matouš // Lampová garáž za tratí // Bunkr s osciloskopy pod Vítkovem
*Prostředí: Processing skica MarkovSpeech z roku 2014, lampový zesilovač Tesla, páječka a kalafuna*

Našli jsme ve starém archivu skicu One-Button Presidential Speech z roku 2014. Tehdy jsme se smáli tomu, jak naprosto stupidní Markovův řetězec dokáže generovat státnické projevy k nerozeznání od skutečných prezidentů. Stiskneš mezerník a vypadne pravda, láska, rozvaha a společenský smír.

A dnes? O dvanáct let později sedí korporátní svět na zadku před obřími jazykovými modely, které nedělají v principu nic jiného — jen mají větší matici a sežerou při tom celou elektrárnu. Je osvobozující vědět, že za tím vším pozlátkem není žádný duch v stroji, jen statistická kulička padající po hřebících.

### Jakub // Půdní retranslátor a kryptografická mansarda // Žižkovský hřeben
*Prostředí: Raspberry Pi boxC, lokální DNS sinkhole, analýza řetězců TC String z IAB TCF lišt*

Pustili jsme se do analýzy tzv. cookie lišt. Člověk klikne na 'Souhlasím se vším' a v tu ránu se jeho digitální stopa rozletí do aukčních systémů 148 reklamních zprostředkovatelů po celém světě v řádu milisekund. Řetězec TC String přenáší consent flags a profiluje každé vaše nadechnutí na síti.

Naše odpověď na boxC a celé flotile je jednoduchá: lokální DNS sinkhole, blokování trackerů na úrovni kernelu a podpora automatických signálů Global Privacy Control. Suverenita nezačíná podpisem petice, ale správně nastaveným firewallem na vlastním železe.

## REDAKČNÍ RADA // EDITORIAL BOARD
- **Kof** — *Žižkovské podkroví, pájka, ThinkPad t520, SuperCollider DSP, poslech 50Hz sítě a fotokomora*
- **Pavel** — *Hluboký čas zemský, prvohorní Barrandien pod Prahou, lomy, sedimenty a trilobiti*
- **Bára** — *Půdní mikrobiologie, permakultura, temná komora, alchymie vývojek, byliny a ruční vazba*
- **Lucia** — *Akustická fenomenologie, hydrofony, radiofrekvenční smog, Punctum Krásovka a mikrozvuky*
- **Matouš** — *Analogová elektronika, bias tranzistorů, magnetofonové pásky Tesla, lampové obvody a pájedlo*
- **Jakub** — *Cypherpunk, malý web, offline repositáře, boxC Raspberry Pi, P2P sítě a kryptografické klíče*

## SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ OBSERVATOŘE (ACTORS.MD)
*Paritní architektura přispěvatelů po třetinách (12 Techniků · 12 Normies · 12 Umělců) & 36 telemetrických stromů sítě*

### I. TECHNICI (C, DSP, SÍTĚ, HARDWARE) — 12 AKTÉRŮ
- **01. Kryštof „Kof“ Pešek** (Praha) — SuperCollider, C/C++, grid-sonifikace
- **02. Mirek Pešek** (Praha) — Hardware, 12V DC zdroje, Class D zesilovače
- **03. Evelyn „Ev“ Vance** (Seattle) — C++ optimalizace raylib, bezbloatwarový kód
- **04. Marcus Brody** (Austin) — ChromaDB, vektorové databázové indexování
- **05. Devon Ray** (San Francisco) — Linux admin, Fail2ban, nftables firewall
- **06. Kenji Sato** (Tokio) — Zakázkové DSP rutiny, wavetable generátory
- **07. Min-Ho Park** (Soul) — Low-level C ring buffers v /dev/shm, nulová latence
- **08. Fatima Al-Hassan** (Dubaj) — Síťová NTP synchronizace, distribuované uzly
- **09. Kwame Mensah** (Akkra) — Solární regulátory, ostrovní napájecí systémy
- **10. Tariq Dlamini** (Johannesburg) — Analogové obvody, chlazení výkonových členů
- **11. Thiago Santos** (Belo Horizonte) — Zpětná kompatibilita gcc/clang na starém Linuxu
- **12. Ignác** (Praha) — Správa uzlů, konfigurační automatizace

### II. NORMIES (PROVOZ, LOGISTIKA, TEXTY, SPRÁVA) — 12 AKTÉRŮ
- **13. Barbora** (Praha) — Archivní křížové vazby, korekce textů, malé weby
- **14. Pavel** (Brno/Praha) — Fakturace, procesní skripty, logistika dodávek
- **15. Aarav Sharma** (Bengaluru) — Správa pythonovského prostředí, správce uv.lock
- **16. Lucia Morales** (Buenos Aires) — Python parsování starých textových logů
- **17. Amina Bello** (Káhira) — Archivářka textových protokolů, struktura dat
- **18. Joaquín Valdés** (Montevideo) — Terminal-first utility (tmux, zsh, vim)
- **19. Liam O'Connor** (Chicago) — Skenování starých hardwarových manuálů
- **20. Vincent** (Praha) — Audio streamy, DVB-T2 / USB tuner testy
- **21. Isla MacLeod** (Melbourne) — Auditní revize dokumentace a síťových tabulek
- **22. Greta Lindqvist** (Stockholm) — Čisté SVG šablony, minimalistický layout webu
- **23. Anomálie-00** (Virtuální uzel) — Simulovaný logovací servisní profil
- **24. Kamil** (Praha) — Lokální správa záloh a správce lokálního git zrcadla

### III. UMĚLCI & UMĚLKYNĚ (AUDIO, VIZUÁL, FILM, TELEMETRIE) — 12 AKTÉRŮ
- **25. Kamila** (Praha) — Fotochemie, 35mm film, vývojka Rodinal, zrno
- **26. Sarah „Satch“ Miller** (Montreal) — Živá elektroakustická improvizace, Ndef/NodeProxy
- **27. Matteo Rossi** (Milán) — Optoelektronika, fotorezistory, patch kabely
- **28. Hans Weber** (Berlín) — Sonifikace 50Hz rozvoden, německé grid datasety
- **29. Claire Laurent** (Paříž) — Výpočty candel/luxů pro optické scope projekce
- **30. Elena Rostova** (Boston) — NURBS křivky, parametrické plochy, geometrický art
- **31. Zoe Kurosawa** (Vancouver) — FFmpeg převody a střih audiovizuálních záznamů
- **32. Mateo Silva** (São Paulo) — Terénní nahrávky (field recording), geomagnetismus
- **33. Camila Rojas** (Santiago) — Seismická telemetrie, převod zlomů do zvukových vln
- **34. Mei-Ling Zhou** (Šanghaj) — Harmonická analýza kmitočtů, filtry vnímaného šumu
- **35. Hiroshi Tanaka** (Kjóto) — Real-time 3D shadery pro osciloskopové kreslení
- **36. Jáchym** (Praha) — Testování XYScope, zvukové performance v prostoru

> **36 REFERENČNÍCH STROMŮ SÍTĚ: 01. Hollar (Praha 3) · 02. Soběslavská (boxC) · 03. Anežka (Staré Město) · 04. Berlin-Grid · 05. Milano-Optic · 06. Paris-Lux · 07. Stockholm-SVG · 08. London-NTP · 09. Seattle-C++ · 10. Austin-Chroma · 11. Montreal-Ndef · 12. SF-Firewall · 13. Boston-NURBS · 14. Chicago-Archive · 15. Vancouver-FFmpeg · 16. São Paulo-Noise · 17. Buenos Aires-Log · 18. Belo Horizonte-GCC · 19. Santiago-Seismic · 20. Montevideo-Zsh · 21. Tokio-DSP · 22. Shanghai-FFT · 23. Bengaluru-Lock · 24. Seoul-Buffer · 25. Dubai-Sync · 26. Kyoto-Shader · 27. Akkra-Solar · 28. Cairo-Protocol · 29. Johannesburg-Amp · 30. Melbourne-Audit · 31. Vítkov · 32. Stromovka · 33. Brdy · 34. Šumava · 35. Krkonoše · 36. Null-Zero (Root).**

## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV
*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*

> *Zatím žádné vzkazy. Buďte první!*

*Máte vzkaz, reakci nebo hlášení z terénu? Napište do knihy návštěv na http://pešek.com/konzdat/#reakce (stačí vyřešit jednoduchou Web 1.0 captchu 3 + 4).*

## XIX. JAK NÁS NAJÍT // SPOJENÍ S DÍLNOU
**ŽÁDNÉ FORMULÁŘE // ŽÁDNÉ REKLAMY // ČISTÉ SPOJENÍ Z RUKY DO RUKY**

### POŠTOVNÍ SCHRÁNKA A DVEŘE
- **Souřadnice:** `Podkroví Žižkov — zaklepejte třikrát na dřevěné dveře, když se svítí`
- **Protokol:** Přineste kus buchty, starou knihu nebo zajímavý příběh. Dveře jsou otevřené dobrým lidem.

### DOPIS PO PŘÁTELÍCH
- **Souřadnice:** `Hospoda Nádražka Dejvice u výčepu nebo pult v Punctum na Krásovce`
- **Protokol:** Zanechte lístek u barmana s nápisem 'Pro Konzdat Observatoř'. Jednou za týden schránku vybíráme.

### ELEKTRONICKÁ POŠTA
- **Souřadnice:** `krystof.pesek@gmail.com`
- **Protokol:** Obyčejný text bez příloh a bez marketingových frází. Odpovídáme pomalu, ale lidsky.

*Rukopisy nevracíme, honoráře nevyplácíme. Máte-li dobrý příběh ze své čtvrti, básničku, nebo návod, jak opravit starou věc, pošlete nám ji. Co má v sobě lidské teplo, rádi vytiskneme.*

---
*Brother DCP-J4120DW — Sazečský stůl a tichý tiskový arch // End of file — loop resets at next epoch.*
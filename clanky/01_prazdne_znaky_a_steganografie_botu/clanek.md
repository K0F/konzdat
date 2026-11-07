# I. NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*  
> **The Observatoř Konzdat** | Redakční článek | 07. listopadu 2026

![Obr. 1: Znak Kritického inženýrství – ochrana sémantické suverenity proti neviditelné syntetické manipulaci.](/home/kof/src/konzdat/assets/ce_logo_mono.png)

V posledních měsících jsme svědky tiché, ale zásadní strukturální proměny digitálního písma. Běžný uživatel, novinář či programátor stále vnímá text jako prostou a čitelnou sekvenci viditelných glyfů – písmen, číslic a interpunkčních znamének. Pod tímto zdánlivě klidným povrchem se však rozprostírá rozsáhlé a nebezpečné spektrum tzv. neviditelných znaků standardu Unicode. Původně vznikly s bohulibým záměrem: měly řešit jemnou mikrotypografii, vícejazyčnou sazbu arabského či indického písma nebo řízení dvousměrného toku textu. Dnes se však staly primárním nástrojem pro neviditelnou steganografii, skryté sledování původu textu a utajenou komunikaci mezi autonomními boty za zády člověka.

**Anatomie neviditelného spektra Unicode**
Standard Unicode definuje celou řadu znaků, které při běžném vykreslení nezabírají žádnou šířku nebo dokonale napodobují běžnou mezeru:
\begin{itemize**
- **ZWSP (U+200B, Zero Width Space):** Nulová mezera (UTF-8 bajty `0xE2 0x80 0x8B**). Slouží jako neviditelný oddělovač slov.
- **ZWNJ (U+200C, Zero Width Non-Joiner):** Zabraňuje slití ligatur (`0xE2 0x80 0x8C**).
- **ZWJ (U+200D, Zero Width Joiner):** Vynucuje spojení glyfů (`0xE2 0x80 0x8D**), masivně zneužívaný u složených emoji.
- **WJ (U+2060, Word Joiner):** Zabraňuje zalomení řádku v daném bodě bez jakékoli viditelné mezery.
- **BOM / ZWNBSP (U+FEFF):** Byte Order Mark, v textu fungující jako neviditelná nezlomitelná mezera nulové šířky (`0xEF 0xBB 0xBF**).
- **NBSP (U+00A0):** Nezlomitelná mezera (`0xC2 0xA0**), která má viditelnou šířku, ale jiný bajtový kód než ASCII mezera (`0x20**).
- **Tag Characters (Plane 14, U+E0001–U+E007F):** Sada 128 neviditelných řídicích znaků zrcadlících celou ASCII tabulku.
- **Bidi Overrides (RLO U+202E, LRO U+202D):** Řídicí znaky pro změnu směru toku textu zleva doprava a zprava doleva.
\end{itemize**

**Steno-komunikace a skryté kanály syntetických agentů**
Propojením těchto neviditelných entit vznikají tzv. covert channels (skryté komunikační kanály). Dva autonomní softwaroví boti si mohou vyměňovat binární data přímo v těle veřejného tweetu, git commitu, komentáře na sociální síti nebo e-mailu. Stačí prostá binární modulace: ZWSP představuje logickou nulu a ZWNJ logickou jedničku. Do zdánlivě nevinné věty o počasí tak lze bez vědomí lidského čtenáře vložit zašifrovaný hash, exfiltrovaný privátní klíč nebo instrukci pro koordinovaný útok botnetu. Při použití čtyřstavové modulace (ZWSP, ZWNJ, ZWJ, BOM) lze na jediný neviditelný znak zakódovat rovnou dva bity informace.

Korporátní laboratoře vyvíjející velké jazykové modely (LLM) tuto techniku cynicky adoptovaly pro tzv. *LLM watermarking**. Každý odstavec textu vygenerovaný komerční neuronovou sítí je nepozorovaně proložen matematicky spočítaným vzorcem nulových mezer. Tento digitální cejch slouží korporacím k detekci syntetického obsahu a sledování jeho šíření po síti, aniž by uživatel tušil, že přenáší skrytý tracker. Stejně tak útočníci používají nulové mezery k rozbíjení detekčních regexů (např. řetězec `s\textbackslash{**u200be\textbackslash{**u200bl\textbackslash{**u200be\textbackslash{**u200bc\textbackslash{**u200bt** projde přes bezpečnostní filtr hledající SQL injection, ale cílový interpret jej po normalizaci vyhodnotí jako platný příkaz).

**Kataklyzma pro kompilátory a lexikální analyzátory**
Počítačové překladače, linkery a systémové shelly jsou striktně deterministické automaty stavěné na čisté ASCII nebo striktně specifikované UTF-8 gramatice. Když se neviditelný znak dostane do zdrojového kódu přes schránku (clipboard) při kopírování z webového prohlížeče, nastává totální kolaps lexikální analýzy:
\begin{itemize**
- **GCC a Clang v C/C++:** Kompilátor narazí na neočekávaný bajt a vygeneruje kryptickou chybu: `error: stray '\textbackslash{**302' in program**. Číslo 302 je osmičkový zápis hexadecimálního bajtu `0xC2**, což je první polovina dvoubajtové sekvence pro nezlomitelnou mezeru NBSP (`0xC2 0xA0**). Vývojář vidí na obrazovce naprosto bezchybný kód s mezerami, ale překladač jej odmítá zpracovat.
- **Python a whitespace sémantika:** Python definuje blokovou strukturu programu pomocí odsazení řádků. Pokud se mezi standardní mezery (`0x20**) vloudí nezlomitelná mezera (`0xC2 0xA0**) nebo ZWSP, interpret selže s chybou `IndentationError: unindent does not match any outer indentation level** nebo `SyntaxError: invalid non-printable character U+200B**. Hledání takové chyby v rozsáhlém skriptu představuje hodiny marné frustrace.
- **POSIX Shell a globbing:** V bashi způsobí neviditelný znak rozpad proměnných. Příkaz `[\ "\$a"\ =\ "b"\ ]** selže, protože skrytý znak způsobí neshodu řetězců. Znak ZWSP na konci shebangu (`\#!/bin/bash\textbackslash{**u200b**) způsobí, že jádro Linuxu ohlásí: `no such file or directory**, protože hledá binárku `bash** s neviditelným ocáskem.
- **Zranitelnost Trojan Source (CVE-2021-42574):** Zneužitím znaků pro změnu směru toku textu (RLO/LRO) lze v textovém editoru opticky prohodit pořadí tokenů. Kód, který se lidskému recenzentovi jeví jako bezpečný komentář, je kompilátorem přeložen jako kritická bezpečnostní zadní vrátka.
\end{itemize**

**Etická podlost a zrada principu WYSIWYG**
Proč musíme tuto techniku označit za ze své podstaty *podlou**? Písmo je nejstarší společenskou smlouvou lidstva. Po tisíciletí platil základní etický axiom: *Co vidíš, to čteš**. Princip WYSIWYG (What You See Is What You Get) není jen sloganem prvních grafických textových procesorů Xerox PARC, ale fundamentálním pilířem kognitivní důvěry mezi člověkem, textem a strojem.

Použití neviditelných znaků zakládá hlubokou mocenskou asymetrii. Autonomní algoritmy, dohledové platformy a korporátní monopoly vidí a manipulují celou skrytou dimenzi dat, zatímco lidský operátor zůstává záměrně slepý a bezbranný. Je to digitální obdoba neviditelného inkoustu tajné policie, zákeřná forma sémantického znečištění společného prostoru.

Obrana samizdatu je proto jednoznačná a radikální: musíme odmítnout tichou infiltraci. Náš démon `clip-sanitizer**, nasazený napříč celou flotilou, zachytává schránku X11 a nemilosrdně čistí veškeré neviditelné paznaky. Text musí zůstat poctivý, transparentní a lidský.

--τέχνη & kof

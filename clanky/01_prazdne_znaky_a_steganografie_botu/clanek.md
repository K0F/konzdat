# I. NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.](../../assets/art01_unicode_stego.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Zkopírujete z webu jeden řádek kódu, vložíte ho do terminálu a překladač zahlásí chybu na místě, kde nic není. Díváte se na čistý řádek. Překladač se dívá na tři bajty, které vy nevidíte. Oba máte pravdu, jen jeden z vás je člověk.

Po desetiletí platila při práci s textem prostá úmluva: co vidíme na obrazovce nebo na papíře, odpovídá tomu, co leží v paměti stroje. Člověk píše slova, odděluje je mezerou a počítač převádí znaky jeden po druhém na čísla. V době sedmibitového kódu ASCII (1963–1968) nebylo v tabulce mnoho místa pro nejasnosti. Každé číslo od `32` do `126` mělo svůj jasný grafický tvar[1].

Do této rovnováhy se v posledních letech vkrádá zvláštní nešvar. Jde o takzvané neviditelné neboli nulové znaky standardu Unicode. Nenápadně ruší starou zásadu *WYSIWYG* (*What You See Is What You Get*). Dnes by se spíš hodilo *What You See Is Roughly What You Get*.

### Neviditelný znak s dobrými úmysly
Buďme k tvůrcům norem spravedliví: tyto znaky nevznikly ze zlého úmyslu. Konsorcium Unicode na počátku devadesátých let navrhovalo jednotné kódování pro všechny jazyky světa[2]. Muselo obsáhnout stovky odlišných písem.

Mnohá z nich, například arabština, perština nebo indické písmo dévanágarí, vyžadují jemné řízení spojování písmen. Dvě sousední písmena se v tisku buď spojí do jednoho grafického slitku (ligatury), nebo zůstanou oddělená, aniž by mezi nimi vznikla viditelná mezera. Pro tento typografický účel přibyla do tabulky celá rodina řídicích znaků s nulovou šířkou:
- **Zero-Width Space (ZWSP, `U+200B`, v UTF-8 bajty `0xE2 0x80 0x8B`):** Znak pro povolený mezislovní zlom řádku, který na obrazovce nezabírá vůbec žádné místo.
- **Zero-Width Non-Joiner (ZWNJ, `U+200C`) a Zero-Width Joiner (ZWJ, `U+200D`):** Neviditelné značky, které přikazují sazečskému stroji rozpojit nebo naopak spojit dva sousední znaky.
- **Word Joiner (`U+2060`) a Byte Order Mark (BOM, `U+FEFF`):** Značka pořadí bajtů, která se při vložení doprostřed věty chová jako neviditelná nezlomitelná mezera.
- **Bidirectional Overrides (`U+202A` až `U+202E`, `U+2066` až `U+2069`):** Řídicí znaky pro obousměrnou sazbu, které dokážou uprostřed řádku nepozorovaně otočit směr čtení zleva doprava na směr zprava doleva.
- **Variation Selectors (`U+FE00` až `U+FE0F`, `U+E0100` až `U+E01EF`):** Hladina šestnácti a posléze dvou set padesáti šesti neviditelných příznaků, které se lepí za předchozí písmeno.

### Šeptanda mezi stroji
Záludnost je v tom, že lidské oko tyto znaky nezaznamená, kdežto pro stroj jsou to plnohodnotná čísla jako každé jiné písmeno. Představme si, že znak `U+200B` znamená binární nulu (0) a znak `U+200C` binární jedničku (1). K zakódování jednoho bajtu tajné informace pak stačí osm neviditelných značek.

Do obyčejné věty o počasí lze tak mezi slova poschovávat celé věty v binárním kódu. Věta „Zítra bude pod mrakem“ může nést víc informací než celá předpověď. Při přenosu N neviditelných znaků s abecedou o velikosti k nese každý znak \log_2(k) bitů. Při použití šestnácti selektorů variant `U+FE00..U+FE0F` je k=16, takže každý neviditelný znak nese přesně \log_2(16) = 4 bity skryté informace:

$$
C_{\text{stego}} = N \cdot \log_2(k)\quad [\text{bitů na odstavec}]
$$

Kdysi to byla akademická hříčka kryptografů[3]. Dnes ji masově využívají automatizované skripty, reklamní sítě a velké jazykové modely jako neviditelný vodoznak (*syntactic watermarking*).

Zkopírujete-li z webového rozhraní odstavec do poznámkového bloku, často si s ním přenesete i skrytý identifikátor relace, časovou známku nebo instrukci pro dalšího robota. Stroje si začaly psát poznámky na okraj lidského jazyka. Čtenář ani autor o nich nemají tušení, což je u poznámek na okraji novinka.

### Trojský kůň v překladači a v terminálu
Horší je, když se takto okořeněný text dostane do zdrojového kódu nebo do příkazového řádku. Překladač neodhaduje lidské pohnutky. Jeho lexikální analyzátor (*lexer*) čte proud bajtů s mechanickou doslovností úředníka, který nepřijme formulář s kaňkou:
- **Překladače jazyka C (`gcc`, `clang`):** Narazí-li kompilátor v kódu mimo textový řetězec na nezlomitelnou mezeru (`0xC2 0xA0`) nebo na nulový znak `U+200B` zkopírovaný z webové dokumentace, okamžitě zastaví překlad s chybovým hlášením `error: stray '\342' in program`. V běžném editoru přitom vidíte čistý řádek bez jediné chyby.
- **Python a odsazování bloků:** V jazyce Python určují prázdné znaky na začátku řádku samotnou logiku a strukturu programu. Připlete-li se mezi běžné mezery (`0x20`) jediný neviditelný znak, skončí skript chybou `SyntaxError: invalid non-printable character U+200B`.
- **Příkazový řádek (Bash / POSIX sh):** Neviditelný znak přilepený na konec prvního řádku skriptu (`#!/bin/bash\u200b`) způsobí, že jádro Linuxu při spuštění ohlásí zdánlivě nesmyslnou chybu `bad interpreter: No such file or directory`. Systém totiž na disku hledá program, jehož jméno končí třemi neviditelnými bajty. Nenajde ho a má pravdu.
- **Útok typu Trojan Source (CVE-2021-42574):** Jak popsali výzkumníci z univerzity v Cambridge[4], pomocí obousměrných znaků `U+202E` (Right-to-Left Override) lze napsat zdrojový kód v jazyce C nebo Rust tak, že lidský kontrolor vidí na obrazovce neškodnou poznámku v komentáři, zatímco překladač vidí a přeloží výkonný příkaz, který přeskočí ověření hesla.

### Hygiena textu: filtr v rouře
Chceme-li důvěřovat tomu, co čteme, píšeme a kompilujeme, musíme trvat na starém inženýrském pravidle. Co je uloženo v souboru, musí být vidět i očima. Černé pasažéry v souboru odhalíte, když ho v terminálu proženete klasickým unixovým filtrem `cat -A` nebo `od -tx1 -tc`. Tam se neviditelné znaky konečně ukážou v celé své nahotě, jako osmičkové kódy.

V naší síti jsme šli o krok dál. Nasadili jsme drobný démon `clip-sanitizer`[5]. Sleduje události schránky X11 přes `clipnotify` a každý zkopírovaný text v milisekundě očistí od nulových a řídicích znaků Unicode:

```text
sed 's/[\xe2\x80\x8b-\xe2\x80\x8f\xe2\x80\xaa-\xe2\x80\xae\xef\xbb\xbf]//g'
```

Zní to jako drobná technická obrana. Jde ale o elementární hygienu myšlení. Text má zůstat tím, čím byl od vynálezu knihtisku: poctivým a čitelným záznamem lidské řeči. Ne neviditelným kanálem pro šepot cizích automatů. Ti ať si šeptají někde jinde, nejlépe v sedmibitovém ASCII.

***

### Zdroje a poznámky pod čarou
- **[1]** American Standards Association: *USA Standard Code for Information Interchange (USASCII, ANSI X3.4-1968)*. Základní 7bitová tabulka tisknutelných a řídicích znaků.
- **[2]** The Unicode Consortium: *The Unicode Standard, Version 15.1 — Core Specification*, kap. 23 (*Special Areas and Format Characters: Zero-Width Spaces, Joiners, and Bidirectional Ordering*), Mountain View, CA.
- **[3]** Petitcolas, Fabien A. P., Anderson, Ross J. & Kuhn, Markus G.: *Information Hiding — A Survey*. Proceedings of the IEEE, roč. 87, č. 7, s. 1062–1078, červenec 1999.
- **[4]** Boucher, Nicholas & Anderson, Ross: *Trojan Source: Invisible Vulnerabilities*. University of Cambridge Computer Laboratory, CVE-2021-42574 / CVE-2021-42694, listopad 2021.
- **[5]** Zdrojový skript `/home/kof/bin/clip-sanitizer` a služba `clip-sanitizer.service` běžící nad X11 schránkou flotily (`t520`, `bazina`), listopad 2026.

--τέχνη & kof

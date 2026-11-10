# I. NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.](../../assets/art01_unicode_stego.png)

Výchozím bodem při práci s jakýmkoli textem na počítači byla po dlouhá desetiletí prostá úmluva: to, co vidíme na obrazovce, odpovídá tomu, co je uloženo v paměti stroje. Člověk píše slova, odděluje je mezerou a stroj tyto znaky jeden po druhém převádí do číselných hodnot. V poslední době se však do této zdánlivě samozřejmé rovnováhy vkrádá zvláštní nešvar, který stojí za pozornější prozkoumání. Jde o takzvané neviditelné neboli nulové znaky standardu Unicode.

### K čemu slouží neviditelný znak?
Abychom byli spravedliví, tyto znaky nevznikly se zlým úmyslem. Standard Unicode musel obsáhnout stovky světových písem, z nichž mnohá — například arabština nebo indická písma — vyžadují jemné řízení toho, zda se dvě sousední písmena v tisku spojí do slitku, nebo zůstanou oddělená, aniž by mezi nimi vznikla viditelná mezera. Za tímto účelem byly zavedeny řídicí znaky s nulovou šířkou:
- **Zero-Width Space (U+200B, v UTF-8 bajty `0xE2 0x80 0x8B`):** Znak pro mezislovní předěl, který na obrazovce nezabírá vůbec žádné místo.
- **Zero-Width Non-Joiner (U+200C) a Joiner (U+200D):** Znaky řídící spojování sousedních glyfů.
- **Byte Order Mark (U+FEFF):** Značka pořadí bajtů, která se uprostřed věty chová jako neviditelná pevná mezera.
- **Bidi Overrides (U+202E, U+202D):** Znaky, které dokážou uprostřed řádku otočit směr čtení zleva doprava na směr zprava doleva.

### Když si stroje šeptají za zády čtenáře
Vtip — a zároveň jistá záludnost — spočívá v tom, že zatímco lidské oko tyto znaky v textu vůbec nezaznamená, pro stroj jsou to plnohodnotné číselné hodnoty jako každé jiné písmeno. Zkusíme-li si představit, že znak `U+200B` znamená nulu a znak `U+200C` jedničku, zjistíme, že do úplně obyčejné věty o počasí lze mezi jednotlivá slova poschovávat celé věty v binárním kódu.

To, co dříve bývalo hříčkou kryptografů, dnes běžně využívají automatizované skripty a velké jazykové modely jako neviditelný vodoznak (*watermarking*). Zkopírujete-li si z webu odstavec textu, často si s ním do svého souboru přenesete i skrytý otisk, podle něhož lze zpětně vysledovat, odkud text pochází a kdo jej vygeneroval.

### Zmatek v překladačích a příkazové řádce
Ještě nepříjemnější situace nastává, když takový text vložíme do zdrojového kódu programu. Počítačový překladač totiž není navržen k tomu, aby odhadoval, co jsme měli na mysli; čte bajt po bajtu s naprostou doslovností:
- **Překladače jazyka C (`gcc`, `clang`):** Narazí-li kompilátor v kódu na nezlomitelnou mezeru (`0xC2 0xA0`) nebo nulový znak zkopírovaný z prohlížeče, zastaví se s hlášením `error: stray '\302' in program`. Na obrazovce přitom vidíte zcela čistý řádek bez jediné chyby.
- **Python a odsazování bloků:** V jazyce Python určují mezery na začátku řádku samotnou logiku programu. Připlete-li se mezi běžné mezery (`0x20`) jediný neviditelný znak, program skončí chybou `SyntaxError: invalid non-printable character U+200B` a začátečník i zkušený programátor nad tím může strávit dlouhé minuty marného hledání.
- **Příkazový řádek (Bash):** Neviditelný znak na konci prvního řádku skriptu (`#!/bin/bash\u200b`) způsobí, že operační systém ohlásí `no such file or directory`. Hledá totiž program jménem `bash` s neviditelným znakem na konci.

### Návrat k poctivému textu
Chceme-li si zachovat důvěru v to, co čteme a píšeme, musíme trvat na starém dobrém pravidle: co je v souboru, má být vidět i očima. V naší síti jsme si proto napsali drobný nástroj `clip-sanitizer`, který při kopírování textu přes schránku všechny tyto skryté značky tiše odstraní. Text tak zůstává tím, čím má být — poctivým prostředkem dorozumění mezi lidmi i se strojem.

--τέχνη & kof

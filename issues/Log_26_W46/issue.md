# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W46 (2026)
### O ZTRACENÉM ČASE, ATOMECH SÍTĚ A MATICÍCH SMLUV // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W46 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 332. SYNODICKÁ LUNACE | 🌒 Dorůstající srpek (Waxing Crescent ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako věcná kronika naší dílny na periferii Vinohrad, lokální sítě a společné práce. Hovoříme-li o stroji, míníme tím otevřenou soustavu, jejíž vnitřní chod si dokážeme ověřit, opravit a trpělivě předat dál. Číslo Log_26_W46 přináší šestnáct samostatných textů — od filtrování neviditelných znaků Unicode ve schránce a historie veřejnoprávních vysílačů, přes rekonstrukci rodinné kuchařky v Pascalu a ranní měření kmitočtu 50Hz sítě, až po jednoduchou statistiku Markovových řetězců, rozbor smluv reklamních aukcí, noční záchranu dat ze starého počítače Dell a rozbor konfigurační složitosti mezi třemi uzly flotily. Vědomosti nesmí být privatizovány.

— Redakce The Observatoř Konzdat.

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W46

> Soubor 8 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT I] NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*

![Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.](../../../../assets/art01_unicode_stego.png)
*Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.*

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

---

### [TRAKTÁT III] MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA
> *Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)*

![Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).](../../../../assets/ce_logo_mono.png)
*Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).*

Aniž bychom si to v každodenním provozu plně uvědomovali, naše současná kultura i způsob, jakým přemýšlíme, jsou formovány technickými nástroji daleko více, než je na první pohled zřejmé. Většinu programů a zařízení jsme si zvykli pouze pasivně přijímat jako hotové krabičky. Přijmeme-li však roli pouhého spotřebitele, přijímáme s ní nevědomky i zájmy a omezení toho, kdo daný přístroj zkonstruoval.

Právě z této úvahy vzešla v říjnu roku 2011 v berlínském ateliéru *Weise7* práce trojice tvůrců — Juliana Olivera, Gordana Savičiće a Danji Vasilieva — nazvaná *The Critical Engineering Manifesto* (Manifest kritického inženýrství). Protože tento krátký text přesně vystihuje i ducha naší práce v Observatoři, uvádím zde jeho úplný český překlad:
- Kritický inženýr považuje inženýrství za nejvlivnější jazyk naší doby, jenž utváří způsob, jakým se pohybujeme, komunikujeme a přemýšlíme. Prací kritického inženýra je tento jazyk studovat a využívat tak, aby odhaloval jeho dopady.
- Kritický inženýr považuje každou technologii, na které je člověk závislý, za výzvu a zároveň hrozbu. Čím větší je závislost na určité technologii, tím větší je potřeba zkoumat a odhalovat její vnitřní fungování — bez ohledu na to, komu patří nebo jaké zákony ji chrání.
- Kritický inženýr zvyšuje povědomí o tom, že s každým technologickým pokrokem přichází výzva pro naši technickou a politickou gramotnost.
- Kritický inženýr dekonstruuje a podněcuje podezření vůči bohatým uživatelským prožitkům.
- Kritický inženýr vidí skrze iluzi uživatelské přívětivosti až k formám nesvobodného vlivu a závislosti.
- Kritický inženýr ví, že každé inženýrské dílo v sobě nese světonázor svého tvůrce.
- Kritický inženýr nepřijímá přirozenost technologií jako hotovou věc; chápe je jako pole neustálých společenských a politických vyjednávání.
- Kritický inženýr sleduje vývoj technologií z historického pohledu, aby pochopil, jak dnešní omezení vyrůstají z dřívějších rozhodnutí.
- Kritický inženýr si je vědom, že psaný kód přesahuje do společenské a psychologické roviny a upravuje vztahy mezi lidmi a stroji.
- Kritický inženýr považuje exploit — tedy využití nečekané chyby v systému — za nejžádanější formu odhalení.
- Kritický inženýr považuje neochvějnou důvěru v technologii za slabost, kterou je třeba podrobit zkoušce.

### Empirická práce na hraně zákona
Za povšimnutí zde stojí zejména desátý bod: práce s chybou a přímým zásahem do sítě. Když skupina v berlínském Neuköllnu na adrese Weisestraße 7 pracovala, nestavěla neškodné galerijní objekty. Jejich přístroj *PRISM: The Beacon Frame* v roce 2013 na festivalu Transmediale přímo v sále zachytával rádiový provoz mobilních telefonů, aby návštěvníkům na vlastní oči ukázal, jak fungují státní odposlechy. Reakce na sebe nenechala dlouho čekat — spolková kriminální policie (BKA) tehdy autorům pohrozila okamžitým zabavením techniky a trestním stíháním.

I po rozchodu původního berlínského ateliéru v těchto přístupech všichni tři autoři pokračují — ať už jde o klimatické a síťové simulace Juliana Olivera, výzkum na univerzitě v Salzburgu u Gordana Savičiće, nebo rozbory síťové infrastruktury Danji Vasilieva. Jejich práce nám připomíná jednoduchou věc: chceme-li si v dnešním světě udržet určitý stupeň svobody, nesmíme se bát otevřít kryt stroje a podívat se, kam skutečně vedou jeho dráty.

--τέχνη & kof

---

### [TRAKTÁT VII] BOB DYLAN U PAPEŽE LVA XIV. VE VATIKÁNU (LISTOPAD 2026): DVA MUŽI ZE STŘEDOZÁPADU, ČERNÁ KAPUCE A STÍN BOLOGNĚ 1997
> *Soukromá audience v Apoštolském paláci 4. listopadu 2026, růženec za Letopisy, protijaderný citát „Go Away You Bomb“ a devětadvacetiletý oblouk od Jana Pavla II.*

![Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec).](../../../../assets/art07_bologna_1997.png)
*Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec).*

Ve středu 4. listopadu 2026 se v římském Apoštolském paláci odehrálo krátké setkání, jehož fotografie stojí za pozornější pohled. Pětaosmdesátiletý americký písničkář Bob Dylan si uprostřed italské části svého koncertního turné odskočil do Vatikánu, aby se v knihovně paláce soukromě setkal se současným papežem **Lvem XIV.** (vlastním jménem Robert Francis Prevost, který byl zvolen 8. května 2025 po odchodu papeže Františka jako vůbec první americký papež v dějinách).

### Černá kapuce a bílá klerika
Podíváme-li se na snímek z tohoto setkání, zaujme nás nejprve jeho naprostá neokázalost. Proti papeži Lvu XIV. v tradiční bílé klerice stojí Bob Dylan v dlouhém černém kabátě, černých rukavicích a černé mikině s kapucí vytaženou vysoko na hlavu. Nevypadá jako slavná hudební hvězda na státní návštěvě, ale spíše jako starý potulný mnich nebo železniční tulák z balad třicátých let, který se zastavil na kus řeči.

Za tímto obrazem se přitom skrývá docela prostá lidská blízkost. Proti sobě zde stáli dva muži z amerického Středozápadu, kteří dostali při narození totéž křestní jméno: **Robert Allen Zimmerman** z hornického městečka Hibbing v Minnesotě a **Robert Francis Prevost** z dělnického předměstí Chicaga v Illinois, augustiniánský řeholník, jenž strávil dlouhá léta jako misionář v Peru.

### Růženec, Letopisy a zapomenutá píseň z roku 1963
Setkání, které pomohl domluvit vatikánský teolog P. Antonio Spadaro, doprovodila tichá výměna darů. Papež Lev XIV. předal Dylanovi požehnaný růženec, zatímco Dylan věnoval papeži výtisk své vzpomínkové knihy *Chronicles: Volume One* (*Letopisy*).

Zajímavá je ale především nit, která oba muže propojila již o několik měsíců dříve. V červenci 2026 totiž papež Lev XIV. v předmluvě k vatikánské knize o míru citoval verše z Dylanova nevydaného protijaderného textu z roku 1963 *„Go Away You Bomb“* (*„Nenávidím bombu, která ničí lidstvo, nenávidím všechnu tu zvrácenou šílenost...“*):

> *„I hate a bomb that destroys humanity, I hate all this twisted insanity... Go away you bomb, dissolve in the rain!“*

Je v tom kus tiché poezie dějin: text, který dvaadvacetiletý písničkář načrtl v roce 1963 na papír pro folkloristku Izzy Youngovou v newyorském Greenwich Village, se po třiašedesáti letech vrací v textu římského biskupa.

### Oblouk devětadvaceti let: od Bologně 1997 k listopadu 2026
Tato listopadová návštěva zároveň uzavírá oblouk, který začal před devětadvaceti lety. Když Dylan 27. září 1997 vystoupil na eucharistickém kongresu v Bologni před Janem Pavlem II. a třemi sty tisíci mladých lidí, zahrál tehdy *Knockin' on Heaven's Door* a *A Hard Rain's A-Gonna Fall*. Jan Pavel II. tehdy ve svém kázání odpověděl na *Blowin' in the Wind* myšlenkou, že odpověď skutečně vane ve větru — ale v dechu Ducha svatého. Tehdejší kardinál Joseph Ratzinger naproti tomu ve svých pamětech neskrýval pochybnosti, zda má „prorok pop-kultury“ na takovém shromáždění vůbec vystupovat.

V listopadu 2026 už o žádném sporu nebylo slyšet. Dva stárnoucí krajané ze Středozápadu si v tichu knihovny podali ruce — jako by chtěli připomenout, že dobrá píseň a tichá modlitba mají k sobě mnohem blíže, než se zvenčí zdá.

--τέχνη & kof

---

### [TRAKTÁT IX] KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.](../../../../assets/plate_kucharka_kamila.png)
*Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.*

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
V duchu naší offline-first doktríny jsme obě větve paměti sjednotili do moderního zdrojového kódu `kucharka.pas`, zkompilovaného pomocí Free Pascalu (`fpc -O2`) do binárky `kucharka` a nasazeného i na webu `pešek.com/kucharka/`.

Program v terminálu spojuje:
- **Plné recepty z ručního sešitu Kamily Peškové** s gramážemi a postupy: Zavářená kmínová polévka pro dva, Dělové koule, Vosí hnízda s rumovým krémem, Kočičí oči s rybízovou marmeládou, Kuře na česneku a slanině, Sváteční taštičky s vepřovým masem, Zapečené fleky se špenátem a Kuřecí srdíčka na smetaně s rýží.
- **Algoritmus Vařit podle surovin:** Interaktivní dotaz na zásoby ve špajzu s okamžitým vyčíslením shody ingrediencí.
- **Doporučení Dávno nevařeno a Železnou statistiku oblíbených jídel.**

Software dokazuje, že rodinné programátorské řemeslo nevzniklo ve vzduchoprázdnu korporací, nýbrž u teplého sporáku v Dejvicích a Bohnicích, z lásky k lidem a dobrému jídlu.

--τέχνη & kof

---

### [TRAKTÁT XII] SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál*

![Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.](../../../../assets/art12_grid50_rano_waveform.png)
*Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.*

Hlavní doménou programovacích prostředí, jako je *Processing* nebo *SuperCollider*, je schopnost vytvářet „živé“ programy — tedy programy běžící v reálném čase, které přímo reagují na své okolí. Stejně jako jsem v knize o *Processingu* používal výraz *syntetický obraz* pro obraz složený z logických prvků v čase, pracujeme v naší dílně na periferii Vinohrad se *syntetickým zvukem*, který v reálném čase převádí do slyšitelné podoby chvění elektrické sítě.

### Cívka u zdi místo ranního budíku
Spustíte-li brzy ráno kolem páté hodiny na starém ThinkPadu `t520` zvukový server `scsynth`, nepotřebujete k němu připojovat mikrofon. Jako čidlo nám slouží obyčejná induktivní cívka z vyřazeného telefonního relé, položená u zdi poblíž rozvodu 230 V. Program v reálném čase měří průchody nulou a s vysokou přesností sleduje, jak se síťová frekvence odchyluje od jmenovité hodnoty 50,000 Hz.

Samotnou frekvenci 50 Hz lidské ucho vnímá jen jako hluboké, jednotvárné bručení, na kterém nepoznáte změnu o několik setin hertzu. Vtip sonifikace spočívá v tom, že tuto nepatrnou odchylku Δ f = f - 50 Hz v programu zesílíme a navážeme na ni parametry zvukové syntézy.

### 1. Noční klid (03:30–04:45)
Mezi třetí a pátou hodinou ranní celé město spí. Těžké parní a vodní turbíny elektráren se otáčejí v klidné rovnováze a frekvence v celoevropské síti plave jen v úzkém rozmezí ± 10 mHz kolem padesáti hertzů. Ve sluchátkách je v tuto dobu slyšet klidný, čistý souzvuk s velmi pomalými zázněji, které připomínají pravidelný dech spícího člověka.

### 2. Ranní záběr města (05:15–06:00)
Kolem čtvrt na šest se však obraz začne proměňovat. V pekárnách se zapínají pece, v měnírnách Dopravního podniku naskakují napaječe pro první ranní tramvaje a v tisících kuchyní se současně rozsvěcují světla a varné konvice.

Tento náhlý odběr si bere energii přímo z setrvačnosti rotujících turbín v elektrárnách. Otáčky generátorů nepatrně klesnou a frekvence sítě se během několika minut propadne z 50,010 Hz k hodnotě 49,940 Hz. V našem programu se tato změna projeví ve třech krocích:
- **Zrychlení záznějů (heterodyn):** Rozdíl mezi pevným vnitřním kmitočtem 50,000 Hz a klesající frekvencí sítě zrychlí tepání zvuku na 6 až 8 pulzů za sekundu.
- **Otevření FM spektra:** Modulační index v *SuperCollideru* je navázán na druhou mocninu odchylky. Jak frekvence klesá, z čistého tónu začnou vystupovat vyšší harmonické složky a zvuk získá kovový, napjatý témbr.
- **Spodní rezonance:** Protože je odchylka záporná (Δ f < 0), otevře program dolní propust se saturací (`tanh`), takže v sluchátkách doslova cítíte, jak soustava zabrala do kopce.

O několik minut později naskočí do regulace přečerpávací elektrárny a frekvence se pomalu vrací zpět k 50,000 Hz. Zvuk se znovu uklidní. Poslouchat po ránu tento přímý přenos z elektrické zásuvky má zvláštní kouzlo: dříve než člověk otevře noviny nebo vyjde na ulici, slyší na vlastní uši, jak se celé město kolem něj probudilo do práce.

--τέχνη & kof

---

### [TRAKTÁT XIII] ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z dadaistického gagu stalo stomiliardové korporátní náboženství*

![Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.](../../../../assets/art13_markov_chain_matrix.png)
*Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.*

### I. NÁLEZ V ARCHIVU: JEDEN STISK KLÁVESY

Procházíme-li starší adresáře v našem *sketchbooku* z let 2014 až 2016, narazíme mezi tehdejšími experimenty v *Processingu* na drobný program nazvaný `MarkovSpeech.pde` (příbuzný skic `markovChainGenerator.pde` a `markovsTTS.pde`). Program má po spuštění jen černé okno, žluté neproporcionální písmo a krátký nadpis:

`ONE-BUTTON PRESIDENTIAL SPEECH [NEURAL LLM PRECURSOR]`

Ovládání je zredukováno na jedinou klávesu. Kdykoli stisknete mezerník, vypíše program do okna nový odstavec slavnostního projevu:

> „Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a práce. Pravda a láska musí zvítězit nad lží a nenávistí v této chvíli, kdy hospodářská síla a technologická tvořivost tvoří budoucnost...“

Čtete-li tyto věty nahlas, okamžitě v nich uslyšíte známou kadenci novoročních projevů z Pražského hradu — zvláštní směsici obratů T. G. Masaryka, Václava Havla, Václava Klause i Miloše Zemana. Věty mají správnou českou stavbu, přirozeně plynou a tváří se nesmírně závažně. Přitom v nich není vůbec žádná myšlenka.

### II. JAK FUNGUJE MARKOVŮV ŘETĚZEC

To, co na obrazovce působí jako státnická úvaha, řídí ve skutečnosti jeden z nejjednodušších statistických postupů vůbec. Když ruský matematik Andrej Andrejevič Markov v roce 1906 ručně počítal střídání samohlásek a souhlásek v Puškinově *Evženu Oněginovi*, popsal proces, v němž pravděpodobnost následujícího stavu závisí pouze na stavu právě probíhajícím, nikoli na celé předchozí historii:

$$
P(X_{t+1} = x \mid X_t = x_t, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t)
$$

Jednoduše řečeno, program si nejprve pomocí funkce `loadStrings()` načte textový soubor se starými projevy a rozebere jej na dvojice sousedních slov. Zjistí například, že po slově `historické` následuje v sedmdesáti procentech případů slovo `křižovatce` a ve třiceti procentech slovo `chvíli`.

Při generování pak stroj nedělá nic jiného, než že si u každého slova hodí pomyslnou kostkou a vybere jedno ze slov, která po něm v původních projevech nejčastěji následovala. Jak jsem psal už v úvodu příručky k *Processingu*: *stroj neví, co počítá, ale dokáže spočítat i to, co sami nevíte.*

### III. ČEMU JSME SE SMÁLI V ROCE 2014

Když jsme tento malý program před dvanácti lety pouštěli na dílnách na FAMU nebo večer s přáteli, pokaždé vyvolal upřímný smích. Za povšimnutí stojí, čemu jsme se tehdy vlastně smáli:
- **Ne chytrosti stroje, ale prázdnotě frází:** Vtip nespočíval v tom, že by náš čtyřicetiřádkový kód v *Processingu* začal myslet. Vtip spočíval v odhalení, jak strnulý a předvídatelný je jazyk oficiální politiky. Ukázalo se, že slavnostní projevy se točí v tak úzkém kruhu ustálených obratů, že je dokáže věrně napodobit i obyčejná tabulka pravděpodobností.
- **Dadaistická hříčka v kapse:** Vnímali jsme to jako přímé pokračování dadaistických básní Tristana Tzary tahajících výstřižky z klobouku nebo literárních dílen skupiny Oulipo. Nikoho v místnosti by tehdy nenapadlo hledat v takovém programu rozum nebo vědomí; byla to prostě názorná technická karikatura.

### IV. TÝŽ PRINCIP O DEKÁDU POZDĚJI

Podíváme-li se z této perspektivy na dnešní velké jazykové modely (LLM), zjistíme, že základní matematická kostra zůstala překvapivě podobná:

$$
w_{t+1} \sim \mathcal{P}(W \mid w_1, w_2, \dots, w_t)
$$

Rozdíl je v měřítku. Místo tabulky o rozměru 50 × 50 slov operují dnešní sítě s miliardami vah, místo jednoho souboru projevů zpracovaly většinu dostupných textů na internetu a místo jediného předchozího slova berou v úvahu dlouhé okno kontextu.

Jako pracovní nástroj pro hledání souvislostí nebo psaní kódu je to nepochybně užitečná věc. Přesto je dobré mít v paměti náš malý žlutý sketch z roku 2014. Připomíná nám totiž, že plynulá a gramaticky bezchybná věta ještě sama o sobě neznamená prožitou zkušenost — a že zaměňovat statistický odhad dalšího slova za lidské myšlení je omyl, před kterým nás nejlépe ochrání, když si takový malý generátor sami naprogramujeme.

--τέχνη & kof

---

### [TRAKTÁT XIV] 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá*

![Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.](../../../../assets/art14_tcf_consent_fanout.png)
*Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.*

Otevřete-li si dnes na telefonu nebo v prohlížeči téměř jakoukoli běžnou zpravodajskou stránku, vyskočí na vás dříve než samotný článek tabulka s otázkou na soukromí. Dole svítí výrazné, přátelsky zelené tlačítko *„Souhlasím a přijímám vše“*, zatímco možnost takový souhlas odmítnout bývá schovaná v nenápadném šedém odkazu vedoucím do spletité nabídky stovek zaškrtávacích políček.

Většina lidí nad tím v ranním spěchu mávne rukou a na zelené tlačítko klikne, aby už měla klid a mohla si přečíst text. Zkusme se ale podívat, co se v tom zlomku sekundy pod povrchem stránky skutečně odehraje.

### Co obsahuje řetězec TC String
Podíváme-li se na malé písmo v záložce „Naši partneři“, najdeme tam obvykle seznam čítající 148 až 890 různých technologických a reklamních společností po celém světě. Celý tento mechanismus běží na standardu nazvaném **TCF (Transparency and Consent Framework)**, který vyvinulo sdružení evropského reklamního průmyslu *IAB Europe*.

Kliknete-li na tlačítko „Přijímám vše“, vygeneruje skript ve vašem prohlížeči zakódovaný textový řetězec (*TC String*). Ten slouží jako digitální plná moc, která stovkám přihlášených firem potvrzuje, že mohou sledovat vaši polohu, typ zařízení, historii čtení a v reálném čase (během několika desítek milisekund při načítání stránky v systému *Real-Time Bidding*) dražit vaši pozornost.

### Právní i logický rozpor jednoho kliknutí
Ponecháme-li stranou samotnou technickou stránku věci, narazíme zde na pozoruhodný právní paradox. V běžném životě platí, že smlouva nebo souhlas vyžadují svobodnou a uvědomělou vůli. Kdyby před vás u vchodu do trafiky postavili stoh devíti set papírových smluv v angličtině a řekli vám, že bez jejich podpisu vám neprodají noviny, patrně byste se otočili na podpatku.

Na toto pokřivení původního smyslu ochrany osobních údajů (GDPR) již začal reagovat i Soudní dvůr Evropské unie (rozsudek ve věci *C-604/22 IAB Europe*) a evropské spotřebitelské organizace. Soud potvrdil jednoduchou věc: samotný identifikační řetězec souhlasu je osobním údajem a tvarování rozhraní tak, aby člověka únavou dotlačilo k souhlasu (*dark patterns*), odporuje zásadě svobodné volby.

### Jak číst web v klidu
Než se tyto spory promítnou do praxe, můžeme si jako uživatelé pomoci sami. Dobrý blokovač skriptů v prohlížeči (například otevřený *uBlock Origin* se zapnutými filtry proti obtěžujícím lištám), případně čtení webů přes prosté kanály *RSS* nebo textové protokoly nás této každodenní přetlačované se zeleným tlačítkem spolehlivě zbaví.

--τέχνη & kof

---

### [TRAKTÁT XVI] SLOŽITOST NA SERVERU MEZI TŘEMI UZLY: DRIFT KONFIGURACÍ, DEVĚT KOPIÍ JEDNOHO DOKUMENTU A POJISTKA V SSH
> *Proč se tři počítače rozejdou za jediný týden: mrtvé adresy v /etc/hosts, aliasy mířící na telefon, devět kopií AGENTS.md, broadcast do mrtvé sítě Zyxelů a hodiny, které přepíšou rozpracovanou práci*

![Obr. 16: Tři uzly flotily, jejich adresy, devět kopií jednoho dokumentu a tři místa, kde se konfigurace rozchází.](../../../../assets/art16_triple_node_config_drift.png)
*Obr. 16: Tři uzly flotily, jejich adresy, devět kopií jednoho dokumentu a tři místa, kde se konfigurace rozchází.*

Existuje zvláštní druh poruchy, který nezpůsobí žádný vir, žádný výpadek proudu ani žádná chyba v jádru systému. Způsobí ho něco mnohem tiššího: skutečnost, že si tři počítače v průběhu jednoho týdne řekly o světě tři mírně odlišné věci. Každý z nich měl pravdu podle svého vlastního souboru. Dohromady vytvořily zmatek, který vypadal jako záhada.

Tento text není o jednom konkrétním incidentu. Je o architektuře, kterou jsme si v naší dílně postavili sami, protože jsme chtěli mít všechno pod kontrolou a na žádném cizím cloudu. Ukazuje se však, že svoboda mít vlastní servery s sebou nese i povinnost mít vlastní kázeň. A kázeň se nepozná podle toho, jak hezky vypadá konfigurační soubor, ale podle toho, jak se zachová ve chvíli, kdy se tři kopie téhož textu rozejdou o tři týdny.

### Tři uzly a šest adres

Flotila, o níž je řeč, není datové centrum. Jsou to tři obyčejné stroje: pracovní stanice `t520` s drátovým rozhraním `enp0s25` a bezdrátovým `wlp3s0`, domácí server `bazina` a skříň `boxC`, která slouží jako úložiště, poštovní a webový uzel. K tomu telefon s Androidem, který se občas připojí přes USB nebo bezdrátově, a starý stroj `dell`, jenž po nedávné reinstalaci slouží jako čistý Debian.

Problém začíná už v samotném počtu adres. Jeden stroj jich má běžně víc než jednu: drátovou, bezdrátovou, adresu ve starším rozsahu `10.0.0.0/24` a případně tunel. Když se k tomu přidá jméno v souboru `/etc/hosts`, záznam v DHCP, položka v DNS a alias v `\textasciitilde/.ssh/config`, vznikne síť, v níž každý uzel zná několik pravd o tomtéž sousedovi. Stačí, aby jedna z nich zestárla, a příkaz, který ráno fungoval, večer zamíří jinam.

### 192.168.1.100: adresa, která patřila telefonu

Konkrétní podnět k tomuto textu byl banální. V souboru `/etc/hosts` na `bazině` i na `boxC` zůstal záznam, podle něhož je `t520` na adrese `192.168.1.100`. Jenže tuto adresu už dávno dostal telefon. Když jsme se tedy z jiného stroje přihlašovali na `t520`, ssh se ve skutečnosti dovolávalo na telefon, který na portu `22` nic nenabízel. Chybová hláška přitom nemluvila o špatné adrese. Mluvila o odmítnutém spojení, což je formulace, která člověka pošle hledat problém do firewallu, do sshd a do oprávnění, tedy všude jinde než do souboru, který měl pravdu naposledy před třemi týdny.

Náprava byla nakonec triviální: zapsat `192.168.1.103`, tedy skutečnou drátovou adresu `t520`, a původní soubory uložit pod příponou `.bak-20261111`. Záznam v `/etc/hosts` je přitom pozůstatek dobrého zvyku z doby, kdy sítě neměly DNS. Je to malý lokální telefonní seznam, který má přednost před vším ostatním. Právě proto je tak užitečný a právě proto tak nebezpečný, když zestárne.

### Aliasy pi, android a penguin: kdo kam doopravdy míří

Druhá vrstva zmatku žije v `\textasciitilde/.ssh/config`. Tam jsme měli aliasy, které vznikaly postupně podle toho, co bylo zrovna potřeba: `pi` pro malý jednodeskový počítač, `android` pro telefon, `penguin` pro starý stroj. V průběhu let se však změnily adresy i porty a aliasy zůstaly. Výsledkem bylo, že `ssh pi` nemířilo na Raspberry Pi, nýbrž na `boxC` na portu `2222`, a `ssh android` na adresu `192.168.1.100:8022`, tedy na telefon, který se mezitím přeinstaloval.

Reinstalace telefonu přinesla ještě jednu jemnou komplikaci. Změnil se nejen otisk hostitelského klíče, ale i identifikátor aplikace, pod nímž v systému běží ssh server: z původního čísla na `u0_a322`. Starý klíč v `known_hosts` pak vyvolával varování o možném útoku, i když šlo o totéž zařízení v novém kabátě. Všechny tři stanice jsme proto srovnali: klíč `t520` přibyl na `bazině`, klíč `boxC` na portu `2222` na všech uzlech a původní soubory `known_hosts` jsme zazálohovali. Není to vzrušující práce. Je to přesně ten druh práce, který nikdo neocení, dokud jednou nezachrání večer.

### Devět kopií jednoho dokumentu

Nejzajímavější část celé historie se netýká sítě, nýbrž textu. Doktrína flotily, soubor `AGENTS.md`, existovala ve třech kopiích na každém ze tří uzlů: v `\textasciitilde/src`, v `\textasciitilde/.agents` a v `\textasciitilde/.gemini`. Devět souborů, z nichž každý měl ambici být tím kanonickým. Když se do jednoho z nich přidala nová věta, zbylých osm o ní nevědělo. Rozdíly se hromadily tiše, protože nikdo neporovnává devět souborů ručně.

Řešení nebylo v novém nástroji, ale v jednoduchém pravidle: jeden kanonický text a všude jinde pouze odkaz nebo kontrolovaná kopie. Sjednotili jsme `AGENTS.md` na všech třech uzlech na obsah o velikosti `14228` bajtů s otiskem `ca8b65ba` a stejně tak `actors.md` na `9459d1ec`. Soubory v `\textasciitilde/.agents` jsou nyní čisté repozitáře na jednom revizním bodu. Není to dokonalé, ale je to měřitelné. A co je měřitelné, to lze ověřit.

### Broadcast do mrtvé sítě a pojistka v hostname

Synchronizační skript `sync-techne` měl jeden zlozvyk zděděný z doby, kdy flotila používala starou síť `10.0.0.0/24` postavenou na routeru Zyxel. Skript rozesílal změny na adresy `10.0.0.18`, `10.0.0.15` a `10.0.0.14`. Tyto adresy už neexistují. Broadcast tedy tiše selhával a my jsme měli dojem, že se konfigurace šíří, zatímco se nešířilo nic. Mrtvá adresa je horší než žádná adresa, protože vypadá jako práce, která proběhla.

Dnes skript míří přes aliasy v ssh config a před zápisem na vzdálený stroj ověřuje jeho `hostname`. Je to malá, ale podstatná pojistka: neposílej konfiguraci tam, kde si nejsi jistý, že je to skutečně ten stroj, kterého se to týká. V síti, kde se adresy mění a telefon dědí jména po serverech, je kontrola totožnosti levnější než důvěra.

### cp -f versus cp -uf: starší soubor, který přepíše novější

Další drobnost měla překvapivě velké následky. Kopírování přes `cp -f` přepisuje cílový soubor bez ohledu na to, který z nich je novější. Když se tedy omylem spustil starší skript, přepsal novější konfiguraci verzí, kterou měl v sobě. Náprava spočívala v přechodu na `cp -uf`, kde `-u` znamená *update*: kopíruj jen tehdy, je-li zdroj novější než cíl. Je to jedno písmeno v příkazu a zároveň celá filosofie. Synchronizace nemá být aktem víry, nýbrž rozhodnutím na základě časové známky.

### Syncthing, dnes done a hodiny, které mažou

Nejbolestivější zkušenost přišla ve chvíli, kdy se do hry vložil Syncthing. Ten drží soubory v souladu mezi uzly a dělá to dobře — možná až příliš dobře. Rozpracované poznámky v souboru `resume.md` nebyly v žádném commitu. V 18:24 proto Syncthing rozhodl, že novější verze je ta z druhého uzlu, a nepotvrzené úpravy přepsal. Nebyla to chyba programu. Byla to chyba našeho pracovního postupu, který spoléhal na to, že soubor na disku je totéž co soubor v historii.

Zároveň jsme zjistili, že nástroj `dnes done` ukládá do gitu pouze `journal.md`. Všechny ostatní editace zůstávají necommitnuté a jsou vydány na milost a nemilost synchronizaci. Řešením byl malý post-commit hook `dnes-konzdat-sync`, který při každém commitu v deníku znovu sestaví číslo Konzdatu, a pravidlo, že `resume.md` se přidává do indexu ručně. Zní to jako byrokracie. Ve skutečnosti je to jediná obrana proti tomu, aby hodiny na dvou strojích rozhodly o tom, která verze textu přežije.

### Malá matematika driftu

Složitost tohoto uspořádání lze zkusit vyjádřit i formálně. Máme-li N uzlů, z nichž každý drží K kopií dokumentu a každý je dosažitelný A adresami, vzniká přibližně

$$
S = N \cdot (K + A)
$$

nezávislých míst, kde se může stav rozejít. Pro naši flotilu N=3, K=3 (tři umístění dokumentu) a A=2 (drát a bezdrát), takže S = 3 \cdot (3+2) = 15 míst. Když k tomu připočteme ještě aliasy v ssh config a položky v `known_hosts`, dostaneme číslo, které roste rychleji, než jsme ochotni kontrolovat ručně.

Pravděpodobnost, že alespoň jedno z těchto míst zestárne během týdne, není malá. Označíme-li p pravděpodobnost, že konkrétní místo zůstane aktuální, a budeme-li je považovat za nezávislá, je pravděpodobnost, že celý systém zůstane v souladu, roven p^{S}. Pro S=15 a p=0{,}98 vychází přibližně 0{,}74. To znamená, že i při velmi slušné kázni se přibližně jednou za čtyři týdny někde rozejdeme. A to je přesně to, co jsme zažili.

### Poučení, které není o nástrojích

Nejde o to, že bychom měli přestat používat `/etc/hosts`, ssh aliasy nebo Syncthing. Všechny tyto nástroje jsou dobré a dělají přesně to, k čemu byly navrženy. Poučení je jinde: každý údaj, který existuje ve více kopiích, potřebuje buď jediný zdroj pravdy, nebo pravidelnou kontrolu, která kopie porovná. A každá automatická synchronizace potřebuje vědět, co je novější, protože jinak rozhoduje náhoda nebo hodiny.

V naší dílně jsme proto zavedli tři jednoduchá pravidla. Za prvé, kanonický text je jen jeden a ostatní jsou odvozené. Za druhé, každý zápis do vzdáleného stroje ověřuje jeho totožnost. Za třetí, co není v commitu, jako by neexistovalo. Nejsou to pravidla nijak půvabná. Ale jsou to pravidla, která lze zkontrolovat, a to je víc, než nabízí většina elegantních architektur.

Tři uzly mezi sebou budou mít vždycky o něco složitější vztah než jeden. Není to vada. Je to cena za to, že síť patří nám a ne nějaké firmě s cizím účtem. Platíme ji drobnou, pravidelnou prací: porovnat, ověřit, zapsat. A občas, když se tři kopie rozejdou, si sednout a říct si, která z nich má pravdu. Nejlepší je, když se to stane dřív, než se z toho stane záhada.

***

### Zdroje a poznámky pod čarou
- **[1]** OpenBSD Project: *ssh_config(5)* a *known_hosts(5)* — manuálové stránky OpenSSH, verze 10.0.
- **[2]** RFC 952 (1985) a RFC 1123 (1989): *DoD Internet Host Table Specification* a *Requirements for Internet Hosts*.
- **[3]** Syncthing Documentation: *Versioning, Conflicts and File Resolution*, syncthing.net.
- **[4]** Git Project: *githooks(5)* — `post-commit` a `pre-commit` hooks.
- **[5]** Beyer, Betsy; Jones, Chris; Petoff, Jennifer; Murphy, Niall Richard (eds.): *Site Reliability Engineering: How Google Runs Production Systems*. O'Reilly Media, 2016, kapitola o konfiguračním driftu a idempotenci.
- **[6]** Vlastní provozní protokoly flotily: `\textasciitilde/src/dnes/journal.md`, záznamy 2026-11-11 (18:13, 18:23, 18:32) a 2026-11-12 (11:52, 12:10, 12:30).

--τέχνη & kof

---

## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV
*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*

> *Zatím žádné vzkazy. Buďte první!*

*Máte vzkaz, reakci nebo hlášení z terénu? Napište do knihy návštěv na http://pešek.com/konzdat/#reakce (stačí vyřešit jednoduchou Web 1.0 captchu 3 + 4).*

## XIX. JAK NÁS NAJÍT // SPOJENÍ S DÍLNOU
**ŽÁDNÉ FORMULÁŘE // ŽÁDNÉ REKLAMY // ČISTÉ SPOJENÍ Z RUKY DO RUKY**

### POŠTOVNÍ SCHRÁNKA A DVEŘE
- **Souřadnice:** `Podkroví na periferii Vinohrad — zaklepejte třikrát na dřevěné dveře, když se svítí`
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
# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W46 (2026)
### O ZTRACENÉM ČASE, ATOMECH SÍTĚ A MATICÍCH SMLUV // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W46 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 2. MĚSÍČNÍ CYKLUS | 🌒 Dorůstající srpek (Waxing Crescent) |  ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako věcná kronika naší dílny na periferii Vinohrad, lokální sítě a společné práce. Hovoříme-li o stroji, míníme tím otevřenou soustavu, jejíž vnitřní chod si dokážeme ověřit, opravit a trpělivě předat dál. Číslo Log_26_W46 přináší patnáct samostatných textů — od filtrování neviditelných znaků Unicode ve schránce a historie veřejnoprávních vysílačů, přes rekonstrukci rodinné kuchařky v Pascalu a ranní měření kmitočtu 50Hz sítě, až po jednoduchou statistiku Markovových řetězců, rozbor smluv reklamních aukcí a noční záchranu dat ze starého počítače Dell. Vědomosti nesmí být privatizovány.

— Redakce The Observatoř Konzdat.

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W46

> Kompletní soubor patnácti samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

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

## HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ

### Kof // Podkroví na periferii Vinohrad // Čtyři obrazovky a kmitočet 50 Hz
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

V 5:15 ráno má město zvláštní zvuk. Než se probudí automobilová doprava a ulice zaplaví lidský hluk, slyšíte v činžáku jen jemné vibrace topných trubek a hluboké, těžké zaúpění transformátoru ve dvoře. To je moment, kdy se zapínají první pekárny na Vinohradech a topná tělesa v bytech.

Pustili jsme tento signál přes analogový pásmový filtr na Krásovce. Není to šum — je to hudba kolektivního těla. Město dýchá jako jediný obrovský organismus, a když se naučíte naslouchat jeho mikrozvukům, přestanete se v něm cítit sami.

### Matouš // Lampová garáž za tratí // Bunkr s osciloskopy pod Vítkovem
*Prostředí: Processing skica MarkovSpeech z roku 2014, lampový zesilovač Tesla, páječka a kalafuna*

Našli jsme ve starém archivu skicu One-Button Presidential Speech z roku 2014. Tehdy jsme se smáli tomu, jak naprosto stupidní Markovův řetězec dokáže generovat státnické projevy k nerozeznání od skutečných prezidentů. Stiskneš mezerník a vypadne pravda, láska, rozvaha a společenský smír.

A dnes? O dvanáct let později sedí korporátní svět na zadku před obřími jazykovými modely, které nedělají v principu nic jiného — jen mají větší matici a sežerou při tom celou elektrárnu. Je osvobozující vědět, že za tím vším pozlátkem není žádný duch v stroji, jen statistická kulička padající po hřebících.

### Jakub // Půdní retranslátor a kryptografická mansarda // Periferie Vinohrad
*Prostředí: Raspberry Pi boxC, lokální DNS sinkhole, analýza řetězců TC String z IAB TCF lišt*

Pustili jsme se do analýzy tzv. cookie lišt. Člověk klikne na 'Souhlasím se vším' a v tu ránu se jeho digitální stopa rozletí do aukčních systémů 148 reklamních zprostředkovatelů po celém světě v řádu milisekund. Řetězec TC String přenáší consent flags a profiluje každé vaše nadechnutí na síti.

Naše odpověď na boxC a celé flotile je jednoduchá: lokální DNS sinkhole, blokování trackerů na úrovni kernelu a podpora automatických signálů Global Privacy Control. Suverenita nezačíná podpisem petice, ale správně nastaveným firewallem na vlastním železe.

## REDAKČNÍ RADA // EDITORIAL BOARD
- **Kof** — *Podkroví na periferii Vinohrad, pájka, ThinkPad t520, SuperCollider DSP, poslech 50Hz sítě a fotokomora*
- **Pavel** — *Hluboký čas zemský, prvohorní Barrandien pod Prahou, lomy, sedimenty a trilobiti*
- **Bára** — *Půdní mikrobiologie, permakultura, temná komora, alchymie vývojek, byliny a ruční vazba*
- **Lucia** — *Akustická fenomenologie, hydrofony, radiofrekvenční smog, Punctum Krásovka a mikrozvuky*
- **Matouš** — *Analogová elektronika, bias tranzistorů, magnetofonové pásky Tesla, lampové obvody a pájedlo*
- **Jakub** — *Cypherpunk, malý web, offline repositáře, boxC Raspberry Pi, P2P sítě a kryptografické klíče*

## SÍŤ 36 STROMŮ OBSERVATOŘE (ACTORS.MD)
*Paritní architektura 36 fyzických a virtuálních telemetrických stromů sítě*

> **36 REFERENČNÍCH STROMŮ SÍTĚ: 01. Hollar (Praha 3) · 02. Soběslavská (boxC) · 03. Anežka (Staré Město) · 04. Berlin-Grid · 05. Milano-Optic · 06. Paris-Lux · 07. Stockholm-SVG · 08. London-NTP · 09. Seattle-C++ · 10. Austin-Chroma · 11. Montreal-Ndef · 12. SF-Firewall · 13. Boston-NURBS · 14. Chicago-Archive · 15. Vancouver-FFmpeg · 16. São Paulo-Noise · 17. Buenos Aires-Log · 18. Belo Horizonte-GCC · 19. Santiago-Seismic · 20. Montevideo-Zsh · 21. Tokio-DSP · 22. Shanghai-FFT · 23. Bengaluru-Lock · 24. Seoul-Buffer · 25. Dubai-Sync · 26. Kyoto-Shader · 27. Akkra-Solar · 28. Cairo-Protocol · 29. Johannesburg-Amp · 30. Melbourne-Audit · 31. Vítkov · 32. Stromovka · 33. Brdy · 34. Šumava · 35. Krkonoše · 36. Null-Zero (Root).**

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
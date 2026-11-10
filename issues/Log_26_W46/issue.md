# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W46 (2026)
### O ZTRACENÉM ČASE, ATOMECH SÍTĚ A MATICÍCH SMLUV // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W46 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 🌑 Nov (New Moon) | Phase: 0.0381 | Illumination: 1.4%        ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako věcná kronika naší dílny, lokální sítě a společné práce. Hovoříme-li o stroji, míníme tím otevřenou soustavu, jejíž vnitřní chod si dokážeme ověřit, opravit a trpělivě předat dál. Číslo Log_26_W46 přináší patnáct samostatných textů — od filtrování neviditelných znaků Unicode ve schránce a historie veřejnoprávních vysílačů, přes rekonstrukci rodinné kuchařky v Pascalu a ranní měření kmitočtu 50Hz sítě, až po jednoduchou statistiku Markovových řetězců, rozbor smluv reklamních aukcí a noční záchranu dat ze starého počítače Dell. Vědomosti nesmí být privatizovány.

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

### [TRAKTÁT II] STUDENTSKÉ ULICE, BITVA O VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE NEDĚLNÍ OBRAZOVKY
> *Kavčí hory a Národní třída v listopadu 2026, paměť let 1968 a 1989, setrvačnost aparátu ANO a televizní rituál u rodičů*

![Obr. 2: Vysílací věž na Kavčích horách vs. decentralizovaná P2P síťová topologie mladé generace (1968–1989–2026).](../../../../assets/art02_vysilace_timeline.png)
*Obr. 2: Vysílací věž na Kavčích horách vs. decentralizovaná P2P síťová topologie mladé generace (1968–1989–2026).*

Projdete-li se v těchto listopadových dnech podvečerní Prahou — kolem Národní třídy nebo vzhůru na Kavčí hory — narazíte na hloučky studentů s kartony od banánů popsanými tlustým černým fixem. Stojí v sychravém větru, pískají na píšťalky a připomínají vládním úředníkům, že veřejnoprávní rozhlas a televize nepatří žádné politické straně. Je to obraz, který se v českých dějinách vrací s téměř železnou pravidelností, a přesto má v roce 2026 zvláštní, trochu paradoxní příchuť.

### Kdo dnes stojí před vysílači
Snaha politického hnutí ANO a jeho spojenců dosadit do mediálních rad poslušné správce vyvolala odezvu především na vysokých a uměleckých školách. Vedle spolků jako *Díky, že můžem* a Studentské komory Rady vysokých škol se ozvaly senáty a studenti z DAMU, FAMU, UMPRUM, AVU i Filozofické fakulty a Fakulty sociálních věd UK. Přidali se dokumentaristé z FITESu, Syndikát novinářů a pražská nezávislá divadla.

Pro každého, kdo zná historii této země, je ten reflex srozumitelný. V srpnu 1968 se o svobodu bojovalo před rozhlasem na Vinohradské třídě, v listopadu 1989 se lámal režim ve chvíli, kdy technici a redaktoři na Kavčích horách odmítli číst oficiální svodky a pustili do éteru záběry z Národní třídy. V naší paměti je zkrátka hluboce zapsáno, že kdo drží v ruce vysílač, drží v ruce i výklad skutečnosti.

### Setrvačnost myšlení dvacátého století
Zde si ale musíme položit jednoduchou otázku: proč o tyto budovy dnes politici vůbec tak úporně usilují? Odpověď spočívá v setrvačnosti. Lidé, kteří dnes řídí velké politické aparáty, vyrostli ve dvacátém století. V jejich představách je televizní obrazovka v sedm hodin večer stále tím ústředním ohništěm, kolem něhož sedí celý národ a čeká, co se dozví.

U starší generace jejich voličů to do značné míry stále platí. Na druhou stranu u dvacetiletých studentů, kteří dnes mrznou s transparenty na Kavčích horách, je situace přesně opačná: téměř nikdo z nich klasickou lineární televizi doma nemá a ani ji nesleduje. Jejich informační svět běží po síti — v malých redakcích, podcastech, šifrovaných kanálech a komunitních fórech. Vtip spočívá v tom, že studenti na ulici vlastně nebrání své vlastní médium, ale svobodu úsudku svých rodičů a prarodičů.

### Nedělní odpoledne s ovladačem v igelitu
Tuto mezigenerační propast si člověk nejlépe uvědomí při nedělním obědě u rodičů. Byt voní vývarem a kávou v skleničce, na stole leží bábovka, ale v rohu pokoje běží naplno obrovská plochá televize. Dálkový ovladač je pečlivě zabalený v průhledném igelitovém sáčku, aby se neošoupala tlačítka, a hlasitost je vytočená vysoko nad běžný hovor.

Zkusíte-li uprostřed odpoledne vyprávět, na čem zrovna pracujete v dílně, otec zvedne ruku a řekne: *„Počkej chvíli, teď mluví premiér, musíme slyšet, co říkají.“* Sedíte pak v křesle, díváte se na žlutou lištu s nápisem o zdražení másla a dojde vám, že žádný politický boj o vysílače nenahradí obyčejný, trpělivý rozhovor u jednoho stolu — nejlépe ve chvíli, kdy se ten blikající stroj v rohu aspoň na hodinu vypne.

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

### [TRAKTÁT IV] ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A JEDENÁCTÝ ROK NEBEZPEČNÉ KNIHY
> *Kamera pro film Voda pro život ve Viole, Politika rozkladu na ČT a finální aktualizace Nebezpečné knihy Shaddacka a Klokánka*

![Obr. 4: 16mm filmová cívka a otevřený samizdatový svazek – jedenáctý rok příprav Nebezpečné knihy na serveru Eldar.cz.](../../../../assets/art04_eldar_topology.png)
*Obr. 4: 16mm filmová cívka a otevřený samizdatový svazek – jedenáctý rok příprav Nebezpečné knihy na serveru Eldar.cz.*

Když se dnes hovoří o internetu, většina lidí si představí několik obřích sociálních sítí a vyhledávačů. Zapomínáme přitom, že skutečná síť vznikala zdola — jako soustava malých, nezávislých serverů, které spravovali konkrétní lidé pro své přátele, divadelníky, básníky a kutily. Jedním z nejcennějších takových ostrovů v českém prostředí zůstává už od devadesátých let komunitní server `Eldar.cz`.

### Co dnes chystá Klokánek
Za chodem Eldaru stojí po desetiletí Petr „Klokánek“ — člověk, který v sobě spojuje trpělivost systémového správce s prací kameramana, fotografa a divadelního technika. Podíváme-li se na jeho současné zápisy, vidíme práci, která plynule přechází mezi péčí o linuxové servery a živou kulturou:
- **Divadlo Viola a film *Voda pro život*:** Klokánek se jako kameraman podílel na vzniku snímku *Voda pro život*, zachycujícího krajinu a přirozený koloběh vody, jehož projekce a setkání probíhají v komorním prostředí pražské Violy na Národní třídě.
- **Dokument *Politika rozkladu*:** Ve vysílání České televize se mezitím objevil dokumentární cyklus *Politika rozkladu*, zkoumající proměny společenské důvěry a veřejného prostoru, na jehož obrazové stránce se rovněž podílel.

### Jedenáctý rok Nebezpečné knihy
Pro čtenáře našeho samizdatu je však na serveru `Eldar.cz` patrně nejzajímavější nenápadný, leč vytrvalý projekt, který Klokánek připravuje společně s legendárním pražským chemikem a kyberpunkerem vystupujícím pod přezdívkou **Shaddack**: rukopis nazvaný prostě *Nebezpečná kniha*.

Kniha vzniká už jedenáctým rokem (2015–2026) a v těchto týdnech prochází závěrečnými úpravami před vydáním. Nejde o žádnou senzacechtivou příručku, ale o poctivý návrat k empirickému poznávání hmotného světa. V době, kdy se školní výuka chemie a fyziky ze strachu z předpisů zredukovala na sledování videí na tabletu, shrnuje *Nebezpečná kniha* klasické laboratorní postupy, pyrotechnické a elektrotechnické pokusy, práci se sklem, kovy i reálnými chemikáliemi.

Platí zde totéž, co u programování: žádná teorie nenahradí chvíli, kdy si člověk věc sám vyzkouší rukama, cítí pach síry nebo kalafuny z pájky a nese za svůj pokus vlastní odpovědnost. Že taková kniha vychází právě na nezávislém serveru Eldar, je vcelku logické — svobodné myšlení potřebuje svobodnou půdu.

--τέχνη & kof

---

### [TRAKTÁT V] PÁD BURZY V NEW YORKU: ŽIVÝ PŘENOS WALL STREET A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“
> *Krvavá čísla na NYSE po prohře Donalda Trumpa, kaskádový výprodej komodit a nezlomná realita lidské práce*

![Obr. 5: Kaskádový pád indexů S&P 500 a NASDAQ na Wall Street oproti stabilnímu 50,000 Hz tepu fyzické sítě a pekařské pece.](../../../../assets/art05_nyse_crash_chart.png)
*Obr. 5: Kaskádový pád indexů S&P 500 a NASDAQ na Wall Street oproti stabilnímu 50,000 Hz tepu fyzické sítě a pekařské pece.*

Sledujeme-li v těchto dnech grafy z newyorské burzy (NYSE), vidíme obraz, který finanční komentátoři rádi popisují dramatickými slovy. Po zprávách o volební prohře Donalda Trumpa a nejistotě kolem celních a daňových opatření zamířily křivky hlavních indexů prudce dolů. Během několika hodin se z tabulek vypařily stovky miliard dolarů účetní hodnoty.

### Pravidlo „Spekulanti budou spekulovat“
Pokusíme-li se na tento jev podívat s odstupem člověka, který pracuje se signály a zpětnou vazbou, zjistíme, že burzovní panika vlastně není žádnou záhadou. Dnešní finanční trhy již z velké části neobsluhují lidé, nýbrž vysokofrekvenční obchodní algoritmy (*High-Frequency Trading*). Tyto programy nečtou knihy a nepřemýšlejí o skutečné užitné hodnotě práce; sledují pouze okamžitou odchylku kurzu a rychlost změny v řádu milisekund.

Jakmile se v takovém systému objeví nečekaný politický podnět, spustí se jednoduchá kladná zpětná vazba: první automat prodá, čímž sníží cenu, na což druhá řada automatů okamžitě zareaguje dalším prodejem. Říkáme tomu prostou větou: *spekulanti budou spekulovat*. Stroj zde opět neví, co počítá — pouze s obrovskou rychlostí násobí nervozitu svých tvůrců.

### Dvě nesouměřitelné veličiny: burzovní index a 50 Hz
Pro názornost si můžeme vedle sebe položit dva grafy z téhož odpoledne. Na prvním grafu z Wall Street padají akcie o procenta během několika minut, jako by se svět ocitl na pokraji zániku. Na druhém grafu, který v týž okamžik vykresluje naše měřicí stanice v Praze na Žižkově, běží frekvence evropské elektrické sítě na hodnotě 50,004 Hz.

Rozdíl mezi těmito dvěma křivkami je poučný. Burzovní index je čistě dohodnutá abstrakce, která se může změnit jediným výrokem v televizi. Frekvence 50 Hz v zásuvce naproti tomu odráží skutečnou fyzikální práci: otáčky těžkých turbín, spotřebu soustruhů v dílnách, rozjezd tramvají a vyhřáté pece v pekárnách.

Když v New Yorku spadne graf, pec v pekárně na Seifertově ulici hřeje úplně stejně jako včera, kvásek v kádích dál pracuje a studený spoj na desce plošných spojů musíte stejně vzít do ruky a přepájet. Pamatovat na tento rozdíl mezi účetní iluzí a hmotnou prací je v dnešní době docela dobrý způsob, jak si zachovat klidnou mysl.

--τέχνη & kof

---

### [TRAKTÁT VI] SOUDNÍČKY A KURIOZITY TÝDNE: SLUŠNÍ ZLODĚJI VE VYŠKOVĚ A BIZAR ČESKÝCH ULIC
> *Když lupiči poděkují policejní hlídce za přednost na přechodu a další panoptikální střípky z městských svodek*

![Obr. 6: Noční přechod pro chodce ve Vyškově – slušní lupiči děkující neoznačené policejní hlídce za přednost.](../../../../assets/art06_soudnicky_vyskov.png)
*Obr. 6: Noční přechod pro chodce ve Vyškově – slušní lupiči děkující neoznačené policejní hlídce za přednost.*

Čtení technických zpráv a síťových protokolů je někdy dobré proložit pohledem do běžných městských svodek. Karel Čapek svého času v *Lidových novinách* s oblibou sbíral drobné soudničky a pouliční příhody, protože v nich bývá o povaze člověka řečeno více než v tlustých sociologických spisech. Uplynulý týden přinesl z Moravy i z Čech několik přesně takových momentů.

### Zdvořilost na přechodu ve Vyškově
Nejhezčí příhoda tohoto týdne se odehrála v noci ve Vyškově. Dva muži se tam vloupali do zaparkovaného auta, posbírali z něj nářadí a s plnou náručí lupu pospíchali pryč. Když dorazili k přechodu pro chodce, přijíždělo po silnici auto. Řidič před přechodem slušně přibrzdil a dal oběma chodcům přednost.

Oba muži byli natolik dobře vychovaní, že uprostřed přechodu zpomalili, otočili se k čelnímu sklu, uctivě smekli a zamávali řidiči na poděkování. Vtip spočíval v tom, že v zastaveném voze seděla policejní hlídka, která právě projížděla městem a podle popisu z vysílačky hledala pachatele čerstvé krádeže. Když policisté pod pouliční lampou uviděli v náručí zdvořilých chodců kradené vrtačky, stačilo jen otevřít dveře.

Je na tom něco odzbrojujícího: i člověk, který jde v noci krást, má v sobě z domova tak pevně vštípený návyk poděkovat na přechodu, že mu to v danou chvíli nedá.

### Dva další střípky z kraje
Podobně úsměvnou zprávu přinesli hasiči z Brněnska, které v noci přivolali k hořícímu kontejneru. Na místě našli podnapilého muže, jenž se snažil oheň uhasit tím, že do popelnice postupně naházel celý svůj čerstvý nákup včetně dvou bochníků chleba a sáčku brambor, načež hasičům s vážnou tváří vysvětloval, že kontejner zaútočil jako první.

A do třetice se na severu Čech podařilo muži přinést na policejní služebnu nalezenou peněženku s doklady — přičemž při sepisování protokolu o poctivém nálezu vyšlo najevo, že na samotného nálezce je již půl roku vydán celostátní příkaz k dodání do výkonu trestu.

Vedle světa chladných algoritmů, které se nikdy nespletou a nikdy neztratí hlavu, působí tato drobná lidská nešikovnost vlastně docela útěšně.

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

### [TRAKTÁT VIII] SLEVOVÝ KARTEL ŘETĚZCŮ: LIDL, ALBERT, PENNY A DIGITÁLNÍ KLECE APLIKACÍ
> *Algoritmická psychóza slevových letáků, umělé marže, sledování přes aplikace a obrana rodinným sešitem*

![Obr. 8: Třítýdenní kartelová rotace cen másla mezi řetězci Lidl, Albert a Penny Market a sledovací klec mobilních aplikací.](../../../../assets/art08_slevovy_kartel_graf.png)
*Obr. 8: Třítýdenní kartelová rotace cen másla mezi řetězci Lidl, Albert a Penny Market a sledovací klec mobilních aplikací.*

Zajdete-li dnes ráno pro chleba, máslo a mléko do kteréhokoli velkého obchodního řetězce — ať už se jmenuje Lidl, Albert nebo Penny — ocitnete se uvnitř zvláštního cenového představení. Kostka másla, která jeden týden stojí sedmdesát korun, se další týden pod červenou cedulí prodává za pětačtyřicet, aby se o týden později tatáž „sleva“ na haléř přesně přestěhovala do vedlejšího řetězce.

### Pilová vlna cen a iluze slevy
Vykreslíme-li si vývoj ceny základních potravin v čase do jednoduchého grafu, nedostaneme přímku ani plynulou křivku, ale pravidelnou pilovou vlnu. Princip této hry je přitom docela prostý. Obchodní řetězce nejprve na krátkou dobu vystřelí běžnou cenu vysoko nad skutečné výrobní náklady — často s marží přes sto procent. Z této uměle nastavené výšky pak spustí hlasitou slevovou akci o třicet či čtyřicet procent.

Zákazník má pocit, že výhodně ušetřil, ačkoli ve skutečnosti zaplatil přesně tolik, kolik by daná věc měla stát v běžném, klidném provozu. Výrobci a zemědělci jsou přitom tlačeni k nejnižším výkupním cenám a většina zisku končí v marži prostředníka.

### Sledovací aplikace místo věrnosti
V posledních letech přibyl k papírovým letákům ještě jeden nástroj: mobilní aplikace v telefonu. U pokladny dnes běžně vidíte dvojí cenovku — jednu přijatelnou pro majitele aplikace a druhou, citelně vyšší, pro člověka, který chce prostě zaplatit hotově a odejít.

Zde si musíme uvědomit, co se u pokladny vlastně směňuje. Ta zdánlivá sleva dvaceti korun na nákupu není darem; je to platba za to, že odevzdáte podrobný digitální záznam o svém životě. Stroj v databázi řetězce si spojí vaše telefonní číslo, bankovní kartu, přesný čas nákupu i složení vašeho košíku. Na základě těchto dat pak algoritmy nezkoumají, jak potraviny zlevnit, ale kam až lze cenu příště napnout, než zákazník přestane nakupovat.

### Jednoduchá obrana v domácnosti
Cesta ven z tohoto kolotoče nevyžaduje žádné složité opatření. Stačí nepoužívat sledovací aplikace u pokladny, platit tam, kde to jde, hotovostí a základní suroviny — brambory, mouku, vejce či pečivo — brát přímo od menších pekařů a pěstitelů v okolí. Stejně jako u softwaru zde platí, že nejzdravější vztah vzniká tehdy, když mezi člověkem a výsledkem práce stojí co nejméně zbytečných prostředníků.

--τέχνη & kof

---

### [TRAKTÁT IX] KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.](../../../../assets/plate_kucharka_kamila.png)
*Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.*

V polici nad pracovním stolem, hned vedle příruček k jazyku C a starých skicáků, leží ohmataný, ručně psaný sešit v pevných deskách. Na jeho stránkách se střídají dva rukopisy: pečlivé, kulaté písmo Heleny Heroutové a energické poznámky Kamily Peškové. Jsou tam zapsány recepty, které držely pohromadě rodinné neděle po celé generace — od poctivého vývaru až po kynuté buchty a bramborové placky.

Papír a inkoust mají své neopakovatelné kouzlo, ale v jedné věci jsou křehké: existují v jediném exempláři. Proto jsme se rozhodli tento rodinný sešit přepsat do podoby, které rozumí i stroj — a zvolili jsme k tomu jazyk *Free Pascal*.

### Proč zrovna Pascal?
Může se nabízet otázka, proč pro přepis kuchařky sahat po jazyce, který navrhl Niklaus Wirth v roce 1970. Odpověď je jednoduchá: málokterý programovací jazyk je tak blízko přirozenému řádu kuchařského předpisu. Každý dobrý recept má totiž nejprve přesný seznam surovin a nádobí (v Pascalu blok `var` a `const`) a teprve poté samotný pracovní postup od prvního kroku do konce (`begin ... end.`).

Pro ilustraci si uveďme, jak vypadá přepis přímo ze sešitu do zdrojového kódu `kucharka_heroutova_kamila.pas`:

```text
program KucharkaHeroutovaKamila;
{mode objfpc}{H+}

type
  TSurovina = record
    Nazev: string[48];
    Mnozstvi: string[24];
    Poznamka: string[64];
  end;

  TRecept = record
    Cislo: Integer;
    Nazev: string[80];
    Autorka: string[40];
    DobaMinut: Integer;
    Postup: string;
  end;

const
  PocetReceptu = 4;

var
  Seznam: array[1..PocetReceptu] of TRecept;
  i: Integer;

procedure NactiSesit;
begin
  with Seznam[1] do begin
    Cislo := 1;
    Nazev := 'Poctivy slepici vyvar s domacimi nudlemi';
    Autorka := 'Helena Heroutova';
    DobaMinut := 180;
    Postup := 'Slepici zalijeme studenou vodou, pridame korenovou ' +
              'zeleninu, cibuli ve slupce a cely pepr. Tahne se ' +
              'na kraji plotny tri hodiny, nesmi zprudka vrit.';
  end;

  with Seznam[2] do begin
    Cislo := 2;
    Nazev := 'Kynute buchty s tvarohem a povidly';
    Autorka := 'Kamila Peskova & Helena Heroutova';
    DobaMinut := 95;
    Postup := 'Z vlazneho mleka, drozdi a lzicic cukru nechame ' +
              'vzejit kvasek. Zadela se hladke testo, po vykynuti ' +
              'balime buchty a kazdou ze vsech stran potreme sadlem.';
  end;

  with Seznam[3] do begin
    Cislo := 3;
    Nazev := 'Zizkovska bramboracka s majorankou a houbami';
    Autorka := 'Kamila Peskova';
    DobaMinut := 45;
    Postup := 'Susene lesni houby namocime. Na sadle udelame ' +
              'tmavsi jizku, zalijeme vyvarem, pridame brambory, ' +
              'korenovou zeleninu a na zaver utreny cesnek s majorankou.';
  end;

  with Seznam[4] do begin
    Cislo := 4;
    Nazev := 'Bramborove lokse / placky na sucho na platne';
    Autorka := 'Helena Heroutova';
    DobaMinut := 40;
    Postup := 'Varene brambory ve slupce nastrouhame na jemno, ' +
              'zapracujeme polohrubou mouku a sul. Valime tenke ' +
              'placky, peceme na suchem litinovem talsi a mastime sadlem.';
  end;
end;

begin
  NactiSesit;
  WriteLn('=== RODINNY SESIT RECEPTU (HEROUTOVA & PESEK) ===');
  for i := 1 to PocetReceptu do
  begin
    WriteLn('[', Seznam[i].Cislo, '] ', Seznam[i].Nazev,
            ' (', Seznam[i].Autorka, ', ', Seznam[i].DobaMinut, ' min)');
    WriteLn('    ', Seznam[i].Postup);
    WriteLn;
  end;
end.
```

### Program, který nezestárne
Zkompilujeme-li tento soubor příkazem `fpc kucharka_heroutova_kamila.pas`, dostaneme malý, samostatný binární program bez jakýchkoli vnějších závislostí. Nepotřebuje internetové připojení, prohlížeč ani žádnou placenou službu. Poběží v terminálu dnes úplně stejně jako za třicet let — a spolu s ním zůstane zachována i přesná míra majoránky a sádla, kterou si zapsaly naše maminky a babičky.

--τέχνη & kof

---

### [TRAKTÁT X] CENY BENZÍNU: ROČNÍ GEOPOLITICKÁ KŘIVKA, BLÍZKÝ VÝCHOD A PREDIKCE PRO ROK 2027
> *Korelace cen Naturalu 95 s ropou Brent, ropovodem TAL-Plus a modelem zavedení emisních povolenek ETS 2*

![Obr. 10: Roční cenová křivka benzínu Natural 95 (2025–2026), náběh ropovodu TAL-Plus a predikce pásma ETS 2 pro rok 2027.](../../../../assets/art10_benzin_2026_2027_graf.png)
*Obr. 10: Roční cenová křivka benzínu Natural 95 (2025–2026), náběh ropovodu TAL-Plus a predikce pásma ETS 2 pro rok 2027.*

Když se člověk dívá na stojany čerpacích stanic za uplynulý rok (listopad 2025 až listopad 2026), vidí na první pohled zdánlivě náhodné kolísání mezi 34 a 39 korunami za litr Naturalu 95. Převedeme-li si ale tato čísla do roční časové řady a porovnáme-li je se světovou cenou ropy Brent a kurzem koruny, vystoupí před námi poměrně čitelná soustava několika spojených nádob.

### Co jsme naměřili v uplynulém roce
V zimních měsících přelomu let 2025 a 2026 se cena u českých stojanů držela v klidnějším pásmu kolem 34,80 až 35,50 Kč za litr. Na jaře a v létě 2026 následoval obvyklý sezónní nárůst spojený s vyšší poptávkou po pohonných hmotách a napětím v Rudém moři a Perském zálivu, kdy se průměrná cena přiblížila k hranici 38,90 Kč. Na podzim pak křivka opět mírně klesla k hodnotám kolem 35,60 Kč.

Za povšimnutí zde stojí zajímavá asymetrie, kterou zná každý řidič z vlastní zkušenosti: zdraží-li surová ropa na burze v Rotterdamu, projeví se to na českých stojanech během několika málo dnů. Když však cena ropy stejným tempem klesne, trvá návrat cen u čerpacích stanic celé týdny. Rafinérské a distribuční marže v tomto mezičase fungují jako jednosměrná západka.

### Technická změna: rozšíření ropovodu TAL-Plus
Z hlediska fyzické infrastruktury přinesl rok 2026 jednu podstatnou změnu: plný náběh rozšířeného alpského ropovodu **TAL-Plus** z italského přístavu Terst přes Alpy do střední Evropy. České rafinérie v Litvínově a Kralupech se tím po desetiletích definitivně odpoutaly od závislosti na východním ropovodu Družba. Ze strojařského a bezpečnostního pohledu jde o krok správným směrem, byť přepravní poplatky a přístavní logistika drží základní nákladovou hladinu o něco výše než v minulé dekádě.

### Výhled na rok 2027 a povolenky ETS 2
Pokusíme-li se odhadnout vývoj pro nadcházející rok 2027, musíme vedle ceny samotné suroviny započítat novou proměnnou: připravované rozšíření evropského systému emisních povolenek na silniční dopravu a vytápění budov (**EU ETS 2**).

Při uvažované ceně povolenky kolem 45 až 55 eur za tunu oxidu uhličitého vychází prostým výpočtem přímý dopad na jeden litr benzínu zhruba na 2,80 až 3,60 Kč (včetně DPH). Nezmění-li se výrazně cena ropy Brent, posune se tím běžné klidové pásmo Naturalu 95 v roce 2027 z dnešních 35–37 Kč do rozmezí přibližně **38 až 42 Kč za litr**. Jako u každé predikce složitého systému je i tuto hodnotu třeba brát jako orientační rámec — ukazuje však, že do ceny dopravy bude stále více promlouvat regulace než samotná těžba.

--τέχνη & kof

---

### [TRAKTÁT XI] BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU
> *Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli*

![Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu.](../../../../assets/art11_blackout_chodov_schema.png)
*Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu.*

V uplynulých dnech muselo pražské Letiště Václava Havla na Ruzyni opakovaně čelit anonymním výhrůžkám o uložení výbušniny. Provoz se zastavil, na plochu vyjeli pyrotechnici a hasiči, cestující čekali v halách — a na druhém konci planety patrně seděl člověk, kterému k vyvolání celého tohoto manévru stačilo odeslat několik řádků textu přes anonymizovaný poštovní server.

### Nepoměr nákladů v síťovém světě
Podíváme-li se na takovou událost očima systémového inženýra, vidíme v ní především obrovskou asymetrii. Odeslání falešné zprávy přes zřetězené VPN uzly nebo brány sítě Tor nestojí útočníka téměř žádnou práci ani peníze. Na straně fyzického světa však týž podnět ze zákona spouští složitý bezpečnostní protokol: výjezd desítek složek, odklon letadel a škody v řádu milionů korun.

Je to obecnější vlastnost dnešních propojených systémů: čím je infrastruktura centralizovanější a složitější, tím snáze ji lze vyvést z rovnováhy nepatrným vnějším impulzem.

### Jak je napájena Praha: tři klíčové rozvodny
Ještě zřetelněji se tato křehkost ukazuje u elektrické sítě. Praha jako město v sobě nemá žádný velký zdroj elektrického výkonu, který by ji dokázal samostatně uživit. Celá metropole je napájena zvenčí prostřednictvím nadřazené přenosové soustavy 400 kV a transformována do městského okruhu 110 kV ve třech hlavních uzlech:
- **Rozvodna Chodov (400/110 kV):** Klíčový jižní uzel, jehož porucha v minulosti již několikrát ukázala, jak rychle může zhasnout pravý břeh Vltavy.
- **Rozvodna Malešice / Běchovice:** Východní napájecí větev pro průmyslové a obytné čtvrtě.
- **Rozvodna Řeporyje / Třeboradice:** Západní a severní přívod do metropole.

### Co se děje při výpadku v prvních dvou hodinách
Zkusíme-li si představit současný výpadek dvou z těchto uzlů, zjistíme, že moderní město je vlastně soustavou čerpadel a relé závislých na nepřetržitém přísunu proudu:
- **0. až 5. minuta:** Zastavují se soupravy metra a tramvají, zhasíná řízení křižovatek. Nemocnice a letiště přecházejí plynule na dieselagregáty.
- **15. až 45. minuta:** Vypadávají tlakové přečerpávací stanice vodovodní sítě ve vyšších patrech panelových a činžovních domů a oběhová čerpadla dálkového vytápění.
- **60. až 120. minuta:** Dochází kapacita záložních baterií na běžných základnových stanicích mobilních operátorů (BTS). Jakmile zhasnou převaděče na střechách, přestávají fungovat mobilní telefony i platební terminály v obchodech.

Nemá smysl z toho propadat panice; přenosová soustava ČEPS je řízena velmi zkušenými dispečery a má své kruhové zálohy. Přesto je dobré si čas od času připomenout, že všechny naše chytré aplikace končí přesně v okamžiku, kdy se v transformátoru na kraji města rozpojí jistič — a že mít v dílně nabitou baterii, kanystr vody, trochu hotovosti a funkční rádio na kličku není žádná výstřednost, ale prostá opatrnost.

--τέχνη & kof

---

### [TRAKTÁT XII] SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál*

![Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.](../../../../assets/art12_grid50_rano_waveform.png)
*Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.*

Hlavní doménou programovacích prostředí, jako je *Processing* nebo *SuperCollider*, je schopnost vytvářet „živé“ programy — tedy programy běžící v reálném čase, které přímo reagují na své okolí. Stejně jako jsem v knize o *Processingu* používal výraz *syntetický obraz* pro obraz složený z logických prvků v čase, pracujeme v naší žižkovské dílně se *syntetickým zvukem*, který v reálném čase převádí do slyšitelné podoby chvění elektrické sítě.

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

### [TRAKTÁT XV] ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU
> *Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13*

![Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live.](../../../../assets/art15_wanttocry_dmz_forensics.png)
*Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live.*

Při práci se stroji platí, že nejcennější zkušenosti člověk obvykle nezíská, když všechno hladce funguje, ale ve chvíli, kdy se něco pokazí. Přesně takovou lekci nám v tomto týdnu připravil čtvrtý uzel naší sítě — starší pracovní stanice `dell`, na níž dosud běžel systém Windows s připojenými externími disky.

### Otevřená vrátka v DMZ a port 445
Příčina celé události byla prostá a stojí za to ji zde popsat jako varování. Při dřívějších síťových pokusech zůstal v nastavení domácího směrovače zapnutý režim **DMZ (Demilitarized Zone)** směřující na IP adresu stroje `dell`. Jednoduše řečeno, počítač se tím ocitl přímo vystavený do veřejného internetu bez ochrany brány firewallu.

Veřejný adresní prostor IPv4 přitom neustále prohledávají automatické skripty. Netrvalo dlouho a jeden z nich narazil na otevřený port `445/TCP`, na němž naslouchal zastaralý protokol sdílení souborů **SMBv1**. Pomocí známé zranitelnosti *EternalBlue* pronikl do stroje v noci šifrovací červ z rodiny **WannaCry / Want To Cry**. Ráno nás na obrazovce přivítala výzva k zaplacení výkupného v bitcoinech a soubory na systémovém disku získaly příponu zašifrovaných dat.

### Klidná rozvaha a spuštění Debianu 13
V takové chvíli je nejdůležitější nepodlehnout zmatku a stroj okamžitě odpojit od sítě. Místo marných pokusů o opravu napadeného systému Windows jsme do počítače vložili instalační médium svobodného systému **Debian GNU/Linux 13 (Trixie)** a spustili čisté prostředí, v němž škodlivý kód pro Windows nemůže běžet.

Když jsme pak v terminálu prozkoumali připojené terabajtové externí disky (`Seagate` a `WD My Passport`) i samotný způsob, jakým červ soubory poškodil, ukázaly se dvě podstatné věci:
- **Šifrování pouze prvních 4 KB (hlavičky souboru):** Aby útočný program dokázal na disku uzamknout tisíce souborů co nejrychleji, nezdržuje se šifrováním celých gigabajtových videí nebo archivů. Zašifruje pouze prvních `4096` bajtů (4 KB) na začátku souboru, kde sídlí formátová hlavička (například značka `%PDF-` u dokumentů nebo tabulka `moov` u videa), zatímco zbytek dat na disku zůstává v původní, nezměněné podobě.
- **Záchrana dat a čistá instalace:** Převážná část historických projektů, fotografií a kódů na externích discích přežila buď zcela nedotčená, nebo šla u poškozených hlaviček zrekonstruovat pomocí nástrojů `dd`, `photorec` a doplněním neporušených hlaviček stejného typu.

### Ponaučení pro celou flotilu
Po bezpečném zkopírování zachráněných archivů na úložiště `boxC:/mnt/kof17` jsme původní oddíl s Windows smazali a na stroj `dell` nainstalovali čistý Debian 13. Směrovač jsme uzavřeli, port 445 je zvenčí neprostupný a zálohy běží v režimu pouze pro čtení. Byla to sice drahá noční směna, ale výsledek za to stál: v naší síti už neběží jediný uzavřený operační systém, kterému bychom neviděli pod ruce.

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
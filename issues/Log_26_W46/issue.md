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
> Dámstvo a panstvo, zdravím vás z editorialu nově vycházejícího online i samodomo tištěného Zinu Konzdat, ConZine? nevím...

Je to stále humor! Self-hosted server jede na pozadí posledního progresu neuronek revolucí každého dne. V taktu atomových hodin tahá za vzdálené, domácí, pájené i placené evropské, čínské, atlantické i tvrdě lokální Spagetti Monster uzlu v Observatoři.

Zároveň vás vybízím ke přátelské kolaboraci ve smyslu jakýchkoli podnětů nebo námětů na články do dalšího čísla, vzniká a vychází každý týden v pátek v 16:00.

→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php
→ Katalog traktátů a hlasování [ APPROVED ] do čísla: https://pešek.com/konzdat/clanky/
→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com

Zdravím všechny a příjemnou zábavu přeju.

Pojďme to trochu rozbít))

Kof

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W46

> Soubor 9 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT I] NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*

![Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.](../../../../assets/art01_unicode_stego.png)
*Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.*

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

---

### [TRAKTÁT III] MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA
> *Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)*

![Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).](../../../../assets/ce_logo_mono.png)
*Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).*

Aniž bychom si to v každodenním provozu plně uvědomovali, naše současná kultura, jazyk i způsob, jakým přemýšlíme o světě, jsou formovány technickými nástroji daleko více, než je na první pohled zřejmé[1]. Většinu programů, sítí a zařízení jsme si zvykli přijímat pouze pasivně jako uzavřené černé skříňky (*black boxes*), jejichž povrch je vyleštěný do přívětivého uživatelského rozhraní. Přijmeme-li však roli pouhého poslušného spotřebitele, přijímáme s ní nevědomky i zájmy, předsudky a omezení toho, kdo daný přístroj zkonstruoval.

Právě z této úvahy vzešla v říjnu roku 2011 v berlínské čtvrti Neukölln práce trojice inženýrů, umělců a hackerů — Juliana Olivera, Gordana Savičiće a Danji Vasilieva — nazvaná *The Critical Engineering Manifesto* (Manifest kritického inženýrství)[2]. Protože tento programový text tvoří už patnáct let jeden ze základních pilířů naší práce v Observatoři a v repozitáři ` /src`, uvádíme zde jeho úplný český překlad všech jedenácti bodů (číslovaných po programátorském způsobu od nuly):
- Kritický inženýr považuje Inženýrství za nejvlivnější jazyk naší doby, jenž utváří způsob, jakým se pohybujeme, komunikujeme a myslíme. Prací Kritického inženýra je tento jazyk studovat a využívat tak, aby odhaloval jeho vliv.
- Kritický inženýr považuje každou technologii, na které je člověk závislý, za výzvu a zároveň za hrozbu. Čím větší je závislost na určité technologii, tím větší je potřeba zkoumat a odhalovat její vnitřní fungování — bez ohledu na vlastnická práva či zákonná omezení.
- Kritický inženýr zvyšuje povědomí o tom, že s každým technologickým pokrokem je zpochybňována naše technicko-politická gramotnost.
- Kritický inženýr dekonstruuje a podněcuje podezření vůči bohatým uživatelským prožitkům (*rich user experiences*).
- Kritický inženýr vidí skrze „úžas z provedení“ (*awe of implementation*), aby určil metody vlivu a jejich konkrétní dopady.
- Kritický inženýr si uvědomuje, že každé inženýrské dílo přetváří svého uživatele úměrně tomu, jak moc je na něm uživatel závislý.
- Kritický inženýr rozšiřuje pojem „stroj“, aby obsáhl vzájemné vztahy zahrnující zařízení, těla, agenty, síly a sítě.
- Kritický inženýr sleduje prostor mezi výrobou a spotřebou technologie. Rychlým reagováním na změny v tomto prostoru odhaluje momenty nerovnováhy a klamu.
- Kritický inženýr čerpá z dějin umění, architektury, aktivismu, filozofie a vynálezectví, kde nachází příkladná díla Kritického inženýrství. Strategie a myšlenky z těchto oborů přejímá a nově nasazuje.
- Kritický inženýr si všímá, že psaný kód proniká do společenské a psychologické roviny, kde upravuje chování mezi lidmi a stroji. Snahou je rekonstruovat tato omezení skrze digitální vykopávky (*digital excavation*).
- Kritický inženýr považuje *exploit* — tedy využití nečekané zranitelnosti v systému — za nejžádoucnější formu odhalení pravdy.

### Ateliér Weise7 v Neuköllnu: Dílna místo bílé galerie
Fyzickou základnou této pracovní skupiny se stal ateliér **Studio Weise7** na adrese Weisestraße 7 v berlínském Neuköllnu[3]. Za povšimnutí zde stojí, jak zásadně se jejich přístup lišil od běžného „novomediálního umění“, které často jen nekriticky oslavuje nejnovější komerční hračky a projekční plochy.

Členové Weise7 pracovali jako skuteční systémoví inženýři: brali telekomunikační protokoly, směrovače, rádiové spektrum a síťové pakety jako sochařský materiál. Ve svých otevřených dílnách (*Networkshop*, *UNIX CLI*, *Othernet*) učili lidi číst surový síťový provoz v programu `tcpdump`, stavět nezávislé lokální sítě a rozumět tomu, co jejich přístroje dělají ve chvíli, kdy se nikdo nedívá.

### Když inženýrské dílo narazí na kriminální policii (PRISM a Newstweek)
Důsledné naplňování prvního a desátého bodu manifestu — tedy zkoumání technologií bez ohledu na vlastnická práva a využívání zranitelností jako nástroje poznání — přivedlo skupinu několikrát do přímého střetu se státní mocí:
- **Newstweek (2011, Zlatá Nica na Prix Ars Electronica):** Julian Oliver a Danja Vasiliev zkonstruovali nenápadnou krabičku vypadající jako obyčejná elektrická rozdvojka nebo nabíječka do zásuvky. Když ji zapojili ve veřejné kavárně, krabička začala na místní síti Wi-Fi provádět směrovací zásah (*ARP spoofing*) a lidem, kteří si v kavárně četli zpravodajské servery, v reálném čase přepisovala titulky a fotografie v prohlížeči[4]. Ukázali tak názorně, jak křehká je iluze důvěryhodnosti nešifrovaného webu.
- **The Transparency Grenade (2012):** Funkční miniaturní počítač se směrovým mikrofonem a síťovým skenerem uzavřený v průhledném odlitku sovětského ručního granátu F1. Po „odjištění“ pojistky začal přístroj zachytávat okolní zvuk i síťové pakety a vynášet je z uzavřených jednacích místností na veřejný server.
- **PRISM: The Beacon Frame (Transmediale 2014) a zásah BKA:** Největší rozruch vyvolala instalace na berlínském festivalu Transmediale v Domě kultur světa (HKW) v lednu 2014, krátce po odhaleních Edwarda Snowdena. Autoři v sále postavili funkční věž se softwarově definovaným rádiem (SDR) a základnovou stanicí GSM (*IMSI-catcher*), která v reálném čase demonstrovala, jak státní zpravodajské služby plošně zachytávají identifikátory mobilních telefonů a posílají na ně varovné SMS. Vedení budovy tehdy propadlo panice a pod pohrůžkou okamžitého zásahu německé Spolkové kriminální policie (**BKA**) a trestního stíhání za nelegální provoz vysílače donutilo autory přístroj odpojit[5].

### Pokračování myšlenky v roce 2026
I po uzavření původní desetileté etapy společného berlínského ateliéru (2011–2021) zůstává myšlenka kritického inženýrství živá — ať už v environmentálních a síťových pracích Juliana Olivera (např. obranné pasti proti korporátním AI crawlerům), ve výzkumu Gordana Savičiće v Salzburgu, nebo v pedagogické práci Danji Vasilieva na Merz Akademie ve Stuttgartu. Jejich manifest nám připomíná jednoduchou pravdu: svoboda v digitálním věku nezačíná prosbou o lepší podmínky služby, ale odvahou vzít do ruky šroubovák, otevřít kryt stroje a podívat se, kam skutečně vedou jeho dráty.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof: *Processing Beta*, kap. *Úvodem — Hovoříme-li o stroji* (o vztahu mezi tvůrcem algoritmu, nástrojem a myšlenkovým prostorem uživatele), Praha 2014/2026.
- **[2]** Oliver, Julian, Savičić, Gordan & Vasiliev, Danja: *The Critical Engineering Manifesto*. Berlín, říjen 2011, publikováno pod licencí Creative Commons Attribution-NoDerivs 3.0 Unported (`https://criticalengineering.org`).
- **[3]**Oliver, J., Savičić, G. & Vasiliev, D. (eds.): *The Critical Engineering Working Group: 2011–2021*. Monografie a dokumentace projektů ateliéru Studio Weise7 (Weisestraße 7, Berlin-Neukölln).
- **[4]** Archiv Prix Ars Electronica 2011, Linec: dokumentace vítězného projektu *Newstweek* v kategorii Interactive Art (manipulace paketů přes ARP spoofing na lokální bezdrátové síti).
- **[5]** Dokumentace festivalu *Transmediale 2014: Afterglow*, Haus der Kulturen der Welt (HKW), Berlín, leden 2014: záznam o odpojení instalace *PRISM: The Beacon Frame* pod hrozbou zásahu Spolkového kriminálního úřadu (Bundeskriminalamt, BKA) podle § 148 německého telekomunikačního zákona (TKG).

--τέχνη & kof

---

### [TRAKTÁT VII] BOB DYLAN U PAPEŽE LVA XIV. VE VATIKÁNU (LISTOPAD 2026): DVA MUŽI ZE STŘEDOZÁPADU, ČERNÁ KAPUCE A STÍN BOLOGNĚ 1997
> *Soukromá audience v Apoštolském paláci 4. listopadu 2026, růženec za Letopisy, protijaderný citát „Go Away You Bomb“ a devětadvacetiletý oblouk od Jana Pavla II.*

![Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec).](../../../../assets/art07_bologna_1997.png)
*Obr. 7: Soukromá audience v Apoštolském paláci (4. 11. 2026) – Bob Dylan v černé kapuci (Letopisy) a papež Lev XIV. v bílé klerice (růženec).*

Ve středu 4. listopadu 2026 se v římském Apoštolském paláci odehrálo krátké, neokázalé setkání, jehož fotografie stojí za pozornější pohled. Pětaosmdesátiletý americký písničkář a básník Bob Dylan si uprostřed italské části svého koncertního turné *Rough and Rowdy Ways* odskočil do Vatikánu, aby se v knihovně paláce soukromě setkal se současným papežem **Lvem XIV.** (vlastním jménem Robert Francis Prevost, který byl zvolen 8. května 2025 po odchodu papeže Františka jako vůbec první americký papež v dějinách církve)[1].

### Černá kapuce tuláka a bílá klerika: Dva muži ze Středozápadu
Podíváme-li se na snímek z tohoto listopadového přijetí, zaujme nás na první pohled jeho naprostá civilnost a nepřítomnost jakéhokoli protokolárního divadla. Proti papeži Lvu XIV. v tradiční bílé klerice stojí Bob Dylan v dlouhém černém kabátě, černých rukavicích a černé mikině s kapucí vytaženou vysoko na hlavu. Nevypadá jako slavná hudební hvězda s Nobelovou cenou za literaturu na státní návštěvě, ale spíše jako starý potulný mnich nebo železniční tulák z balad Woodyho Guthrieho ze třicátých let, který se cestou kolem zastavil v teple knihovny na kus řeči.

Za tímto obrazem se přitom skrývá docela prostá lidská a zeměpisná blízkost. Proti sobě zde stáli dva muži téměř stejného věku, kteří vyrostli jen pár set mil od sebe na americkém Středozápadě u Velkých jezer a dostali při narození totéž křestní jméno:
- **Robert Allen Zimmerman (nar. 24. května 1941 v Duluthu, vyrůstal v hornickém městečku Hibbing v Minnesotě):** Syn židovských obchodníků z kraje železné rudy, který v devatenácti letech odjel s kytarou do New Yorku a proměnil americkou lidovou píseň v jazyk biblických podobenství.
- **Robert Francis Prevost, OSA (nar. 14. září 1955 v Chicagu v Illinois):** Syn z dělnického předměstí Dolton na jihu Chicaga, jenž vystudoval matematiku na Villanova University, vstoupil k řádu svatého Augustina a strávil dlouhá desetiletí jako misionář a biskup v chudých severoperuánských diecézích Chulucanas a Chiclayo[2].

### Růženec za Letopisy a zapomenutá píseň z roku 1963
Soukromou audienci, kterou pomohl zprostředkovat vatikánský teolog a publicista P. Antonio Spadaro, doprovodila tichá výměna darů. Papež Lev XIV. předal Dylanovi osobně požehnaný růženec, zatímco Dylan věnoval papeži výtisk své vzpomínkové knihy *Chronicles: Volume One* (*Letopisy*)[3].

Zajímavá je ale především vnitřní nit, která oba muže propojila již o několik měsíců dříve. V červenci 2026 totiž papež Lev XIV. v předmluvě k vatikánské publikaci o odzbrojení a míru citoval verše z Dylanova téměř zapomenutého protijaderného textu z roku 1963 nazvaného *„Go Away You Bomb“*[4]:

> *„I hate a bomb that destroys humanity, I hate all this twisted insanity... Go away you bomb, dissolve in the rain!“*

> (*„Nenávidím bombu, která ničí lidstvo, nenávidím všechnu tu pokroucenou šílenost... Jdi pryč, ty bombo, rozpusť se v dešti!“*)

Za povšimnutí stojí historie tohoto úryvku: dvaadvacetiletý Dylan jej načrtl v roce 1963 na kus papíru pro folkloristku Izzy Youngovou do jejího sešitu v *Folklore Center* v newyorském Greenwich Village. Píseň tehdy nikdy nevyšla na žádné oficiální desce. A přesto se po třiašedesáti letech tato syrová věta mladého písničkáře vrací v oficiálním textu římského biskupa.

### Oblouk devětadvaceti let: Od Bologně 1997 k listopadu 2026
Tato tichá listopadová návštěva zároveň uzavírá pozoruhodný dějinný oblouk, který začal přesně před devětadvaceti lety. Když Bob Dylan 27. září 1997 vystoupil na XXIII. Světovém eucharistickém kongresu v italské Bologni před Janem Pavlem II. a třemi sty tisíci mladých lidí, měl na hlavě bílý kovbojský klobouk a zahrál s kapelou tři písně: *Knockin' on Heaven's Door*, *A Hard Rain's A-Gonna Fall* a *Forever Young*[5].

Tehdejší setkání provázelo velké teologické napětí:
- **Homilie Jana Pavla II.:** Polský papež tehdy Dylanovi vřele stiskl ruku a ve svém kázání přímo navázal na verše z *Blowin' in the Wind*: *„Ptáte se, kolik cest musí člověk ujít, než pozná, že je člověkem? Odpověď skutečně vane ve větru — ale ne ve větru, který věci odnáší do prázdna, nýbrž v dechu a hlase Ducha svatého.“*
- **Pochybnosti kardinála Ratzingera:** Naproti tomu tehdejší prefekt Kongregace pro nauku víry Joseph Ratzinger (pozdější papež Benedikt XVI.) ve svých pamětech z roku 2007 otevřeně napsal, že měl vážné pochybnosti, zda bylo správné nechat na eucharistickém shromáždění vystupovat „tento typ proroka pop-kultury“, jehož hudební svět považoval za cizí liturgickému řádu[6].

V listopadu roku 2026 už v knihovně Apoštolského paláce o žádném takovém sporu nebylo slyšet. Dylana — jehož alba od *Slow Train Coming* (1979) přes *Oh Mercy* (1989) až po *Tempest* (2012) jsou doslova protkána obrazy z knihy Izajáš, Žalmů a Zjevení Janova — nepřijal Vatikán jako cizorodou atrakci, ale jako starého poutníka. Dva stárnoucí krajané ze Středozápadu si v tichu mezi knihami podali ruce — jako by chtěli dnešnímu rozkřičenému světu připomenout, že poctivá píseň a tichá modlitba mají k sobě mnohem blíže, než se zvenčí zdá.

***

### Zdroje a poznámky pod čarou
- **[1]** Bollettino della Sala Stampa della Santa Sede & L'Osservatore Romano: zpráva o soukromém přijetí Boba Dylana u papeže Lva XIV. v Apoštolském paláci, Vatikán, 4. listopadu 2026.
- **[2]** Biografický archiv Řádu sv. Augustina (Ordo Sancti Augustini): služba Roberta Francise Prevosta (papeže Lva XIV., zvoleného v konkláve 8. května 2025) v Chicagu a v peruánském Chiclayo.
- **[3]** Dylan, Bob: *Chronicles: Volume One*. Simon & Schuster, New York 2004 (česky *Letopisy*, Argo, Praha 2005).
- **[4]** Dylan, Bob: rukopis textu *„Go Away You Bomb“* (1963) pro archiv Izzy Youngové (*Folklore Center*, Greenwich Village, New York); citováno papežem Lvem XIV. v červenci 2026.
- **[5]** Jan Pavel II.: *Homilie na závěr XXIII. národního eucharistického kongresu v Bologni*, 27.–28. září 1997, publikováno v *Insegnamenti di Giovanni Paolo II*, Vatikán 1997.
- **[6]** Ratzinger, Joseph (Benedikt XVI.): *Milestones: Memoirs / Erinnerungen*, 1997–2007 (pasáž o eucharistickém kongresu v Bologni a vystoupení Boba Dylana).

--τέχνη & kof

---

### [TRAKTÁT IX] KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.](../../../../assets/plate_kucharka_kamila.png)
*Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.*

Kuře, nudle, ananas. Tak zní záznam z neděle 6. září 1998 a v závorce za ním stojí velkými písmeny „KRYŠTOF“. Našli jsme ho tento týden při hloubkové archeologii archivních disků stanice `bazina`. Kopali jsme ve svazku `/mnt/seagate/MIREK DATA/` a v zálohách starých DOSovských kódů v `/mnt/data/archive/kof/dos/p/V/`[1]. Čekali jsme staré ovladače a poškozené archivy. Místo toho jsme vykopali rodinnou kuchařku.

Nebyl to pasivní papírový sešit. Byl to živý, vyvíjený a denně provozovaný softwarový systém, který se v naší rodině předával po generace. Spojoval inženýrskou přesnost se starostí o teplo domova a společný stůl. Jinde se dědí příbory. U nás se dědil zdrojový kód.

### 1. Nález v Dejvicích a Bohnicích: Software-salon ALTÁN (Turbo Pascal)
Nejstarší vrstva leží uvnitř zdrojové jednotky jazyka Turbo Pascal, v souborech `POMUCKY.BAK` a `POMUCKY.PAS`[2]. Tam jsme našli původní autorský otisk zakladatelky:

```text
const rec : array[1..3] of string =
  ('S PRIPOMINKAMI SE OBRACEJTE:',
   '  Ing. B. Mikulecky, CSc., Ing. H. Heroutova',
   '  Software-salon ALTAN, Vaclavkova 2, Praha 6');
```

Konstanta s adresou pro připomínky. Dnes by to byl ticketovací systém se třemi úrovněmi eskalace. Tehdy stačila ulice a číslo popisné.

Ing. Helena Heroutová patřila k průkopnické generaci českých softwarových inženýrek. V osmdesátých a devadesátých letech navrhovaly strukturované procedurální knihovny, textová rozhraní a databázové pomůcky. Psaly je pro překladač Borland Turbo Pascal pod systémem MS-DOS v pražských Dejvicích, ve Václavkově ulici č. 2 nedaleko Hradčanské. Salon se jmenoval ALTÁN. Lepší jméno pro dílnu, kde se ladí kód, si lze těžko představit.

Na přelomu tisíciletí přešel koncept rodinné databáze z textového režimu DOSu do 32bitového prostředí Borland Delphi 4. Vznikl spustitelný program `KUCHARKA.EXE` o velikosti `457 216` bajtů, přeložený z jednotek `Kucharka.dpr` a `Unit1.pas`. Vyzdvihli jsme ho neporušený z adresáře `/mnt/seagate/MIREK DATA/Kucharka 2/`[1]. Čtvrt století na disku a ani jeden vadný bajt. Některé knedlíky tolik nevydrží.

### 2. Kronika 510 zapsaných večeří a obědů (1998–2021)
Vedle binárky ležely v archivu čisté textové databázové soubory `JIDLA.TXT`, `JIDLA-bohnice.TXT` a seznamy receptů. Dohromady čítají **331 strukturovaných receptů** a **568 pokrmů**[3]. Samotný deník jídelníčku je unikátní gastronomická a rodinná kronika. Má **510 autentických záznamů** rozložených přes více než dvě desetiletí:
- **3. srpna 1998 (pondělí):** Zahájení elektronických zápisů v Bohnicích stručnou večeří: *„PIZZA“*.
- **4. srpna 1998 (úterý):** *„Špenát, uzené maso, bramborový knedlík [večeře]“*.
- **6. září 1998 (neděle):** Záznam z dětství s explicitní poznámkou v závorce: *„Kuře, nudle, ananas (KRYŠTOF) [oběd]“*.
- **13. září 1998 (neděle):** Sváteční rodinný stůl: *„Maso – uzený jazyk, brambory [oslava]“*.
- **Období 2019–2021:** Pozdější zápisy již nesou důslednou ontologickou typizaci výchozích surovin velkými písmeny pro vyhledávací algoritmus: *„MASO-kuřecí, SMETANA, RÝŽE, kuřecí-srdce“*, *„FAZOLKY, BRAMBOR, SMETANOVÁ OMÁČKA, NIVA“* či *„SÝR SMAŽENÝ, BRAMBOR, TATARSKÁ OMÁČKA“*.

Databáze se tedy otevřela pizzou. Každý velký systém potřebuje jednoduchý první test. Hned druhý den přišel špenát s uzeným a knedlíkem, tedy zátěžový test v plném provozu.

### 3. Jádro algoritmu v KUCHARKA.EXE: „Vařit podle surovin“
Binárku `KUCHARKA.EXE` jsme podrobili reverznímu rozboru. Prošli jsme symboly formuláře `TForm1` a obslužné procedury událostí `DoporucODblClick`, `DoporucDDblClick` a `SeznamSurovinClick`[4]. Vyšlo najevo, jak důvtipně byl program navržen. Nebyl to čtecí prohlížeč. Byl to rozhodovací systém nad množinou zásob ve špajzu:
- **Průnik zásob a receptů (Vaření podle surovin):** Kuchař zadal množinu dostupných surovin S_{špajz}, které má právě doma v lednici a ve sklepě (*brambory, maso, smetana, vejce, špenát, cibule*). Program pro každý recept R_k vyčíslil skóre shody w(R_k) = |S_{špajz} \cap S(R_k)| a seřadil pokrmy podle toho, co lze uvařit okamžitě bez cesty do obchodu.
- **Časový filtr „Dávno nevařeno“ (`DoporucD`):** Program měřil interval Δ t = t_{dnes} - t_{poslední}(R_k) od posledního výskytu jídla v `JIDLA.TXT` a doporučoval pokrmy s nejdelší dobou klidu, aby se rodinný jídelníček neopakoval v krátkém kruhu.
- **Frekvenční statistika „Oblíbená jídla“ (`DoporucO`):** Empirická četnost za 23 let provozu vynesla na povrch železné stálice rodinného stolu: *smažený sýr* (32×), *milánské špagety* (29×), *domácí lečo* (27×), *rizoto* (25×), *kuřecí a vepřový řízek* (24×), *domácí sekaná* (23×) a *bramborák s majoránkou* (22×).

První funkce je průnik množin. Druhá je ochrana proti monotónnosti. Třetí je statistika oblíbenosti. Dnešní startupy by z toho udělaly tři aplikace s předplatným a jednu konferenci. Tady to obstaral jeden formulář a dvojklik.

Vítězem po třiadvaceti letech měření je smažený sýr. Statistika je neúprosná a tatarská omáčka s ní souhlasí.

### 4. Obnovený Free Pascal (`kucharka.pas`) a ruční sešit Kamily Peškové
Druhou větví nálezu byly naskenované listy ručně psaného sešitu receptů **Kamily Peškové** a **Heleny Heroutové** (sešit `KAMILA_KUCHARKA`)[5]. Jsou psané kulatým inkoustovým písmem. Obsahují rodinné klenoty: *Zavářenou kmínovou polévku pro dva*, *Dělové koule*, *Vosí hnízda s rumovým krémem*, *Kočičí oči s rybízovou marmeládou*, *Babiččino kuře na česneku a slanině* a *Sváteční taštičky z listového těsta*.

Sešit nemá žádnou verzi, žádný changelog a žádný bug. Má jen pár mastných skvrn, a ty jsou svým způsobem nejpoctivější dokumentace.

Držíme se zásady, že rodinná paměť nesmí zůstat zamčená v zaniklých binárních formátech. Obě větve jsme proto sjednotili do čitelného zdrojového kódu `kucharka.pas` pro překladač *Free Pascal* (`fpc -O2`)[6]. Současně jsme postavili živý interaktivní **online simulátor kuchařky** v autentickém textovém stylu CRT obrazovky Turbo Pascalu 7.0. Má modrý podklad `#0000AA`, žluté nadpisy `#FFFF55`, klávesové zkratky `F1`–`F10`, algoritmus *Vařit podle surovin* a český fulltextový vyhledávač se skloňováním. Online simulátor běží živě na adrese `https://pešek.com/kucharka/`.

### 5. Kde se doopravdy programuje
Nález dokazuje prostou věc. Skutečné programátorské řemeslo u nás nevzniklo v korporátních kancelářích. Vzniklo u teplého sporáku v Dejvicích a Bohnicích — z lásky k rodině, řádu a dobrému jídlu. Algoritmus „Dávno nevařeno“ přitom zůstává aktuální. Podle našich výpočtů je nejvyšší čas otevřít simulátor na `https://pešek.com/kucharka/` a zadat dělové koule.

***

### Zdroje a poznámky pod čarou
- **[1]** Archivní svazek stanice `bazina`: `/mnt/seagate/MIREK DATA/Kucharka 2/KUCHARKA.EXE` (Borland Delphi 4 PE32 executable, 1998–2001) a záloha na `boxC:/mnt/kof17`.
- **[2]** Heroutová, Helena, Ing. & Mikulecký, B., Ing., CSc.: *POMUCKY.PAS / POMUCKY.BAK — Knihovna procedur pro Turbo Pascal*, Software-salon ALTÁN, Václavkova 2, Praha 6 – Dejvice (`/mnt/data/archive/kof/dos/p/V/`).
- **[3]** Databázové soubory `JIDLA.TXT`, `JIDLA-bohnice.TXT` (510 záznamů z let 1998–2021) a korpus 331 receptů převedených z kódování CP1250/CP852 a LaTeXových zlomků do čistého UTF-8 JSONu.
- **[4]** Wirth, Niklaus: *Algorithms + Data Structures = Programs*. Prentice-Hall, Englewood Cliffs 1976 (základní principy záznamových struktur `record` a množinového vyhledávání v jazyce Pascal).
- **[5]** Rukopisný sešit receptů Kamily Peškové a Heleny Heroutové (`KAMILA_KUCHARKA`), 1-bitová ditherovaná reprodukce v `assets/plate_kucharka_kamila.png`.
- **[6]** Repozitář `/home/kof/src/kucharka` (Gitea uzel `boxC`, repozitář č. 79) a živá aplikace v režimu Turbo Pascal 7.0 CRT na `https://pešek.com/kucharka/`.

--τέχνη & kof

---

### [TRAKTÁT XII] SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál*

![Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.](../../../../assets/art12_grid50_rano_waveform.png)
*Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.*

Je pět hodin ráno, káva ještě nevychladla a ze sluchátek se ozývá něco, co zní jako dech spícího obra. Tím obrem je kontinentální elektrická síť. Prostředí jako *Processing* nebo *SuperCollider* umějí vytvářet „živé“ programy — programy běžící v reálném čase, které přímo komunikují se svým okolím[1]. My jim dáváme poslouchat zeď.

V knize o *Processingu* jsem používal výraz *syntetický obraz*. Myslel jsem tím obraz, který není statickou kresbou, ale rodí se v čase ze soustavy logických pravidel a vstupních dat. V naší dílně na periferii Vinohrad dnes pracujeme se *syntetickým zvukem*. Ten v reálném čase převádí do slyšitelné podoby jemné chvění kontinentální sítě. Je to rozhlas, jehož jediným moderátorem je fyzika.

### Fyzika kmitočtu 50 Hz: Evropa jako jeden velký setrvačník
Abychom rozuměli tomu, co po ránu ve sluchátkách posloucháme, musíme si připomenout jednu věc z elektrotechniky. Napětí v zásuvce nekmitá na frekvenci 50{,}000 Hz proto, že by ji někde řídil krystalový oscilátor jako v hodinkách. Žádný centrální metronom v Bruselu není.

Kmitočet v evropské propojené soustavě ENTSO-E (od Portugalska až po Polsko a Turecko) je přímým mechanickým odrazem otáček synchronních generátorů. Točí se v parních, jaderných a vodních elektrárnách, které jsou zrovna k síti připojeny. Všechny dohromady tvoří jediný obří setrvačník rozložený přes půl kontinentu. Platí pro něj pohybová rovnice rotujících hmot (*swing equation*)[2]:

$$
\frac{df(t)}{dt} = \frac{f_0}{2 H S_{\text{celk}}} \left( P_{\text{výroba}}(t) - P_{\text{spotřeba}}(t) \right)
$$

kde f_0 = 50 Hz je jmenovitý kmitočet, H je celková konstanta mechanické setrvačnosti turbín a S_{celk} je celkový instalovaný výkon soustavy.

Lidsky řečeno: když domácnosti a továrny chtějí víc, než elektrárny právě dodávají (P_{spotřeba} > P_{výroba}), chybějící energie se vezme z kinetické energie rotujících ocelových válců turbín. Všechny generátory v Evropě nepatrně zpomalí. Kmitočet v zásuvce klesne třeba na 49{,}965 Hz. Je-li proudu naopak přebytek, turbíny se o zlomek otáčky rozběhnou a frekvence stoupne nad 50{,}000 Hz. Síť tedy nemá žádnou skrytou rezervu v šuplíku. Půjčuje si přímo ze své vlastní hybnosti.

### Cívka u zdi a sdílená paměť místo budíku
Spustíte-li kolem páté ranní na našem ThinkPadu `t520` zvukový server `scsynth` a měřicí démon `grid50-reflector`[3], mikrofon nepotřebujete. Jako čidlo slouží obyčejná induktivní cívka z vyřazeného telefonního relé. Leží u zdi poblíž rozvodu 230 V a po letech v ústředně si konečně užívá klidnou penzi u radiátoru.

Program s vysokou přesností měří časové intervaly mezi průchody napětí nulou (*zero-crossing detection*). Naměřenou odchylku Δ f(t) = f(t) - 50 Hz zapisuje přes bezuzávěrový (*lock-free*) kruhový buffer přímo do sdílené paměti `/dev/shm`[4]. Data tak nikdy nesáhnou na disk. Ten si může dál spát, i když my už nespíme.

### Jak zesílit tisícinu hertzu
Samotných 50 Hz slyší lidské ucho jen jako hluboké, jednotvárné bručení transformátoru. Změnu o několik tisícin hertzu v něm pouhým sluchem nepoznáte. Proto tuto nepatrnou odchylku Δ f v programu mnohonásobně zesílíme. Pak na ni navážeme parametry syntézy v prostředí *SuperCollider*[5]:

```text
// SuperCollider: Nelineární ranní sonifikace odchylky 50 Hz
SynthDef(\grid50_morning, { |freq_grid = 50.000, amp = 0.25|
    var df = freq_grid - 50.0;
    var beat_freq = df.abs * 120.0; // Zesílení záznějů 120x
    var mod_idx = (df * 100.0).squared.clip(0.0, 18.0);
    var carrier = SinOsc.ar(100.0 + [0, beat_freq],
                            SinOsc.ar(50.0) * mod_idx);
    var sub = (SinOsc.ar(50.0 + (df * 40.0)) * (1.0 + (df.neg.max(0) * 30.0))).tanh;
    var sig = LPF.ar(carrier + (sub * 0.6), 400.0 + (mod_idx * 180.0));
    Out.ar(0, sig * amp);
}).add;
```

Odchylka tedy řídí tři věci najednou: rychlost záznějů, jas modulace a hrubost spodního vrčení. Čím víc síť trpí, tím víc to slyšíte.

### Dvě dějství: od spánku k první tramvaji
Posloucháte-li tento živý zvukový obraz před svítáním se šálkem horké kávy v ruce, zažijete dvě odlišná dějství:
- **Noční rovnováha (03:30–04:45 CET):** Mezi třetí a pátou hodinou ranní město spí. Těžké turbíny se otáčejí v klidné rovnováze. Frekvence sítě plave jen v úzkém pásmu ± 8 mHz kolem padesáti hertzů. Ve sluchátkách zní čistý souzvuk dvou blízkých tónů s velmi pomalými zázněji. Připomínají pravidelný dech spícího člověka, který ještě neví, že mu za chvíli zazvoní budík.
- **Ranní záběr města (05:15–06:00 CET):** Kolem čtvrt na šest se obraz prudce mění. V pekárnách se zapínají elektrické pece. V měnírnách Dopravního podniku naskakují trakční napaječe pro první ranní tramvaje. V továrnách se rozbíhají kompresory a v desítkách tisíc kuchyní se současně rozsvěcují světla a varné konvice. Tento náhlý odběr srazí frekvenci sítě během několika minut na **49,940 Hz**. V syntezátoru se heterodynní tepání zrychlí na 7 pulzů za sekundu. Kvadratický modulační index otevře vyšší harmonické. Hyperbolický tangens (`tanh`) ve spodním pásmu rozezní stůl hlubokým, kovovým vrčením. Doslova slyšíte, jak celá soustava zabrala do kopce.

### Konvice proti turbínám, stav 1:0
O deset minut později naskočí do sekundární regulace vodní a přečerpávací elektrárny. Vyrovnají výkonový schodek a zvuk se znovu ztiší do klidného souzvuku. Kontinent si oddechne, varná konvice vyhrála jen první poločas.

Poslouchat po ránu tento přímý přenos ze zdi má zvláštní poezii. Dřív než člověk otevře okno nebo vyjde na ulici, slyší na vlastní uši, že město kolem něj žije a pustilo se do práce. Je to nejpoctivější zpravodajství, jaké znám. Neobsahuje reklamu, nemá názor a moderátorovi nikdy nepřeskočí hlas — jen mu občas o šedesát tisícin hertzu klesne.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof (*Kof*): *Processing Beta*, kap. *Syntetický obraz a práce v reálném čase*, Praha (`https://github.com/K0F/processing_1`).
- **[2]** Kundur, Prabha: *Power System Stability and Control*. McGraw-Hill, New York 1994 (odvození pohybové rovnice synchronního stroje — *Swing Equation* a primární/sekundární frekvenční regulace v soustavě ENTSO-E).
- **[3]** Projekt `observator` (`/home/kof/src/observator`): démon `grid50-reflector` a telemetrický osciloskop `otop` v čistém jazyce C.
- **[4]** Pešek, Kryštof: `XYScope` — bezuzávěrový POSIX IPC kruhový buffer v `/dev/shm` pro přenos audio-rate signálů ze serveru `scsynth`.
- **[5]** McCartney, James: *Rethinking the Computer Music Language: SuperCollider*. Computer Music Journal, roč. 26, č. 4, s. 61–68, MIT Press 2002.

--τέχνη & kof

---

### [TRAKTÁT XIII] ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z dadaistického gagu stalo stomiliardové korporátní náboženství*

![Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.](../../../../assets/art13_markov_chain_matrix.png)
*Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.*

### I. NÁLEZ V ARCHIVU: PREZIDENT NA MEZERNÍK

Ve starších adresářích našeho *sketchbooku* z let 2014 až 2016 leží mezi pokusy v prostředí *Processing* drobný, sotva padesátiřádkový program. Jmenuje se `MarkovSpeech.pde` a patří do rodiny skic `markovChainGenerator.pde` a `markovsTTS.pde`[1]. Po spuštění ukáže malé černé okno o rozměru 640 × 480 bodů, žluté neproporcionální písmo a krátký nadpis v záhlaví:

`ONE-BUTTON PRESIDENTIAL SPEECH [STATISTICAL AUTOMATON]`

Ovládání celého stroje je zredukováno na jedinou klávesu. Stisknete mezerník a program vypíše do okna i do hlasového syntezátoru nový odstavec slavnostního státnického projevu:

> „Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a poctivé práce. Pravda a láska musí zvítězit nad lží a nenávistí v této nelehké chvíli, kdy hospodářská síla a technologická tvořivost tvoří naši společnou budoucnost...“

Přečtěte si to nahlas s náležitou pomlkou za každou tečkou. Okamžitě uslyšíte důvěrně známou kadenci novoročních projevů z Pražského hradu. Je to statistická slitina obratů T. G. Masaryka, Václava Havla, Václava Klause i Miloše Zemana. Věty mají bezchybnou českou stavbu, plynou a tváří se nesmírně závažně. Není v nich přitom žádná myšlenka, žádný záměr a žádný prožitý osud. Jen kravata bez krku.

### II. MATEMATICKÁ KOSTRA: KOSTKA, KTERÁ ČETLA PUŠKINA

Co na nepřipraveného posluchače působí jako hluboká státnická úvaha, řídí jeden z nejprostších pravděpodobnostních mechanismů vůbec. Ruský matematik Andrej Andrejevič Markov v roce 1906 ručně počítal střídání dvaceti tisíc samohlásek a souhlásek v Puškinově veršovaném románu *Evžen Oněgin*[2]. Kalkulačku neměl, trpělivost ano. Popsal stochastický proces s diskrétním časem. Podmíněná pravděpodobnost následujícího stavu X_{t+1} v něm závisí výhradně na přítomném stavu X_t (či konečné n-tici předchozích slov), nikoli na celé předchozí historii systému:

$$
P(X_{t+1} = x \mid X_t = x_t, X_{t-1} = x_{t-1}, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t) = p_{x_t, x}
$$

o přechodové matici \mathbf{P} = (p_{ij}), kde součet pravděpodobností v každém řádku je roven jedné (\sum_j p_{ij} = 1).

Stroj tedy nemá paměť delší než jedno slovo. U politického projevu to, jak uvidíme, kupodivu nevadí.

### III. HASHMAPA JAKO TISKOVÝ MLUVČÍ

Náš program v *Processingu* dělá při startu v proceduře `setup()` jen tohle. Funkcí `loadStrings("projevy.txt")` načte textový soubor se starými projevy. Rozseká jej podle mezer na jednotlivá slova. Do asociativní tabulky (`HashMap<String, ArrayList<String>>`) si ke každému slovu uloží seznam všech slov, která po něm kdy v původním textu následovala:

```text
// Jádro generátoru MarkovSpeech.pde (Processing, 2014)
HashMap<String, ArrayList<String>> chain = new HashMap<String, ArrayList<String>>();

void trainMarkov(String[] words) {
  for (int i = 0; i < words.length - 1; i++) {
    String w = words[i];
    if (!chain.containsKey(w)) chain.put(w, new ArrayList<String>());
    chain.get(w).add(words[i + 1]);
  }
}

String nextWord(String current) {
  ArrayList<String> opts = chain.get(current);
  if (opts == null || opts.size() == 0) return "občané";
  return opts.get(int(random(opts.size())));
}
```

Všimněte si nouzového východu: když stroj neví kudy kam, řekne „občané“. Tuto strategii nevynalezl on.

Dejme tomu, že po slově `historické` následovalo v projevech sedmkrát slovo `křižovatce` a třikrát `zkoušce`. Seznam pak má deset položek. Funkce `random()` hodí pomyslnou kostkou a vytáhne z klobouku další slovo. Jak jsem psal už v úvodu knihy *Processing Beta*[1]: *stroj neví, co počítá, ale dokáže spočítat i to, co sami nevíte.*

### IV. ČEMU JSME SE SMÁLI V ROCE 2014

Před dvanácti lety jsme program pouštěli na dílnách, na FAMU i večer s přáteli u stolu. Pokaždé vyvolal upřímný, osvobozující smích. Stojí za to říct, čemu jsme se vlastně smáli:
- **Prázdnotě politických frází, ne chytrosti stroje:** Náš třicetiřádkový kód v Javě nenabyl vědomí a nezačal státnicky uvažovat. Byl to empirický důkaz, jak vyprázdněný, strnulý a mechanický je jazyk oficiální moci. Slavnostní projevy mají tak nízkou informační entropii (ve smyslu Claudea Shannona[3]), že je k nerozeznání napodobí i hloupá tabulka pravděpodobnostních přechodů prvního řádu. Řečníka nahradil hrnec se slovy.
- **Tradici dadaismu a dílny Oulipo:** Brali jsme experiment jako pokračování dadaistického návodu Tristana Tzary z roku 1920 (*Jak udělat dadaistickou báseň* taháním vystřižených novinových slov z klobouku). Dále prvního počítačového generátoru milostných dopisů Christophera Stracheyho na sálovém počítači Manchester Mark 1 z roku 1952[4]. A kombinatorických her francouzské skupiny *Oulipo* (Raymond Queneau, Italo Calvino). Nikoho by tehdy nenapadlo pokleknout před obrazovkou a tvrdit, že se v tabulce `HashMap` zrodila myslící bytost.

### V. TÝŽ PRINCIP O DVANÁCT LET POZDĚJI: OD HŘÍČKY K NÁBOŽENSTVÍ

Z této střízlivé perspektivy se podívejme na dnešní velké jazykové modely (LLM) roku 2026. Transformátorové sítě s mechanismem pozornosti (*self-attention*)[5] jsou architektonicky nesrovnatelně složitější. Základní úloha stroje však zůstala překvapivě totožná: autoregresivní odhad rozdělení pravděpodobnosti následujícího tokenu w_{t+1} vzhledem k předchozí posloupnosti:

$$
w_{t+1} \sim \mathcal{P}_{\Theta}(W \mid w_1, w_2, \dots, w_t) = \text{softmax}\!\left(\frac{\mathbf{h}_t \mathbf{W}_e^\top}{\tau}\right)
$$

Rozdíl mezi lety 2014 a 2026 je hlavně v měřítku a ve společenské psychologii. Místo tabulky o několika kilobajtech dnes sítě násobí matice s desítkami miliard parametrů \Theta. Spotřebovávají přitom elektrický výkon celých měst. Kostka zůstala, jen se z ní stal kasinový stůl.

Jako inženýrský nástroj pro třídění textu, hledání v dokumentaci nebo psaní pomocného kódu je to užitečný vynález. Sami ho v dílně denně používáme. Přesto je zdravé mít v paměti malý žlutý sketch `MarkovSpeech.pde`. Připomíná, co lingvista Noam Chomsky a filozofové jazyka zdůrazňují po desetiletí. Hladce plynoucí, statisticky pravděpodobná věta ještě neznamená pravdu ani prožitou lidskou zkušenost. A nejlepší obranou proti uctívání „umělé inteligence“ je sednout si k terminálu a takový pravděpodobnostní mlýnek na slova si naprogramovat vlastníma rukama. Po padesáti řádcích se zbožnost obvykle rozplyne.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof (*Kof*): *Processing Beta — Syntetický obraz, algoritmus a interakce*, Praha 2014, repozitář `https://github.com/K0F/processing_1` a archiv skic `MarkovSpeech.pde` / `markovsTTS.pde`.
- **[2]** Markov, Andrej Andrejevič: *Příklad statistického zkoumání textu Evžena Oněgina ilustrující propojení pokusů v řetěz (Пример статистического исследования над текстом «Евгения Онегина»)*. Izvestija Imperatorskoj Akademii Nauk, série VI, sv. 7, č. 3, s. 153–162, Petrohrad 1913 (předneseno 1906).
- **[3]** Shannon, Claude Elwood: *A Mathematical Theory of Communication*. Bell System Technical Journal, roč. 27, č. 3, s. 379–423, červenec 1948 (kapitola o aproximaci přirozeného jazyka Markovovými procesy n-tého řádu).
- **[4]** Strachey, Christopher: *The „Thinking“ Machine (Love Letter Generator on the Ferranti Mark I)*. Encounter, říjen 1954; srov. Bender, Emily M., Gebru, Timnit et al.: *On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?*, FAccT 2021.
- **[5]** Vaswani, Ashish et al.: *Attention Is All You Need*. Advances in Neural Information Processing Systems (NeurIPS 30), 2017.

--τέχνη & kof

---

### [TRAKTÁT XIV] 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá*

![Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.](../../../../assets/art14_tcf_consent_fanout.png)
*Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.*

Otevřete-li si dnes na telefonu nebo v počítačovém prohlížeči téměř jakoukoli běžnou zpravodajskou stránku, vyskočí na vás dříve než samotný článek rozměrná tabulka s otázkou na soukromí. Dole svítí velké, přátelsky zelené tlačítko *„Souhlasím a přijímám vše“*, zatímco možnost takový souhlas odmítnout bývá schovaná v nenápadném šedém odkazu vedoucím do spletité nabídky stovek zaškrtávacích políček.

Většina čtenářů nad tím v ranním spěchu mávne rukou a na zelené tlačítko klikne, aby už měla klid a mohla si přečíst pět vět o počasí nebo o dopravě. Zkusme se ale podívat s lupou v ruce na to, co se v tom zlomku sekundy pod povrchem webové stránky technicky a právně odehraje.

### Anatomie jednoho kliknutí: Standard IAB TCF a řetězec TC String
Rozkliknete-li si na takové liště drobný odkaz „Naši partneři“ (*Vendors*), nenajdete tam redakci daných novin, ale abecední seznam čítající obvykle **148 až 890 různých reklamních, analytických a datových korporací** rozesetých od Delaware a Londýna až po Singapur[1]. Celý tento mechanismus běží na průmyslovém standardu nazvaném **TCF (Transparency and Consent Framework, verze 2.2)**, který vyvinulo bruselské sdružení digitálního reklamního průmyslu *IAB Europe*.

Ve chvíli, kdy stisknete zelené tlačítko, sestaví JavaScriptová knihovna (*Consent Management Platform, CMP*) ve vašem prohlížeči binární bitové pole zakódované do znaků Base64, nazývané **TC String** (*Transparency and Consent String*)[1]:

```text
CPz8wAAPz8wAAEsACBENApCsAP_AAH_AAAqIDgF5gC7gG2g...
├── Bit 0..35:   Časová známka (Timestamp) a ID formuláře CMP
├── Bit 36..179: 24 účelů zpracování (sledování polohy, profilování...)
└── Bit 180..N:  Bitový vektor 1..890 schválených dodavatelů (Vendors)
```

Tento krátký textový řetězec se okamžitě uloží do vašeho prohlížeče a v následujících **50 až 120 milisekundách** — ještě dříve, než se na obrazovce vůbec vykreslí první odstavec článku — se rozletí do globální sítě okamžitých reklamních dražeb (*Real-Time Bidding, RTB*)[2].

V této bleskové aukci se stovkám přihlášených zprostředkovatelů (*data brokers*) předá nejen váš čerstvě „podepsaný“ řetězec souhlasu, ale spolu s ním i vaše IP adresa, rozlišení obrazovky, stav baterie, seznam nainstalovaných písem (*browser fingerprinting*) a přesná adresa článku, který se právě chystáte číst. Jediným pohybem ukazováčku jste tak de facto uzavřeli stovky souběžných smluv o zpracování osobních údajů se subjekty, jejichž jména jste v životě neslyšeli.

### Právní fikce a přelomový rozsudek Soudního dvora EU (C-604/22)
Ponecháme-li na chvíli stranou síťovou techniku a podíváme-li se na věc očima klasického občanského práva, narazíme na naprostý logický rozpor. Základním pilířem každého právního jednání i samotného evropského nařízení o ochraně osobních údajů (**GDPR**, čl. 4 odst. 11 a čl. 7)[3] je požadavek, aby byl souhlas *svobodný, konkrétní, informovaný a jednoznačný*.

Zkusme si položit jednoduchou kontrolní otázku: kdyby praxe vyžadovala přečíst si podmínky každého z 890 partnerů (každé o délce přibližně deset stran právního textu), musel by čtenář před otevřením jednoho novinového článku prostudovat přibližně **8 900 stran textu**, což při běžné rychlosti čtení zabere zhruba pětatřicet pracovních dnů. Тvrdit, že člověk klikající za půl vteřiny na zelené tlačítko udělil „informovaný a konkrétní souhlas“ osmi stům firmám, je čistá právní fikce vynucená únavou uživatele (*consent fatigue*) a manipulativním návrhem rozhraní (*dark patterns*).

Právě proti této praxi zasáhl v březnu 2024 přelomovým rozsudkem **Soudní dvůr Evropské unie ve věci C-604/22 (*IAB Europe v. Gegevensbeschermingsautoriteit*)**[4], na nějž v letech 2025 a 2026 navázala rozhodnutí belgického odvolacího soudu a Evropského sboru pro ochranu osobních údajů (EDPB)[5]. Soudní dvůr v Lucemburku postavil najisto dvě zásadní věci:
- **Samotný řetězec TC String je osobním údajem:** Protože lze tento kód ve spojení s IP adresou přiřadit ke konkrétnímu člověku a jeho preferencím, podléhá plné ochraně podle GDPR.
- **Sdružení IAB Europe nese odpovědnost jako společný správce:** Ten, kdo navrhne a vynucuje technický standard pro hromadný sběr souhlasů, se nemůže vymlouvat, že je jen neutrálním tvůrcem šablony. Současně sbor EDPB ve svém stanovisku ke schématu *„Pay or Okay“* potvrdil, že stavět občana před volbu „buď odevzdáš své soukromí stovkám reklamních firem, nebo zaplať“ narušuje samotnou podstatu svobodného souhlasu[5].

### Praktická sebeobrana v prohlížeči a na síti
Než se však tyto soudní rozsudky plně propíší do každodenní reality internetu, nemusíme čekat se založenýma rukama. V naší síti řešíme tento problém přímo u kořene ve třech vrstvách: na směrovači a uzlu `boxC` blokujeme domény reklamních dražeb na úrovni překladu jmen (DNS sinkhole), v prohlížečích používáme otevřený filtr **uBlock Origin** se zapnutými seznamy *EasyList Cookie* a rozšířením *Consent-O-Matic* (které lišty automaticky odmítá), a tam, kde to jde, odebíráme články přímo přes čistý protokol **RSS**. Svoboda čtení totiž nezačíná kliknutím na zelené tlačítko, ale čistou trubkou bez sledovacích přílepků.

***

### Zdroje a poznámky pod čarou
- **[1]** IAB Europe & IAB Tech Lab: *Transparency and Consent Framework (TCF v2.2) — Technical Specification for the Transparency and Consent String and Global Vendor List Format*, Brusel / New York 2023–2026.
- **[2]** Ryan, Johnny (Irish Council for Civil Liberties, ICCL): *The Biggest Data Breach: ICCL Report on Scale of Real-Time Bidding (RTB) Data Broadcasts in Europe and the US*, Dublin 2022–2025.
- **[3]** Nařízení Evropského parlamentu a Rady (EU) 2016/679 ze dne 27. dubna 2016 (Obecné nařízení o ochraně osobních údajů — GDPR), čl. 4 odst. 11, čl. 5, čl. 6 a čl. 7.
- **[4]** Rozsudek Soudního dvora Evropské unie (čtvrtého senátu) ze dne 7. března 2024 ve věci **C-604/22**, *IAB Europe proti Gegevensbeschermingsautoriteit (APD/GBA)*, ECLI:EU:C:2024:214.
- **[5]** European Data Protection Board (EDPB): *Opinion 08/2024 on Valid Consent in the Context of „Consent or Pay“ Models Implemented by Large Online Platforms*, přijato 17. dubna 2024, Brusel.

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

### [TRAKTÁT XVII] JAK BYCH TO JEŠTĚ JEN NEVZPOMNĚL: PALINDROMATICKÝ LINUX, REVERZIBILNÍ PROCESY A BABYLONSKÁ KNIHOVNA V RYTMU 1/36 DNE
> *Co se stane s živým unixovým systémem při skoku o hodinu zpět nebo při plynulém chodu pozpátku: kauzální inverze v make, dekanová vlna 1.00.00 dh36, akustická předtucha v Račím kánonu a bijektivní procesy s nulovou entropií*

![Obr. 17: Palindromatická dekanová vlna 1/36 dne (1.00.00 dh36 = 2400 s), bijektivní průchod šestibokou Babylonskou knihovnou a akustická inverze dozvuku (pre-echo) v bodě zrcadla.](../../../../assets/art17_jak_bych_to_jeste_jen_nevzpomnel.png)
*Obr. 17: Palindromatická dekanová vlna 1/36 dne (1.00.00 dh36 = 2400 s), bijektivní průchod šestibokou Babylonskou knihovnou a akustická inverze dozvuku (pre-echo) v bodě zrcadla.*

Kolem čtvrté hodiny ranní, kdy venku za oknem na Žižkově svítí jen mlha a v terminálu na `t520` tiše tepe padesátihertzová odchylka rozvodné sítě v `/dev/shm/grid50.json`, napadne člověka zdánlivě nevinná technická otázka: *Co by se vlastně v živém linuxovém systému pokazilo, kdybychom ho teď vrátili o hodinu dozadu? A co kdybychom udělali fork systému, který se od této vteřiny rozběhne pozpátku?*

V běžném světě je paměť to, co sahá do minulosti. V operačním systému, jehož hodiny se otočí proti směru příčin a následků, se však minulost a budoucnost prohodí: soubory, které jsme před deseti minutami uložili na disk, leží náhle před námi jako ještě nenarozené události. Člověk se na ně dívá ve výpisu `ls -l` a říká si s tím podivným pocitem déj\`a vu naruby: *jak bych to ještě jen nevzpomněl, vždyť se to přece stane až za čtyřicet minut.*

### Anatomie jedné hodiny v protisměru

Moderní linuxové jádro má pro přežití časových otřesů chytrou pojistku: rozlišuje dvě nezávislé časové osy. První z nich, `CLOCK_MONOTONIC`, tiká v nanosekundách od okamžiku startu počítače a nikdy nesmí couvnout — drží při životě plánovač procesů, TCP/IP retransmise, `epoll()` smyčky i `nanosleep()`. Druhá osa, `CLOCK_REALTIME`, je občanský čas světa, který se zapisuje do metadat souborů (`mtime`, `ctime`), do hlaviček e-mailů, databázových žurnálů a kryptografických razítek.

Jakmile na živém stroji posuneme `CLOCK_REALTIME` o pouhou jednu hodinu zpět (Δ t = -3600 s) — nebo jej necháme plynule couvat podle rovnice

$$
T(\tau) = T_0 - \alpha \cdot (\tau - \tau_0),
$$

začne se klasický unixový userland drolit na šesti přesně měřitelných místech, která jsme v dnešním nočním auditu zmapovali nástrojem `\textasciitilde/bin/timewarp-audit`:

Za prvé, **kryptografické tunely a autentizace**: jaderný WireGuard vkládá do každého iniciačního paketu dvanáctibajtové časové razítko `TAI64N` jako obranu proti replay útokům. Protější uzel (`boxC`) si pamatuje nejvyšší přijatý čas. Jakmile hodiny na `t520` couvnou o hodinu zpět, `boxC` vyhodnotí každý další handshake jako podvržený paket ze starého světa a spojení na šedesát minut tiše oněmí.

Za druhé, **systémové žurnály a časovače**: démon `systemd-journald` kontroluje při každém zápisu do `/var/log/journal/*/system.journal`, zda je časová značka nové zprávy větší nebo rovna předchozí. Při skoku do minulosti okamžitě prohlásí aktivní žurnál za nekonzistentní, odřízne jej příponou `.journal\textasciitilde` a založí nový soubor. Podobně soubory `/var/lib/systemd/timers/stamp-*.timer` a poštovní fronta Postfixu (`/var/spool/postfix/deferred`), která počítá další pokus o doručení z `mtime` souboru ve frontě, zamrznou, dokud reálný čas nedožene jejich „budoucí`` razítko.

Za třetí, **kauzální inverze v `make` a překladačích**: to nejzvláštnější divadlo nastane v okamžiku, kdy v experimentálním Alpine Linux sandboxu (`/tmp/alpine-timewarp`) pomocí naší předsunuté C knihovny `libtimewarp.so` obrátíme tok času za běhu (\mathrm{d}T/\mathrm{d}\tau < 0). V čase T_0 přeložíme program `main.c` na binárku `hello`. O chvíli později — kdy už ale hodiny systému couvly o tři minuty do minulosti — otevřeme `main.c`, upravíme v něm řetězec, uložíme jej a spustíme `make`. Výsledek? `make: 'hello' is up to date.` Protože systém běží pozpátku, nese čerstvě upravený zdrojový kód časovou značku *starší* než dříve zkompilovaná binárka! V retrográdním vesmíru se každá naše oprava odehrála dříve než překlad, který měla opravit, a změnu tak nelze přeložit, dokud se neobrátí samotná logika relace `mtime(target) < mtime(source)`.

### Palindromatický dech 1/36 dne: 1.00.00 dh36

Proč by ale měl systém couvat do nekonečné minulosti, když příroda ani astronomie žádnou přímku neznají? V našem chronometrickém enginu `src/metricTime/dh36` a v projektu *Jihlavská DH* dělíme otočku Země (360^\circ = 86 400 SI s) podle staroegyptského vzoru na **36 dekanů**:

$$
1{,}00{,}00\text{ dh}_{36} = \frac{1}{36}\text{ dne} = 2\,400\text{ SI s} = 40\text{ občanských minut} = 10^\circ\text{ azimutu.}
$$

Nejmenším metrickým tepem je pak **1 DS_{36} = 0{,}24 s = 240 ms** (4{,}1667 Hz), přičemž při Jihlavské časové dilataci 1/360 se celý 24hodinový den promítne do čtyř minut (240 s) a jeden dekan `1.0 dh36` do přesných 6{,}67 sekundy.

Místo lineární unixové epochy, v níž čas od roku 1970 jen tupě přibývá, jsme v knihovně `libtimewarp.c` zavedli **palindromatickou trojúhelníkovou vlnu** s krokem `1.0 dh36`. Jednu třicetšestinu dne systém dýchá dopředu (`PROGRADE`, \mathrm{d}T/\mathrm{d}\tau = +1): procesy se rodí, zapisují stavy a rozvíjejí výpočet od počátku T_0 k vrcholu dekanu. Přesně na hranici 10^\circ planetárního pootočení však hodiny narazí na zrcadlo (\mathrm{d}T/\mathrm{d}\tau = 0) a celou následující třicetšestinu dne se odvíjejí pozpátku (`RETROGRADE`, \mathrm{d}T/\mathrm{d}\tau = -1) zpět do bodu T_0.

### Zvuk na pozadí: Račí kánon a dozvuky, které přicházejí před úderem

Představme si nyní, že v takovém palindromatickém Linuxu běží na pozadí zvukový syntezátor (`palindrom-dsp`). V běžném počítači má audio engine vlastní slepé počítadlo vzorků `sample++`, které běží bez ohledu na to, kolik je hodin. V našem systému je však čtecí i zapisovací hlava kruhového zvukového pásu ve sdílené paměti (`/dev/shm/palindrome_tape.f32`) pevně uzamčena přímo na virtuální hodiny `clock_gettime(CLOCK_REALTIME)` T(\tau) a na šestatřicetinnou harmonickou řadu (108 Hz, 216 Hz, 324 Hz, 432 Hz).

Když systém kráčí dopředu (\mathrm{d}T/\mathrm{d}\tau = +1), zanechá každá systémová událost — kompilace souboru, zápis do databáze, tik metrické sekundy po 240 ms — na pásce v čase T_i ostrý perkusivní náběh (*attack*) následovaný exponenciálním dozvukem:

$$
A(T) = \mathrm{e}^{-(T - T_i)/\tau_{\text{decay}}} \cdot \sin\bigl(2\pi f_i (T - T_i)\bigr), \quad T \ge T_i.
$$

Jakmile se však na vrcholu dekanu (`1.00.00 dh36`) čas odrazí od zrcadla a začne couvat (\mathrm{d}T/\mathrm{d}\tau = -1), čtecí hlava se rozjede po pásce zprava doleva a prohodí levý a pravý kanál azimutu. Co v tu chvíli slyšíme ve sluchátkách? Dříve než se couvající hodiny přiblíží k okamžiku T_i, kdy v minulosti vznikl soubor, začne se z úplného ticha vynořovat tichý přízračný tón. Exponenciálně sílí (\mathrm{e}^{+(T - T_i)/\tau_{decay}}) jako **akustická předtucha (pre-echo)** a přesně v mikrosekundě, kdy systém docouvá k časové značce T_i, tento narůstající dozvuk imploduje do ostrého úderu a utichne. Dozvuk zde předchází svou vlastní příčinu — přesně jako v Bachově *Račím kánonu* (*Canon Cancrizans* z *Hudební obětiny*, BWV 1079), kde druhý hlas hraje tutéž melodii od posledního taktu k prvnímu.

### Všechny procesy reverzibilní: Borgesova Babylonská knihovna

Aby však systém při návratu do paty palindromu (T_0) skutečně nezanechal žádný nepořádek, nestačí otočit jen hodiny a zvukovou pásku. Musíme obrátit samotnou povahu procesů.

Rolf Landauer už v roce 1961 ukázal, že výpočet sám o sobě není termodynamicky nevratný: entropie (Δ S = k_{\mathrm{B}} \ln 2 na bit) vzniká teprve tehdy, když proces *vymaže informaci* a ztratí stopu, odkud přišel. Charles Bennett a Edward Fredkin na to navázali konstrukcí reverzibilních Turingových strojů a logických hradel, v nichž je každý krok bijekcí S_{k+1} = \Pi(S_k), k níž existuje jednoznačná inverze S_k = \Pi^{-1}(S_{k+1}).

Jak vypadá operační systém, v němž jsou všechny procesy bijektivní? Přesně jako **Babylonská knihovna** (*La biblioteca de Babel*, 1941) Jorgeho Luise Borgese. V Borgesově Knihovně se žádná kniha nikdy nepíše od nuly a žádná se nepálí: veškeré myslitelné kombinace 25 ortografických znaků na 410 stranách v nekonečné síti šestibokých galerií už dávno existují.

V našem démonu `borges-proc` (`\textasciitilde/src/timewarp-alpine/borges_proc.c`) jsme proto procesy zbavili destruktivního přepisování: stav systému v kroku k je 128bitová souřadnice v šestiboké galerii (`Hexagon : Stěna : Police : Svazek : Strana`), transformovaná čtyřkolovou kryptografickou Feistelovou sítí:

$$
(L_{r+1}, R_{r+1}) = \bigl(R_r,\; L_r \oplus f(R_r, K_{k,r})\bigr) \quad \Longleftrightarrow \quad (L_r, R_r) = \bigl(R_{r+1} \oplus f(L_{r+1}, K_{k,r}),\; L_{r+1}\bigr).
$$

V dopředné polovině dekanu (\mathrm{d}T/\mathrm{d}\tau = +1) prochází čtecí hlava šestibokými sály Knihovny vpřed a v `/tmp/lab/borges/` materializuje z hexadecimálních souřadnic jednotlivé svazky a stavy:

```text
[T0 ORIGIN] step=00 | L=cafebabe19410036 R=0b5e27a70cd03600
  [PROGRADE   +1] step=01 -> Hex[8474c62f]:W2:S1:V14:P185 | "xpnklytrvccfdqza"
  [PROGRADE   +1] step=06 -> Hex[6d08f05a]:W1:S5:V21:P225 | "fsvt,p,qdrt.mzxw"
— Mirror Point (APEX of 1/36 Day Decan): Reversing Arrow of Time —
  [RETROGRADE -1] step=00 <- Hex[cafebabe]:W3:S1:V01:P158 | "awbwhmebzpefykjc"
[OK] RETURN TO ORIGIN: EXACT BIJECTIVE RESTORATION (dS = 0.0000 bits)
```

V okamžiku obratu na vrcholu třicetšestiny dne se Feistelova bijekce přepne na \Pi^{-1}. Procesy začnou kráčet sály Knihovny pozpátku, soubory v `/tmp/lab/borges/` se v přesném rytmu couvajících dozvuků odhmotňují v opačném pořadí svého vzniku a na konci dekanu se celý systém ocitne na bit přesně ve výchozím stavu S_0 s nulovou čistou entropií (Δ S = 0{,}0000 bitů).

Možná právě proto máme občas nad ránem u stroje pocit, že si na něco nemůžeme vzpomenout: ne proto, že by se nám to vykouřilo z hlavy, ale proto, že zrovna procházíme sestupnou větví dekanu a ta věc, kterou se snažíme vybavit, ještě o pár šestibokých galerií zpátky čeká, až k ní docouváme. *Jak bych to ještě jen nevzpomněl.*

***

### Zdroje a poznámky pod čarou
- **[1]** Borges, Jorge Luis: *La biblioteca de Babel* (*Babylonská knihovna*), in: *El jardín de senderos que se bifurcan*, Sur, Buenos Aires, 1941.
- **[2]** Landauer, Rolf: *Irreversibility and Heat Generation in the Computing Process*. IBM Journal of Research and Development, roč. 5, č. 3, 1961, s. 183–191.
- **[3]** Bennett, Charles H.: *Logical Reversibility of Computation*. IBM Journal of Research and Development, roč. 17, č. 6, 1973, s. 183–191.
- **[4]** Bach, Johann Sebastian: *Musikalisches Opfer* (BWV 1079), *Canon 1 a 2 Cancrizans* (Račí kánon), Lipsko, 1747.
- **[5]** Linux Kernel Documentation: *Time Namespaces (`CLONE_NEWTIME`, `/proc/PID/timens_offsets`)*, Linux 5.6+ – 6.18.
- **[6]** Experimentální implementace a zvukový záznam Observatoře: `\textasciitilde/src/timewarp-alpine/` (`libtimewarp.c`, `borges_proc.c`, `palindrom_dsp.c`, `palindrome_borges.wav`) a `\textasciitilde/bin/timewarp-audit`, 2026-11-15.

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
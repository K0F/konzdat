#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rewrites the Konzdat W46 articles (00..15) and editorial in the authentic literary and
technical voice of Kryštof Pešek's book 'Processing Beta' (https://github.com/K0F/processing_1):
- Calm, civil, empirical, conversational tone without bombastic AI hyperbole
- Characteristic '-li' conditionals (Hovoříme-li o stroji, Podíváme-li se, Vyjdeme-li z...)
- Turns of phrase: 'Jednoduše řečeno', 'Vtip spočívá v tom, že', 'Za povšimnutí zde stojí',
  'To, co zní odpudivě, je ve skutečnosti docela prosté', 'Stroj neví, co počítá, ale dokáže
  spočítat i to, co sami nevíte', 'Intuici považuji za avantgardu logiky', 'Vědomosti nesmí
  být privatizovány'.
"""

import os
import re

KONZDAT_ROOT = "/home/kof/src/konzdat"
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")

BODIES_LATEX = {
    "00_sedmidenni_kronika_flotily_a_metabolismus_casu": r"""
\subsubsection*{1. Páteční uzávěrka a klid na stole}
Vážení čtenáři, tento zápis by měl sloužit jako stručný přehled toho, čím naše dílna na periferii Vinohrad žila v~uplynulých sedmi dnech. Minulé číslo jsme uzavřeli v~pátek v~šestnáct hodin. Z~tiskárny \texttt{Brother DCP-J4120DW} tehdy vyjely poslední teplé archy papíru a~nastalo krátké ticho, které provází každou dokončenou práci. Venku se mezitím přehoupl čas do 2.~měsíčního cyklu a~do novoluní. Čas v~dílně se tím ale pochopitelně nezastavil; spíše se proměnil v~klidnější zkoumání toho, jak naše stroje vlastně spolupracují a~kde zbytečně ztrácejí sílu.

Hovořím-li zde o~strojích, mám na mysli pět vcelku obyčejných počítačů, které postupem let srostly v~jednu společnou síť. Termín \emph{stroj} používám záměrně, abych připomněl, že nejde o~žádné nehmotné úložiště v~oblacích, nýbrž o~konkrétní skříně z~plechu a~křemíku, které vrní pod stolem, hřejí a~občas také chybují.

\subsubsection*{2. Pět uzlů jedné sítě a zbytečné zápisy na disk}
Základní kostru naší práce dnes tvoří přenosný počítač \texttt{t520} jako řídicí středobod, pracovní stanice \texttt{bazina} s~grafickou kartou AMD po levé ruce, tichý malinový server \texttt{boxC} s~připojeným diskem \texttt{kof17} po pravé ruce, znovuzrozený \texttt{dell} s~čistým Debianem a~malý terénní terminál \texttt{crostini}. Všechny tyto stroje sdílejí jedinou klávesnici a~myš pomocí programu \texttt{synergy-fleet} a~jediný pracovní kontext.

Podíváme-li se na provoz takové sítě zblízka, zjistíme zajímavou věc: počítače si často přidělávají práci samy. Na hlavním stroji \texttt{t520} jsme si všimli, že pevný disk v~adresáři \texttt{/home/kof} neustále tiše zapisuje, i~když u~klávesnice nikdo nesedí. Běžným pozorováním pomocí nástroje \texttt{iotop} vyšlo najevo, že za tím stojí drobné skripty (\texttt{gensign} a~telemetrie \texttt{grid50\_remote.py}), které každou minutu přepisovaly stavové soubory přímo na fyzické plotně disku.

Řešení bylo ve své podstatě docela prosté: přesměrovat tyto prchavé záznamy do operační paměti \texttt{/dev/shm}, tedy do prostoru, který existuje jen v~elektrickém náboji RAM. Disk se okamžitě ztišil. Podobným způsobem jsme ošetřili i~domácí směrovač \texttt{Archer VR400} na lince VDSL2, která trpí útlumem 31,2~dB. Místo abychom čekali, až spojení zamrzne a~někdo bude muset vstát a~vytáhnout kabel ze zásuvky, napsali jsme krátký skript \texttt{archer-watchdog}. Ten linku v~tichosti sleduje a~při výpadku ji nejprve jemně oživí přes protokol Telnet, aniž by shazoval celou domácí síť.

\subsubsection*{3. Empirický přístup, staré sešity a otevřené nástroje}
Velkou část týdne jsme věnovali také čištění starších knihoven a~přepisu rodinného sešitu receptů Heleny Heroutové a~Kamily Peškové do jazyka \emph{Free Pascal}. Může se to zdát jako podivná kombinace — míchat dohromady síťové protokoly, elektrickou frekvenci 50~Hz a~kynuté buchty. Ze své zkušenosti ale mohu říci, že organizace poznatků do jednoduché, čitelné struktury má vždy smysl, ať už jde o~zdrojový kód, nebo o~rodinnou kuchařku.

Programování ani psaní těchto archů totiž nepovažuji za uzavřenou vědu pro zasvěcené. Je to spíše neustálý pokus zformulovat myšlenku tak jasně, aby přežila jak ve stroji, tak na papíře. Odložte proto klidně tento úvodní přehled a~začtěte se přímo do jednotlivých textů nového vydání.
""",

    "01_prazdne_znaky_a_steganografie_botu": r"""
Výchozím bodem při práci s~jakýmkoli textem na počítači byla po dlouhá desetiletí prostá úmluva: to, co vidíme na obrazovce, odpovídá tomu, co je uloženo v~paměti stroje. Člověk píše slova, odděluje je mezerou a~stroj tyto znaky jeden po druhém převádí do číselných hodnot. V~poslední době se však do této zdánlivě samozřejmé rovnováhy vkrádá zvláštní nešvar, který stojí za pozornější prozkoumání. Jde o~takzvané neviditelné neboli nulové znaky standardu Unicode.

\textbf{K čemu slouží neviditelný znak?}
Abychom byli spravedliví, tyto znaky nevznikly se zlým úmyslem. Standard Unicode musel obsáhnout stovky světových písem, z~nichž mnohá — například arabština nebo indická písma — vyžadují jemné řízení toho, zda se dvě sousední písmena v~tisku spojí do slitku, nebo zůstanou oddělená, aniž by mezi nimi vznikla viditelná mezera. Za tímto účelem byly zavedeny řídicí znaky s~nulovou šířkou:
\begin{itemize}
\item \textbf{Zero-Width Space (U+200B, v~UTF-8 bajty \texttt{0xE2 0x80 0x8B}):} Znak pro mezislovní předěl, který na obrazovce nezabírá vůbec žádné místo.
\item \textbf{Zero-Width Non-Joiner (U+200C) a~Joiner (U+200D):} Znaky řídící spojování sousedních glyfů.
\item \textbf{Byte Order Mark (U+FEFF):} Značka pořadí bajtů, která se uprostřed věty chová jako neviditelná pevná mezera.
\item \textbf{Bidi Overrides (U+202E, U+202D):} Znaky, které dokážou uprostřed řádku otočit směr čtení zleva doprava na směr zprava doleva.
\end{itemize}

\textbf{Když si stroje šeptají za zády čtenáře}
Vtip — a~zároveň jistá záludnost — spočívá v~tom, že zatímco lidské oko tyto znaky v~textu vůbec nezaznamená, pro stroj jsou to plnohodnotné číselné hodnoty jako každé jiné písmeno. Zkusíme-li si představit, že znak \texttt{U+200B} znamená nulu a~znak \texttt{U+200C} jedničku, zjistíme, že do úplně obyčejné věty o~počasí lze mezi jednotlivá slova poschovávat celé věty v~binárním kódu.

To, co dříve bývalo hříčkou kryptografů, dnes běžně využívají automatizované skripty a~velké jazykové modely jako neviditelný vodoznak (\emph{watermarking}). Zkopírujete-li si z~webu odstavec textu, často si s~ním do svého souboru přenesete i~skrytý otisk, podle něhož lze zpětně vysledovat, odkud text pochází a~kdo jej vygeneroval.

\textbf{Zmatek v překladačích a příkazové řádce}
Ještě nepříjemnější situace nastává, když takový text vložíme do zdrojového kódu programu. Počítačový překladač totiž není navržen k~tomu, aby odhadoval, co jsme měli na mysli; čte bajt po bajtu s~naprostou doslovností:
\begin{itemize}
\item \textbf{Překladače jazyka C (\texttt{gcc}, \texttt{clang}):} Narazí-li kompilátor v~kódu na nezlomitelnou mezeru (\texttt{0xC2 0xA0}) nebo nulový znak zkopírovaný z~prohlížeče, zastaví se s~hlášením \texttt{error: stray '\textbackslash{}302' in program}. Na obrazovce přitom vidíte zcela čistý řádek bez jediné chyby.
\item \textbf{Python a~odsazování bloků:} V~jazyce Python určují mezery na začátku řádku samotnou logiku programu. Připlete-li se mezi běžné mezery (\texttt{0x20}) jediný neviditelný znak, program skončí chybou \texttt{SyntaxError: invalid non-printable character U+200B} a~začátečník i~zkušený programátor nad tím může strávit dlouhé minuty marného hledání.
\item \textbf{Příkazový řádek (Bash):} Neviditelný znak na konci prvního řádku skriptu (\texttt{\#!/bin/bash\textbackslash{}u200b}) způsobí, že operační systém ohlásí \texttt{no such file or directory}. Hledá totiž program jménem \texttt{bash} s~neviditelným znakem na konci.
\end{itemize}

\textbf{Návrat k poctivému textu}
Chceme-li si zachovat důvěru v~to, co čteme a~píšeme, musíme trvat na starém dobrém pravidle: co je v~souboru, má být vidět i~očima. V~naší síti jsme si proto napsali drobný nástroj \texttt{clip-sanitizer}, který při kopírování textu přes schránku všechny tyto skryté značky tiše odstraní. Text tak zůstává tím, čím má být — poctivým prostředkem dorozumění mezi lidmi i~se strojem.
""",

    "02_studentske_revoluce_statni_media": r"""
Projdete-li se v~těchto listopadových dnech podvečerní Prahou — kolem Národní třídy nebo vzhůru na Kavčí hory — narazíte na hloučky studentů s~kartony od banánů popsanými tlustým černým fixem. Stojí v~sychravém větru, pískají na píšťalky a~připomínají vládním úředníkům, že veřejnoprávní rozhlas a~televize nepatří žádné politické straně. Je to obraz, který se v~českých dějinách vrací s~téměř železnou pravidelností, a~přesto má v~roce 2026 zvláštní, trochu paradoxní příchuť.

\textbf{Kdo dnes stojí před vysílači}
Snaha politického hnutí ANO a~jeho spojenců dosadit do mediálních rad poslušné správce vyvolala odezvu především na vysokých a~uměleckých školách. Vedle spolků jako \emph{Díky, že můžem} a~Studentské komory Rady vysokých škol se ozvaly senáty a~studenti z~DAMU, FAMU, UMPRUM, AVU i~Filozofické fakulty a~Fakulty sociálních věd UK. Přidali se dokumentaristé z~FITESu, Syndikát novinářů a~pražská nezávislá divadla.

Pro každého, kdo zná historii této země, je ten reflex srozumitelný. V~srpnu 1968 se o~svobodu bojovalo před rozhlasem na Vinohradské třídě, v~listopadu 1989 se lámal režim ve chvíli, kdy technici a~redaktoři na Kavčích horách odmítli číst oficiální svodky a~pustili do éteru záběry z~Národní třídy. V~naší paměti je zkrátka hluboce zapsáno, že kdo drží v~ruce vysílač, drží v~ruce i~výklad skutečnosti.

\textbf{Setrvačnost myšlení dvacátého století}
Zde si ale musíme položit jednoduchou otázku: proč o~tyto budovy dnes politici vůbec tak úporně usilují? Odpověď spočívá v~setrvačnosti. Lidé, kteří dnes řídí velké politické aparáty, vyrostli ve dvacátém století. V~jejich představách je televizní obrazovka v~sedm hodin večer stále tím ústředním ohništěm, kolem něhož sedí celý národ a~čeká, co se dozví.

U~starší generace jejich voličů to do značné míry stále platí. Na druhou stranu u~dvacetiletých studentů, kteří dnes mrznou s~transparenty na Kavčích horách, je situace přesně opačná: téměř nikdo z~nich klasickou lineární televizi doma nemá a~ani ji nesleduje. Jejich informační svět běží po síti — v~malých redakcích, podcastech, šifrovaných kanálech a~komunitních fórech. Vtip spočívá v~tom, že studenti na ulici vlastně nebrání své vlastní médium, ale svobodu úsudku svých rodičů a~prarodičů.

\textbf{Nedělní odpoledne s ovladačem v igelitu}
Tuto mezigenerační propast si člověk nejlépe uvědomí při nedělním obědě u~rodičů. Byt voní vývarem a~kávou v~skleničce, na stole leží bábovka, ale v~rohu pokoje běží naplno obrovská plochá televize. Dálkový ovladač je pečlivě zabalený v~průhledném igelitovém sáčku, aby se neošoupala tlačítka, a~hlasitost je vytočená vysoko nad běžný hovor.

Zkusíte-li uprostřed odpoledne vyprávět, na čem zrovna pracujete v~dílně, otec zvedne ruku a~řekne: \emph{„Počkej chvíli, teď mluví premiér, musíme slyšet, co říkají.“} Sedíte pak v~křesle, díváte se na žlutou lištu s~nápisem o~zdražení másla a~dojde vám, že žádný politický boj o~vysílače nenahradí obyčejný, trpělivý rozhovor u~jednoho stolu — nejlépe ve chvíli, kdy se ten blikající stroj v~rohu aspoň na hodinu vypne.
""",

    "03_critical_engineering_manifesto_weise7": r"""
Aniž bychom si to v~každodenním provozu plně uvědomovali, naše současná kultura i~způsob, jakým přemýšlíme, jsou formovány technickými nástroji daleko více, než je na první pohled zřejmé. Většinu programů a~zařízení jsme si zvykli pouze pasivně přijímat jako hotové krabičky. Přijmeme-li však roli pouhého spotřebitele, přijímáme s~ní nevědomky i~zájmy a~omezení toho, kdo daný přístroj zkonstruoval.

Právě z~této úvahy vzešla v~říjnu roku 2011 v~berlínském ateliéru \emph{Weise7} práce trojice tvůrců — Juliana Olivera, Gordana Savičiće a~Danji Vasilieva — nazvaná \emph{The Critical Engineering Manifesto} (Manifest kritického inženýrství). Protože tento krátký text přesně vystihuje i~ducha naší práce v~Observatoři, uvádím zde jeho úplný český překlad:

\begin{enumerate}
\setcounter{enumi}{-1}
\setlength{\itemsep}{1pt}\setlength{\parskip}{1pt}
\item Kritický inženýr považuje inženýrství za nejvlivnější jazyk naší doby, jenž utváří způsob, jakým se pohybujeme, komunikujeme a~přemýšlíme. Prací kritického inženýra je tento jazyk studovat a~využívat tak, aby odhaloval jeho dopady.
\item Kritický inženýr považuje každou technologii, na které je člověk závislý, za výzvu a~zároveň hrozbu. Čím větší je závislost na určité technologii, tím větší je potřeba zkoumat a~odhalovat její vnitřní fungování — bez ohledu na to, komu patří nebo jaké zákony ji chrání.
\item Kritický inženýr zvyšuje povědomí o~tom, že s~každým technologickým pokrokem přichází výzva pro naši technickou a~politickou gramotnost.
\item Kritický inženýr dekonstruuje a~podněcuje podezření vůči bohatým uživatelským prožitkům.
\item Kritický inženýr vidí skrze iluzi uživatelské přívětivosti až k~formám nesvobodného vlivu a~závislosti.
\item Kritický inženýr ví, že každé inženýrské dílo v~sobě nese světonázor svého tvůrce.
\item Kritický inženýr nepřijímá přirozenost technologií jako hotovou věc; chápe je jako pole neustálých společenských a~politických vyjednávání.
\item Kritický inženýr sleduje vývoj technologií z~historického pohledu, aby pochopil, jak dnešní omezení vyrůstají z~dřívějších rozhodnutí.
\item Kritický inženýr si je vědom, že psaný kód přesahuje do společenské a~psychologické roviny a~upravuje vztahy mezi lidmi a~stroji.
\item Kritický inženýr považuje exploit — tedy využití nečekané chyby v~systému — za nejžádanější formu odhalení.
\item Kritický inženýr považuje neochvějnou důvěru v~technologii za slabost, kterou je třeba podrobit zkoušce.
\end{enumerate}

\textbf{Empirická práce na hraně zákona}
Za povšimnutí zde stojí zejména desátý bod: práce s~chybou a~přímým zásahem do sítě. Když skupina v~berlínském Neuköllnu na adrese Weisestraße~7 pracovala, nestavěla neškodné galerijní objekty. Jejich přístroj \emph{PRISM: The Beacon Frame} v~roce 2013 na festivalu Transmediale přímo v~sále zachytával rádiový provoz mobilních telefonů, aby návštěvníkům na vlastní oči ukázal, jak fungují státní odposlechy. Reakce na sebe nenechala dlouho čekat — spolková kriminální policie (BKA) tehdy autorům pohrozila okamžitým zabavením techniky a~trestním stíháním.

I~po rozchodu původního berlínského ateliéru v~těchto přístupech všichni tři autoři pokračují — ať už jde o~klimatické a~síťové simulace Juliana Olivera, výzkum na univerzitě v~Salzburgu u~Gordana Savičiće, nebo rozbory síťové infrastruktury Danji Vasilieva. Jejich práce nám připomíná jednoduchou věc: chceme-li si v~dnešním světě udržet určitý stupeň svobody, nesmíme se bát otevřít kryt stroje a~podívat se, kam skutečně vedou jeho dráty.
""",

    "04_zprava_z_eldaru_klokanek_nebezpecna_kniha": r"""
Když se dnes hovoří o~internetu, většina lidí si představí několik obřích sociálních sítí a~vyhledávačů. Zapomínáme přitom, že skutečná síť vznikala zdola — jako soustava malých, nezávislých serverů, které spravovali konkrétní lidé pro své přátele, divadelníky, básníky a~kutily. Jedním z~nejcennějších takových ostrovů v~českém prostředí zůstává už od devadesátých let komunitní server \texttt{Eldar.cz}.

\textbf{Co dnes chystá Klokánek}
Za chodem Eldaru stojí po desetiletí Petr „Klokánek“ — člověk, který v~sobě spojuje trpělivost systémového správce s~prací kameramana, fotografa a~divadelního technika. Podíváme-li se na jeho současné zápisy, vidíme práci, která plynule přechází mezi péčí o~linuxové servery a~živou kulturou:
\begin{itemize}
\item \textbf{Divadlo Viola a~film \emph{Voda pro život}:} Klokánek se jako kameraman podílel na vzniku snímku \emph{Voda pro život}, zachycujícího krajinu a~přirozený koloběh vody, jehož projekce a~setkání probíhají v~komorním prostředí pražské Violy na Národní třídě.
\item \textbf{Dokument \emph{Politika rozkladu}:} Ve vysílání České televize se mezitím objevil dokumentární cyklus \emph{Politika rozkladu}, zkoumající proměny společenské důvěry a~veřejného prostoru, na jehož obrazové stránce se rovněž podílel.
\end{itemize}

\textbf{Jedenáctý rok Nebezpečné knihy}
Pro čtenáře našeho samizdatu je však na serveru \texttt{Eldar.cz} patrně nejzajímavější nenápadný, leč vytrvalý projekt, který Klokánek připravuje společně s~legendárním pražským chemikem a~kyberpunkerem vystupujícím pod přezdívkou \textbf{Shaddack}: rukopis nazvaný prostě \emph{Nebezpečná kniha}.

Kniha vzniká už jedenáctým rokem (2015–2026) a~v~těchto týdnech prochází závěrečnými úpravami před vydáním. Nejde o~žádnou senzacechtivou příručku, ale o~poctivý návrat k~empirickému poznávání hmotného světa. V~době, kdy se školní výuka chemie a~fyziky ze strachu z~předpisů zredukovala na sledování videí na tabletu, shrnuje \emph{Nebezpečná kniha} klasické laboratorní postupy, pyrotechnické a~elektrotechnické pokusy, práci se sklem, kovy i~reálnými chemikáliemi.

Platí zde totéž, co u~programování: žádná teorie nenahradí chvíli, kdy si člověk věc sám vyzkouší rukama, cítí pach síry nebo kalafuny z~pájky a~nese za svůj pokus vlastní odpovědnost. Že taková kniha vychází právě na nezávislém serveru Eldar, je vcelku logické — svobodné myšlení potřebuje svobodnou půdu.
""",

    "05_pad_burzy_v_nyc_spekulanti": r"""
Sledujeme-li v~těchto dnech grafy z~newyorské burzy (NYSE), vidíme obraz, který finanční komentátoři rádi popisují dramatickými slovy. Po zprávách o~volební prohře Donalda Trumpa a~nejistotě kolem celních a~daňových opatření zamířily křivky hlavních indexů prudce dolů. Během několika hodin se z~tabulek vypařily stovky miliard dolarů účetní hodnoty.

\textbf{Pravidlo „Spekulanti budou spekulovat“}
Pokusíme-li se na tento jev podívat s~odstupem člověka, který pracuje se signály a~zpětnou vazbou, zjistíme, že burzovní panika vlastně není žádnou záhadou. Dnešní finanční trhy již z~velké části neobsluhují lidé, nýbrž vysokofrekvenční obchodní algoritmy (\emph{High-Frequency Trading}). Tyto programy nečtou knihy a~nepřemýšlejí o~skutečné užitné hodnotě práce; sledují pouze okamžitou odchylku kurzu a~rychlost změny v~řádu milisekund.

Jakmile se v~takovém systému objeví nečekaný politický podnět, spustí se jednoduchá kladná zpětná vazba: první automat prodá, čímž sníží cenu, na což druhá řada automatů okamžitě zareaguje dalším prodejem. Říkáme tomu prostou větou: \emph{spekulanti budou spekulovat}. Stroj zde opět neví, co počítá — pouze s~obrovskou rychlostí násobí nervozitu svých tvůrců.

\textbf{Dvě nesouměřitelné veličiny: burzovní index a 50 Hz}
Pro názornost si můžeme vedle sebe položit dva grafy z~téhož odpoledne. Na prvním grafu z~Wall Street padají akcie o~procenta během několika minut, jako by se svět ocitl na pokraji zániku. Na druhém grafu, který v~týž okamžik vykresluje naše měřicí stanice v~Praze na periferii Vinohrad, běží frekvence evropské elektrické sítě na hodnotě 50,004~Hz.

Rozdíl mezi těmito dvěma křivkami je poučný. Burzovní index je čistě dohodnutá abstrakce, která se může změnit jediným výrokem v~televizi. Frekvence 50~Hz v~zásuvce naproti tomu odráží skutečnou fyzikální práci: otáčky těžkých turbín, spotřebu soustruhů v~dílnách, rozjezd tramvají a~vyhřáté pece v~pekárnách.

Když v~New Yorku spadne graf, pec v~pekárně na Vinohradech hřeje úplně stejně jako včera, kvásek v~kádích dál pracuje a~studený spoj na desce plošných spojů musíte stejně vzít do ruky a~přepájet. Pamatovat na tento rozdíl mezi účetní iluzí a~hmotnou prací je v~dnešní době docela dobrý způsob, jak si zachovat klidnou mysl.
""",

    "06_kuriozity_tydne_vyskov_zlodeji": r"""
Čtení technických zpráv a~síťových protokolů je někdy dobré proložit pohledem do běžných městských svodek. Karel Čapek svého času v~\emph{Lidových novinách} s~oblibou sbíral drobné soudničky a~pouliční příhody, protože v~nich bývá o~povaze člověka řečeno více než v~tlustých sociologických spisech. Uplynulý týden přinesl z~Moravy i~z~Čech několik přesně takových momentů.

\textbf{Zdvořilost na přechodu ve Vyškově}
Nejhezčí příhoda tohoto týdne se odehrála v~noci ve Vyškově. Dva muži se tam vloupali do zaparkovaného auta, posbírali z~něj nářadí a~s~plnou náručí lupu pospíchali pryč. Když dorazili k~přechodu pro chodce, přijíždělo po silnici auto. Řidič před přechodem slušně přibrzdil a~dal oběma chodcům přednost.

Oba muži byli natolik dobře vychovaní, že uprostřed přechodu zpomalili, otočili se k~čelnímu sklu, uctivě smekli a~zamávali řidiči na poděkování. Vtip spočíval v~tom, že v~zastaveném voze seděla policejní hlídka, která právě projížděla městem a~podle popisu z~vysílačky hledala pachatele čerstvé krádeže. Když policisté pod pouliční lampou uviděli v~náručí zdvořilých chodců kradené vrtačky, stačilo jen otevřít dveře.

Je na tom něco odzbrojujícího: i~člověk, který jde v~noci krást, má v~sobě z~domova tak pevně vštípený návyk poděkovat na přechodu, že mu to v~danou chvíli nedá.

\textbf{Dva další střípky z kraje}
Podobně úsměvnou zprávu přinesli hasiči z~Brněnska, které v~noci přivolali k~hořícímu kontejneru. Na místě našli podnapilého muže, jenž se snažil oheň uhasit tím, že do popelnice postupně naházel celý svůj čerstvý nákup včetně dvou bochníků chleba a~sáčku brambor, načež hasičům s~vážnou tváří vysvětloval, že kontejner zaútočil jako první.

A~do třetice se na severu Čech podařilo muži přinést na policejní služebnu nalezenou peněženku s~doklady — přičemž při sepisování protokolu o~poctivém nálezu vyšlo najevo, že na samotného nálezce je již půl roku vydán celostátní příkaz k~dodání do výkonu trestu.

Vedle světa chladných algoritmů, které se nikdy nespletou a~nikdy neztratí hlavu, působí tato drobná lidská nešikovnost vlastně docela útěšně.
""",

    "07_bob_dylan_u_papeze_bologna_1997": r"""
Ve středu 4.~listopadu 2026 se v~římském Apoštolském paláci odehrálo krátké setkání, jehož fotografie stojí za pozornější pohled. Pětaosmdesátiletý americký písničkář Bob Dylan si uprostřed italské části svého koncertního turné odskočil do Vatikánu, aby se v~knihovně paláce soukromě setkal se současným papežem \textbf{Lvem XIV.} (vlastním jménem Robert Francis Prevost, který byl zvolen 8.~května 2025 po odchodu papeže Františka jako vůbec první americký papež v~dějinách).

\textbf{Černá kapuce a bílá klerika}
Podíváme-li se na snímek z~tohoto setkání, zaujme nás nejprve jeho naprostá neokázalost. Proti papeži Lvu XIV. v~tradiční bílé klerice stojí Bob Dylan v~dlouhém černém kabátě, černých rukavicích a~černé mikině s~kapucí vytaženou vysoko na hlavu. Nevypadá jako slavná hudební hvězda na státní návštěvě, ale spíše jako starý potulný mnich nebo železniční tulák z~balad třicátých let, který se zastavil na kus řeči.

Za tímto obrazem se přitom skrývá docela prostá lidská blízkost. Proti sobě zde stáli dva muži z~amerického Středozápadu, kteří dostali při narození totéž křestní jméno: \textbf{Robert Allen Zimmerman} z~hornického městečka Hibbing v~Minnesotě a~\textbf{Robert Francis Prevost} z~dělnického předměstí Chicaga v~Illinois, augustiniánský řeholník, jenž strávil dlouhá léta jako misionář v~Peru.

\textbf{Růženec, Letopisy a zapomenutá píseň z roku 1963}
Setkání, které pomohl domluvit vatikánský teolog P.~Antonio Spadaro, doprovodila tichá výměna darů. Papež Lev XIV. předal Dylanovi požehnaný růženec, zatímco Dylan věnoval papeži výtisk své vzpomínkové knihy \emph{Chronicles: Volume One} (\emph{Letopisy}).

Zajímavá je ale především nit, která oba muže propojila již o~několik měsíců dříve. V~červenci 2026 totiž papež Lev XIV. v~předmluvě k~vatikánské knize o~míru citoval verše z~Dylanova nevydaného protijaderného textu z~roku 1963 \emph{„Go Away You Bomb“} (\emph{„Nenávidím bombu, která ničí lidstvo, nenávidím všechnu tu zvrácenou šílenost...“}):
\begin{quote}
\emph{„I hate a bomb that destroys humanity, I hate all this twisted insanity... Go away you bomb, dissolve in the rain!“}
\end{quote}
Je v~tom kus tiché poezie dějin: text, který dvaadvacetiletý písničkář načrtl v~roce 1963 na papír pro folkloristku Izzy Youngovou v~newyorském Greenwich Village, se po třiašedesáti letech vrací v~textu římského biskupa.

\textbf{Oblouk devětadvaceti let: od Bologně 1997 k listopadu 2026}
Tato listopadová návštěva zároveň uzavírá oblouk, který začal před devětadvaceti lety. Když Dylan 27.~září 1997 vystoupil na eucharistickém kongresu v~Bologni před Janem Pavlem II. a~třemi sty tisíci mladých lidí, zahrál tehdy \emph{Knockin' on Heaven's Door} a~\emph{A~Hard Rain's A-Gonna Fall}. Jan Pavel II. tehdy ve svém kázání odpověděl na \emph{Blowin' in the Wind} myšlenkou, že odpověď skutečně vane ve větru — ale v~dechu Ducha svatého. Tehdejší kardinál Joseph Ratzinger naproti tomu ve svých pamětech neskrýval pochybnosti, zda má „prorok pop-kultury“ na takovém shromáždění vůbec vystupovat.

V~listopadu 2026 už o~žádném sporu nebylo slyšet. Dva stárnoucí krajané ze Středozápadu si v~tichu knihovny podali ruce — jako by chtěli připomenout, že dobrá píseň a~tichá modlitba mají k~sobě mnohem blíže, než se zvenčí zdá.
""",

    "08_slevovy_kartel_lidl_albert_penny": r"""
Zajdete-li dnes ráno pro chleba, máslo a~mléko do kteréhokoli velkého obchodního řetězce — ať už se jmenuje Lidl, Albert nebo Penny — ocitnete se uvnitř zvláštního cenového představení. Kostka másla, která jeden týden stojí sedmdesát korun, se další týden pod červenou cedulí prodává za pětačtyřicet, aby se o~týden později tatáž „sleva“ na haléř přesně přestěhovala do vedlejšího řetězce.

\textbf{Pilová vlna cen a iluze slevy}
Vykreslíme-li si vývoj ceny základních potravin v~čase do jednoduchého grafu, nedostaneme přímku ani plynulou křivku, ale pravidelnou pilovou vlnu. Princip této hry je přitom docela prostý. Obchodní řetězce nejprve na krátkou dobu vystřelí běžnou cenu vysoko nad skutečné výrobní náklady — často s~marží přes sto procent. Z~této uměle nastavené výšky pak spustí hlasitou slevovou akci o~třicet či čtyřicet procent.

Zákazník má pocit, že výhodně ušetřil, ačkoli ve skutečnosti zaplatil přesně tolik, kolik by daná věc měla stát v~běžném, klidném provozu. Výrobci a~zemědělci jsou přitom tlačeni k~nejnižším výkupním cenám a~většina zisku končí v~marži prostředníka.

\textbf{Sledovací aplikace místo věrnosti}
V~posledních letech přibyl k~papírovým letákům ještě jeden nástroj: mobilní aplikace v~telefonu. U~pokladny dnes běžně vidíte dvojí cenovku — jednu přijatelnou pro majitele aplikace a~druhou, citelně vyšší, pro člověka, který chce prostě zaplatit hotově a~odejít.

Zde si musíme uvědomit, co se u~pokladny vlastně směňuje. Ta zdánlivá sleva dvaceti korun na nákupu není darem; je to platba za to, že odevzdáte podrobný digitální záznam o~svém životě. Stroj v~databázi řetězce si spojí vaše telefonní číslo, bankovní kartu, přesný čas nákupu i~složení vašeho košíku. Na základě těchto dat pak algoritmy nezkoumají, jak potraviny zlevnit, ale kam až lze cenu příště napnout, než zákazník přestane nakupovat.

\textbf{Jednoduchá obrana v domácnosti}
Cesta ven z~tohoto kolotoče nevyžaduje žádné složité opatření. Stačí nepoužívat sledovací aplikace u~pokladny, platit tam, kde to jde, hotovostí a~základní suroviny — brambory, mouku, vejce či pečivo — brát přímo od menších pekařů a~pěstitelů v~okolí. Stejně jako u~softwaru zde platí, že nejzdravější vztah vzniká tehdy, když mezi člověkem a~výsledkem práce stojí co nejméně zbytečných prostředníků.
""",

    "09_kucharka_v_pascalu_heroutova_kamila": r"""
Při hloubkové archeologii archivních disků stanice \texttt{bazina} (svazek \texttt{/mnt/seagate/MIREK DATA/} a~zálohy DOSovských kódů v~\texttt{/mnt/data/archive/kof/dos/p/V/}) jsme učinili objev mimořádného významu: rodinná kuchařka nebyla pouhým pasivním sešitem kulinářských receptů, ale po generace živým, vyvíjeným a~provozovaným softwarovým systémem, který propojoval programátorskou exaktnost se starostí o~teplo domova a~společný stůl.

\textbf{1. Nález v Dejvicích a Bohnicích: Software-salon ALTÁN}
V~archivních souborech jednotky Turbo Pascalu (\texttt{POMUCKY.BAK}) jsme nalezli původní stopu zakladatelky:
\begin{verbatim}
const rec : array[1..3] of string =
  ('S PRIPOMINKAMI SE OBRACEJTE:',
   '  Ing. B. Mikulecky, CSc., Ing. H. Heroutova',
   '  Software-salon ALTAN, Vaclavkova 2, Praha 6');
\end{verbatim}
Ing. Helena Heroutová patřila k~průkopnické generaci českých softwarových inženýrek, které v~80. a~90. letech tvořily procedurální knihovny pro Turbo Pascal a~DOS v~Dejvicích. Na přelomu tisíciletí se koncept rodinné kuchařky přetavil do 32bitové aplikace \texttt{KUCHARKA.EXE} v~Delphi 4 (nalezené v~\texttt{/mnt/seagate/MIREK DATA/Kucharka 2/}).

\textbf{2. 510 zapsaných večeří a obědů: Kronika 1998--2021}
Společně s~binárkou ležely v~archivu databázové soubory \texttt{JIDLA.TXT} a~\texttt{JIDLA-bohnice.TXT}. Jde o~gastronomickou kroniku čítající 510 autentických záznamů rozložených přes více než dvě dekády:
\begin{itemize}
\setlength{\itemsep}{0pt}\setlength{\parskip}{1pt}
\item \textbf{3. srpna 1998:} Zahájení zápisů v~Bohnicích večeří: \emph{„PIZZA“}.
\item \textbf{4. srpna 1998:} \emph{„Špenát, uzené maso, bramborový knedlík [večeře]“}.
\item \textbf{6. září 1998:} Záznam z~dětství: \emph{„Kuře, nudle, ananas (KRYŠTOF) [oběd]“}.
\item \textbf{13. září 1998:} Sváteční stůl: \emph{„Maso -- uzený jazyk, brambory [oslava]“}.
\item \textbf{2019--2021:} Záznamy s~typizací surovin: \emph{„MASO-kuřecí, SMETANA, RÝŽE, kuřecí-srdce“}, \emph{„FAZOLKY, BRAMBOR, SMETANOVÁ OMÁČKA, NIVA“}, \emph{„SÝR SMAŽENÝ, BRAMBOR, TATARSKÁ OMÁČKA“}.
\end{itemize}

\textbf{3. Jádro algoritmu: „Vařit podle surovin“}
Při reverzním inženýrství formuláře \texttt{TForm1} a~událostí \texttt{DoporucODblClick} a~\texttt{DoporucDDblClick} v~\texttt{KUCHARKA.EXE} vyšlo najevo, v~čem spočívala skutečná síla programu:
\begin{enumerate}
\setlength{\itemsep}{0pt}\setlength{\parskip}{1pt}
\item \textbf{Vaření podle surovin:} Kuchař zadal, co má ve špajzu a~lednici (\emph{brambory, maso, smetana, vejce, špenát}). Algoritmus prohledal databázi a~ohodnotil recepty podle počtu shodných surovin.
\item \textbf{Dávno nevařeno (\texttt{DoporucD}):} Program spočítal čas od posledního navaření pokrmu a~nabídl jídla, která rodina dlouho neměla, aby se jídelníček netočil v~kruhu.
\item \textbf{Oblíbená jídla (\texttt{DoporucO}):} Frekvenční analýza vyhodnocovala stálice rodiny (smažený sýr 32$\times$, milánské špagety 29$\times$, domácí lečo 27$\times$, rizoto 25$\times$, řízek 24$\times$, sekaná 23$\times$, bramborák 22$\times$).
\end{enumerate}

\textbf{4. Obnovený Free Pascal: kucharka.pas (2026)}
V~duchu naší offline-first doktríny jsme obě větve paměti sjednotili do moderního zdrojového kódu \texttt{kucharka.pas}, zkompilovaného pomocí Free Pascalu (\texttt{fpc -O2}) do binárky \texttt{kucharka} a~nasazeného i~na webu \texttt{pešek.com/kucharka/}.

Program v~terminálu spojuje:
\begin{itemize}
\setlength{\itemsep}{0pt}\setlength{\parskip}{1pt}
\item \textbf{Plné recepty z ručního sešitu Kamily Peškové} s~gramážemi a~postupy: Zavářená kmínová polévka pro dva, Dělové koule, Vosí hnízda s~rumovým krémem, Kočičí oči s~rybízovou marmeládou, Kuře na česneku a~slanině, Sváteční taštičky s~vepřovým masem, Zapečené fleky se špenátem a~Kuřecí srdíčka na smetaně s~rýží.
\item \textbf{Algoritmus Vařit podle surovin:} Interaktivní dotaz na zásoby ve špajzu s~okamžitým vyčíslením shody ingrediencí.
\item \textbf{Doporučení Dávno nevařeno a Železnou statistiku oblíbených jídel.}
\end{itemize}

Software dokazuje, že rodinné programátorské řemeslo nevzniklo ve vzduchoprázdnu korporací, nýbrž u~teplého sporáku v~Dejvicích a~Bohnicích, z~lásky k~lidem a~dobrému jídlu.
""",

    "10_ceny_benzinu_rocni_graf_predikce_2027": r"""
Když se člověk dívá na stojany čerpacích stanic za uplynulý rok (listopad 2025 až listopad 2026), vidí na první pohled zdánlivě náhodné kolísání mezi 34 a~39 korunami za litr Naturalu~95. Převedeme-li si ale tato čísla do roční časové řady a~porovnáme-li je se světovou cenou ropy Brent a~kurzem koruny, vystoupí před námi poměrně čitelná soustava několika spojených nádob.

\textbf{Co jsme naměřili v uplynulém roce}
V~zimních měsících přelomu let 2025 a~2026 se cena u~českých stojanů držela v~klidnějším pásmu kolem 34,80 až 35,50~Kč za litr. Na jaře a~v~létě 2026 následoval obvyklý sezónní nárůst spojený s~vyšší poptávkou po pohonných hmotách a~napětím v~Rudém moři a~Perském zálivu, kdy se průměrná cena přiblížila k~hranici 38,90~Kč. Na podzim pak křivka opět mírně klesla k~hodnotám kolem 35,60~Kč.

Za povšimnutí zde stojí zajímavá asymetrie, kterou zná každý řidič z~vlastní zkušenosti: zdraží-li surová ropa na burze v~Rotterdamu, projeví se to na českých stojanech během několika málo dnů. Když však cena ropy stejným tempem klesne, trvá návrat cen u~čerpacích stanic celé týdny. Rafinérské a~distribuční marže v~tomto mezičase fungují jako jednosměrná západka.

\textbf{Technická změna: rozšíření ropovodu TAL-Plus}
Z~hlediska fyzické infrastruktury přinesl rok 2026 jednu podstatnou změnu: plný náběh rozšířeného alpského ropovodu \textbf{TAL-Plus} z~italského přístavu Terst přes Alpy do střední Evropy. České rafinérie v~Litvínově a~Kralupech se tím po desetiletích definitivně odpoutaly od závislosti na východním ropovodu Družba. Ze strojařského a~bezpečnostního pohledu jde o~krok správným směrem, byť přepravní poplatky a~přístavní logistika drží základní nákladovou hladinu o~něco výše než v~minulé dekádě.

\textbf{Výhled na rok 2027 a povolenky ETS 2}
Pokusíme-li se odhadnout vývoj pro nadcházející rok 2027, musíme vedle ceny samotné suroviny započítat novou proměnnou: připravované rozšíření evropského systému emisních povolenek na silniční dopravu a~vytápění budov (\textbf{EU ETS~2}).

Při uvažované ceně povolenky kolem 45 až 55~eur za tunu oxidu uhličitého vychází prostým výpočtem přímý dopad na jeden litr benzínu zhruba na 2,80 až 3,60~Kč (včetně DPH). Nezmění-li se výrazně cena ropy Brent, posune se tím běžné klidové pásmo Naturalu~95 v~roce 2027 z~dnešních 35–37~Kč do rozmezí přibližně \textbf{38 až 42~Kč za litr}. Jako u~každé predikce složitého systému je i~tuto hodnotu třeba brát jako orientační rámec — ukazuje však, že do ceny dopravy bude stále více promlouvat regulace než samotná těžba.
""",

    "11_bombove_hrozby_ruzyne_a_prazsky_blackout": r"""
V~uplynulých dnech muselo pražské Letiště Václava Havla na Ruzyni opakovaně čelit anonymním výhrůžkám o~uložení výbušniny. Provoz se zastavil, na plochu vyjeli pyrotechnici a~hasiči, cestující čekali v~halách — a~na druhém konci planety patrně seděl člověk, kterému k~vyvolání celého tohoto manévru stačilo odeslat několik řádků textu přes anonymizovaný poštovní server.

\textbf{Nepoměr nákladů v síťovém světě}
Podíváme-li se na takovou událost očima systémového inženýra, vidíme v~ní především obrovskou asymetrii. Odeslání falešné zprávy přes zřetězené VPN uzly nebo brány sítě Tor nestojí útočníka téměř žádnou práci ani peníze. Na straně fyzického světa však týž podnět ze zákona spouští složitý bezpečnostní protokol: výjezd desítek složek, odklon letadel a~škody v~řádu milionů korun.

Je to obecnější vlastnost dnešních propojených systémů: čím je infrastruktura centralizovanější a~složitější, tím snáze ji lze vyvést z~rovnováhy nepatrným vnějším impulzem.

\textbf{Jak je napájena Praha: tři klíčové rozvodny}
Ještě zřetelněji se tato křehkost ukazuje u~elektrické sítě. Praha jako město v~sobě nemá žádný velký zdroj elektrického výkonu, který by ji dokázal samostatně uživit. Celá metropole je napájena zvenčí prostřednictvím nadřazené přenosové soustavy 400~kV a~transformována do městského okruhu 110~kV ve třech hlavních uzlech:
\begin{enumerate}
\item \textbf{Rozvodna Chodov (400/110~kV):} Klíčový jižní uzel, jehož porucha v~minulosti již několikrát ukázala, jak rychle může zhasnout pravý břeh Vltavy.
\item \textbf{Rozvodna Malešice / Běchovice:} Východní napájecí větev pro průmyslové a~obytné čtvrtě.
\item \textbf{Rozvodna Řeporyje / Třeboradice:} Západní a~severní přívod do metropole.
\end{enumerate}

\textbf{Co se děje při výpadku v prvních dvou hodinách}
Zkusíme-li si představit současný výpadek dvou z~těchto uzlů, zjistíme, že moderní město je vlastně soustavou čerpadel a~relé závislých na nepřetržitém přísunu proudu:
\begin{itemize}
\item \textbf{0. až 5. minuta:} Zastavují se soupravy metra a~tramvají, zhasíná řízení křižovatek. Nemocnice a~letiště přecházejí plynule na dieselagregáty.
\item \textbf{15. až 45. minuta:} Vypadávají tlakové přečerpávací stanice vodovodní sítě ve vyšších patrech panelových a~činžovních domů a~oběhová čerpadla dálkového vytápění.
\item \textbf{60. až 120. minuta:} Dochází kapacita záložních baterií na běžných základnových stanicích mobilních operátorů (BTS). Jakmile zhasnou převaděče na střechách, přestávají fungovat mobilní telefony i~platební terminály v~obchodech.
\end{itemize}

Nemá smysl z~toho propadat panice; přenosová soustava ČEPS je řízena velmi zkušenými dispečery a~má své kruhové zálohy. Přesto je dobré si čas od času připomenout, že všechny naše chytré aplikace končí přesně v~okamžiku, kdy se v~transformátoru na kraji města rozpojí jistič — a~že mít v~dílně nabitou baterii, kanystr vody, trochu hotovosti a~funkční rádio na kličku není žádná výstřednost, ale prostá opatrnost.
""",

    "12_sonifikace_po_ranu_probouzeni_site": r"""
Hlavní doménou programovacích prostředí, jako je \emph{Processing} nebo \emph{SuperCollider}, je schopnost vytvářet „živé“ programy — tedy programy běžící v~reálném čase, které přímo reagují na své okolí. Stejně jako jsem v~knize o~\emph{Processingu} používal výraz \emph{syntetický obraz} pro obraz složený z~logických prvků v~čase, pracujeme v~naší dílně na periferii Vinohrad se \emph{syntetickým zvukem}, který v~reálném čase převádí do slyšitelné podoby chvění elektrické sítě.

\textbf{Cívka u zdi místo ranního budíku}
Spustíte-li brzy ráno kolem páté hodiny na starém ThinkPadu \texttt{t520} zvukový server \texttt{scsynth}, nepotřebujete k~němu připojovat mikrofon. Jako čidlo nám slouží obyčejná induktivní cívka z~vyřazeného telefonního relé, položená u~zdi poblíž rozvodu 230~V. Program v~reálném čase měří průchody nulou a~s~vysokou přesností sleduje, jak se síťová frekvence odchyluje od jmenovité hodnoty 50,000~Hz.

Samotnou frekvenci 50~Hz lidské ucho vnímá jen jako hluboké, jednotvárné bručení, na kterém nepoznáte změnu o~několik setin hertzu. Vtip sonifikace spočívá v~tom, že tuto nepatrnou odchylku $\Delta f = f - 50\text{ Hz}$ v~programu zesílíme a~navážeme na ni parametry zvukové syntézy.

\textbf{1. Noční klid (03:30–04:45)}
Mezi třetí a~pátou hodinou ranní celé město spí. Těžké parní a~vodní turbíny elektráren se otáčejí v~klidné rovnováze a~frekvence v~celoevropské síti plave jen v~úzkém rozmezí $\pm 10\,\text{mHz}$ kolem padesáti hertzů. Ve sluchátkách je v~tuto dobu slyšet klidný, čistý souzvuk s~velmi pomalými zázněji, které připomínají pravidelný dech spícího člověka.

\textbf{2. Ranní záběr města (05:15–06:00)}
Kolem čtvrt na šest se však obraz začne proměňovat. V~pekárnách se zapínají pece, v~měnírnách Dopravního podniku naskakují napaječe pro první ranní tramvaje a~v~tisících kuchyní se současně rozsvěcují světla a~varné konvice.

Tento náhlý odběr si bere energii přímo z~setrvačnosti rotujících turbín v~elektrárnách. Otáčky generátorů nepatrně klesnou a~frekvence sítě se během několika minut propadne z~50,010~Hz k~hodnotě 49,940~Hz. V~našem programu se tato změna projeví ve třech krocích:
\begin{enumerate}
\setlength{\itemsep}{0pt}\setlength{\parskip}{1pt}
\item \textbf{Zrychlení záznějů (heterodyn):} Rozdíl mezi pevným vnitřním kmitočtem 50,000~Hz a~klesající frekvencí sítě zrychlí tepání zvuku na 6 až 8 pulzů za sekundu.
\item \textbf{Otevření FM spektra:} Modulační index v~\emph{SuperCollideru} je navázán na druhou mocninu odchylky. Jak frekvence klesá, z~čistého tónu začnou vystupovat vyšší harmonické složky a~zvuk získá kovový, napjatý témbr.
\item \textbf{Spodní rezonance:} Protože je odchylka záporná ($\Delta f < 0$), otevře program dolní propust se saturací (\texttt{tanh}), takže v~sluchátkách doslova cítíte, jak soustava zabrala do kopce.
\end{enumerate}

O~několik minut později naskočí do regulace přečerpávací elektrárny a~frekvence se pomalu vrací zpět k~50,000~Hz. Zvuk se znovu uklidní. Poslouchat po ránu tento přímý přenos z~elektrické zásuvky má zvláštní kouzlo: dříve než člověk otevře noviny nebo vyjde na ulici, slyší na vlastní uši, jak se celé město kolem něj probudilo do práce.
""",

    "13_markovovy_retezce_prezidentsky_projev_a_legrace_roku_2014": r"""
\subsubsection*{I. NÁLEZ V ARCHIVU: JEDEN STISK KLÁVESY}
Procházíme-li starší adresáře v~našem \emph{sketchbooku} z~let 2014 až 2016, narazíme mezi tehdejšími experimenty v~\emph{Processingu} na drobný program nazvaný \texttt{MarkovSpeech.pde} (příbuzný skic \texttt{markovChainGenerator.pde} a~\texttt{markovsTTS.pde}). Program má po spuštění jen černé okno, žluté neproporcionální písmo a~krátký nadpis:

\texttt{ONE-BUTTON PRESIDENTIAL SPEECH [NEURAL LLM PRECURSOR]}

Ovládání je zredukováno na jedinou klávesu. Kdykoli stisknete mezerník, vypíše program do okna nový odstavec slavnostního projevu:
\begin{quote}
„Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a~společenský smír. Důvěra v~instituce pramení z~čistého svědomí a~práce. Pravda a~láska musí zvítězit nad lží a~nenávistí v~této chvíli, kdy hospodářská síla a~technologická tvořivost tvoří budoucnost...“
\end{quote}
Čtete-li tyto věty nahlas, okamžitě v~nich uslyšíte známou kadenci novoročních projevů z~Pražského hradu — zvláštní směsici obratů T.~G.~Masaryka, Václava Havla, Václava Klause i~Miloše Zemana. Věty mají správnou českou stavbu, přirozeně plynou a~tváří se nesmírně závažně. Přitom v~nich není vůbec žádná myšlenka.

\subsubsection*{II. JAK FUNGUJE MARKOVŮV ŘETĚZEC}
To, co na obrazovce působí jako státnická úvaha, řídí ve skutečnosti jeden z~nejjednodušších statistických postupů vůbec. Když ruský matematik Andrej Andrejevič Markov v~roce 1906 ručně počítal střídání samohlásek a~souhlásek v~Puškinově \emph{Evženu Oněginovi}, popsal proces, v~němž pravděpodobnost následujícího stavu závisí pouze na stavu právě probíhajícím, nikoli na celé předchozí historii:
\begin{equation*}
\begin{aligned}
P(X_{t+1} = x &\mid X_t = x_t, \dots, X_0 = x_0) \\
&= P(X_{t+1} = x \mid X_t = x_t)
\end{aligned}
\end{equation*}
Jednoduše řečeno, program si nejprve pomocí funkce \texttt{loadStrings()} načte textový soubor se starými projevy a~rozebere jej na dvojice sousedních slov. Zjistí například, že po slově \texttt{historické} následuje v~sedmdesáti procentech případů slovo \texttt{křižovatce} a~ve třiceti procentech slovo \texttt{chvíli}.

Při generování pak stroj nedělá nic jiného, než že si u~každého slova hodí pomyslnou kostkou a~vybere jedno ze slov, která po něm v~původních projevech nejčastěji následovala. Jak jsem psal už v~úvodu příručky k~\emph{Processingu}: \emph{stroj neví, co počítá, ale dokáže spočítat i~to, co sami nevíte.}

\subsubsection*{III. ČEMU JSME SE SMÁLI V ROCE 2014}
Když jsme tento malý program před dvanácti lety pouštěli na dílnách na FAMU nebo večer s~přáteli, pokaždé vyvolal upřímný smích. Za povšimnutí stojí, čemu jsme se tehdy vlastně smáli:
\begin{enumerate}
\item \textbf{Ne chytrosti stroje, ale prázdnotě frází:} Vtip nespočíval v~tom, že by náš čtyřicetiřádkový kód v~\emph{Processingu} začal myslet. Vtip spočíval v~odhalení, jak strnulý a~předvídatelný je jazyk oficiální politiky. Ukázalo se, že slavnostní projevy se točí v~tak úzkém kruhu ustálených obratů, že je dokáže věrně napodobit i~obyčejná tabulka pravděpodobností.
\item \textbf{Dadaistická hříčka v kapse:} Vnímali jsme to jako přímé pokračování dadaistických básní Tristana Tzary tahajících výstřižky z~klobouku nebo literárních dílen skupiny Oulipo. Nikoho v~místnosti by tehdy nenapadlo hledat v~takovém programu rozum nebo vědomí; byla to prostě názorná technická karikatura.
\end{enumerate}

\subsubsection*{IV. TÝŽ PRINCIP O DEKÁDU POZDĚJI}
Podíváme-li se z~této perspektivy na dnešní velké jazykové modely (LLM), zjistíme, že základní matematická kostra zůstala překvapivě podobná:
\begin{equation*}
w_{t+1} \sim \mathcal{P}(W \mid w_1, w_2, \dots, w_t)
\end{equation*}
Rozdíl je v~měřítku. Místo tabulky o~rozměru $50 \times 50$ slov operují dnešní sítě s~miliardami vah, místo jednoho souboru projevů zpracovaly většinu dostupných textů na internetu a~místo jediného předchozího slova berou v~úvahu dlouhé okno kontextu.

Jako pracovní nástroj pro hledání souvislostí nebo psaní kódu je to nepochybně užitečná věc. Přesto je dobré mít v~paměti náš malý žlutý sketch z~roku 2014. Připomíná nám totiž, že plynulá a~gramaticky bezchybná věta ještě sama o~sobě neznamená prožitou zkušenost — a~že zaměňovat statistický odhad dalšího slova za lidské myšlení je omyl, před kterým nás nejlépe ochrání, když si takový malý generátor sami naprogramujeme.
""",

    "14_900_smluv_jednim_klikem_souhlas_s_podminkami_a_tcf": r"""
Otevřete-li si dnes na telefonu nebo v~prohlížeči téměř jakoukoli běžnou zpravodajskou stránku, vyskočí na vás dříve než samotný článek tabulka s~otázkou na soukromí. Dole svítí výrazné, přátelsky zelené tlačítko \emph{„Souhlasím a~přijímám vše“}, zatímco možnost takový souhlas odmítnout bývá schovaná v~nenápadném šedém odkazu vedoucím do spletité nabídky stovek zaškrtávacích políček.

Většina lidí nad tím v~ranním spěchu mávne rukou a~na zelené tlačítko klikne, aby už měla klid a~mohla si přečíst text. Zkusme se ale podívat, co se v~tom zlomku sekundy pod povrchem stránky skutečně odehraje.

\textbf{Co obsahuje řetězec TC String}
Podíváme-li se na malé písmo v~záložce „Naši partneři“, najdeme tam obvykle seznam čítající 148 až 890 různých technologických a~reklamních společností po celém světě. Celý tento mechanismus běží na standardu nazvaném \textbf{TCF (Transparency and Consent Framework)}, který vyvinulo sdružení evropského reklamního průmyslu \emph{IAB Europe}.

Kliknete-li na tlačítko „Přijímám vše“, vygeneruje skript ve vašem prohlížeči zakódovaný textový řetězec (\emph{TC String}). Ten slouží jako digitální plná moc, která stovkám přihlášených firem potvrzuje, že mohou sledovat vaši polohu, typ zařízení, historii čtení a~v~reálném čase (během několika desítek milisekund při načítání stránky v~systému \emph{Real-Time Bidding}) dražit vaši pozornost.

\textbf{Právní i logický rozpor jednoho kliknutí}
Ponecháme-li stranou samotnou technickou stránku věci, narazíme zde na pozoruhodný právní paradox. V~běžném životě platí, že smlouva nebo souhlas vyžadují svobodnou a~uvědomělou vůli. Kdyby před vás u~vchodu do trafiky postavili stoh devíti set papírových smluv v~angličtině a~řekli vám, že bez jejich podpisu vám neprodají noviny, patrně byste se otočili na podpatku.

Na toto pokřivení původního smyslu ochrany osobních údajů (GDPR) již začal reagovat i~Soudní dvůr Evropské unie (rozsudek ve věci \emph{C-604/22 IAB Europe}) a~evropské spotřebitelské organizace. Soud potvrdil jednoduchou věc: samotný identifikační řetězec souhlasu je osobním údajem a~tvarování rozhraní tak, aby člověka únavou dotlačilo k~souhlasu (\emph{dark patterns}), odporuje zásadě svobodné volby.

\textbf{Jak číst web v klidu}
Než se tyto spory promítnou do praxe, můžeme si jako uživatelé pomoci sami. Dobrý blokovač skriptů v~prohlížeči (například otevřený \emph{uBlock Origin} se zapnutými filtry proti obtěžujícím lištám), případně čtení webů přes prosté kanály \emph{RSS} nebo textové protokoly nás této každodenní přetlačované se zeleným tlačítkem spolehlivě zbaví.
""",

    "15_anatomie_nocniho_utoku_ransomware_want_to_cry_a_zachrana_dellu": r"""
Při práci se stroji platí, že nejcennější zkušenosti člověk obvykle nezíská, když všechno hladce funguje, ale ve chvíli, kdy se něco pokazí. Přesně takovou lekci nám v~tomto týdnu připravil čtvrtý uzel naší sítě — starší pracovní stanice \texttt{dell}, na níž dosud běžel systém Windows s~připojenými externími disky.

\textbf{Otevřená vrátka v DMZ a port 445}
Příčina celé události byla prostá a~stojí za to ji zde popsat jako varování. Při dřívějších síťových pokusech zůstal v~nastavení domácího směrovače zapnutý režim \textbf{DMZ (Demilitarized Zone)} směřující na IP adresu stroje \texttt{dell}. Jednoduše řečeno, počítač se tím ocitl přímo vystavený do veřejného internetu bez ochrany brány firewallu.

Veřejný adresní prostor IPv4 přitom neustále prohledávají automatické skripty. Netrvalo dlouho a~jeden z~nich narazil na otevřený port \texttt{445/TCP}, na němž naslouchal zastaralý protokol sdílení souborů \textbf{SMBv1}. Pomocí známé zranitelnosti \emph{EternalBlue} pronikl do stroje v~noci šifrovací červ z~rodiny \textbf{WannaCry / Want To Cry}. Ráno nás na obrazovce přivítala výzva k~zaplacení výkupného v~bitcoinech a~soubory na systémovém disku získaly příponu zašifrovaných dat.

\textbf{Klidná rozvaha a spuštění Debianu 13}
V~takové chvíli je nejdůležitější nepodlehnout zmatku a~stroj okamžitě odpojit od sítě. Místo marných pokusů o~opravu napadeného systému Windows jsme do počítače vložili instalační médium svobodného systému \textbf{Debian GNU/Linux 13 (Trixie)} a~spustili čisté prostředí, v~němž škodlivý kód pro Windows nemůže běžet.

Když jsme pak v~terminálu prozkoumali připojené terabajtové externí disky (\texttt{Seagate} a~\texttt{WD My Passport}) i~samotný způsob, jakým červ soubory poškodil, ukázaly se dvě podstatné věci:
\begin{enumerate}
\item \textbf{Šifrování pouze prvních 4~KB (hlavičky souboru):} Aby útočný program dokázal na disku uzamknout tisíce souborů co nejrychleji, nezdržuje se šifrováním celých gigabajtových videí nebo archivů. Zašifruje pouze prvních \texttt{4096} bajtů (4~KB) na začátku souboru, kde sídlí formátová hlavička (například značka \texttt{\%PDF-} u~dokumentů nebo tabulka \texttt{moov} u~videa), zatímco zbytek dat na disku zůstává v~původní, nezměněné podobě.
\item \textbf{Záchrana dat a~čistá instalace:} Převážná část historických projektů, fotografií a~kódů na externích discích přežila buď zcela nedotčená, nebo šla u~poškozených hlaviček zrekonstruovat pomocí nástrojů \texttt{dd}, \texttt{photorec} a~doplněním neporušených hlaviček stejného typu.
\end{enumerate}

\textbf{Ponaučení pro celou flotilu}
Po bezpečném zkopírování zachráněných archivů na úložiště \texttt{boxC:/mnt/kof17} jsme původní oddíl s~Windows smazali a~na stroj \texttt{dell} nainstalovali čistý Debian~13. Směrovač jsme uzavřeli, port~445 je zvenčí neprostupný a~zálohy běží v~režimu pouze pro čtení. Byla to sice drahá noční směna, ale výsledek za to stál: v~naší síti už neběží jediný uzavřený operační systém, kterému bychom neviděli pod ruce.
"""
}

def main():
    for slug, new_body in sorted(BODIES_LATEX.items()):
        tex_path = os.path.join(CLANKY_ROOT, slug, "clanek.tex")
        if not os.path.exists(tex_path):
            print(f"[WARN] Missing {tex_path}")
            continue
        with open(tex_path, "r", encoding="utf-8") as f:
            c = f.read()

        # Find the multicols block and preserve the opening \begin{multicols}{2} + illustration block
        m = re.search(
            r"(\\begin\{multicols\}\{2\}\s*\\begin\{center\}\s*\\includegraphics.*?\\end\{center\}\\vspace\{4pt\})(.*?)(\\end\{multicols\})",
            c,
            flags=re.DOTALL
        )
        if not m:
            print(f"[WARN] Could not match multicols+image in {tex_path}")
            continue

        header_part = m.group(1)
        footer_part = (
            "\n\n\\par\\vspace{4pt}\\hfill{\\footnotesize\\textbf{--τέχνη \\& kof}}\n"
            "\\end{multicols}"
        )
        new_tex = c[:m.start()] + header_part + "\n\n" + new_body.strip() + footer_part + c[m.end():]
        new_tex = new_tex.replace("BRUTALIST ARCHIVE | PRAHA-ŽIŽKOV 2026", "BRUTALIST ARCHIVE | PRAHA — PERIFERIE VINOHRAD 2026")
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(new_tex)
        print(f"[OK] Rewrote {slug} in Kof's processing_1 style")

if __name__ == "__main__":
    main()

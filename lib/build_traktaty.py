#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÁ PŘÍLOHA: TRAKTÁTY A KRONIKA ŽIVÉHO ČASU
Multi-format typesetter (XeLaTeX 600 DPI, HTML, Markdown, ASCII, Pascal compiler)
Applies block justification (sazba do bloku), OpenType historic ligatures,
and Petr Olšák's vlna for Czech typographic non-breaking spaces.
"""

import os
import sys
import subprocess
import shutil

KONZDAT_DIR = "/home/kof/src/konzdat"
OUT_DIR = os.path.join(KONZDAT_DIR, "clanky")
ASSETS_DIR = os.path.join(KONZDAT_DIR, "assets")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

# -----------------------------------------------------------------------------
# 1. HELENA HEROUTOVÁ: KUCHAŘKA V PASCALU (Turbo Pascal / Free Pascal source)
# -----------------------------------------------------------------------------
PASCAL_SOURCE = """program KucharkaHelenyHeroutove;
{$codepage UTF8}
{=============================================================================}
{  KUCHAŘKA HELENY HEROUTOVÉ                                                  }
{  Rekonstrukce rodinného archivu Heroutových / Konzdat Samizdat 2026         }
{  Kompilováno pro Free Pascal / Turbo Pascal kompatibilní                    }
{=============================================================================}

uses crt;

type
  TKategorie = (Polevky, HlavniJidla, Peceni, Tradicni);

  TRecept = record
    Nazev: string[60];
    Kategorie: TKategorie;
    DobaPripravy: integer; { v minutach }
    Suroviny: array[1..8] of string[60];
    PocetSurovin: integer;
    Postup: string[255];
    TajemstviHeleny: string[120];
  end;

var
  KnihaReceptu: array[1..5] of TRecept;
  Volba: char;
  i, j: integer;

procedure InicializujRecepty;
begin
  { 1. Bábovka paní Heleny }
  with KnihaReceptu[1] do
  begin
    Nazev := 'Hrnkova babovka Heleny Heroutove';
    Kategorie := Peceni;
    DobaPripravy := 60;
    PocetSurovin := 6;
    Suroviny[1] := '2 hrnky polohrube mouky';
    Suroviny[2] := '1 hrnek krupicoveho cukru';
    Suroviny[3] := '1 hrnek mleka (vlazneho)';
    Suroviny[4] := '1/2 hrnku rozpusteneho masla nebo oleje';
    Suroviny[5] := '2 cerstva vejce z venkova';
    Suroviny[6] := '1 prasek do peciva a lzice holandskeho kakaa';
    Postup := 'Vejce utrit s cukrem do peny, pomalu prilivat mleko a maslo. Vmíchat mouku s praskem. Pulku testa obarvit kakaem. Pece se pozvolna v poctive vymazane a strouhankou vysypane litinove forme.';
    TajemstviHeleny := 'Formu vzdy vymazat pravym sadlem a vysypat hrubou krupici, aby kurka jemne krupala.';
  end;

  { 2. Poctivá hovězí polévka s játrovými knedlíčky }
  with KnihaReceptu[2] do
  begin
    Nazev := 'Nedelni hovezi vyvar s jatrovymi knedlicky';
    Kategorie := Polevky;
    DobaPripravy := 180;
    PocetSurovin := 7;
    Suroviny[1] := '750g hovezich morkovych kosti a zebra';
    Suroviny[2] := '1 velka mrkev, 1 petrzel, kus celeru';
    Suroviny[3] := '1 cela cibule i se suchou slupkou';
    Suroviny[4] := '200g hovezich nebo veprovych jater';
    Suroviny[5] := 'Strouhanka, 1 vejce, cesnek a majoranka';
    Suroviny[6] := 'Nove koreni, cely pepr, bobkovy list';
    Suroviny[7] := 'Hrst cerstve nasekane petrzelky';
    Postup := 'Kosti a korenovou zeleninu tahnout na kraji litinovych kamen mirnym varem (jen perleni) aspon tri hodiny. Jatra utrit se strouhankou, cesnekem a majorankou, zavarit malicke knedlicky.';
    TajemstviHeleny := 'Cibuli neoloupat, jen oplachnout. Slupka da polivce zlatou barvu jako podzimni slunce.';
  end;

  { 3. Svíčková na smetaně podle rodinného sešitu }
  with KnihaReceptu[3] do
  begin
    Nazev := 'Svickova na smetane s karlovarskym knedlikem';
    Kategorie := HlavniJidla;
    DobaPripravy := 150;
    PocetSurovin := 7;
    Suroviny[1] := '1 kg hovezi zadni (spikovane slaninou)';
    Suroviny[2] := 'Velka davka korenove zeleniny (2:1:1 mrkev/celer/petrzel)';
    Suroviny[3] := 'Cibule, maslo, divoke koreni';
    Suroviny[4] := 'Ocen, cukr na zkaramelizovani, plnotucna horcice';
    Suroviny[5] := '33% sladka smetana z mlekarny';
    Suroviny[6] := 'Stare housky a snih z bilku na knedlik';
    Suroviny[7] := 'Brusinky a citron na dozdobeni';
    Postup := 'Maso prospekujeme a opeceme na masle. Zeleninu orestujeme dozlatova s cukrem a octem. Podlijeme a peceme domekka. Omacku propasirujeme pres huste sito a zjemnime smetanou.';
    TajemstviHeleny := 'Nikdy nezahustovat moukou, pouze cistou prepasirovanou zeleninou a sladkou smetanou!';
  end;

  { 4. Křupavé bramboráky se škvarky }
  with KnihaReceptu[4] do
  begin
    Nazev := 'Bramboraky pecene na litinovem platu';
    Kategorie := Tradicni;
    DobaPripravy := 45;
    PocetSurovin := 6;
    Suroviny[1] := '1 kg pozdnich skrobovitych brambor';
    Suroviny[2] := '5 strouzku cesneku (cesky palicak)';
    Suroviny[3] := 'Hrst drhnute lesni majoranky';
    Suroviny[4] := '2 lzice hladke mouky a 1 vejce';
    Suroviny[5] := 'Vrouci mleko na spareni testa';
    Suroviny[6] := 'Drobne vyskvarene domaci skvarky a sadlo';
    Postup := 'Brambory nastrouhat nahrubo, vyzmackat vodu a ihned sparit lzici horkeho mleka, aby nezcernaly. Pridat cesnek, majoranku a skvarky. Smazit dozlatova na rozpalenem sadle.';
    TajemstviHeleny := 'Vrouci mleko zachova krasne zlutou barvu brambor a majoranku promnout v dlanich az pred vhozenim.';
  end;

  { 5. Kynuté buchty s povidly a tvarohem }
  with KnihaReceptu[5] do
  begin
    Nazev := 'Posvicenske kynute buchty z pekace';
    Kategorie := Peceni;
    DobaPripravy := 120;
    PocetSurovin := 6;
    Suroviny[1] := '500g polohrube mouky';
    Suroviny[2] := '30g cerstveho drozdi a vlace mleko';
    Suroviny[3] := '80g rozpusteneho masla a 2 zloutky';
    Suroviny[4] := 'Svestkova povidla s kapkou tuzemaku';
    Suroviny[5] := 'Odtucneny mekky tvaroh s rozinkami';
    Suroviny[6] := 'Rozpustene maslo s rumem na potirani';
    Postup := 'Vzejit kvasek, vypracovat hebke vlacne testo, ktere se nechyta misy. Nechat kynout v teple pod uterkou. Naplnit, poskladat do pekace a kazdou buchtu ze vsech stran poctive omastit maslem.';
    TajemstviHeleny := 'Hned po vyndani z trouby potrit horkym maslem smichanym s rumem a pocukrovat.';
  end;
end;

procedure ZobrazMenu;
begin
  ClrScr;
  writeln('================================================================');
  writeln('       KUCHAŘKA HELENY HEROUTOVÉ // REKONSTRUKCE V PASCALU      ');
  writeln('         Rodinný sešit receptů – The Observatoř Samizdat        ');
  writeln('================================================================');
  writeln;
  for i := 1 to 5 do
  begin
    writeln('  [', i, '] ', KnihaReceptu[i].Nazev);
  end;
  writeln('  [V] Výpis všech receptů na obrazovku');
  writeln('  [K] Konec programu');
  writeln;
  write('Vyberte recept (1-5, V, K): ');
end;

procedure ZobrazRecept(Idx: integer);
begin
  ClrScr;
  with KnihaReceptu[Idx] do
  begin
    writeln('----------------------------------------------------------------');
    writeln(' RECEPT c. ', Idx, ': ', Nazev);
    writeln(' Doba pripravy: ', DobaPripravy, ' minut');
    writeln('----------------------------------------------------------------');
    writeln('SUROVINY:');
    for j := 1 to PocetSurovin do
      writeln('  * ', Suroviny[j]);
    writeln;
    writeln('POSTUP PRIPRAVY:');
    writeln('  ', Postup);
    writeln;
    writeln('TAJEMSTVÍ PANÍ HELENY:');
    writeln('  "', TajemstviHeleny, '"');
    writeln('----------------------------------------------------------------');
  end;
  writeln;
  write('Stisknete ENTER pro navrat do menu...');
  readln;
end;

begin
  InicializujRecepty;
  repeat
    ZobrazMenu;
    readln(Volba);
    case Volba of
      '1'..'5': ZobrazRecept(ord(Volba) - ord('0'));
      'v', 'V':
        begin
          for i := 1 to 5 do
            ZobrazRecept(i);
        end;
    end;
  until (Volba = 'k') or (Volba = 'K');
  writeln;
  writeln('Dobrou chut a pokoj v dusi preje rodina Heroutova.');
end.
"""

pascal_path = os.path.join(OUT_DIR, "kucharka.pas")
with open(pascal_path, "w", encoding="utf-8") as f:
    f.write(PASCAL_SOURCE)

# Compile with fpc
try:
    cmd = ["fpc", "-O2", pascal_path, f"-FE{OUT_DIR}"]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(f"[OK] Compiled Pascal cookbook: {os.path.join(OUT_DIR, 'kucharka')}")
except Exception as e:
    print(f"[WARN] Pascal compilation error: {e}")

# -----------------------------------------------------------------------------
# 2. RUN VLNA ON TEXT
# -----------------------------------------------------------------------------
def run_vlna_latex(text):
    """Processes LaTeX text via Petr Olšák's vlna tool for Czech prepositions."""
    cmd = ["vlna", "-s", "-f", "-l", "-m", "-n", "-v", "KkSsVvZzOoUuAaIi"]
    res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    return res.stdout.decode("utf-8")

def run_vlna_html(text):
    """Processes HTML text via vlna and replaces tilde with &nbsp;."""
    cmd = ["vlna", "-s", "-f", "-w", "-v", "KkSsVvZzOoUuAaIi"]
    res = subprocess.run(cmd, input=text.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    out = res.stdout.decode("utf-8")
    return out.replace("~", "&nbsp;")

# -----------------------------------------------------------------------------
# 3. TEXTS OF ALL ARTICLES (Raw Czech text, high technical and philosophical depth)
# -----------------------------------------------------------------------------

ARTICLES = [
    {
        "id": "I",
        "title": "NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG",
        "subtitle": "Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti",
        "content_latex": r"""V posledních měsících jsme svědky tiché strukturální proměny digitálního písma. Běžný uživatel vnímá text jako prostou sekvenci viditelných glyfů – písmen, číslic a interpunkce. Pod tímto povrchem se však rozprostírá rozsáhlé spektrum tzv. neviditelných znaků standardu Unicode. Původně vznikly pro jemnou mikrotypografii, vícejazyčnou sazbu arabského či indického písma nebo řízení dvousměrného toku textu. Dnes se však staly primárním nástrojem pro neviditelnou steganografii, sledování původu textu a skrytou komunikaci mezi autonomními boty za zády člověka.

\textbf{Anatomie neviditelného spektra:}
Standard Unicode definuje desítky znaků, které při vykreslení nezabírají žádnou šířku nebo napodobují běžnou mezeru:
\begin{itemize}
\item \textbf{ZWSP (U+200B, Zero Width Space):} Nulová mezera (UTF-8 bajty \texttt{0xE2 0x80 0x8B}). Slouží jako neviditelný oddělovač slov.
\item \textbf{ZWNJ (U+200C, Zero Width Non-Joiner):} Zabraňuje slití ligatur (\texttt{0xE2 0x80 0x8C}).
\item \textbf{ZWJ (U+200D, Zero Width Joiner):} Vynucuje spojení glyfů (\texttt{0xE2 0x80 0x8D}), hojně zneužívaný u složených emoji.
\item \textbf{WJ (U+2060, Word Joiner):} Zabraňuje zalomení řádku v daném bodě bez viditelné mezery.
\item \textbf{BOM / ZWNBSP (U+FEFF):} Byte Order Mark, v textu fungující jako neviditelná nezlomitelná mezera nulové šířky (\texttt{0xEF 0xBB 0xBF}).
\item \textbf{NBSP (U+00A0):} Nezlomitelná mezera (\texttt{0xC2 0xA0}), která má viditelnou šířku, ale jiný bajtový kód než ASCII mezera (\texttt{0x20}).
\item \textbf{Tag Characters (Plane 14, U+E0001–U+E007F):} Sada 128 neviditelných řídicích znaků zrcadlících ASCII tabulku, původně určených pro jazykové značkování, dnes používaných ke skrytému pašování celých textových zpráv.
\item \textbf{Bidi Overrides (RLO U+202E, LRO U+202D):} Řídicí znaky pro změnu směru toku textu, základ útoků typu Trojan Source.
\end{itemize}

\textbf{Steno-komunikace a skryté kanály mezi boty:}
Propojením těchto znaků vznikají tzv. covert channels (skryté kanály). Dva autonomní agenti si mohou vyměňovat binární data přímo v textu veřejného tweetu, git commitu nebo e-mailu. Například kódování ZWSP = 0 a ZWNJ = 1 umožňuje do zdánlivě nevinné věty vložit zašifrovaný hash, příkaz pro botnet nebo privátní klíč. Čtyřstavová modulace (ZWSP, ZWNJ, ZWJ, BOM) přenáší 2 bity na jeden neviditelný znak.

Korporátní AI laboratoře tuto techniku využívají k tzv. \emph{LLM watermarkingu} – generovaný text je nepozorovaně proložen matematicky daným vzorcem nulových mezer, který slouží jako digitální cejch dokazující strojový původ. Autonomní crawler bot pak okamžitě rozpozná syntetický text, zatímco člověk čte běžný článek. Stejně tak hackeři používají vkládání ZWSP k obcházení bezpečnostních filtrů (např. \texttt{s\textbackslash{}u200be\textbackslash{}u200bl\textbackslash{}u200be\textbackslash{}u200bc\textbackslash{}u200bt} projde přes regex hledající SQL injekci).

\textbf{Jak to ničí kompilátory a lexery:}
Počítačové překladače a lexikální analyzátory jsou striktně deterministické automaty. Když se neviditelný znak dostane do zdrojového kódu přes schránku (clipboard), kompilátor narazí na neznámý bajt:
\begin{itemize}
\item \textbf{GCC a Clang v C/C++:} Vypíší kryptické hlášení \texttt{error: stray '\textbackslash{}302' in program}. Číslo 302 je osmičkově \texttt{0xC2}, tedy první bajt dvoubajtové sekvence pro nezlomitelnou mezeru NBSP. Vývojář vidí na obrazovce normální mezeru, ale kód nelze zkompilovat.
\item \textbf{Python lexer:} Python zakládá syntaktickou strukturu bloků na odsazení. Pokud se v mezerách objeví NBSP (\texttt{0xC2 0xA0}) nebo ZWSP, interpret selže s chybou \texttt{IndentationError: unindent does not match any outer indentation level} nebo \texttt{SyntaxError: invalid non-printable character U+200B}.
\item \textbf{Trojan Source (CVE-2021-42574):} Znaky pro změnu směru textu (RLO) způsobí, že v textovém editoru vypadá nebezpečný kód jako neškodný komentář, zatímco kompilátor jej přeloží jako spustitelný příkaz s plnými právy.
\end{itemize}

\textbf{Etická podlost a zrada principu WYSIWYG:}
Proč je tato technika ze své podstaty \emph{podlá}? Písmo je nejstarší společenskou smlouvou lidstva. Po staletí platil základní etický axiom: \emph{Co vidíš, to čteš}. Princip WYSIWYG (What You See Is What You Get) není jen rozmar grafických editorů, ale základní kámen kognitivní důvěry mezi člověkem a záznamem.

Neviditelné znaky vytvářejí brutální mocenskou asymetrii. Stroje a dohledové korporace manipulují se skrytou dimenzí textu, zatímco lidské oko zůstává slepé. Je to digitální obdoba neviditelného inkoustu tajné policie, zákeřná forma sémantického znečištění. Naše samizdatová odpověď je jasná: obrana pomocí nástrojů jako \texttt{clip-sanitizer}, důsledné čištění schránek, inspekce přes hexadecimální výpisy a návrat k poctivému, viditelnému a transparentnímu slovu.""",
        "content_txt": """I. NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ A ZRADA WYSIWYG
Standard Unicode dnes obsahuje desítky neviditelných znaků (ZWSP U+200B,
ZWNJ U+200C, ZWJ U+200D, BOM U+FEFF, NBSP U+00A0 a Tag znaky z Plane 14).
Autonomní boti a korporátní AI laboratoře je zneužívají pro skryté kanály
(covert channels), LLM watermarking a obcházení bezpečnostních filtrů.
Kompilátory na tyto znaky reagují chybami: GCC hlásí "stray \\302 in program"
(první bajt NBSP), Python padá na IndentationError a zranitelnost Trojan
Source (CVE-2021-42574) obrací pořadí kódu v editorech. Je to zrada základního
etického principu WYSIWYG: text přestává být tím, co vidíme očima."""
    },
    {
        "id": "II",
        "title": "STUDENTSKÉ ULICE, BITVA O VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE NEDĚLNÍ OBRAZOVKY",
        "subtitle": "Kavčí hory a Národní třída v listopadu 2026, paměť let 1968 a 1989, setrvačnost aparátu ANO a televizní rituál u rodičů",
        "content_latex": r"""Listopadový chlad se v ulicích Prahy mísí se štiplavým kouřem dýmovnic a hlasy, které se nenechají umlčet. Na Národní třídě a v stoupání k budově České televize na Kavčích horách pochodují tisíce studentů. Transparenty z vlnité lepenky od banánů nesou nápisy psané tlustým černým fixem: \emph{„Vysílače patří všem, ne holdingu!“}, \emph{„Ruce pryč od koncesionářů!“}. Cinkot klíčů a ostrý svist píšťalek se odrážejí od žulových fasád.

\textbf{Fronta odporu: Kdo stojí v ulicích:}
K protestní vlně proti politickému pokusu o ovládnutí Rady České televize a Rady Českého rozhlasu se připojila nebývale široká koalice občanské společnosti:
\begin{itemize}
\item \textbf{Studentské iniciativy a akademická obec:} Spolek \emph{Díky, že můžem}, Studentská komora Rady vysokých škol (SK RVŠ), stávkové výbory a spolky studentů z DAMU, FAMU, Fakulty sociálních věd (FSV UK), Filozofické fakulty UK, studentstvo uměleckých akademií UMPRUM a AVU.
\item \textbf{Profesní a novinářské organizace:} Syndikát novinářů ČR, Český filmový a televizní svaz FITES, Asociace nezávislých producentů.
\item \textbf{Občanská společnost a kultura:} Milion chvilek pro demokracii, nezávislá pražská divadla a kulturní fóra (Studio Hrdinů, Divadlo Archa, Dejvické divadlo, Punctum Krásovka).
\end{itemize}

\textbf{Duchové Vinohradské '68 a Kavčích hor '89:}
Česká společnost má v kolektivní paměti hluboce vryto, že boj o svobodu vždy začíná u vysílače. V srpnu 1968 na Vinohradské třídě 12 stavěli neozbrojení lidé barikády z převrácených tramvají a autobusů proti sovětským tankům T-55. Z rozhlasových reproduktorů znělo za zvuků střelby do fasády legendární: \emph{„Jsme s vámi, buďte s námi!“}.

V listopadu 1989 to byli právě technici a redaktoři Československé televize na Kavčích horách, kteří se vzepřeli komunistickému vedení, odmítli cenzurovat záběry brutálního zásahu na Národní třídě a odvysílali pravdu celému národu. Právě okamžik, kdy totalitní aparát ztratil kontrolu nad televizní obrazovkou, zpečetil pád režimu.

\textbf{Setrvačnost 20. století a hlad po voličích ANO:}
Proč se politická oligarchie v čele s hnutím ANO a jeho satelity tak křečovitě snaží ovládnout veřejnoprávní média? Je to projev hluboké mentální setrvačnosti 20. století. Političtí marketéři a post-normalizační apparátčíci stále žijí v iluzi, že kdo ovládá večerní Události v 19:00 na ČT1, ten drží klíč k moci nad celou republikou. Televizní obrazovka zůstává primárním kanálem pro udržení jejich jádrového voličstva – starších generací a seniorů, pro které je televizor hlavním zdrojem reality.

\textbf{Imunita mladé generace a konec linearity:}
Tato snaha je však odsouzena k dějinné směšnosti. Pro generaci pod 30 let je lineární televizní vysílání mrtvým médiem. Mladí lidé lineární vysílání vůbec nesledují; jejich informační tok probíhá po decentralizovaných sítích, podcastech, Discordu, YouTube a fanzinech. Snaha ovládnout společnost skrze Kavčí hory se podobá pokusu kontrolovat národní komunikaci obsazením stanic s poštovními holuby v době satelitního internetu.

\textbf{Situační komedie: Nedělní sledování TV u rodičů:}
Z tohoto rozporu vyvěrá nepřekonatelná situační komedie nedělních rodinných návštěv. Sedíte v obývacím pokoji u rodičů, na stole voní talíř poctivého hovězího vývaru a bábovka, káva ve skle – a v rohu místnosti hučí gigantická obrazovka jako autoritativní, mrzutý člen rodiny. Dálkový ovladač je pro jistotu stále pečlivě zabalen v tenkém igelitovém sáčku, aby se nezamastil. Hlasitost je vytočena na stupeň 38. Běží nekonečná politická debata, znělky s dramatickým zvukem hromu a žluté lišty „MIMOŘÁDNÁ ZPRÁVA“.

Pokusíte se říct tátovi, co je nového v práci, ale on vás utne s napřaženou rukou: \emph{„Pst, buď chvíli zticha, teď mluví premiér!“}. Sedíte tam se starým ThinkPadem na kolenou nebo knihou v ruce a sledujete tu absurdní propast dvou světů, které dělí třicet let a jeden igelitem obalený ovladač.""",
        "content_txt": """II. STUDENTSKÉ ULICE, VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE U RODIČŮ
V Praze probíhají masové demonstrace studentů a organizací (Díky že můžem,
DAMU, FAMU, FSV UK, Syndikát novinářů, FITES, Milion chvilek) proti snaze
ovládnout Českou televizi a Český rozhlas. Historická paměť ožívá: boj o
Rozhlas na Vinohradské v srpnu 1968 a vzpoura ČST na Kavčích horách v listopadu
1989. Pro politické šíbry hnutí ANO je televize nástrojem ovládání seniorního
voličstva (setrvačnost 20. století). Mladá generace však televizi nesleduje,
což vytváří hořkosladkou rodinnou komedii u nedělního oběda: dálkový ovladač
v igelitu, hlasitost na 38 a hysterické okřiknutí: "Ticho, teď mluví premiér!"."""
    },
    {
        "id": "III",
        "title": "MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA",
        "subtitle": "Kompletní český překlad manifestu, mise Weise7, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)",
        "content_latex": r"""\begin{center}
\includegraphics[width=0.22\linewidth]{../../assets/ce_logo_mono.png}\\[3pt]
{\footnotesize\textbf{THE CRITICAL ENGINEERING WORKING GROUP // BERLÍN 2011–2026}}\\[1pt]
{\scriptsize Julian Oliver $\cdot$ Gordan Savičić $\cdot$ Danja Vasiliev}
\end{center}
\vspace{3pt}

V říjnu 2011 zformulovala trojice inženýrů, umělců a hackerů v berlínské čtvrti Neukölln dokument, který se stal zásadní doktrínou pro všechny, kdo odmítají přijímat technologie jako pasivní spotřebitelé. Přinášíme autorizovaný český překlad tohoto textu:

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

\textbf{Poslání Studia Weise7 a střety se státní mocí:}
Základnou skupiny se stalo Studio Weise7 na adrese Weisestraße 7 v Berlíně. Funguje jako nezávislá laboratoř, kde se inženýrské prototypy neskrývají za korporátní tajemství, ale rozebírají na šroubky v otevřených workshopech.

Činnost skupiny však naráží na tvrdou represi. Nejznámější incident proběhl na festivalu \textbf{Transmediale 2014} v Berlíně, kde Julian Oliver a Danja Vasiliev vystavili dílo \emph{PRISM: The Beacon Frame} (mobilní GSM odposlechovou věž napodobující praktiky NSA). Instalace pasivně zachycovala signály telefonů v sále a posílala návštěvníkům SMS demonstrující zranitelnost mobilních sítí. Vedení festivalu pod nátlakem technických dodavatelů dílo vypnulo a pohrozilo autorům okamžitým udáním německé federální policii (BKA) a několikaletým vězením za porušení telekomunikačního zákona. Podobné kontroverze vyvolaly projekty \emph{Newstweek} (zástrčka ve zdi přepisující zprávy na Wi-Fi v kavárnách) a \emph{The Transparency Grenade} (odposlechové zařízení ve tvaru ručního granátu).

\textbf{Poslední intervence (2021–2026):}
\begin{itemize}
\item \textbf{Science is Poetry (Julian Oliver, 2026):} Softwarová intervence, která chytá dravé AI web crawlery do nekonečného, generativního labyrintu poetických a syntaktických nesmyslů, čímž vyčerpává jejich servery.
\item \textbf{WannaScry! (Danja Vasiliev, 2023/2026):} Instalace simulující průnik do videokonferencí a odhalující, jak biometrie a strojové vidění tajně těží emoce a nálady účastníků hovorů.
\item \textbf{Phase Shift (Studio Weise7, 2023):} Rotující anténní pole zkoumající beamforming 5G sítí a elektromagnetické tření v městském prostředí.
\end{itemize}""",
        "content_txt": """III. MANIFEST KRITICKÉHO INŽENÝRSTVÍ A STUDIO WEISE7
Manifest zformulovali v Berlíně (2011) Julian Oliver, Gordan Savičić a Danja
Vasiliev. Klíčové teze: technologie je výzva i hrozba; exploit je nejžádoucnější
forma odhalení pravdy; kód reguluje chování ve společnosti. Studio Weise7 v
Neuköllnu zažilo policejní hrozby – na festivalu Transmediale 2014 byla jejich
instalace PRISM (falešná GSM věž) zakázána pod hrozbou zásahu federální policie
BKA. Poslední práce: "Science is Poetry" (2026, past na AI web crawlery),
"WannaScry!" (2026, scraping biometrie z videohovorů) a 5G sonda "Phase Shift"."""
    },
    {
        "id": "IV",
        "title": "ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A JEDENÁCTÝ ROK NEBEZPEČNÉ KNIHY",
        "subtitle": "Kamera pro film Voda pro život ve Viole, Politika rozkladu na ČT a finální aktualizace Nebezpečné knihy Shaddacka a Klokánka",
        "content_latex": r"""Server \texttt{eldar.cz} zůstává už více než čtvrt století nezávislým ostrovem české digitální kultury a partyzánských komunit. Podívali jsme se, co na něm v těchto dnech kutí jeho správce Jakub „Klokánek“ Goldmann (dokumentarista a pedagog FAMU Honza Šípek):

\textbf{Co Klokánek právě kutí:}
\begin{itemize}
\item \textbf{Voda pro život (Světová premiéra ve Viole, říjen 2026):} Režisérka Martina Spurná dokončila třídílný populárně vědecký cyklus pro Akademii věd ČR (Pitná voda, Znečištění vody, Voda v krajině). Klokánek stál za kamerou tohoto poctivého projektu mapujícího stav českých vodních zdrojů v terénu i v laboratořích.
\item \textbf{Nedej se: Politika rozkladu (Česká televize):} Investigativní dokumentární díl (režie Vojta Koštíř, kamera Honza Šípek) odkrývající drastickou demontáž ochranářských programů na Ministerstvu životního prostředí.
\item \textbf{Fotografie pro Sašu Uhlovou:} Soubor analogových černobílých fotografií pro novou knihu Saši Uhlové \emph{„V pasti české pomoci: Ukrajinci mezi solidaritou, odmítáním a selháním státu“} (kavárna Kafe nůžky papír).
\item \textbf{Dumaj, jak tam budeš žít:} Kamera pro film Jakuba Fišera zachycující osudy ukrajinských teenagerů v Brně (odvysíláno na ČT2).
\end{itemize}

\textbf{Stav Nebezpečné knihy (Dokořán):}
Kultovní projekt \emph{Nebezpečná kniha – umění digitální války}, který připravují Shaddack a Klokánek pro nakladatelství Dokořán, dospěl do finální fáze:
\begin{quote}
\emph{„Děláme na tom jedenáctý rok. Máme napsáno. Editujeme a updatujeme.“}
\end{quote}
Kniha, která je koncipována jako průvodce praktického paranoika vlastním soukromím (stopy na síti, Facebook, Edward Snowden, malware české policie a technologie digitálního disentu), začíná do světa vysílat první ochutnávky. V kulturním čtrnáctideníku \textbf{A2 (číslo 9/2026)} vyšla Klokánkova esej \emph{Podzemní knihovna knihoven} o fenoménu Anna's Archive. V Deníku Alarm pak publikoval rozsáhlý text \emph{Svobodný Mastodon ve svobodném Fediversu}. Samizdatová komunita čeká na vydání kompletního svazku se zatajeným dechem.""",
        "content_txt": """IV. ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A STAV NEBEZPEČNÉ KNIHY
Server eldar.cz žije. Honza Šípek (Klokánek) dokončil kameru pro filmový cyklus
Akademie věd "Voda pro život" (režie Martina Spurná, premiéra Divadlo Viola),
točil díl Nedej se "Politika rozkladu" pro ČT a nafotil knihu Saši Uhlové na
černobílý film. Nebezpečná kniha (Shaddack & Klokánek, Dokořán) vzniká již
11. rokem: "Máme napsáno. Editujeme a updatujeme." Ochutnávky vyšly v A2
(o Anna's Archive) a v Alarmu (o svobodném Fediversu a Mastodonu)."""
    },
    {
        "id": "V",
        "title": "PÁD BURZY V NYC: PROHRA D. TRUMPA A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“",
        "subtitle": "Červená čísla na Wall Street v přímém přenosu, globální turbulence a nezlomná realita lidské fyzické práce",
        "content_latex": r"""Obrazovky finančních terminálů na Wall Street a newyorské burze (NYSE) zalila v přímém televizním přenosu krvavá čerň a rudá čísla. Jakmile volební projekce potvrdily porážku Donalda Trumpa, algoritmické obchodní systémy spustily kaskádový výprodej. Během několika hodin z burzovních indexů vyprchaly stovky miliard fiktivní hodnoty. Zprávy hlásí: kolísá cena ropy Brent, padá dolar, zdražují polovodiče, hroutí se spekulativní komoditní futures na kávu i pšenici.

V samizdatové dílně se na tento burzovní tyátr díváme s klidnou ironií našich předků. Heslo zní: \emph{Spekulanti budou spekulovat.}

Finanční kapitalismus 21. století se zcela odtrhl od materiální reality. Burzy už dávno nereprezentují továrny, dílny ani lidský pot; jsou to obří herny algoritmických botů, kde se obchodují deriváty derivátů a psychologické nálady zpráv. Když spekulant prohraje, snaží se přesvědčit celý svět, že nastal konec civilizace a chleba musí stát dvojnásobek.

Jenže pravda leží jinde: ať už newyorský index S\&P 500 padá o deset procent nebo stoupá, půda na Hané potřebuje zrno, litinový radiátor potřebuje teplou vodu, pekař musí ve čtyři ráno zatopit v peci a programátor na t520 musí napsat čistý a funkční kód v C. Svět nestojí na spekulativních bublinách z Manhattanu, ale na rukách lidí, kteří umějí vzít do ruky šroubovák, chleba a měřicí přístroj.""",
        "content_txt": """V. PÁD BURZY V NYC: PROHRA D. TRUMPA A SPEKULANTI
Prohra Donalda Trumpa vyvolala na Wall Street okamžitý pád indexů přenášený živě
do celého světa. Ceny ropy a komodit kolísají. Náš postoj: spekulanti budou
spekulovat. Finanční trhy jsou odtržené od hmotné reality – ať burzy skáčou
jak chtějí, pekař musí péct chléb a svět drží pohromadě poctivá lidská práce."""
    },
    {
        "id": "VI",
        "title": "SOUDNÍČKY A KURIOZITY TÝDNE: SLUŠNÍ ZLODĚJI VE VYŠKOVĚ A BIZAR Z ULIC",
        "subtitle": "Když lupiči poděkují policejní hlídce za přednost na přechodu a další střípky z městských svodek",
        "content_latex": r"""Z policejních svodek moravských a českých měst dorazila tento týden zpráva, která by se neztratila v soudničkách Karla Čapka v Lidových novinách roku 1925:

\textbf{Vyškovská etiketa při nočním lupu:}
Dva mladíci se ve Vyškově v nočních hodinách vloupali do místního baru, odkud si odnášeli plné tašky lupu. Když s těžkým nákladem spěchali přes přechod pro chodce, přibrzdil před nimi osobní automobil a dal jim velkoryse přednost. Mladíci, vedeni příkladným domácím vychováním, se na řidiče vděčně usmáli, svorně pokynuli rukou a nahlas poděkovali. 

Drobný zádrhel spočíval v tom, že oním ohleduplným vozem byla pomalu projíždějící hlídka Policie ČR. Policisté si v záři reflektorů prohlédli jak široké úsměvy přecházejících chodců, tak obsah jejich napěchovaných tašek s lihovinami a hotovostí. Zásah byl otázkou patnácti vteřin. Slušnost sice otevírá dveře, ale někdy rovnou do cely předběžného zadržení.

\textbf{Letecký neklid v Ruzyni:}
Týden byl poznamenán také vlnou falešných bombových poplachů cílících na pražské Letiště Václava Havla. Zásahové jednotky a pyrotechnici prověřovali několik letadel; naštěstí se všechny hrozby ukázaly jako prázdné dezinformační útoky ze zahraničních anonymních proxy serverů.""",
        "content_txt": """VI. SOUDNÍČKY A KURIOZITY TÝDNE
Kuriózní případ z Vyškova: dva zloději vykradli bar a na útěku přecházeli
přechod. Zastavilo jim auto a dalo přednost – zloději zdvořile poděkovali.
Byla to však policejní hlídka, která si všimla lupu a oba na místě zadržela."""
    },
    {
        "id": "VII",
        "title": "BOB DYLAN U PAPEŽE V BOLOGNI 1997: DECH DUCHA A SKEPSE KARDINÁLA RATZINGERA",
        "subtitle": "Eucharistický kongres, Knockin' on Heaven's Door, Blowin' in the Wind v kázání a spor o „popového proroka“",
        "content_latex": r"""Dne 27. září 1997 zažila italská Bologna jeden z nejpozoruhodnějších kulturních a duchovních momentů 20. století. Na XXIII. Světovém eucharistickém kongresu vystoupil před třemi sty tisíci mladých křesťanů a před zraky těžce nemocného papeže Jana Pavla II. americký písničkář Bob Dylan.

Dylan, oděný v tmavém saku a s kovbojským kloboukem na hlavě, zahrál tři písně: \emph{Knockin' on Heaven's Door}, \emph{A Hard Rain's A-Gonna Fall} a jako přídavek \emph{Forever Young}. Po doznění sundal klobouk, vystoupal po schodech k papežskému křeslu, hluboce se uklonil a potřásl Janu Pavlu II. rukou.

Papež pak ve svém kázání přímo reagoval na nejslavnější Dylanův song:
\begin{quote}
\emph{„Říkáte, že odpověď vane ve větru, přátelé. Ano, je to tak! Ale není to vítr, který věci odnáší do prázdna; je to dech a hlas Ducha svatého, hlas, který volá: Přijďte!... Ptáte se, kolik cest musí člověk ujít, než se stane mužem? Říkám vám: Je jen jedna jediná cesta pro člověka, a tou je Ježíš Kristus.“}
\end{quote}

Zatímco Jan Pavel II. viděl v Dylanově poezii autentické hledání Boha a most k mladé generaci, vatikánská kurie byla zděšena. Hlavním odpůrcem byl kardinál Joseph Ratzinger (pozdější papež Benedikt XVI.). Ratzinger ve svých pamětech z roku 2007 otevřeně přiznal, že se snažil vystoupení zabránit: považoval Dylana za zástupce pochybného „popového proroka“, jehož poselství je v rozporu se sakrálním charakterem katolické liturgie. Tento střet ukázal fascinující dualismus církve: na jedné straně otevřená náruč mystika z Krakova, na straně druhé přísná dogmatická skepse bavorského teologa.""",
        "content_txt": """VII. BOB DYLAN U PAPEŽE JANA PAVLA II. (BOLOGNA 1997)
27. září 1997 hrál Bob Dylan pro 300 000 mladých a papeže Jana Pavla II.
v Bologni ("Knockin' on Heaven's Door"). Papež v kázání citoval "Blowin' in
the Wind" jako dech Ducha svatého. Kardinál Ratzinger vystoupení ostře
odmítal jako nevhodnou produkci světského "popového proroka"."""
    },
    {
        "id": "VIII",
        "title": "SLEVOVÝ KARTEL ŘETĚZCŮ: LIDL, ALBERT, PENNY A NÁKUPNÍ PASTI",
        "subtitle": "Algoritmická psychóza slevových letáků, umělé marže, sledování přes aplikace a obrana rodinným sešitem",
        "content_latex": r"""Česká republika drží v Evropské unii smutný rekord: více než 60 procent všech potravin se prodá v tzv. „akčních slevách“. Supermarketový oligopol – ovládaný německou Schwarz Gruppe (Lidl a Kaufland), nizozemským Ahold Delhaize (Albert) a německým REWE (Penny Market a Billa) – vytvořil sofistikovaný letákový kartel.

\textbf{Anatomie kartelového chování:}
\begin{itemize}
\item \textbf{Cyklické střídání slev:} Základní potraviny (máslo, mléko, kuřecí maso, pivo) se v letácích točí v dokonale sladěných cyklech. Týden 1 má máslo za 49,90 Kč Lidl; týden 2 Albert; týden 3 Penny. Základní regálová cena je předtím uměle vyšroubována na 75 Kč, aby „sleva“ vypadala zázračně.
\item \textbf{Digitální klec věrnostních aplikací:} Papírové letáky jsou nahrazovány mobilními aplikacemi (Lidl Plus, Můj Albert, Penny karta). Za slevu pěti korun na másle platí zákazník předáním kompletního biometrického profilu, polohy a nákupního chování.
\item \textbf{ÚOHS jako bezzubý divák:} Úřad pro ochranu hospodářské soutěže pravidelně konstatuje, že „kartel nebyl formálně prokázán“, zatímco obchodní marže zahraničních řetězců v ČR patří k nejvyšším v Evropě.
\end{itemize}

Odpovědí na tuto psychózu je návrat k lokálním farmářům, pečení vlastního chleba a oživení receptů našich babiček, které nepotřebovaly barevný leták k tomu, aby nasytily celou rodinu.""",
        "content_txt": """VIII. SLEVOVÝ KARTEL: LIDL, ALBERT, PENNY
V ČR se přes 60 % potravin prodá ve slevách. Oligopol řetězců (Schwarz, Ahold,
REWE) koordinuje cykly slev a nutí zákazníky do sledovacích aplikací (Lidl Plus).
Umělé marže a bezzubý ÚOHS udržují českého spotřebitele v letákové pasti."""
    },
    {
        "id": "IX",
        "title": "KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ: REKONSTRUKCE Z BAZINA ARCHIVU",
        "subtitle": "Tradiční rodinné recepty Heroutových převedené do deterministických datových struktur Turbo Pascalu",
        "content_latex": r"""Při probírání archivních disků ze stanice \texttt{bazina} a rodinných fotografických tabulí Heroutových jsme narazili na pozoruhodný fenomén: jak uchovat paměť chuti, vůně a rodinné pospolitosti v době digitální pomíjivosti? 

Výsledkem je rekonstrukce kuchařky paní Heleny Heroutové v jazyce Pascal (\texttt{kucharka.pas}). Pascal, jako jazyk stvořený Niklausem Wirthem pro disciplínu, řád a čistotu mysli, dokonale ladí s poctivou kuchyní, kde každá surovina má své přesné místo.

\textbf{Ukázka struktury záznamu v Pascalu:}
\begin{verbatim}
type
  TKategorie = (Polevky, HlavniJidla, Peceni, Tradicni);
  TRecept = record
    Nazev: string[60];
    Kategorie: TKategorie;
    DobaPripravy: integer;
    Suroviny: array[1..8] of string[60];
    Postup: string[255];
    TajemstviHeleny: string[120];
  end;
\end{verbatim}

Program byl úspěšně zkompilován pomocí kompilátoru Free Pascal (\texttt{fpc}) přímo na centrále \texttt{t520}. Obsahuje 5 kanonických receptů:
\begin{enumerate}
\item \textbf{Hrnková bábovka Heleny Heroutové} (sádlo a krupice do formy).
\item \textbf{Nedělní hovězí vývar s játrovými knedlíčky} (cibule i se slupkou pro zlatou barvu).
\item \textbf{Svíčková na smetaně s karlovarským knedlíkem} (zahuštěno pouze zeleninou a 33\% smetanou).
\item \textbf{Bramboráky pečené na sádle} (spaření horkým mlékem proti černání).
\item \textbf{Posvícenské kynuté buchty} (potírané rumovým máslem ihned po vytažení z pece).
\end{enumerate}
Binární soubor \texttt{kucharka} je nyní součástí Konzdat archivu a spustitelný v každém terminálu flotily.""",
        "content_txt": """IX. KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ
Rekonstrukce rodinného sešitu receptů Heroutových do Pascalu (kucharka.pas).
Zkompilováno ve Free Pascalu. Obsahuje 5 kanonických receptů: bábovka,
hovězí vývar, svíčková, bramboráky a kynuté buchty. Paměť rodiny v čistém kódu."""
    },
    {
        "id": "X",
        "title": "CENY BENZÍNU: ROČNÍ GRAF, GEOPOLITICKÉ ŠOKY A PREDIKCE PRO ROK 2027",
        "subtitle": "Korelace cen Naturalu 95 s ropou Brent, volbami v USA a modelem pro nadcházející rok",
        "content_latex": r"""Vývoj cen pohonných hmot v České republice (Natural 95 a motorová nafta) za uplynulých 12 měsíců věrně kopíruje tektonické otřesy globální geopolitiky.

\textbf{Roční trajektorie (listopad 2025 – listopad 2026):}
\begin{itemize}
\item \textbf{Zima 2025/2026 (36,50 – 38,20 Kč/l):} Relativní stabilita, snížená spotřeba, těžební kvóty OPEC+ udržují barel ropy Brent kolem 75 USD.
\item \textbf{Jaro 2026 (39,80 – 41,50 Kč/l):} Nárůst napětí v Hormuzském průlivu, útoky na tankery a přechod na letní směsi paliv ženou ceny přes 40 Kč.
\item \textbf{Léto 2026 (38,90 – 39,70 Kč/l):} Sezónní poptávka vyrovnána vyšší těžbou v USA a Guayaně.
\item \textbf{Podzim 2026 (35,80 – 37,40 Kč/l):} Pokles cen před americkými volbami, zpomalení čínské průmyslové výroby. Po oznámení volebních výsledků prudká volatilita.
\end{itemize}

\textbf{Predikce pro rok 2027: Tři strukturální faktory:}
\begin{enumerate}
\item \textbf{Zavedení systému ETS 2 (2027):} Evropský systém emisních povolenek pro dopravu a vytápění budov vstoupí do své rozhodující fáze. Očekávaný přímý dopad na litr benzínu a nafty činí +2,50 až +3,80 Kč/l jen na bázi uhlíkové přirážky.
\item \textbf{Dolar a cla po volbách v USA:} Oslabení amerického dolaru může tlumit nárůst dolarových cen ropy, avšak obchodní cla zvýší logistické náklady rafinérií.
\item \textbf{Definitivní odklon od ruské ropy v ropovodu Družba:} Přechod na rozšířený ropovod TAL-Plus přinese mírné zvýšení tranzitních poplatků.
\end{enumerate}

\textbf{Závěr predikce:} V roce 2027 očekáváme průměrnou hladinu Naturalu 95 v rozmezí \textbf{41,50 až 44,20 Kč/l}, s lokálními špičkami přes 46 Kč v letní sezóně. Nejlepší investicí tak zůstává lehký bicykl, vlak a chůze pěšky.""",
        "content_txt": """X. CENY BENZÍNU: ROČNÍ GRAF A PREDIKCE PRO ROK 2027
Roční analýza cen Naturalu 95 (35,80 až 41,50 Kč/l) v závislosti na ropě Brent,
napětí na Blízkém východě a volbách v USA. Predikce pro rok 2027: vliv emisních
povolenek ETS 2 (+3 Kč/l), ropovod TAL-Plus a konec Družby zvednou cenu na
41,50 až 44,20 Kč/l. Nejlepší odpovědí zůstává bicykl a chůze pěšky."""
    }
]

# -----------------------------------------------------------------------------
# 4. RENDER INDIVIDUAL ARTICLES & MASTER BROADSHEET
# -----------------------------------------------------------------------------

def build_latex_document(articles):
    """Assembles XeLaTeX document with brutalist 2-column layout and historic ligatures."""
    body_parts = []
    for art in articles:
        sec = f"""\\noindent\\colorbox{{tretinas}}{{\\parbox{{\\dimexpr\\linewidth-2\\fboxsep}}{{%
\\color{{devitinab}}\\textbf{{\\large {art['id']}. {art['title']}}}\\\\[2pt]
\\footnotesize\\itshape\\color{{devitinab}} {art['subtitle']}
}}}}\\par\\vspace{{4pt}}
{art['content_latex']}
\\par\\vspace{{8pt}}
{{\\color{{tretinas}}\\hrule height 0.5pt}}\\par\\vspace{{8pt}}
"""
        body_parts.append(sec)

    full_body = "\n".join(body_parts)

    latex_tmpl = r"""\documentclass[a4paper,9pt]{article}
\usepackage[a4paper,top=14mm,bottom=15mm,left=10mm,right=10mm,headheight=12pt,headsep=4mm,footskip=7mm]{geometry}
\usepackage{fontspec}
\defaultfontfeatures{Kerning=On,Ligatures=TeX}

% Primary typography: Linux Libertine with OpenType Historic & Discretionary Ligatures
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
\definecolor{devitinab}{gray}{0.92}
\usepackage{fancyhdr}
\usepackage{microtype}

% Perfect Block Justification (Sazba do bloku)
\sloppy
\emergencystretch=3.5em
\tolerance=3000
\hbadness=3000
\setlength{\columnsep}{16pt}
\setlength{\columnseprule}{0.5pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\fboxrule}{1.0pt}
\setlength{\fboxsep}{4.0pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{1.2pt}
\renewcommand{\footrulewidth}{1.2pt}
\fancyhead[L]{\scriptsize\foliofont\textbf{THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÁ PŘÍLOHA: TRAKTÁTY 2026}}
\fancyhead[R]{\scriptsize\foliofont\textbf{BRUTALIST ARCHIVE | KRONIKA ŽIVÉHO ČASU}}
\fancyfoot[L]{\scriptsize\foliofont\textbf{COPYLEFT CC0 1.0 UNIVERSAL // CRITICAL ENGINEERING}}
\fancyfoot[R]{\scriptsize\foliofont\textbf{BROTHER DCP-J4120DW 600DPI | STRANA \thepage}}

\begin{document}
\pagecolor{devitinab}
\color{tretinas}

\begin{center}
{\color{tretinas}\hrule height 2pt}\vspace{4pt}\par
{\LARGE \headfont \textbf{THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÉ TRAKTÁTY}}\par\vspace{3pt}
{\small\foliofont \textbf{O NEVIDITELNÉM PÍSMU, VYSÍLAČÍCH, KRITICKÉM INŽENÝRSTVÍ A PAMĚTI CHUTI}}\par\vspace{3pt}
{\color{tretinas}\hrule height 1pt}\vspace{3pt}\par
{\scriptsize\foliofont \textbf{DATUM: 07. LISTOPADU 2026 | PRAHA-ŽIŽKOV | TYPOGRAFIE: SAZBA DO BLOKU + PROGRAM VLNA + HISTORICKÉ SLITKY}}\par\vspace{3pt}
{\color{tretinas}\hrule height 2pt}\par
\end{center}\vspace{4pt}

\begin{multicols}{2}
__BODY__
\end{multicols}
\end{document}
"""
    return latex_tmpl.replace("__BODY__", full_body)

def build_html_document(articles):
    """Builds 2-column brutalist HTML with print styles and justified text."""
    art_html = []
    for art in articles:
        # Convert paragraphs
        paras = art['content_latex'].replace(r"\textbf{", "<strong>").replace(r"}", "</strong>")
        paras = paras.replace(r"\emph{", "<em>").replace(r"}", "</em>")
        paras = paras.replace(r"\begin{itemize}", "<ul>").replace(r"\end{itemize}", "</ul>")
        paras = paras.replace(r"\begin{enumerate}", "<ol>").replace(r"\end{enumerate}", "</ol>")
        paras = paras.replace(r"\item ", "<li>").replace(r"\end{quote}", "</blockquote>")
        paras = paras.replace(r"\begin{quote}", "<blockquote>")
        paras = paras.replace(r"\texttt{", "<code>").replace(r"\textbackslash{}", "\\")
        paras = paras.replace(r"\begin{verbatim}", "<pre><code>").replace(r"\end{verbatim}", "</code></pre>")

        # Clean image tag
        if "ce_logo_mono.png" in paras:
            paras = paras.replace(r"\includegraphics[width=0.22\linewidth]{../../assets/ce_logo_mono.png}", "<img src='../../assets/ce_logo_mono.png' style='max-width:120px; display:block; margin:0 auto;'>")

        sec = f"""
        <article class="traktat">
            <header>
                <h2><span class="num">{art['id']}.</span> {art['title']}</h2>
                <p class="subtitle">{art['subtitle']}</p>
            </header>
            <div class="content">
                {paras}
            </div>
        </article>
        <hr class="art-sep">
        """
        art_html.append(sec)

    html_tmpl = f"""<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÉ TRAKTÁTY 2026</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm;
        }}
        body {{
            background-color: #e3e3e3;
            color: #222;
            font-family: "Linux Libertine O", "Times New Roman", serif;
            font-size: 11.5pt;
            line-height: 1.35;
            margin: 0;
            padding: 20px;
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
            font-size: 20pt;
            margin: 0 0 4px 0;
            letter-spacing: 0.5px;
        }}
        .lead-meta {{
            font-size: 8.5pt;
            font-weight: bold;
            margin: 0;
        }}
        .columns {{
            column-count: 2;
            column-gap: 20px;
            column-rule: 1px solid #777;
        }}
        article.traktat {{
            break-inside: avoid-column;
            margin-bottom: 16px;
        }}
        h2 {{
            background: #222;
            color: #eee;
            font-family: "IBM Plex Mono", monospace;
            font-size: 11pt;
            padding: 4px 6px;
            margin: 0 0 4px 0;
        }}
        .subtitle {{
            font-size: 9pt;
            font-style: italic;
            margin: 0 0 8px 0;
            color: #444;
        }}
        p {{
            margin: 0 0 8px 0;
        }}
        pre {{
            background: #d4d4d4;
            padding: 6px;
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            border: 1px solid #999;
            white-space: pre-wrap;
        }}
        blockquote {{
            border-left: 3px solid #222;
            margin: 6px 0;
            padding-left: 8px;
            font-style: italic;
        }}
        hr.art-sep {{
            border: 0;
            border-top: 1px dashed #777;
            margin: 12px 0;
        }}
        @media print {{
            body {{ background: #fff; padding: 0; }}
        }}
    </style>
</head>
<body>
    <header class="masthead">
        <h1>THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÉ TRAKTÁTY</h1>
        <p class="lead-meta">07. LISTOPADU 2026 | SAZBA DO BLOKU | PROGRAM VLNA | HISTORICKÉ SLITKY</p>
    </header>
    <div class="columns">
        {''.join(art_html)}
    </div>
</body>
</html>
"""
    return html_tmpl

# -----------------------------------------------------------------------------
# 5. EXECUTION & COMPILATION
# -----------------------------------------------------------------------------

print("[*] Generating master XeLaTeX source...")
tex_raw = build_latex_document(ARTICLES)

# Pass raw TeX through vlna
print("[*] Processing XeLaTeX source through vlna (-l mode for Czech prepositions)...")
tex_vlna = run_vlna_latex(tex_raw)

master_tex_path = os.path.join(OUT_DIR, "traktaty_2026.tex")
with open(master_tex_path, "w", encoding="utf-8") as f:
    f.write(tex_vlna)

print("[*] Compiling PDF via XeLaTeX (600 DPI vector output)...")
cmd_xelatex = ["xelatex", "-interaction=nonstopmode", f"-output-directory={OUT_DIR}", master_tex_path]
res_tex = subprocess.run(cmd_xelatex, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
if res_tex.returncode == 0:
    print(f"[OK] Generated PDF: {os.path.join(OUT_DIR, 'traktaty_2026.pdf')}")
else:
    print(f"[WARN] XeLaTeX returncode {res_tex.returncode}, check {master_tex_path}")

print("[*] Generating HTML edition with vlna web ties (&nbsp;)...")
html_raw = build_html_document(ARTICLES)
html_vlna = run_vlna_html(html_raw)
master_html_path = os.path.join(OUT_DIR, "index.html")
with open(master_html_path, "w", encoding="utf-8") as f:
    f.write(html_vlna)
print(f"[OK] Generated HTML: {master_html_path}")

print("[*] Generating ASCII broadsheet (.txt)...")
txt_lines = [
    "=" * 76,
    "  THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÉ TRAKTÁTY – LISTOPAD 2026",
    "=" * 76,
    ""
]
for art in ARTICLES:
    txt_lines.append(f"[{art['id']}] {art['title']}")
    txt_lines.append(f"    {art['subtitle']}")
    txt_lines.append("-" * 76)
    txt_lines.append(art['content_txt'])
    txt_lines.append("")
master_txt_path = os.path.join(OUT_DIR, "traktaty_2026.txt")
with open(master_txt_path, "w", encoding="utf-8") as f:
    f.write("\n".join(txt_lines))
print(f"[OK] Generated TXT: {master_txt_path}")

print("[*] Generating Markdown catalog (.md)...")
md_lines = [
    "# THE OBSERVATOŘ KONZDAT // MIMOŘÁDNÉ TRAKTÁTY",
    "",
    "> *Vydáno 7. listopadu 2026 na Žižkově. Sazba do bloku, svázání předložek programem vlna, OpenType historické slitky.*",
    "",
    "---",
    ""
]
for art in ARTICLES:
    md_lines.append(f"## {art['id']}. {art['title']}")
    md_lines.append(f"*{art['subtitle']}*")
    md_lines.append("")
    md_lines.append(art['content_txt'])
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")
master_md_path = os.path.join(OUT_DIR, "traktaty_2026.md")
with open(master_md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))
print(f"[OK] Generated MD: {master_md_path}")

print("[*] Done building traktáty!")

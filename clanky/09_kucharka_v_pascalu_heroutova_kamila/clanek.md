# IX. KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.](../../assets/plate_kucharka_kamila.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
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

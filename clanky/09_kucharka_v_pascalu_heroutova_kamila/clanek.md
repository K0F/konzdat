# IX. KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠEK A KAMILY PEŠEK: ARCHEOLOGIE ZDROJOVÝCH KÓDŮ A VAŘENÍ PODLE SUROVIN
> *Nález programu KUCHARKA.EXE a 510 záznamů rodinného jídelníčku z let 1998–2021 na starých discích stanice bazina. Rekonstrukce algoritmu vaření podle zásob ve špajzu v jazyce Free Pascal.*  
> **The Observatoř Konzdat** | Redakční článek | 07. listopadu 2026

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Pešek.](/home/kof/src/konzdat/assets/plate_kucharka_kamila.png)

Při hloubkové archeologii archivních disků stanice `bazina` (zejména svazku `/mnt/seagate/MIREK DATA/` a starých záloh DOSovských zdrojových kódů v `/mnt/data/archive/kof/dos/p/V/`) jsme učinili objev mimořádného významu. Ukázalo se, že rodinná kuchařka nebyla pouhým pasivním sešitem kulinářských předpisů, ale po generace živým, vyvíjeným a provozovaným softwarovým systémem, který propojoval programátorskou exaktnost s každodenní starostí o teplo domova a společný stůl.

### 1. Nález v Dejvicích a Bohnicích: Software-salon ALTÁN
V archivních souborech jednotky Turbo Pascalu (`POMUCKY.BAK`) jsme identifikovali původní programátorskou stopu:
```pascal
const rec : array[1..3] of string =
  ('S PŘIPOMÍNKAMI A DOTAZY SE OBRACEJTE NA ADRESU:',
   '  Ing. B. Mikulecký, CSc., Ing. H. Heroutová',
   '  Software-salon ALTÁN  ',
   '  Václavkova 2, 160 00 Praha 6, tel. 02/311 13 25');
```
Ing. Helena Heroutová patřila k průkopnické generaci českých softwarových inženýrek, které v 80. a 90. letech tvořily základní procedurální knihovny pro Turbo Pascal a DOS v dejvickém ateliéru na Václavkově ulici. Když se pak na přelomu tisíciletí objevilo vývojové prostředí Borland Delphi, koncept rodinné kuchařky se přetavil do plnohodnotné 32bitové aplikace `KUCHARKA.EXE` (nalezené v adresáři `/mnt/seagate/MIREK DATA/Kucharka 2/`).

### 2. 510 zapsaných večeří a obědů: Kronika rodinného stolu (1998–2021)
Společně s binárkou jsme objevili původní databázové soubory `JIDLA.TXT` a `JIDLA-bohnice.TXT`. Jde o fascinující gastronomickou kroniku čítající 510 autentických záznamů rozložených přes více než dvě dekády:
- **3. srpna 1998:** Založení záznamů v Bohnicích jednoduchou večeří: *„PIZZA“*.
- **4. srpna 1998:** *„Špenát, uzené maso, bramborový knedlík [večeře]“*.
- **6. září 1998:** Nezapomenutelný záznam z dětství: *„Kuře, nudle, ananas (KRYŠTOF) [oběd]“*.
- **13. září 1998:** Sváteční nedělní tabule: *„Maso – uzený jazyk, brambory, obloha [oslava]“*.
- **2019–2021:** Aktualizované záznamy s moderní typizací surovin: *„MASO-kuřecí, SMETANA, RÝŽE, kuřecí-srdce“*, *„FAZOLKY, BRAMBOR, SMETANOVÁ OMÁČKA, NIVA“*, *„SÝR SMAŽENÝ, BRAMBOR, TATARSKÁ OMÁČKA“*.

### 3. Jádro algoritmu: „Vařit podle surovin“ a prevence stereotypu
Při dekompilaci a analýze formulářů `TForm1` a obsluh událostí `DoporucODblClick` a `DoporucDDblClick` v `KUCHARKA.EXE` vyšlo najevo, v čem spočívala skutečná genialita programu. Nebyla to jen kartotéka. Byl to rozhodovací systém pro hospodyni:
1. **Vaření podle surovin:** Uživatel zadal, jaké suroviny má právě ve špajzu a lednici (např. *brambory, maso, smetana, vejce, špenát*). Program prohledal databázi a ohodnotil recepty podle počtu shodných položek.
2. **Dávno nevařeno (`DoporucD`):** Algoritmus spočítal dny od posledního navaření pokrmu a nabídl jídla, která rodina dlouho neměla, aby se jídelníček neopakoval.
3. **Oblíbená jídla (`DoporucO`):** Statistika frekvencí vyhodnocovala nejoblíbenější stálice (smažený sýr s tatarkou 32×, milánské špagety 29×, poctivé lečo s klobásou 27×, rizoto 25×, řízek 24×).

### 4. Obnovený Free Pascal program: kucharka.pas (2026)
V duchu naší offline-first doktríny jsme oba světy sjednotili do moderního, ale přísně procedurálního zdrojového kódu `kucharka.pas`, který byl zkompilován pomocí Free Pascalu (`fpc -O2`) do samostatné binárky `kucharka`. 

Program v terminálu nabízí:
- **Plné recepty z ručního sešitu Kamily Pešek** s přesnými gramážemi, postupy a „Tajemstvím Kamily Pešek“ (od citronové kůry v mletém mase po zjemnění kmínové polévky lžící kysané smetany na talíři).
- **Interaktivní modul Vaření podle surovin:** Zadáte libovolné suroviny a algoritmus okamžitě nabídne odpovídající plné recepty i historické pokrmy z bohnické databáze s vyčíslením shody ingrediencí.
- **Doporučení Dávno nevařeno a Železnou statistiku oblíbených jídel.**

### 5. Živý webový emulátor: Turbo Pascal 7.0 CRT v prohlížeči
Pro okamžité vyzkoušení rodinného rozhodovacího systému a procházení receptáře Kamily Pešek byl vytvořen a nasazen samostatný interaktivní webový emulátor věrně simulující modré CRT rozhraní Borland Turbo Pascalu:
- **Živá aplikace v prohlížeči:** [pešek.com/kucharka/](https://xn--peek-h6a.com/kucharka/)
- **Zdrojový kód a Git repozitář na boxC:** [git.pešek.com/kof/kucharka](https://git.xn--peek-h6a.com/kof/kucharka)

Tento software je hmatatelným důkazem, že počítačové řemeslo naší rodiny nevzniklo ve vzduchoprázdnu technologických korporací, nýbrž u teplého sporáku v Dejvicích a Bohnicích, z lásky k lidem a dobrému jídlu.

--kof & τέχνη

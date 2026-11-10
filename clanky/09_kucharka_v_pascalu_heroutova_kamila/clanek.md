# IX. KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.](../../assets/plate_kucharka_kamila.png)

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

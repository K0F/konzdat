# IX. KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*  
> **The Observatoř Konzdat** | Redakční článek | 07. listopadu 2026

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Heroutové.](/home/kof/src/konzdat/assets/plate_kucharka_kamila.png)

Při důkladném zkoumání rozsáhlých archivních disků ze stanice `bazina** a rodinných fotografických fondů rodiny Heroutových jsme narazili na mimořádný poklad. V adresáři `KAMILA\_KUCHARKA** ležely desítky pečlivě naskenovaných stran ručně psaného rodinného sešitu receptů paní Kamily a Heleny Heroutových. 

Vyvstala před námi naléhavá otázka: jakým způsobem uchovat křehkou paměť lidské chuti, rodinného tepla a poctivého vaření v digitální éře, aniž bychom ji vydali napospas komerčním kuchařským webům plným sledovacích skriptů a vyskakovacích reklam?

**Volba jazyka Pascal: Řád a čistota**
Odpověď byla ryze samizdatová: přepsat a rekonstruovat kuchařku do čistého, deterministického zdrojového kódu v jazyce Pascal (`kucharka.pas**). Jazyk Pascal, vytvořený profesorem Niklausem Wirthem na přelomu 60. a 70. let pro výuku strukturovaného myšlení, má s poctivou kuchyní překvapivě mnoho společného. Vylučuje chaos, trestá nedbalost a vyžaduje přesné definování surovin dříve, než se přistoupí k samotnému algoritmu vaření:

\begin{verbatim**
type
  TKategorie = (Polevky, HlavniJidla, Cukrovi, Peceni);
  TRecept = record
    Nazev: string[60];
    Kategorie: TKategorie;
    DobaPripravy: integer; { v minutach **
    Suroviny: array[1..8] of string[60];
    PocetSurovin: integer;
    Postup: string[255];
    TajemstviKamily: string[120];
  end;
\end{verbatim**

**Autentická data z Kamilina sešitu**
Z naskenovaných listů (viz reprodukce na vedlejší straně) jsme do datových struktur programu přepsali šest klíčových receptů:
\begin{enumerate**
- **Zavářená kmínová polévka pro dva:** Jednoduchá polévka starých časů. Základem je malá cibule zpěněná na másle, dvě brambory nakrájené na drobné kostky, lžička sladké a špetka pálivé papriky. Po změknutí brambor se přidá litr mléka s rozkvedlanou lžící hrubé mouky a zavaří se. Tajemství Kamily: *„Při vaření nešetřit celým kmínem a před podáváním vmíchat lžíci kyselé smetany.“**
- **Dělové koule (nepečené cukroví):** 10 dkg pravého másla, 10 lžic jemného moučkového cukru, 1 sáček vanilkového cukru, 1 vaječný žloutek a dvě lžíce holandského kakaa. Z husté propracované hmoty se vyválí kuličky a obalí se v kokosu nebo mletých vlašských ořeších.
- **Vosí hnízda s rumovým krémem:** 16 dkg najemno rozdrcených piškotů, 16 dkg cukru moučky, 6 dkg másla, 2 lžíce mléka, 2 lžíce kakaa a kapka tuzemáku. Krém: do 5 dkg másla utřít žloutek, vanilku a rum. Hmota se vtlačí do formiček vysypaných moučkovým cukrem, vyklepne a uzavře piškotem.
- **Kočičí oči s rybízovou marmeládou:** Křehké těsto z 10 dkg hladké mouky, 8 dkg másla a cukru. Vykrajují se plná kolečka a kolečka s třemi dírkami. Po upečení se slepují ostrou domácí rybízovou zavařeninou a sypou vanilkou.
- **Babiččino kuře na česneku a slanině:** Kuře naporcované na čtvrtky, osolené a opepřené. Do litinového pekáče se nakrájí na kostičky domácí uzená slanina a přidá se celá hlavička třeného českého česneku. Peče se pomalu pod poklopem.
- **Sváteční taštičky z listového těsta:** Balíček poctivého listového těsta naplněný směsí mletého vepřového masa, vejce, jemně nasekané cibulky, uzené slaniny a strouhané citronové kůry.
\end{enumerate**

Program byl úspěšně zkompilován pomocí kompilátoru Free Pascal (`fpc -O2 kucharka.pas**) přímo na naší hlavní pracovní stanici `t520**. Vzniklý binární soubor `kucharka** funguje v textovém terminálu napříč všemi uzly flotily (`t520**, `bazina**, `boxC**). Stisknutím klávesy si může kdokoli z nás v dílně kdykoli vyvolat postupy, které voní dětstvím a domovem.

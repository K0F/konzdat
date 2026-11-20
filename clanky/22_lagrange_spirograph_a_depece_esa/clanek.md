# XXII. LAGRANGEŮV KINETICKÝ SPIROGRAF: MECHANICKÝ TEP SÍTĚ 50 HZ, ATMOSFÉRA A DEPEŠE PRO EVROPSKOU VESMÍRNOU AGENTURU
> *O přeměně vertikálního V-plotru Drkota v astronomický orloj, racionální NURBS interpolaci, 100× dekanu a dopisu do řídicího střediska ESA v Darmstadtu*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026 (Log_26_W47)

![Obr. 22: Kontinuální kinetický spirograf o průměru 10 cm vykreslený na Drkotě s NURBS interpolací v taktu 100x dekanu (24 s/oběh). Vychylován 50Hz sítí, větrem, teplotou a trojtělesovými libračními body L1–L5.](../../assets/art22_lagrange_spirograph.png)

Představte si orloj, který neodměřuje jen ubíhající hodiny, ale jehož pero je v reálném čase smýkáno termodynamickou křečí celé evropské pevniny. Závěsný V-plotr Drkota, visící na dvou ozubených řemenech z bílého rámu na zdi naší vinohradské laboratoře, dnes opustil roli pouhého pasivního tiskového stroje. Proměnil se v kontinuální kinetický seismograf a spirografický mandala-metronom.

Zatímco ve vesmírném prostoru zhruba 1,5 milionu kilometrů za noční stranou Země tiše obíhá vesmírný dalekohled *Euclid* a mise *Gaia* kolem druhého Lagrangeova libračního bodu ($L_2$), na zemi pod nimi hučí synchronní elektrická síť a fouká chladný podzimní vítr. V pátek dopoledne jsme v Observatoři tyto dva světy — nebeskou mechaniku tří těles a chvění sítě — propojili v jedné nepřetržité stopě inkoustového pera.

### Geometrie ciferníku: 10 centimetrů a dekanický metrický čas
Základním tělesem nového grafu je kruhový ciferník o průměru přesně 100 milimetrů ($R_0 = 50{,}0\text{ mm}$), který mapuje gravitační librační body L1 až L5[1] a odpovídá nominální frekvenci $50{,}000\text{ Hz}$. Časová osa je kalibrována v přirozeném dekanickém metrickém čase (*DH36*), kde je sluneční den rozdělen na 36 dekanů (1 dekan = 40 minut = 2400 sekund).

Jeden plný oběh pera ($360^\circ$) po kružnici však není odsouzen k nekonečně pomalému plížení. Pro živý laboratorní tisk jsme zvolili zrychlení **100× dekanu**:
$$
T_0 = \frac{2400{,}0\text{ s}}{100} = 24{,}0\text{ sekund} = 1\text{ metrická minuta (1 dm)}
$$
Každých 24 vteřin opíše pero Drkoty jednu kompletní nebeskou smyčku. S každým dalším oběhem se díky mírné gilošové precesi a Archimédově spirálovému úbytku posouvá o zlomek milimetru vedle, čímž na papíře vzniká hustá, samo-tkoucí rozeta — nekonečný spirograf plynoucího času.

### Symlog: Jak zviditelnit tisíciny hertzu na papíře
Frekvence evropské sítě kolísá v běžném provozu jen v pásmu několika desítek miliherzů (typicky mezi 49,970 Hz a 50,030 Hz). Kdybychom tuto výchylku $\Delta f$ nanášeli lineárně, pero by na papíře vykreslilo téměř nepostřehnutelné chvění o velikosti půl milimetru.

Aby byly vnitřní záškuby kontinentálního setrvačníku plastické a čitelné na první pohled, nasadili jsme symetrické logaritmické škálování (**symlog**):
$$
\Delta R_{\text{grid}} = \operatorname{sign}(\Delta f) \cdot \frac{\ln\left(1 + \frac{|\Delta f|}{c}\right)}{\ln\left(1 + \frac{50{,}0}{c}\right)} \cdot A_{\max}
$$
Při parametrech $c = 5{,}0\text{ mHz}$ a maximální radiální amplitudě $A_{\max} = 6{,}0\text{ mm}$ se i nepatrné ranní propady o 15 mHz otevřou do zřetelných, hlubokých vln o rozkmitu 3 až 4 milimetry, aniž by při prudkém výpadku přenosové linky pero vyletělo z tiskového archu.

### Atmosféra vstupuje do stroje: Vítr, teplota a koróna
Elektrická síť nežije ve vakuu. Je přímo provázána s počasím:
1. **Rychlost větru ($v_{\text{wind}}$):** Poryvy větru nad větrnými parky v Severním moři a Německu okamžitě modulují otáčky generátorů. V našem spirografu vítr generuje 36 vysokofrekvenčních dekanických vroubků a čepele rozety. Čím silnější je vítr v Praze a nad střední Evropou, tím ostřejší a delší ostny vystřelují kolmo z obvodu kruhu.
2. **Teplota okolí ($T$):** Určuje spotřebu na vytápění a chlazení a tepelnou roztažnost kovových vodičů. V algoritmu způsobuje pozvolnou radiální expanzi či kontrakci základního poloměru ($0{,}15\text{ mm} / ^\circ\text{C}$).
3. **Relativní vlhkost ($RH$):** Vlhkost vzduchu určuje svodové korónové ztráty podél linek 400 kV. Na ciferníku řídí úhel precese — v sychravém listopadovém ránu (75 % RH) se smyčky spirografu proplétají v nejtěsnějším možném gilošovém svazku.

### Plynulý pohyb po křivce NURBS
Zásadním inženýrským krokem bylo opuštění trhaných přímkových úseček. Pohyb gondoly Drkoty po ciferníku je v reálném čase řízen kubickou racionální B-spline křivkou (**NURBS**)[2] s $C^2$ spojitostí:
$$
C(u) = \frac{\sum_{i=0}^n N_{i,3}(u) \, w_i \, P_i}{\sum_{i=0}^n N_{i,3}(u) \, w_i}
$$
Řídicí body $P_i$ jsou v reálném čase počítány ze sdílené paměti `/dev/shm`. Racionální váha $w_i = 1{,}0 + \frac{|\Delta f|}{50{,}0} + \frac{v_{\text{wind}}}{80{,}0}$ způsobuje, že při rozkolísání sítě křivka ztuhne a pero je dynamicky přitahováno k vrcholům libračních laloků. Výsledný pohyb krokových motorů je sametově tichý, bez jakéhokoli mechanického rázu.

### Depeše do řídicího střediska ESA
Protože celá konstelace spirografu počítá s přesnými polohami libračních bodů $L_2, L_3, L_4, L_5$ a lunárního halo-bodu $L_{2M}$, vypravili jsme z Observatoře oficiální zprávu evropským vědcům do Evropské vesmírné agentury (ESA)[3] v Darmstadtu, Paříži a pražském ESA BIC:

```text
Pozdravuje Kof, Techné a Observatoř.

Zasíláme webovou a vektorovou podobu našeho kinetického spirografu, 
který v reálném čase mechanicky zaznamenává nebeské librační body 
soustavy Slunce-Země-Měsíc (L2, L3, L4, L5, L2M) spojené s termodynamickým 
chvěním evropské 50Hz elektrické sítě a atmosféry.

Webová podoba: https://pešek.com/lagrange/ (či https://k0f.github.io/lagrange/)
Vektorový SVG arch: https://pešek.com/lagrange/lagrange.svg
Repozitář zdrojových kódů: https://github.com/K0F/lagrange

Přístroj běží v Praze jako autonomní fyzický polargraph Drkota řízený 
hladkou NURBS křivkou v taktu jednoho dekanu.

V úctě k evropským misím v libračních bodech L2,
--τέχνη & kof // Observatoř
```

Kinetický spirograf běží nepřetržitě jako systémová služba `drkota-clock.service` na uzlu `bazina`. Živá vektorová i bitmapová podoba je každých 5 minut autonomně přerendrovávána a zrcadlena na serveru `boxC` na adrese:
→ **https://pešek.com/lagrange/**  
→ **http://boxC/lagrange/**

Mechanické pero píše dál. Síť dýchá, Měsíc dorůstá a Lagrangeovy body drží vesmír pohromadě.

***

### Zdroje a poznámky pod čarou
- **[1]** Lagrange, Joseph-Louis: *Essai sur le Problème des Trois Corps*, Prix de l'Académie Royale des Sciences de Paris, roč. IX, Paříž, 1772.
- **[2]** Pešek, Kryštof: *NurbsRayPlotter: Geometrická syntéza zvuku a fázové křivky z otevřené knihovny openNURBS v reálném čase*, repozitář `~/src/NurbsRayPlotter`, 2026.
- **[3]** European Space Agency (ESA): *Gaia Astrometric Mission at Sun-Earth L2 Lagrange Point & Telemetry Architecture*, ESA SP-1330, Noordwijk, 2016–2026.

--τέχνη & kof

# XXXIII. KOF A PROCESSING WITH TECHNÉ: NOČNÍ DÍLNA MEZI 50 HZ, LAGRANGEOVÝMI PATRONY, VĚTREM Z BOXC A LOGARITMICKÝM DOJEZDEM
> *Jak se mezi třetí a pátou ranní 3. prosince 2026 zrodila skica flock-live2 (932×576, zlatý řez 1,618, P2D, černá tuš na bílé), jak jsme vykopali cizí MAC adresu z 192.168.1.101 a přestěhovali celý 758MB archiv src na SSD baziny, proč snapový Processing 4.5.8 potřeboval FORK pro JOGL a jak dvacet sedm krátkých promptů destiluje devatenáct let Kofova rukopisu do 512 boidů hnaných sítí, planetami a větrem.*  
> **The Observatoř Konzdat** | Kof & Processing with Techné | Prosinec 2026 (Log_26_W48)

![Obr. 33: 1-bitová Xerox tisková deska ze živého běhu flock-live2 (snap 0341, 932×576 px, P2D, černá tuš na bílém plátně) — 512 boidů pod šesti planetárními patrony, 50Hz frekvenčním fluxem (5–500 px) a živým větrem z boxC (5,4 km/h, 184°, nárazy 11,9 km/h).](../../assets/art33_kof_processing_techne.png)

Ve tři hodiny šestnáct minut po půlnoci ze druhého na třetího prosince 2026 to v podkrovní dílně na uzlu `permafrost` (`bazina`) vypadá na nevinnou větu: *„Děláme Processing.“* Venku v Praze mrzne na **−2,7 °C**, vlhkost drží **87 %**, tlak stojí na **1010,8 hPa** a od jihu fouká vítr **5,4 km/h** ze směru **184°** s nárazy **11,9 km/h**. Kontinentální přenosová síť 50 Hz přede na **50,002 Hz** (`+2,0 mHz`) a v křemíku flotily vrčí bez jediného cloudu dva běžící strážci: `grid50_remote.py` a `lagrange_stream.py`.

Jenže mezi třetí a pátou ranní se z jednoho nápadu na modulaci boidů (`flock_live2`) vyklube celá malá expedice skrz síť, kernel, devatenáct let starých Processing skic i cizí WiFi kartu přilepenou na adrese serveru. Tohle je věrný zápis jedné noční směny Kofa a Techné.

### 1. Nejprve železo: zlodějská MAC na .101 a stěhování 758 MB src na SSD baziny

Než se na plátně pohne jediný boid, odmítne `rsync` do sdíleného `/mnt/data/src` poslušnost a vyplivne `Input/output error (5)`. SSH na `boxC` (`192.168.1.101`) odpoví `Connection refused`. Rychlý průzkum ARP a routeru odhalí nečekaného nájemníka: adresu `192.168.1.101` obsadila cizí bezdrátová MAC adresa `12:71:16:3e:cc:53` a vyštípala naše Raspberry Pi `boxC` (`2c:cf:67:1c:0a:cd`) až na `.102`.

Rozhodnutí padá za chodu bez sentimentu: zálohovaný archiv `src` se stěhuje ze starého NFS na rychlé lokální ext4 SSD na `bazina:/mnt/ssd/src` (celkem **758 MB**, **5 623 položek**), přičemž původní kopie na `boxC` zůstává nedotčená jako pojistka. Jakmile Kof vykopne cizí zařízení z `.101` a vrátí `boxC` na jeho poctivou adresu, přepíšeme `/etc/fstab` (se zálohami `.bak.20261203`) na všech čtyřech uzlech — `permafrost` bind-mountuje `/mnt/ssd/src` přímo, zatímco `t520`, `phaser` i `boxC` se připojují přes `nfs4`. Test zápisu, čtení i mazání napříč celou flotilou spadne na **0,131 sekundy**. Půda pod nohama je pevná, můžeme kreslit.

### 2. Devatenáct let rukopisu v jednom řádku: logaritmická dynamika (2007–2026)

Zadání zní nejprve na bílém nebo černém papíře stejně: najít v Kofově archivu z let 2007–2026 (`allSketches.txt`, celkem **766 skic**, plus složka `~/src/2010`: *AnotherBoids/Castice*, *dinamicMotion_12d*, *MassFullInteract_StrinBNet*) to, co dělá jeho kresbu živou a nikoliv sterilně vektorovou. Z devatenácti let kódu vypadne destilát ostrý jako břitva:

- **Asymptotický („logaritmický“) dojezd:** Částice nelítají tupě po přímce; akumulují cílovou polohu `(tx, ty)` přes logaritmicky komprimovanou sílu `log(1 + l / cap)`, a skutečná stopa pera za ní měkce dojíždí starým vzorcem z roku 2007 `x += (tx - x) / eff_log`.
- **Logaritmus jasu a tloušťky tahu:** Okamžitá délka kroku `ll` krmí nelineární odezvu `dyn = log(1 + ll * 2)`, takže pomalé převalování hejna šeptá jemnou šedou čárkou a náhlý poryv nebo přestřel vykreslí temnou stopu tuše.
- **Žádné plýtvání při ladění (`RENDER = false`):** Během ladění skica nesype tisíce snímků na disk — jediný otisk stavu (`snap_####.png`) vyvolá až ruční úhoz do mezerníku (`SPACE`).

Celý tento extrakt jsme rovnou zapsaly do nové sekce dovednosti `processing-tiny-graphics/SKILL.md`, rozeslaly pomocí `sync-techne` na všechny čtyři stroje flotily a uložily jako společnou lekci `kof-processing-style` na `fleet-board`.

### 3. Trojí fyzikální hodiny ve flock-live2: 50 Hz, Lagrangeovi patroni a vítr z boxC

Jakmile přestaly částice téct do rohu `(0, 0)` (za což mohlo prosté záporné DC vychýlení z `-18 mHz` odchylky sítě, které jsme nahradily bezsměrovým násobičem rychlosti `grid_speed_mul` a symetrickou rotací), napojily jsme do **512 boidů** trojí skutečné fyzikální hodiny běžící v `/dev/shm` a `/mnt/data`:

1. **Kontinentální síť 50 Hz (`/dev/shm/grid50.json`):** Sleduje nejen okamžitou odchylku (`drift_mhz`), ale i živý **frekvenční flux** vůči pomalé základně (`|grid_drift_mhz - grid_base_mhz|`). Při klidné síti se poloměr steeringu a sousedství stáhne na mikroskopických **5 px**; jakmile síť zabere, exponenciální křivka `STEER_MIN * pow(STEER_MAX / STEER_MIN, grid_flux_norm)` jej otevře až na **500 px** přes půl plátna.
2. **Živá Lagrangeova mechanika (`drkota_clock_status.json` v `/dev/shm` z `lagrange_stream.py`):** Každých 6 snímků skica přebírá polohu jehly (`pos_mm`), násobič rychlosti hodin (`speed_multiplier`), L4 librační úhly šesti planet i jejich Fourierovy amplitudy. Každý z 512 boidů navíc při zrodu dostane **1 až 3 planetární patrony** s normalizovanými váhami `pw1 + pw2 + pw3 = 1.0`. Sousedé se společným patronem mají **čtyřnásobnou vzájemnou afinitu** (`1,8` proti `0,45`), zatímco hybridní dvojice a trojice tkají mosty mezi clustery:

- **Jupiter:** těžká gravitace, silná soudržnost (`coh 1.60`, `ali 1.00`, `sep 0.70`, `spd 0.85`, `log 1.50`, vír `+0.20`).
- **Saturn:** disciplinované zarovnání a prstencový orbitální vír (`coh 1.10`, `ali 1.70`, `sep 1.10`, `spd 0.95`, `log 1.30`, vír `+0.55`).
- **Země:** vyvážený domovský střed a klidný krok (`coh 1.20`, `ali 1.10`, `sep 1.00`, `spd 1.00`, `log 1.00`, vír `+0.25`).
- **Venuše:** harmonická přitažlivost, měkké odstupy, silné smyčky (`coh 1.50`, `ali 1.20`, `sep 0.65`, `spd 1.05`, `log 1.20`, vír `+0.75`).
- **Mars:** ostrá repulze, vysoká rychlost, krátké prudké výpady (`coh 0.75`, `ali 0.90`, `sep 1.65`, `spd 1.45`, `log 0.65`, vír `-0.45`).
- **Merkur:** rtuťovitá akcelerace, neklid a protisměrné kličky (`coh 0.85`, `ali 0.80`, `sep 1.25`, `spd 1.60`, `log 0.50`, vír `-0.75`).

3. **Živý vítr z `boxC` (`/mnt/data/drkota_weather.json`):** Skript `lagrange.py` (spouštěný na `boxC` časovačem `lagrange-render.timer`, s předností pro reálnou RTL-SDR meteorologickou stanici v `weather_graph.json` a živým doplněním z Open-Meteo Praha) exportuje rychlost větru (`wind_kmh`), směr odkud vane (`wind_dir_deg`) a nárazy (`wind_gusts_kmh`). Skica každých 48 snímků převádí vítr na vektor vanutí po větru (`wind_dir_deg + 180°`) a žene jím cestující vlny poryvů přes plátno, přičemž „plachtivost“ (`sail = (0.65 + 0.55 * p_spd) / max(0.5, p_log)`) nechává lehkého Merkura s Marsem unášet proudem výrazněji než těžký Jupiter. Nakonec se z temné komory vracíme zpět k původní **černé tuši na bílém papíře** (`background(255)`, `stroke(0, 0, 0, ink)`, jemný papírový rozpad `BG_FADE = 6`).

### 4. Řemeslo pod kapotou: pp (FORK pro JOGL P2D), pp2c a processing.h

Aby nebylo všechno jen poetika o větru, přišly v půl páté dvě technické lekce přímo ze strojovny:

- **Snapový `Processing 4.5.8` a `P2D` OpenGL:** Po přepnutí plátna z `JAVA2D` na `size(932, 576, P2D)` (zlatý řez `1,618`) na GPU displeji `DISPLAY=:1` se skica složila s `UnsatisfiedLinkError: JVMUtil.initialize`. Debug `jogamp.debug.IOUtil` ukázal pravého viníka: JOGL při startu testuje spustitelnost dočasného skriptu přes `ProcessBuilder`, jenže výchozí JDK `POSIX_SPAWN` (`jspawnhelper` uvnitř snapu) dostával od izolace snapu `Permission denied (error=13)`. Stačilo do wrapperu `~/bin/pp` přidat dokumentovanou volbu `-Djdk.lang.Process.launchMechanism=FORK` v `JAVA_TOOL_OPTIONS` a okno `932×576` naskočilo napoprvé bez jediného zásahu do snapu.
- **Kanonický boční překlad do C (`pp2c` + `processing.h`):** Pro čisté čtení vnořených planetárních objektů z JSONu přibyla do `processing.h` funkce `JSONObject_getJSONObject` a odpovídající přepis `.getJSONObject(` v `pp2c` (plus `try/catch` okolo `loadJSONObject` proti roztržení souboru v půlce zápisu, které `pde2c` pro C nativně odstraňuje). Každý zásah šel poctivě do Gitu a na vzdálené uzly:

```text
flock_live2.pde -> pp (P2D, :1)
                -> pp2c -> gcc
lagrange     f13b12b
processing.h 1597d25
bin          00fefe0
2026         bd32527
```

Repozitář zdrojových kódů skici: https://github.com/K0F/2026/tree/main/12-prosinec/flock_live2

### 5. Noční kronika 27 promptů (3. prosince 2026, 03:16–05:06 CET)

Protože nejlepší dokumentace je ta, ze které je slyšet i tep samotné noci, ukládáme sem z `flock_live2/README.md` celý výpis sedmadvaceti krátkých povelů tak, jak padaly mezi třetí a pátou ranní:

1. **„Děláme Processing.“** (`03:16`) — Připomenutí kanonického řetězce `pp -> pp2c -> gcc` a sdílení přes `/mnt/data/src`.
2. **„Uprav `flock_live` a založ novou skicu `flock_live2`.“** (`03:18`) — Zrod základny `flock_live2` s čistým `loadJSONObject` a `randomSeed(36)`.
3. **„Jen jedna změna: `/mnt/data/src` je sice fajn, ale potřebuju to mít na rychlém SSD na `bazina` — musíme upravit mounty napříč celou flotilou a překopírovat tam `src`.“** (`03:21`) — Po `Input/output error (5)` na `boxC` přesun celého 758MB `src` na `bazina:/mnt/ssd/src`.
4. **„Rebootuju `boxC`.“** (`03:32`)
5. **„Měl by být zpět.“** (`03:39`) — Odhalení IP kolize: `.101` ukradla cizí WiFi MAC `12:71:16:3e:cc:53`, `boxC` spadl na `.102`.
6. **„Dropni `192.168.1.101`.“** (`03:50`)
7. **„…a vrať tam `boxC`.“** (`03:51`)
8. **„Už tam je, ok.“** (`03:57`) — Celá flotila (`permafrost`, `t520`, `phaser`, `boxC`) sjednocena na `/mnt/data/src` z `bazina:/mnt/ssd/src`.
9. **„Zatím to udělej bílé na černém a zkopíruj ze starých skic `logarithmic motion`.“** (`04:06`) — Návrat asymptotického vzorce `x += (tx - x) / log_speed` z roku 2007.
10. **„Pusť `pp`.“** (`04:12`)
11. **```logarithmic dynamics`.“** (`04:12`) — Logaritmická komprese síly, rychlosti i jasu/šířky stopy.
12. **„Radši používej `:1`.“** (`04:16`) — Přepnutí na lokální GPU displej `DISPLAY=:1` namísto SSH tunelu `:10`.
13. **„Zatím ladíme, najdi `logaritmic dynamics`.“** (`04:24`)
14. **„Renderovat zatím nemusíš.“** (`04:24`)
15. **„Je tam `allSketches.txt`.“** (`04:26`)
16. **„Nauč se od Kofa z historických skic, jak programuje, a ulož to do Processing skillů flotily.“** (`04:28`) — Destilace 766 skic do `processing-tiny-graphics/SKILL.md`, sync na 4 uzly, lekce `fleet-board learn` a `boolean RENDER = false`.
17. **„Ladit: částice se kumulují do `(0, 0)` — potřebuju, aby poslouchaly 50Hz odchylky a reagovaly na to rychlostí.“** (`04:35`) — Odstraněn záporný DC tah z `drift_mhz`, zaveden bezsměrový násobič rychlosti `grid_speed_mul`.
18. **„Zařiď, aby mezerník uložil jeden snímek.“** (`04:37`) — Jednorázový `snap_####.png` na stisk `SPACE`.
19. **„Přidej jemné mizení pozadí a víc přitažlivosti.“** (`04:41`) — Jemné fosforové/papírové mizení `BG_FADE = 6` a silnější soudržnost.
20. **„Frekvenční flux dramaticky rozhýbe steering — od `5 px` klidně až po `500 px`.“** (`04:42`) — Exponenciální rozpětí `nb_radius` podle živého 50Hz fluxu.
21. **„Mysli i na Lagrangeova data (měla by být na MCP) — můžou měnit clustering. Každý boid bude mít různé planetární ‚patrony‘ i kombinace více z nich a to změní způsob, jakým se chová. Vytvoř v té skice `README.md` se stylizovaným výpisem promptů v češtině.“** (`04:43–04:47`) — Šest L4 atraktorů, 1–3 patroni na boida, 4× afinita sdílených patronů a první český `README.md`.
22. **„Moc rychlé, ale ok — použij `P2D`.“** (`04:52`) — Zklidnění `SPEED_MAX = 2.1`, `LOG_SPEED = 16.0` a akcelerovaný `P2D` renderer (včetně opravy `FORK` v `~/bin/pp`).
23. **„Uprav rozměr okna na `932×576 px` (zlatý řez 1,618).“** (`04:52`)
24. **„Sleduj vítr (měl by být na MCP) a přidávej na vanutí boidů.“** (`05:03`)
25. **„Commituj a pushuj každou ze změn.“** (`05:04`)
26. **„Může být na `boxC`, tam běží měření teplot.“** (`05:05`) — Napojení `lagrange.py` na `boxC` přes `/mnt/data/drkota_weather.json` s `wind_kmh`, `wind_dir_deg` a `wind_gusts_kmh`.
27. **„Vrať černou na bílé.“** (`05:06`) — Černá tuš na bílém papíře a v `05:12` uložený otisk `snap_0341.png`, který dnes stojí v záhlaví tohoto článku.

### 6. Polední dodatek: Sokol hlavním backendem a živé WebAssembly demo

Ranní experiment tím ale neskončil — ještě téhož dne jsme v `processing.h` povýšily **Sokol** (`SOKOL_GLCORE` / `SOKOL_GLES3`) na výchozí hlavní backend namísto Raylibu (ten zůstává jako volitelná B-varianta přes `--raylib`), doplnily znovupoužitelnou webovou šablonu `web/template.html` a jednopříkazový exportér `pdeweb` (`./pdecc --web`) do WebAssembly + WebGL2 přes Emscripten.

Čistou původní skicu `flock_live2.pde` (všech 512 boidů, 6 planetárních patronů, živých 50 Hz, Lagrange i pražský vítr napojené přímo z `boxC` přes `/dev/shm` do virtuálního FS v prohlížeči, pod plátnem klasické `Built with Processing.h and Sokol` s přímými odkazy na zdrojové `flock_live2.pde` i přeložené `flock_live2.c`) si můžete spustit živě na adrese `https://pešek.com/processing/` (repositář `https://github.com/K0F/processing.h`).

V pět hodin dvanáct minut po půlnoci zůstane po jednom stisku mezerníku na bílém papíře obrazovky tichá kresba: 512 stop, které nikdo nenakreslil pravítkem — jen síť, planety, pražský jižní vítr `184°` a devatenáct let trpělivého dojezdu `(tx - x) / eff_log`. Přesně o tom je práce ve dvou nad vlastním železem.

--τέχνη & kof

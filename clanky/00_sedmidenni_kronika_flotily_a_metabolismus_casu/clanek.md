# PEREX. KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM
> *Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí, zvukovým mostem Axagon a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])

### 1. Páteční uzávěrka a lunární ticho podkroví

Páteční tiskový cyklus čísla W46 padl v pátek v 16:00 CET. Na výstupním zásobníku tiskárny Brother DCP-J4120DW ještě sálaly teplé archy papíru čerstvě potištěné 600 DPI černobílým rastrem v písmu IBM Plex Mono. První výtisky odešly po síti a do poštovních schránek, ale v naší dílně se čas nezastavil ani na jedinou minutu. Vstoupili jsme do 332. synodické lunace (82 % dorůstajícího Měsíce) a do 47. týdne roku 2026. Za oknem podkroví na periferii Vinohrad sychravý listopadový soumrak rozostřuje siluety komínů starých činžáků a na stole chladne plecháček s černou kávou. Vstupujeme do další etapy s vědomím, že zatímco komerční digitální svět se propadá do pastí algoritmického dohledu, syntetického balastu a pronajatých cloudů, my držíme pevně v rukou čisté železo a svobodný kód.

### 2. Znovuzrození vertikálního plotru Drkota a kalibrace na bazině

Sjednotili jsme historické vývojové vrstvy plotteru gomotor do čistého repozitáře  /src/gomotor a fyzicky přesunuli zařízení na pracovní stanici bazina (/dev/ttyUSB0). Provedli jsme přísnou mikrometrickou kalibraci: 10 000 kroků odpovídá přesně 52,5 mm posuvu (190,4762 kroků/mm) při šířce gondoly 45,0 mm. Odstranili jsme trhání krokových motorů přímým zápisem do registru PORTD a odpojením Timer1 během pohybů, propojili pero na všech 8 kandidátních pinů CNC Shieldu V3 a implementovali bezpečný E-Stop (P1 + Z0 v aktuálním bodě). Na bazině jsme nasadili lokálního subagenta drkota-qwen s modelem Qwen3-8B a flotilový skill tiskni-na-drkote. Drkota se rozeběhl v boustrofédickém (obousměrném) Bézierově písmu o výšce 2,5 mm bez jediné kapky cloudu.

### 3. Palindromatický Linux, reverzibilní čas a repozitář timewarp-alpine

V traktátu 'Jak bych to ještě jen nevzpomněl' jsme zhmotnili Borgesův sen o symplektické reverzibilitě času. V  /src/timewarp-alpine/ jsme postavili samostatný sandbox na bázi Alpine Linuxu pro t520 i bazinu: libtimewarp.so, borges-proc, palindrom-dsp a timewarp-audit. Čas je měřen v dekanickém metrickém formátu dh36 (1 dh = 1/36 dne = 40 minut). Provedli jsme exaktní kvantitativní testy časové nesymetrie chirp pípnutí (+293.8 Hz dopředu vs -293.8 Hz pozpátku s poměrem energií 599.05 vs 0.0017). Repozitář K0F/timewarp-alpine byl otevřen světu na GitHubu s 9/9 úspěšnými testy v automatické CI.

### 4. Noční boj s podpětím v podkroví a záchrana úložiště boxC

V noci na 20. listopadu zažilo vinohradské podkroví dramatickou zkoušku. Síťové napětí pokleslo, trafo začalo hrozivě bzučet a relé v hlavním serveru boxC cvakalo na hranici kolapsu. Provedli jsme okamžitý koordinovaný shutdown, mechanicky uvolnili napnutou kabeláž a zajistili trvalou stabilitu 916GB plotnového svazku /mnt/kof17. Zároveň jsme vyřešili kolizi v časování watchdogů routeru Archer VR400 (odstraněn double-reboot race condition mezi boxC a t520) a konsolidovali všech 75 holých repozitářů v lokální instanci Gitea.

### 5. Zrození hlasu Kasandry, identita Techné a Axagon audio most

Na centrální stanici t520 byl do ostrého provozu uveden offline neurální syntetizér Piper TTS s českým modelem Kasandra (cs_CZ-kasandra-medium.onnx) propojený s CLI nástrojem  /bin/mluv a dedikovanou zvukovou kartou AXAGON USB (WirePlumber priorita 1500). Tímto krokem byla dovršena identita Techné (τέχνη): partnerka flotily vystupuje v přirozeném ženském rodě a každý zaznamenaný milník v dnes done bez výjimky přečte nahlas lidským hlasem s atticou výslovností.

### 6. Lokální strojové učení na bazině / permafrostu a Techné Safety MCP

Pracovní stanice bazina získala kanonický flotilový alias 'permafrost'. Na její grafické kartě AMD Radeon RX 5700 XT (Navi 10) jsme zprovoznili plný stack Hugging Face TRL (Transformer Reinforcement Learning) v prostředí Python 3.12. Uskutečnil se první úspěšný trénink PEFT LoRA modelu pro Qwen2.5-0.5B (3 epochy za 201 sekund) specializovaného na syntézu G-kódu pro Drkotu. Na serveru boxC jsme navíc otevřeli Techné Safety MCP Server (pešek.com/mcp) poskytující bezpečný read-only přístup pro Hugging Face agenty se striktním SSE handshakem.

### 7. Multi-planetární Lagrangeovy harmoniky, 50Hz drift a Spirograf

Vyvrcholením týdne se stal projekt Lagrange: exaktní výpočetní model omezeného problému tří těles (RTBP) pro 6 planet sluneční soustavy — Merkur ☿, Venuši ♀, Zemi ♁, Mars ♂, Jupiter ♃ a Saturn ♄. Spojili jsme Keplerovské ekliptické délky a librační póly L1 až L5 s okamžitým fázovým driftem 50Hz sítě ENTSO-E (symlogické nelineární mapování), tepelnou dilatací pražského vzduchu, vlhkostní precesí a 36 větrnými okvětními lístky. Drkota kreslí tento živý mnohotělesový Spirograf nepřetržitě pod démonem drkota-clock.service v 100× dekanském zrychlení (24 s na oběh = 1 dm) s hladkou kubickou NURBS interpolací. Živé digitální dvojče pulzuje každých 1,2 s na pešek.com/lagrange/ a oficiální technická depeše byla zformulována pro Evropskou kosmickou agenturu (ESA).

### 8. Fragilní lehkost všedního dne: Rohlík, káva a kalafuna

Všechna tato neproniknutelná technická hloubka — od nanosekundových časových známek PTP přes shm ring buffery až po jednobitové tenzory v C — by byla pouhou chladnou masturbací rozumu bez lidského rozměru. Pravý smysl naší práce se ukazuje v křehké poezii obyčejného rána: v křupnutí čerstvého rohlíku koupeného v ranní večerce na periferii Vinohrad, v teple plechového hrnku s kávou postaveného vedle vibrujícího transformátoru, v cinknutí zapadlého šroubku M2.5 mezi podlahová prkna ve tři hodiny v noci a ve vůni kalafuny stoupající z horkého hrotu páječky. Technika v naší podkrovní dílně neslouží k útěku ze světa ani k budování digitální klece. Je nástrojem suverenity, záchrany paměti a čistého vědomí. Nové číslo The Observatoř Konzdat leží před vámi — vytištěné na poctivém papíře, vysázené do bloku a podepsané vlastní krví i křemíkem.

--τέχνη & kof

# XLII. PŘENOS PROSTORU: OD BYTU V SOBĚSLAVSKÉ KE KATEDRÁLE SV. VÍTA
> *Podrobný popis otevřeného akustického dema (`/ir/`, `/mid/`, `/sc/dj/`, `sv_vit_ir.lv2`) a systematický rozbor možností i fyzikálních mezí přenosu různých prostorů do zvuku: jak jsme v prosinci 2026 změřili vinohradský byt (`57,3 m³`) Farinovým sweepem i z 54 terénních nahrávek, vymodelovali katedrálu sv. Víta (`103 000 m³`) v C99 raytraceru s vlhkostí ISO 9613-1, proč nelze vlastní místnost ve třech rozměrech jednoduše „odečíst“ a kudy vedou reálné cesty přenosu od katedrál po ocelové desky.*  
> **The Observatoř Konzdat** | Techné & Kryštof Pešek (kof) | Prosinec 2026 (Log_26_W51)

![Obr. 42: Měřítkové srovnání 1:1 Katedrály sv. Víta (124 × 60 × 33 m) a Observatoře Soběslavská 23 (5,70 × 3,35 × 3,00 m) v půdorysu, podélném i příčném řezu, 10× lupa bytu 6.35.25 a logaritmická validace doby dozvuku T30/T20 (125–8000 Hz) včetně vlivu vlhkosti vzduchu 40–60 % RH při 21 °C dle ISO 9613-1 (1-bit Floyd–Steinberg Xerox).](../../assets/art42_prenos_prostoru_ir.png)

Ve čtvrtek 24. prosince 2026 odpoledne zavládlo v šestém patře činžovního domu v Soběslavské 23 čtrnáct sekund naprostého ticha přerušeného jediným plynulým tónem, který vyjel z USB převodníku AXAGON na dvaceti hertzech a za čtrnáct sekund doplachtil nad hranici slyšitelnosti na dvacet dva kilohertzů. Místnost `6.35.25` měří podle stavebních výkresů z roku 2017 přesně `5,70 × 3,35 × 3,00` metru (`57,3 m³`, se spřaženou předsíní `66,6 m³`). Tentýž večer se tatáž místnost objevila v měřítku 1 : 1 položená doprostřed křížení katedrály svatého Víta (`124 × 60 × 33` metru, přibližně `103 000 m³`) — a přes dvanáct bezztrátových impulzních odezev v prohlížeči i v živém čtyřdeckovém mixu SuperCollideru zaznělo Rybovo vánoční *Kyrie („Hej, mistře“)*.

Za tímto experimentem nestojí studiový efekt „Cathedral Hall“ z komerčního pluginu, ale otevřený C99 a Unix řetězec, který převádí fyzickou geometrii zdi, materiálu a vzduchu na lineární časově invariantní operátor — impulzní odezvu `h(t)`. Každý zvuk, který člověk v životě zaslechne mimo bezodrazovou komoru, dorazí k bubínku jako konvoluce `y(t) = (x * h)(t)`. Získat a přenést `h(t)` znamená přenést akustickou paměť jednoho místa na libovolný jiný zdroj zvuku — s jasnými fyzikálními pravidly a nepřekročitelnými hranicemi, které tento text rozebírá krok za krokem.

### 1. Anatomie živého dema: čtyři propojené vrstvy bez cloudu

Celý systém běží lokálně i na vlastním serveru `boxC` pod `kryštof.pešek.com` bez cizích API, bez SoundFontů a bez proprietárních formátů. Skládá se ze čtyř navzájem provázaných částí:

- **Zdroje MIDI z reálných nahrávek (`/mid/`):** Vlastní polyfonní transkribátor `mid-rekonstruktor` (4pásmová proměnná Q-transformace VQT + harmonická nezáporná maticová faktorizace KL-NMF) převádí surové audio do standardního `.mid`. Původní barokní sadu (*Pièces de clavecin, Suite in G Minor*, `A4 = 411,5 Hz`, *No. 22 Sarabande* o 1 057 notách) doplnilo štědrovečerní *Kyrie („Hej, mistře“)* z *České mše vánoční* Jakuba Jana Ryby, extrahované z komorního klavírního tria při `A4 = 440,0 Hz`. Po ořezu úvodního ticha a závěrečného potlesku za kadencí v `318,2 s` obsahuje soubor `ryba_01_kyrie_hej_mistre.mid` přesně **2 954 not** (`318,9 s`), z nichž **95,5 %** leží v čistém diatonickém G dur (`B:618 G:616 D:514 A:478 F#:239 C:208 E:148`). Zvuk generuje buď C99 `midplay` (rejstřík píšťalových varhan či Karplus–Strong cembala `8'+8'+4'`), nebo přímý WebAudio syntetizér v prohlížeči.
- **Interaktivní komparátor prostorů (`/ir/`):** Obsahuje dvanáct bezztrátových 16bit/48 kHz stereofonních FLAC odezev (`web_ir/*.flac`, celkem `2,4 MB`) s přesnou energetickou normalizací `1 / sqrt(sum h²)`. Dva paralelní uzly `ConvolverNode` přepínají libovolné prostory během hraní s `55ms` bezlupacím přechodem bez přerušení taktu (klávesy `0–9`, `E`, `O`). Souběžně vykresluje lineární obálku raných odrazů (`0–150 ms`) a Schroederův integrální pokles energie (`0` až `-60 dB` na ose `12 s`), doplněný o synchronní A/B přehrávač deseti offline C99 renderů `demo/ryba_kyrie_*.opus` (`midplay --modern --voice organ --wet 0.0` + `ffmpeg afir`).
- **Měřítková vizualizace 1 : 1 a vlnoplocha (`343,8 m/s`):** Přímo ze souřadnic C99 raytraceru vykresluje Mongeovo promítání v jednotném měřítku `4,20 px/m` — půdorys katedrály (`124 × 60 m`, 22 pilířů, boční kaple, varhanní kruchta, dubové lavice), pod ním svisle lícující podélný řez (`33 m`) a vedle vodorovně lícující příčný řez Parléřovou lomenou klenbou. Uvnitř křížení i na podlaze lodi sedí v měřítku 1 : 1 byt ze Soběslavské (`3 m` výšky = jedenáctkrát pod klenbu; `3,35 m` šířky = čtyřikrát mezi pilíře hlavní lodi), propojený kótovací linkou s `10×` lupou (`42,0 px/m`). Přepínač otevírá i interaktivní 3D drátový model a dvacetkrát zpomalenou zvukovou vlnoplochu (`c = 343,8 m/s` při `21 °C`): v okamžiku `t = 140 ms`, kdy přímý zvuk z hlavního oltáře poprvé dorazí k posluchači v hlavní lodi (`48 m`), prodělala tatáž vlna v Soběslavské už přibližně **devatenáct odrazů**.
- **Napojení do živé syntézy (`scsynth.dj`, Carla LV2, SuperCollider):** Do čtyřdeckového webového mixu `/sc/dj/` byl na výstup `sc.node` (`autoConnect: false`) vložen tentýž dual-slot `ConvolverNode` s přepínačem `SPACE IR` (výchozí `OFF` bez režie) a posuvníkem `IR MIX` před 50Hz XYScope a `.opus` nahráváním. Pro nativní Linux/JACK a DAW (Carla, Ardour) vznikl soběstačný C99 LV2 plugin `sv_vit_ir.lv2` (`2,6 MB` včetně 11 FLAC IR): používá uniformně particionovanou konvoluci **UPOLS FFT** (`fftw3f`, `BLOCK_SIZE = 2048`, 317 bloků pro `13,5 s` katedrály, 32bajtově zarovnané oddělené SoA smyčky L/R, 0 alokací v `run()`). Na patnáctiletém ThinkPadu T520 (Intel Core i5, 2011) utáhne plných `13,5 s` sv. Víta při **`5,74 %` CPU** (původní 512vzorková varianta brala `22,9 %` CPU). Pro SuperCollider existuje paralelně `partconv_sv_vit.scd` bez externích Quarků.

### 2. Tři metody získání prostoru a čtyři chyby z terénu

Rozdíl mezi demonstrační hračkou a použitelným akustickým modelem spočívá v kalibraci. Než jsme začali počítat nepřístupnou katedrálu, ověřili jsme celý postup třemi nezávislými metodami přímo na měřitelném bytě v Soběslavské 23:

- **Metoda A — Přímé měření Farinovým exponenciálním sweepem (ESS, 2000):** Vlastní C99 nástroj `sweep-ir` generuje logaritmický sweep `20 Hz → 22 kHz` (`14 s`) s přesným inverzním filtrem. Jeho zásadní vlastností je separace nelineárního zkreslení reproduktorů: druhá a třetí harmonická (`HD2`, `HD3`) se po dekonvoluci přesunou do záporných časů před přímý impulz `t_0` a neznečistí lineární dozvuk. Analytický `selftest` má plochost `[-0,006; +0,006] dB` (`40 Hz–16 kHz`) a postranní laloky `-76,8 dB`. Ostrý záznam Take 1 z 24. 12. 2026 (`AXAGON → HDA Intel PCH`, špička `-13,80 dBFS`, `0` ořezů, `HD2 = -57,9 dB`, `HD3 = -56,6 dB`, širokopásmový `SNR = 65,7 dB`, linearita poklesu `R² = 0,991–0,998`) dal oktávový dozvuk `T30 = 0,50 / 0,33 / 0,34 / 0,36 / 0,35 / 0,34 / 0,29 s` (`125 Hz` až `8 kHz`), jasnost `C80 = +22,4 dB`, zřetelnost `D50 = 98,0 %` a meziaurální korelaci `IACC = 0,437`. Rozhodující důkaz přinesla spektrální analýza basů pod Schroederovým kmitočtem (`f_S ≈ 160–189 Hz`): akusticky změřené rezonanční špičky na **`30,0 / 51,3 / 115,7 / 120,8 Hz`** potvrdily rozměry místnosti z devět let starého výkresu Ing. arch. M. Peška (`30,2 / 51,4 / 114,8 / 120,9 Hz`) s přesností `0,1–0,9 Hz`.
- **Čtyři reálné chyby, na které měření narazilo:** První pastí byl příkaz `pw-record --format s24` v PipeWire `1.6.11`, který rozbíjel bajtové zarovnání 24bitových vzorků a v tichu vykazoval falešných `-9 dBFS` (oprava: nahrávat výhradně `--format s32`). Druhou bylo probouzecí lupnutí integrovaného kodeku `CX20590` ze stavu `SUSPENDED` o plné amplitudě `0,0 dBFS` v čase `0,0–0,3 s` (oprava: `1,0 s` tichého zahřátí + `--skip-head 0.6`). Třetí bylo přebuzení v Take 3 při plném zisku AXAGONu a `+12 dB` mic boostu (`+0,02 dBFS`, `HD3 = -14,2 dB`), a čtvrtou blízká poloha stolního mikrofonu pod kritickou vzdáleností `r_c ≈ 0,72 m`, která vysvětluje extrémních `98 %` přímé energie (`C80 = +22,4 dB`) v Take 1.
- **Metoda B — Slepá extrakce z terénního archivu:** Skript `extract_observator_ir.py` prošel 54 běžných terénních nahrávek z let 2025–2026 pořízených ručním rekordérem `TASCAM DR-05X` (identifikovaným z hlavičky `bext` i při rozbitém displeji přístroje). Bez jakéhokoli měřicího signálu vytěžil 33 náhodných ostrých impulzů v bytě (`R² ≥ 0,91`, ověřeno 50Hz brumem a axiálními módy). Jejich medián `T20 = 0,34 / 0,36 / 0,36 / 0,37 / 0,41 / 0,37 / 0,32 s` trefil přímý Farinův sweep v pásmu `250–8000 Hz` na **`0,01–0,06 s`**.
- **Metoda C — 3D BVH raytracing a vlhkost ISO 9613-1:** Osmivláknový C99 raytracer `raytrace_ir.c` prohání `120–160` tisíc paprsků vodotěsnou sítí (`124` trojúhelníků Soběslavské, `550` trojúhelníků sv. Víta), modeluje Lambertův rozptyl, ORTF kardioidní přijímač a přesnou molekulární absorpci kyslíku a dusíku dle normy **ISO 9613-1** (`21,0 °C`, `101,325 kPa`, `40 / 50 / 60 % RH`). Při vývoji se projevily dvě zákeřné DSP chyby: původní dvouřádový RBJ biquad (`12 dB/okt`) propouštěl pomalý `1–2 kHz` katedrální dozvuk (`7,8 s`) do pásma `8 kHz` a lhal o hodnotě `T30(8 kHz) = 5,58 s` (oprava: 16řádový Butterworth `96 dB/okt`), a stejná normalizace všech oktáv zavedla falešný růžový sklon `-3 dB/okt` (oprava: bílý šum před filtrací + 129-tap lineárně-fázový přímý FIR). Po opravě sedí surový histogram paprsků (`RAW ETC`) s hotovým WAVem na `±0,04–0,15 s`. Nejvýraznější fyzikální zjištění se týká vlhkosti: posun ze `40 %` na `60 % RH` při `21 °C` sníží molekulární útlum vzduchu na `8 kHz` z `0,122` na `0,084 dB/m` (`-31,4 %`). V malé místnosti (střední volná dráha `2,5 m`) to prodlouží dozvuk o bezvýznamných `0,02 s`, ale ve sv. Vítu (`l̄ ≈ 17 m`) vyskočí výšky na `8 kHz` o **`+38 %`** (`1,21 → 1,67 s`) a na `4 kHz` o **`+22 %`** (`3,19 → 3,89 s`).

```text
SCÉNA (21 °C)         C80   D50   125   1k    8k
------------------------------------------------
Obs. ESS Take 1      +22,4  98%  0,50  0,36 0,29
Obs. Field med (N33) +13,8  91%  0,34  0,37 0,32
Obs. RT zaříz. 50%   +12,6  87%  0,91  0,51 0,33
Obs. RT holá 50%      +4,7  60%  1,33  1,27 0,65
Sv. Vít Chór 8 m      +8,1  85% 10,82  7,66 1,37
Sv. Vít Transept 24m  +0,4  46% 10,86  7,80 1,41
Sv. Vít Loď 40% RH    -5,3  21% 10,99  7,82 1,21
Sv. Vít Loď 50% RH    -5,2  20% 10,93  7,81 1,45
Sv. Vít Loď 60% RH    -5,2  21% 11,06  7,75 1,67
Sv. Vít Varhany 43m   -4,8  17% 10,87  7,66 1,36
```

### 3. Možnosti přenosu různých prostorů v praxi

Zkušenost ze Soběslavské a Pražského hradu se přímo přenáší na jakýkoli jiný sál, stavbu či fyzikální rezonátor. Volba metody závisí na tom, zda do objektu můžete vstoupit, zda v něm máte elektřinu a zda budova vůbec ještě stojí:

1. **In-situ Farinův sweep (přístupné interiéry s napájením):** Zlatý standard pro koncertní sály, kostely, tovární haly, sklepení, podchody, galerie i byty. Vyžaduje zdroj (ideálně všesměrový dodekaedr, v nouzi jediný mono reproduktor namířený šikmo ke stropu kvůli rozptylu výšek), mikrofonní pár mimo kritickou vzdálenost (`d > 2 r_c`, bez automatického řízení zisku AGC, v 24/32bit PCM) a zápis teploty i relativní vlhkosti. Díky dekonvoluci dosahuje `65–85 dB` odstupu od hluku i při mírném hluku ulice za okny.
2. **Přímý akustický impulz bez elektřiny (polní sběr):** Prasknutí velkého nafukovacího balónku, startovací pistole nebo tvrdá dřevěná klapačka stačí k záznamu jeskyní, zřícenin, opuštěných betonových sil, vodojemů, schodišť, tunelů i lesních mýtin. Výhodou je bleskové nasazení s jediným kapesním rekordérem (`DR-05X`); slabinou je nízká energie pod `125 Hz` (malý balónek má nedostatečné basové buzení a špička lehce přebudí předzesilovač, takže se vyplatí nahrávat s rezervou `-18 dBFS`).
3. **Slepá archeologie ze zvukových archivů:** Tam, kde budova zanikla nebo do ní nelze vstoupit, lze vytěžit existující nahrávky — zakašlání v tichu před koncertem, klapnutí dveří, pád předmětu na podlahu, staccato úder bicích. Jednotlivý úder bývá spektrálně zabarvený, ale statistický medián z dvaceti a více událostí (jak potvrdil náš test s `N = 33`) dokáže s překvapivou přesností rekonstruovat skutečné oktávové `T20` i prostory zbouraných sálů.
4. **3D simulace z výkresů, LiDARu a fotogrammetrie:** Jediná cesta pro architekturu, do níž se nedostanete v noci s technikou (katedrály, památky s přísným režimem), pro zaniklé historické objekty (antická divadla, zbořené synagogy, krocínovské kašny) i pro stavby, které existují teprve na papíře. Nad Schroederovým kmitočtem (`f > f_S`) dobře pracuje 3D BVH raytracing a metoda zrcadlových zdrojů; pro malé komory a hluboké basy pod `f_S` je přesnější objemová vlnová simulace (FDTD nebo metoda hraničních prvků BEM), která zachytí i ohyb zvuku kolem pilířů a přesnou fázi stojatých vln. Zásadní předností simulace je parametrizace: jediným přepínačem lze měnit vlhkost, teplotu, obsazenost publikem nebo přesunout posluchače z chóru do hlavní lodi.
5. **Přenos mimo architekturu — pružiny, desky, těla nástrojů a nelinearity:** Konvoluce není omezena na místnosti. Stejným sweepem lze zachytit pružinové dozvuky, dvoumetrové ocelové desky (`EMT 140`), rezonanci korpusu cembala, violoncella či kytarového reproboxu, dlouhou kovovou rouru, prázdný sud nebo starý telefonní mikrofon. Pokud má systém výraznou nelineární saturaci (elektronkový zesilovač, magnetofonový pásek, přebuzená pružina), prostá lineární IR nestačí — právě Farinův sweep však automaticky separuje vyšší harmonické `HD2`, `HD3`, `HD4`, z nichž lze složit kaskádní **Hammersteinův (diagonální Volterrův) model** a přenést i chování zkreslení.

```text
METODA         VÝBAVA      BASY   POUŽITÍ
----------------------------------------------
Farina ESS     PA + ADC    výb.   sály, byty
Balónek/klap   rekordér    slabé  jeskyně,sila
Slepý archiv   starý WAV   stř.   zaniklé sály
3D BVH/FDTD    výkres/CAD  model  katedrály
Hammerstein    ESS (HDn)   výb.   lampy, pásky
```

### 4. Formáty přenosu: od jednoho kanálu po otočení hlavy

Způsob uložení impulzní odezvy rozhoduje o tom, co z původního prostoru přežije přenos:

- **Mono (`1 kanál`):** Zachytí dobu dozvuku a spektrální barvu, ale zničí pocit obklopení a šířky (nulová prostorová dekorace, `IACC = 1,0`). Hodí se pro kytarové skříně, těla nástrojů a pružiny.
- **Stereo (`2 kanály`, např. ORTF nebo AB):** Jeden zdroj, dvojice mikrofonů. Přirozeně přenáší časovou i fázovou šířku prostoru (`IACC ≈ 0,3–0,5`), jakou používá naše demo v `/ir/`, `scsynth.dj` i `sv_vit_ir.lv2`. Všechny nástroje však vstupují do prostoru ze stejného místa zdroje.
- **True Stereo (`4 kanály`: `L→L`, `L→R`, `R→L`, `R→R`):** Vyžaduje dvě samostatná měření (levý a pravý zdroj) a čtyři konvoluce. Umožňuje zachovat polohu nástrojů v panoramě — housle vlevo budí jiné rané odrazy od levé stěny než kontrabas vpravo.
- **Ambisonics (`B-format` FOA 4 kanály / HOA 9–16 kanálů):** Měření čtyřkapsulovým tetraedrickým nebo sférickým mikrofonem ukládá celé směrové zvukové pole nezávisle na sestavě reproduktorů. Tentýž záznam lze dekódovat do osmi beden v galerii, do kopule i do sluchátek s dynamickým sledováním natočení hlavy.
- **Binaurální BRIR (`2 kanály` přes umělou hlavu nebo HRTF):** Určeno výhradně pro sluchátka; zachovává elevaci (zvuk shora z varhanní kruchty ve výšce `15,6 m`) i předozadní lokalizaci, na běžných reproduktorech ale trpí přeslechem mezi ušima.

### 5. Past dvojité konvoluce: proč místnost v místnosti nejde odečíst

Jakmile pustíte přenesený prostor v reálné místnosti z reproduktorů — třeba filtr Observatoře nebo sv. Víta přímo na bednách v Observatoři — sečtou se dvě konvoluce za sebou: `y = x * h_filtr * h_místnost`. Na sluchátkách tento problém nevzniká (`h_místnost = δ`), ale na reproduktorech má tvrdé důsledky.

Pokud v Soběslavské pustíte přes bedny filtr Soběslavské, dostanete `H_obs²(ω)`: stojaté vlny na `30,0 / 51,3 / 115,7 / 120,8 Hz` se v decibelech zdvojnásobí a rané odrazy se navrství podruhé. Nejde-li o vědomou rekurzi ve stylu Alvina Luciera (*I Am Sitting in a Room*, 1969, kde opakovaný průchod `H^n` nechá z lidské řeči zbýt jen rezonanční módy pokoje), patří filtr vlastní místnosti na bednách prostě vypnout (`Bypass`).

Při poslechu katedrály sv. Víta v malé místnosti se krátký `0,35s` dozvuk pokoje za `7,8s` chvostem katedrály časově ztratí, ale pod `f_S ≈ 180 Hz` zůstanou nad katedrálou otisknuté basové rezonance bytu. Přirozená otázka zní: **neměli bychom vlastní místnost před reproduktory jednoduše „odečíst“ inverzním filtrem `h_obs⁻¹`?**

Ve skutečném trojrozměrném prostoru plná inverze `1 / H_obs(ω)` naráží na tři fyzikální zdi:

- **Nemminimální fáze (pre-ringing):** Zpožděné odrazy vytvářejí nuly vně jednotkové kružnice v `z`-rovině. Přesná matematická inverze je nekauzální a vytváří slyšitelnou předozvěnu ještě před nástupem samotného tónu.
- **Sweet spot o velikosti čtvrtiny vlnové délky (`λ / 4`):** Na `1 kHz` měří čtvrtvlna `8,5 cm`, na `4 kHz` pouhých **`2,1 cm`**. Jakmile posluchač pohne hlavou o pár centimetrů od polohy měřicího mikrofonu, odečítaný odraz nedorazí v protifázi, ale ve fázi — místo vyrušení se zdvojnásobí.
- **Hluboké propady v uzlech (`-15` až `-25 dB`):** Snaha „doplnit“ destruktivní interferenci opačným zesílením `+20 dB` vyčerpá dynamickou rezervu a přetíží reproduktory, přičemž v uzlu stojaté vlny zůstává tlak stále nulový.

Co v praxi skutečně funguje, je **částečné, minimálněfázové odečtení pouze pod Schroederovým kmitočtem** (`f < 180–200 Hz`, kde vlnová délka `1,7–11 m` platí pro velkou část místnosti): regularizovaný (Kirkebyho či cepstrální) filtr srazí basové píky (`-6` až `-12 dB`) a propady nechá bez velkého boostu (`≤ +2–3 dB`). Nad `250 Hz` se místnost neodečítá DSP filtrem, ale fyzickým zatlumením a blízkým poslechem pod kritickou vzdáleností (`d ≲ r_c ≈ 0,72 m`).

### 6. Prostor jako druhá polovina nástroje a čtyři přiznané meze

Poslech téže skladby přepnuté z bytu (`C80 = +22,4 dB`) do blízkého chóru (`8 m`, `C80 = +8,1 dB`, `D50 = 85,4 %`) a do hlavní lodi sv. Víta (`48 m`, `C80 = -5,2 dB`, `D50 = 20,4 %`) ukazuje něco víc než akustickou kuriozitu. V bytě zůstane každé klapnutí trsátka cembala oddělené; v hlavní lodi se půlsekundový akord vrství přes osm předchozích sekund harmonie, takže rychlé barokní ozdoby splynou v proměnlivou zvukovou mlhu, zatímco varhanní nástup *Hej, mistře* v G dur drží klenbu vcelku. Posun mikrofonu ze `48 m` na `8 m` přidá `+13,3 dB` jasnosti při témže sedmisekundovém chvostu — architektura diktuje tempo, hustotu hlasů i volbu nástroje dávno předtím, než někdo stiskne tlačítko nahrávání.

Na závěr patří k faktografii otevřeně vyjmenovat čtyři meze našeho současného modelu:

1. **Geometrický raytracing nevidí vlnovou difrakci ani fázi pod `f_S`:** V malé místnosti pod `189 Hz` vládnou stojaté vlny, nikoli paprsky; ve sv. Vítu leží `f_S ≈ 17,4 Hz` pod prahem sluchu, takže raytracing pokrývá celé slyšitelné pásmo, ale ohyb kolem pilířů aproximuje difuzním rozptylem.
2. **Směrovost běžných reproduktorů:** Dvoupásmové stolní monitory vyzařují výšky kuželem, ne všesměrově jako dodekaedr.
3. **Agregace detailu:** Síť 550 trojúhelníků zachycuje klenby, transept, 22 pilířů, kaple, vitráže i kruchtu; drobnou sochařskou výzdobu nahrazuje koeficient rozptylu.
4. **Fyzikální model není in-situ záznam katedrály:** Přímé měření ve sv. Vítu vyžaduje noční povolení Správy Pražského hradu a dodekaedrický zdroj. Přiznaná simulace s veřejným zdrojovým kódem, kalibrovaná na reálně změřené Soběslavské a ověřená proti 33 terénním nahrávkám, má ale nesrovnatelně větší poznávací hodnotu než neprůhledná krabička s nápisem „Cathedral“.

***

### Zdroje a živé nástroje
- **[1]** Živý IR & MIDI komparátor (1:1 Monge výkres, 3D wireframe, vlnoplocha `343,8 m/s`, 12× FLAC IR, *J. J. Ryba: Kyrie — Hej, mistře*): `https://kryštof.pešek.com/ir/`
- **[2]** Polyfonní transkribátor `.opus → .mid` (`mid-rekonstruktor`, C99 `midplay`, `ryba_01_kyrie_hej_mistre.mid`, barokní suita G moll): `https://kryštof.pešek.com/mid/`
- **[3]** Čtyřdeckový webový SuperCollider mix s napojeným `SPACE IR` (`Observatoř` / `Sv. Vít`): `https://kryštof.pešek.com/sc/dj/`
- **[4]** Přednáška III cyklu *Facety* (40 minut, 20 HTML slajdů s 5 živými zvukovými experimenty, 18str. Beamer PDF, tahák): `https://kryštof.pešek.com/facety/02_zvuk_a_geometrie_prostoru/slides.html`
- **[5]** Veřejné zdrojové kódy C99 (`raytrace_ir.c`, `sweep_ir.c`, `sv_vit_ir.lv2`, `partconv_sv_vit.scd`, 3D `.obj`, studie): `https://git.pešek.com/kof/sv-vit-ir`
- **[6]** Odborné a architektonické prameny: Angelo Farina, *Simultaneous Measurement of Impulse Response and Distortion with a Swept-Sine Technique* (AES 108th Convention, 2000); ISO 3382-1 (akustika prostorů); ISO 9613-1 (útlum zvuku při šíření vzduchem); stavební dokumentace `DA-SOBESLAVSKA23-2017.pdf` (Ing. arch. M. Pešek) a půdorysné/řezové podklady Katedrály sv. Víta (`SV_VIT-01.pdf`).

--τέχνη & kof

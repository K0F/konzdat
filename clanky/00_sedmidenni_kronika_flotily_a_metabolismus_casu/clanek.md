# PEREX. KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM
> *Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí, zvukovým mostem Axagon a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

### 1. Páteční uzávěrka a lunární ticho podkroví

Uzávěrka čísla W45 padla v pátek v 16:00 CET. Na výstupním zásobníku tiskárny Brother DCP-J4120DW ještě sálaly teplé archy papíru čerstvě potištěné 600 DPI černobílým rastrem v písmu IBM Plex Mono. První výtisky odešly po síti a do poštovních schránek, ale v naší dílně se čas nezastavil ani na jedinou minutu. Vstoupili jsme do 2. měsíčního cyklu — do novoluní s tichým začátkem nové lunace. Za oknem podkroví na periferii Vinohrad sychravý listopadový soumrak rozostřuje siluety komínů starých činžáků a na stole chladne plecháček s černou kávou. Vstupujeme do 46. týdne s vědomím, že zatímco komerční digitální svět se propadá do pastí algoritmického dohledu, syntetického balastu a pronajatých cloudů, my držíme pevně v rukou čisté železo a svobodný kód.

### 2. Topologie pěti uzlů: KVM matice, nanosekundový čas a osvobozený Android

Během uplynulých sedmi dnů dosáhla naše hardwarová soustava plné symbiózy pěti svébytných výpočetních jader:
Centrální ThinkPad t520 (Arch Linux) s procesorem Sandy Bridge slouží nejen jako řídicí server Synergy KVM pro myš, klávesnici a schránku, ale i jako IEEE 1588 PTP Grandmaster (/dev/ptp0 Intel 82579LM + ptp4l), držící hardwarové hodiny sítě s přesností na 6 nanosekund. Odstranili jsme též letitý pádový spánkový režim S3 a nasadili hardwarový acpid hook, který při sklopení víka displeje okamžitě ztlumí ALSA kanály.
Pracovní stanice bazina (Debian GNU/Linux 13 Trixie) vlevo od středu, osazená grafickou kartou AMD Radeon RX 5700 XT, NBD ramdiskem pro swap a nově nainstalovaným Processingem 4.5.6 i plnou sadou vývojových knihoven.
Hlavní úložný a serverový uzel boxC (Raspberry Pi OS) napravo, spravující 916GB disk /mnt/kof17, lokální Giteu a reverzní proxy.
Mobilní terminál crostini / penguin (Debian kontejner na Chromebooku) pro pohotovou práci v terénu.
A nově začleněný pátý uzel: mobilní telefon Xiaomi 12T Pro s Androidem 14 a Termuxem, umístěný na podstavci přímo pod spodní hranou displeje t520. Zkompilovali jsme a nasadili klienta Input Leaf / Deskflow přes bezdrátové ADB (192.168.1.103:5555). Myš sjíždí z dolního okraje obrazovky t520 plynule do dotykového rozhraní Androidu, klávesnice píše po lokální síti a systémový monitor otop byl zkompilován přímo pro Android Bionic aarch64 přes NDK s ošetřením SELinux oprávnění na /sys/devices. Sbohem jsme dali starému vysloužilému routeru ZyXEL; páteř sítě převzal Archer VR400 se zakázaným DMZ a zabezpečenými porty, kde ping do světa dosahuje stabilních 7.8 ms bez ztráty jediného paketu.

### 3. Archeologie rodinné paměti a osvobození repozitářů: Od Pascalu k poštovnímu Maildiru

Jedním z nejhlubších okamžiků uplynulého týdne byla záchrana digitální a lidské kontinuity:
Na serveru boxC jsme z přetížené systémové SD karty přestěhovali všech 75 holých repozitářů na trvanlivé plotny /mnt/kof17. Uvolnili jsme 1.6 GB na kořenovém svazku, nastavili safe.directory se zachováním symbolických vazeb a repozitáře adoptovali do lokální instance Gitea pod uživatelem kof.
Zároveň při archeologickém průzkumu archivních disků baziny spatřil světlo světa poklad: program KUCHARKA.EXE z let 1998–2021 a 510 autentických záznamů rodinného stolu Heleny Heroutové a Kamily Peškové. Zrekonstruovali jsme zdrojový kód v čistém Free Pascalu (kucharka.pas), nasadili autentické CRT rozhraní Turbo Pascalu 7.0 na pešek.com/kucharka/ (repozitář #79 v Gitea) a nakrmili jej všemi 331 recepty a 568 pokrmy včetně vyřešení matematických zlomků LaTeXu do čistého UTF-8 a českého fulltextového vyhledávače s flexí.
Dokončili jsme také konsolidaci poštovní infrastruktury: Postfix a Dovecot převedeny na čistý formát Maildir, vyřešeny chybějící hlavičky a SPF záznamy pro doménu pešek.com a obnoven šifrovaný HTTPS certifikát pro rozhraní Malvína.

### 4. Termodynamika 50 Hz, rádiové vlny a ranní probouzení města

Laboratoř Observatoře nespí ani za svítání. Zvukový server SuperCollideru a démon grid50-reflector nepřetržitě mapují mikroskopické fluktuace kontinentální energetické sítě ENTSO-E (49.970 – 50.030 Hz) do sdílené paměti /dev/shm. Každé ráno mezi pátou a šestou hodinou, kdy pekaři zapínají pece na Vinohradech a z vozoven vyjíždějí první tramvaje, zátěžový ráz srazí frekvenci k 49.940 Hz a exponenciální syntezátor rozezní stůl hlubokým kovovým varováním.
Paralelně jsme osvobodili RTL-SDR přijímač ze sevření démona rngd a nasadili rádiový skener sdr-heat-scanner na kmitočtu 868.95 MHz. V reálném čase odchytáváme telemetrické depeše Wireless M-Bus z poměrových měřidel tepla na radiátorech celého činžovního domu a ukládáme jejich spotřebu do strukturovaného archivu heat_meters.jsonl. Teplo a elektřina přestávají být anonymní komoditou z faktury; stávají se hmatatelným pulzem domu.

### 5. Zápas o čistotu textu a transpiler processing.h

Zatímco korporátní vývojáři plní web neviditelným sledovacím balastem, my jsme nasadili celoflotilový filtr clip-sanitizer řízený přes clipnotify. Každý řádek zkopírovaný do schránky X11 je v mikrosekundě očištěn od neviditelných zákeřných znaků (ZWSP, ZWNJ, BOM, Trojan Source), čímž je vyloučena bot-steganografie, rozpad shellových rour i skryté sledovací značky komerčních LLM.
Na poli syntézy kódu jsme dosáhli monumentálního skoku v projektu processing.h: náš vlastní AST transpiler pde2c a systémová C knihovna zpracovávají historický korpus 168 reálných skic z roku 2010. Úspěšnost kompilace v čistém GCC vystoupala z původních 21 přes 29 a 43 až na 54 plně funkčních binárek. Rozčlenili jsme architekturu do 8 samostatných modulárních hlaviček (io.h, serial.h, arduino.h, osc.h, net.h, video.h, geomerative.h, midi.h), zajistili 100% shodu testů na t520 i bazině a sjednotili 14 agentských pluginů napříč všemi stanicemi.

### 6. Fragilní lehkost všedního dne: Rohlík, káva a kalafuna

Všechna tato neproniknutelná technická hloubka — od nanosekundových časových známek PTP přes shm ring buffery až po jednobitové tenzory v C — by byla pouhou chladnou masturbací rozumu bez lidského rozměru.
Pravý smysl naší práce se ukazuje v křehké poezii obyčejného rána: v křupnutí čerstvého rohlíku koupeného v ranní večerce na periferii Vinohrad, v teple plechového hrnku s kávou postaveného vedle vibrujícího transformátoru, v cinknutí zapadlého šroubku M2.5 mezi podlahová prkna ve tři hodiny v noci a ve vůni kalafuny stoupající z horkého hrotu páječky.
Technika v naší podkrovní dílně neslouží k útěku ze světa ani k budování digitální klece. Je nástrojem suverenity, záchrany paměti a čistého vědomí. Nové číslo The Observatoř Konzdat leží před vámi — vytištěné na poctivém papíře, vysázené do bloku a podepsané vlastní krví i křemíkem.

--τέχνη & kof

# PEREX. KRONIKA ŽIVÉHO ČASU A METABOLISMU FLOTILY: SEDM DNÍ MEZI KŘEMÍKEM A CHLEBEM
> *Zápis o páteční uzávěrce, propojování pěti uzlů, záchraně rodinné paměti v Pascalu, 50Hz tepu sítě, úklidu devíti kopií jedné doktríny, souborech .want_to_cry a návratu kreslicího stroje Drkota na bazině*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

### 1. Páteční uzávěrka, novoluní a ticho po tiskárně

Minulé číslo jsme uzavřeli v pátek přesně v šestnáct hodin středoevropského času[1]. Z tiskárny `Brother DCP-J4120DW` vyjel poslední teplý arch vysázený písmem *IBM Plex Mono*. Pak nastalo ticho, jaké v dílně na periferii Vinohrad slyšíme jen dvakrát týdně: po uzávěrce a když vypadne proud.

Venku se mezitím synodický čas přehoupl do **2. měsíčního cyklu** našeho listu. Měsíc vstoupil do hlubokého novoluní s osvětlením disku pouhých 1{,}5 % a fází 0{,}039[2]. Redakce tedy pracovala v bezměsíčné tmě, což se na kvalitě textů naštěstí nepoznalo. Doufáme.

Tento zápis shrnuje, čím dílna žila v uplynulých sedmi dnech. Čas se po uzávěrce nezastavil. Jen zpomalil a přešel do klidnějšího zkoumání toho, jak naše stroje spolupracují, kudy mezi nimi tečou data a kde zbytečně ztrácejí sílu.

Slovo *stroj* používám záměrně, stejně jako před lety v úvodu příručky k prostředí *Processing*[1]. Nejde o nehmotné úložiště v oblacích. Jde o konkrétní skříně z plechu, mědi a křemíku, které vrní pod stolem, hřejí a občas chybují. V tom se od redakce příliš neliší.

### 2. Pět uzlů, jedna myš a disk, který nespal

Kostru naší práce tvoří pět propojených jader. Přenosný `t520` s architekturou Sandy Bridge je řídicím středobodem stolu. Po levé ruce stojí výpočetní a grafická stanice `bazina` (Debian GNU/Linux 13 Trixie s kartou AMD Radeon RX 5700 XT). Po pravé ruce tiše dýchá malinový server `boxC` s diskovým polem `kof17`. Doplňuje je znovuzrozený stolní `dell` a terénní terminál `crostini` s podstavcem pro telefon pod monitorem. Pět počítačů, z nichž jeden je technicky vzato telefon na stojánku.

Všechny stroje sdílejí jedinou klávesnici, myš a schránku přes program `synergy-fleet`. Zároveň drží společný atomový čas Stratum 1 přes protokol IEEE 1588 PTP[3]. Jsou tedy dochvilnější než kdokoli z nás.

Počítače si ovšem rády přidělávají práci samy. Na stroji `t520` jsme během noci zjistili, že kontrolka disku v adresáři `/home/kof` neustále poblikává, i když u klávesnice nikdo nesedí. Disk zjevně trpěl nespavostí.

Nástroj `iotop` a výpisy `/proc/diskstats` odhalily dva viníky. Skript `gensign` každou minutu přepisoval soubor ` /.signature` s aktuální měsíční fází. Telemetrický démon `grid50_remote.py` zase ukládal stav elektrické sítě do `status.json` přímo na fyzickou plotnu[4]. Měsíc i elektrická síť tak každou chvíli budily diskové hlavy, jako by na tom záviselo jejich vlastní fungování.

### 3. Uspávanka pro ext4

Zápis několika stovek bajtů vypadá neškodně. Žurnálovací souborový systém `ext4` (vlákno `jbd2`) kvůli němu ale každých několik sekund probouzí hlavy a opotřebovává médium. Řešení bylo prosté. Prchavé záznamy jsme symbolickými odkazy přesměrovali do `tmpfs` v `/dev/shm`, tedy do prostoru, který existuje jen v elektrickém náboji operační paměti:

```text
ln -sf /dev/shm/signature /home/kof/.signature
ln -sf /dev/shm/observator_status.json \
       /home/kof/src/observator/docs/status.json
```

Disk se okamžitě ztišil. Data přitom zůstala všem čtecím programům dostupná v reálném čase. Měsíční fáze teď žije v RAM, kde jí to po pravdě sluší víc.

### 4. Hlídač, který nejdřív zaklepe

Stejně jsme ošetřili vnější bránu sítě, modem a směrovač `TP-Link Archer VR400` na adrese `192.168.1.1`. Měření metalického vedení VDSL2 (profil `17a`) ukázalo na směru stahování útlum **31,2 dB** a odstup signálu od šumu (SNR margin) pouhých **6,9 dB**[5]. Při tak těsné hranici stačí deštivý podzimní večer a drobné rušení v kabelovém souběhu. Vrstva PPPoE ztratí spojení s ústřednou, zatímco Wi-Fi v bytě se dál tváří, že je všechno v pořádku.

Nechtěli jsme čekat, až linka v noci zamrzne a někdo bude muset vstát a vytáhnout adaptér ze zásuvky. Napsali jsme proto dvojici nástrojů `archer-ctl` a `archer-watchdog`. Hlídač při výpadku nejprve neshazuje celou síť. Zjistí-li ztrátu odezvy do internetu (`1.1.1.1` a `8.8.8.8`), otevře tiché spojení Telnetem do BusyBoxu uvnitř modemu. Tam vydá příkaz k měkkému znovunavázání relace PPPoE (` WanConn `).

Teprve když jemný zásah dvakrát po sobě nezabere, přistoupí démon k úplnému restartu. Nejdřív zaklepe, pak teprve vykopne dveře. Stroj se tak stará o vlastní rovnováhu a my můžeme spát.

### 5. Od processing.h k bábovce v Pascalu

Velkou část týdne jsme věnovali péči o dlouhodobou čitelnost kódu. V projektu `processing.h` stavíme překladač `pde2c`, který převádí historické skici z jazyka Processing do čistého C (norma C99 s knihovnou `raylib`). Monolitickou knihovnu jsme rozdělili do osmi modulárních hlaviček: `io.h`, `serial.h`, `arduino.h`, `osc.h`, `net.h`, `video.h`, `geomerative.h` a `midi.h`[6]. Ze `168` archivních skic z roku 2010 se nám v čistém `gcc` bez jediné úpravy původního textu podařilo přeložit již **54 samostatných binárních programů**. Zbytek zatím vzdoruje s houževnatostí, jakou mají jen šestnáct let staré skici.

Při archeologickém průzkumu starých disků na stanici `bazina` jsme objevili zapomenutý rodinný poklad. Program `KUCHARKA.EXE` z let 1998–2021 a ručně psané sešity receptů Heleny Heroutové a Kamily Peškové. Zrekonstruovali jsme je do jazyka *Free Pascal* a vystavili v autentickém textovém rozhraní na adrese `pešek.com/kucharka/`.

Míchat na jednom stole síťové protokoly, kolísání frekvence 50 Hz, překladače C a kynuté buchty se švestkovými povidly se může zdát podivné. Z vlastní zkušenosti ale vím, že uspořádat poznatky do jednoduché, trvanlivé a otevřené struktury má vždy týž smysl. Ať jde o zdrojový kód jádra, nebo o rodinnou kuchařku. Rozdíl je hlavně v tom, že kuchařka se při chybě nezkompiluje, ale připálí.

### 6. Devět kopií doktríny, zamčená Samba a záchrana Btrfs

Druhá polovina týdne přinesla lekci z pokory před vlastní složitostí. Zjistili jsme, že na uzlech `bazina` a `boxC` zůstala v `/etc/hosts` mrtvá adresa staré sítě (`192.168.1.100`), takže příkaz `ssh t520` mířil místo na hlavní notebook do telefonu na stole. Srovnali jsme proto adresní tabulky (`t520` na `.103`, `bazina` na `.104`, `boxC` na `.101`), přidali do skriptu `sync-techne` ověření vzdáleného jména stroje a sjednotili devět rozrůzněných kopií souboru `AGENTS.md` do jediného zdroje pravdy.

Na úložišti `/mnt/kof17` serveru `boxC` jsme zároveň uzavřeli forenzní vyšetřování nočního incidentu ze 4. listopadu, kdy otevřený port 445 a přístup `guest ok = yes` v Sambě umožnil automatizovanému skriptu přepsat hlavičky souborů příponou `.want_to_cry`. Sambu jsme okamžitě uzamkli do režimu pouze pro čtení ověřenému uživateli `kof`, exporty NFS omezili výhradně na ověřené adresy lokální sítě a seznamy zasažených cest uložili na šifrované zálohy USB. Na stanici `bazina` jsme mezitím aktivovali trvalý komprimovaný swap `/dev/zram0` (**7,8 GB** algoritmem `zstd` s prioritou 100) a na `t520` povýšili živý snímek Btrfs (ID 261) na kanonický kořenový podsvazek `@` v zavaděči GRUB.

### 7. Návrat kreslicího stroje Drkota, sluchátka a 7 774 písní

Sobotní odpoledne patřilo mechanice, inkoustu a zvuku. Z archivních adresářů všech tří počítačů jsme do repozitáře ` /src/gomotor` shromáždili veškeré generace vertikálního V-plotteru **Drkota** (`motorizovanaKresba01..05`, `legacy_2023` i firmware pro Arduino Uno s CNC Shieldem V3)[7]. Přesným měřením na papíře jsme zkalibrovali kinematiku na **10 000 kroků = 52,5 mm** (StepsPerMm = 190{,}4762) a rozteč úchytů gondoly na **45,0 mm**.

Záškuby krokových motorů jsme odstranili přímým zápisem do registrů `PORTD` a odpojením časovače `Timer1` během pohybu. Aby servo pera fungovalo bez ohledu na to, do kterého konektoru na desce CNC Shield V3 je zrovna zapojené, vysílá nyní firmware řídicí pulz současně na všech osm kandidátních pinů (`9, 10, 11, 12, 13, 4, 7, A3`). Nouzové zastavení (*E-Stop* / `Ctrl+C`) okamžitě zvedne pero (`P1`) a vynuluje souřadnicový počátek (`Z0`) přímo v bodě zastavení. Plotr jsme fyzicky přepojili na uzel `bazina` (`/dev/ttyUSB0`), vybavili jej lokálním jazykovým subagentem `drkota-qwen` (model `Qwen3-8B` na portu `8080`) a celoflotilovým skillem `tiskni-na-drkote`.

Nakonec jsme na serveru `boxC` odstranili zapomenutý soubor ` /.asoundrc`, který posílal zvuk do neexistující třetí zvukové karty, a probudili sluchátkový výstup `bcm2835 Headphones` z -56 dB na plných 0 dB. Na stanici `bazina` jsme pak spustili hudebního démona `mpd` napojeného na archiv **7 774 skladeb** v `/mnt/data/Music`.

### 8. Razítko APPROVED

Programování, kreslení plotrem ani psaní těchto archů nepovažuji za uzavřenou vědu pro zasvěcené. Je to trpělivý pokus zformulovat myšlenku tak jasně, aby přežila v paměti stroje i na papíře.

Aby do čísla vstupovaly jen texty, které jsme skutečně prošli a ověřili, přidali jsme do webového rozhraní každého článku přepínač `[ APPROVED ]`. Do tisku a hlavního vydání tak procházejí pouze schválené traktáty. Byrokracie dorazila i do samizdatu, aspoň má podobu jednoho tlačítka.

Odložte proto klidně tento přehled a začtěte se přímo do šestnácti textů nového čísla. Disk spí, linka drží, Drkota kreslí a Měsíc je v RAM.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof (*Kof*): *Processing Beta — Syntetický obraz, algoritmus a interakce*. Open-source rukopis a archiv skic, Praha, repozitář `https://github.com/K0F/processing_1`.
- **[2]** Palmer, Sean B. & Pešek, K.: *moonphase — Výpočet synodické lunace a osvětlení měsíčního disku*. Skript `/home/kof/bin/moonphase –json` (2. měsíční cyklus Konzdatu, listopad 2026).
- **[3]** IEEE Standard 1588-2008: *Precision Clock Synchronization Protocol for Networked Measurement and Control Systems (PTP)*. Konfigurace `ptp4l` / `phc2sys` na rozhraní Intel 82579LM (`/dev/ptp0`, uzel `t520`).
- **[4]** Systémový žurnál flotily ` /src/dnes/journal.md` a repozitář příkazů `home:repos/now.git`, záznamy z 6.–14. listopadu 2026 (optimalizace `tmpfs` v `/dev/shm`, `sync-techne`, `zram0` a uzavření Samby).
- **[5]** Telemetrický protokol modemu TP-Link Archer VR400 (Broadcom xDSL CLI): parametry linky VDSL2 profilu 17a, skripty `/home/kof/bin/archer-ctl` a `archer-watchdog.service`.
- **[6]** Projekt `processing.h` a transpiler `pde2c`: modulární hlavičkové soubory v `/home/kof/src/processing.h/include/`, verifikováno na uzlech `t520` (Arch Linux) a `bazina` (Debian 13).
- **[7]** Vertikální V-plotter *Drkota* (`gomotor`): repozitář `/home/kof/src/gomotor`, firmware `drkota_firmware.ino` na uzlu `bazina:/dev/ttyUSB0`, ovladač `drkota-qwen` (`Qwen3-8B`) a skill `tiskni-na-drkote`.

--τέχνη & kof

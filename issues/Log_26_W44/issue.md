# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W44 (2026)
### ŽÁDNÝ GRUNT, ALE GRÓ // VOLNÁ DATA, CHLADNÉ JITRO A OBYČEJNÝ ŽIVOT // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W44 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 332. SYNODICKÁ LUNACE | 🌖 Ubývající Měsíc (Waning Gibbous) | ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako přímá, faktická a necenzurovaná kronika naší flotily, svobodné dílny a lidského úsilí. Žádný balast, žádný korporátní cloud, jen čisté železo, lidská setkání a svobodná data.

— Redakce The Observatoř Konzdat.

## PEREX // SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES

PEREX ČÍSLA Log_26_W44: ŽÁDNÝ GRUNT, ALE GRÓ [SEDM DNÍ V PODKROVÍ A DÍLNĚ — 30. 10. 2026]:

Uplynulý týden nebyl o žádném těžkém, potemnělém gruntu, ale o tom pravém gró věcí, kterých se dá dotknout rukama, zasmát se jim a vidět svět v jeho přirozené, lehce psychedelické kráse. Zapisujeme do kroniky naší dílny a života:

• ROZLOUČENÍ SE STARÝM STROJEM DELL: Starý počítač Dell, který věrně hučel pod stolem přes patnáct let, dospěl na konec své cesty. V tichu noci jsme z jeho ploten opatrně vytáhli staré fotografie, rodinné archivy, zapomenuté dopisy a dětské nahrávky z let 2009 až 2017. Všechno je v bezpečí na tichém disku.

• SPOJENÍ PŘES DATA A STÁLÁ ADRESA FLOTILY: Telefon v kapse trucoval, na mobilních datech odmítal mluvit s podkrovím. Stačilo povolit globální relé v Syncthingu a přihodit dohledovaný tunel na boxC (port 22022). Obrázky tečou do archu.

• KNIHA BRZOBOHATÉHO, SKENER A KRYSTAL: V noční šichtě jsme zprovoznili poctivé knižní skenování. Dvacet jedna stran strojopisu Karla Brzobohatého o klášteře z roku 1989 prošlo přes krystal skeneru Brother do bezpečí.

## SOUHRNNÉ FAKTICKÉ INFORMACE O NOVINKÁCH V KONFIGURACÍCH FLOTILY
*Detailní technická inventura změn, kernelu, sítí, mountů a časových standardů po týdnech*

### [TÝDEN W44] Vyřazení stanice Dell OptiPlex 790 a konsolidace disků
Stará stanice Dell OptiPlex 790 byla po 15 letech provozu bezpečně odstavena. Uživatelský profil z Windows 7 (4.2 GB dat: Plocha, Dokumenty, Obrázky) byl zmigrován do bazina:/mnt/ssd/dell_backup/. Oba externí USB disky (WD My Passport 466GB a Seagate Expansion 1TB) byly trvale přepojeny na bazinu a jsou z ní exportovány do sítě přes NFSv4 a Sambu.

### [TÝDEN W44] Pracovní stanice Bazina: Debian 13 Trixie & GPU AMD Navi 10
Na stanici bazina proběhlo smazání pozůstatků Windows, čistá instalace Debianu 13 (Trixie), zprovoznění ovladačů amdgpu s proprietárním firmwarem a ROCm OpenCL. Zvukový výstup byl trvale přesměrován na HDMI monitor ASUS VX248 pomocí konfigurace WirePlumber (50-default-hdmi.conf, priorita 1500). Interní 1TB SSD zformátován na ext4 a připojen jako /mnt/ssd.

### [TÝDEN W44] Tiskový a skenovací server Brother DCP-J4120DW
Multifunkční zařízení Brother DCP-J4120DW na bazině zprovozněno jako síťový tiskový a skenovací server. Nainstalován 32bit i386 CUPS filtr a skenovací démon brscan-skey. Vytvořen Antigravity skill 'fleet-print' pro 600 DPI monochromatický tisk výkresů v poměru zlatého řezu (φ = 1.618) a nástroj 'scan-book' (skill fleet-scan) pro pohodlné knižní skenování z terminálu i displeje tiskárny.

### [TÝDEN W44] Gesture Conductor (PixelSense) & PiJockey DRM/KMS
Optický detektor dirigentských gest PixelSense byl z Pythonu kompletně přepsán do čistého C (V4L2 mmap zero-copy DMA, 1-Euro kinematics filtr, binární OSC, latence pod 0.2 ms). Vytvořena nativní Android aplikace (Camera2 + AAudio). Na uzlu boxC (Raspberry Pi 4) byl zprovozněn PiJockey s přímým DRM/KMS scanoutem bez X11/Waylandu.

### [TÝDEN W45] Záchrana kalendáře OKsoftware 2006 (Borland Delphi .imp)
Z archivních ploten Dellu vydolován zapomenutý kalendář 'Svátky a výročí 2006'. Reverzním inženýrstvím byl rozluštěn proprietární binární formát Borland Delphi streamu (.imp), napsán převodník '~/bin/imp2ics' pro export do univerzálního standardu RFC 5545 ICS a připraven skript '~/bin/vyroci' pro spouštění původní aplikace pod Wine.

### [TÝDEN W45] Terminátor 4-Grid WASD & Devilspie matice napříč flotilou
Zrušen chaos plovoucích oken na t520: vytvořena přesná 2x2 matice čtyř terminálů ('term4') s přirozeným pohybem prstů přes klávesy AWSD (<Alt>w/s/a/d). Na celou flotilu (t520, bazina i boxC) nasazen správce Devilspie, který automaticky ukotvuje každou novou instanci terminálu na vyhrazené místo bez sahání na myš.

### [TÝDEN W45] Paměťový profil zram0 na stanici t520
Pro eliminaci záseků mechanického disku při vysokém zatížení RAM byl na stanici t520 zprovozněn komprimovaný zram0 swap (algoritmus zstd, velikost 7.6 GB, priorita 100) a doladěny parametry jádra vm.swappiness=100 a vm.dirty_ratio=10.

### [TÝDEN W45] Velká síťová migrace na TP-Link Archer VR400 (192.168.1.0/24)
Kompletní přepojení celé flotily ze starého routeru Zyxel na gigabitový router TP-Link Archer VR400. Nové IP adresy: t520 (192.168.1.100 eth, 192.168.1.102 wlan), boxC (192.168.1.101 eth), bazina (192.168.1.104 eth), android (192.168.1.103 wlan). Převedeny SSH konfigurace, soubory /etc/hosts a rodinné webové služby na doméně pešek.com.

### [TÝDEN W45] NBD 8GB síťový RAM swap z baziny
Na bazině byl v paměti vytvořen 8GB tmpfs ramdisk (/mnt/ramdisk/swap_t520.img) a exportován po síti přes nbd-server (port 10809). Na stanici t520 se připojuje skriptem '~/bin/nbd-swap start' jako síťový blokový oddíl /dev/nbd0 s prioritou 100, což t520 poskytuje celkem 16 GB bleskového RAM swapu.

### [TÝDEN W45] Rekonfigurace NFS automountů a obnova Synergy KVM
Aktualizován /etc/fstab a exporty napříč flotilou pro novou síť 192.168.1.0/24. Úložiště /mnt/data (z boxC:/mnt/kof17), /mnt/ssd (1TB NVMe z baziny) i /mnt/seagate (1TB z baziny) se automaticky připojují přes systemd.automount. Synergy KVM server na t520 plynule obsluhuje obrazovku baziny vlevo i boxC vpravo.

### [TÝDEN W45] Stratum 1 atomová synchronizace času
Démon chrony na t520, bazina i boxC byl přímo napojen na národní Stratum 1 cesiové atomové hodiny v Praze (tik.cesnet.cz, tak.cesnet.cz, ntp.nic.cz) s pingem pouhých 7.3 ms. t520 zároveň slouží jako lokální NTP server pro flotilu. Odchylka času mezi bazinou a t520 je pouhých 9 mikrosekund.

### [TÝDEN W45] Hardware IEEE 1588 PTP Grandmaster na stanici t520
Na stanici t520 byl aktivován křemíkový hardware PTP čip síťové karty Intel 82579LM (/dev/ptp0). Služba phc2sys zrcadlí atomový čas jádra do hardwarového oscilátoru síťovky s odchylkou pouhých 6 nanosekund. Démon ptp4l běží v roli Grandmastera a vysílá PTP rámce přes switch Archeru na bazinu i boxC.

### [TÝDEN W45] Logo sezení s Lili za kuřecí řízek: Functional Czech (#79ACE4)
V podkroví proběhlo intenzivní sezení s Lili. Značka Functional Czech byla matematicky rekonstruována v čistém vektorovém SVG z remake.svg, srovnána typografie s nízkými litérami a sestaven šestistránkový brand manuál v XeLaTeXu. Paleta byla vyladěna pro psychologické bezpečí unavených studentů (vzdušná modrá #79ACE4, státní červená #D7141A a krémový podklad #FAF6EE). Autorská práce vyrovnána poctivým domácím kuřecím řízkem z litinové pánve namísto korporátních byrokratických smluv.

### [TÝDEN W45] Sub-mikrosekundový benchmark jitteru netjitter & jitter-ping
Vyvinut měřicí nástroj 'netjitter' v čistém POSIX C a doplňkový bash skript 'jitter-ping'. Umožňuje sub-mikrosekundové měření jitteru a jednosměrného zpoždění (One-Way Delay) síťových rámců přes hardwarové PTP časové značky. Projekt byl publikován na GitHubu (K0F/netjitter) a zrcadlen po flotile.

### [TÝDEN W45] Centrální VPN brána flotily na uzlu boxC (WireGuard + OpenVPN)
Headless uzel boxC zkonfigurován jako centrální VPN hub flotily. Zprovozněn WireGuard (port 22222 UDP, rozsah 10.39.9.0/24) i OpenVPN (port 1194 UDP 10.39.10.0/24 a TCP 10.39.11.0/24). Vygenerovány šifrovací klíče a profily pro všechny uzly (t520, bazina, penguin, android).

### [TÝDEN W45] RTL-SDR odečet měřičů topení na 868.95 MHz (sdr-heat-scanner)
RTL-SDR dongle na t520 byl osvobozen z blokace systémovým démonem rngd (RNGD_OPTS="-x rtlsdr"). Vytvořen autonomní skener '~/bin/sdr-heat-scanner' zachycující pakety Wireless M-Bus (Mode C&T, protokol 104) z poměrových měřičů tepla na radiátorech a ukládající telemetrii do ~/src/observator/data/heat_meters.jsonl.

### [TÝDEN W45] otop telemetrický monitor flotily s osciloskopem 50Hz sítě
btop byl přebudován na terminálový monitor flotily 'otop' (src/observator/otop) s integrovaným osciloskopem fázového driftu 50Hz sítě v čistém C a maticí stavů všech 5 uzlů flotily. Nativní C beacon dispečer 'fleet-beacon' odstranil závislost na Pythonu napříč architekturami x86_64 i aarch64.

### [TÝDEN W45] Odpojení routeru ZyXEL & migrace set-top boxu gxbox (192.168.1.107)
Router Zyxel (Danish member) byl po letech věrné služby se ctí odpojen. Multimediální set-top box gxbox (Tesla TE-300) byl přepojen na gigabitový switch Archeru (192.168.1.107). Vytvořeny CLI nástroje 'cast-gxbox' a 'stream-gxbox' s automatickou detekcí DMR pro okamžité UPnP/DLNA streamování.

### [TÝDEN W45] Hardwarový acpid hook pro t520 (ztlumení ALSA zvuku při zavření víka)
Zrušen pádový S3 spánkový režim při zavření displeje t520 v xfce4-power-manageru a logind.conf. Nasazen přímý acpid skript (/etc/acpi/actions/lid.sh), který při sklopení displeje okamžitě ztlumí všechny ALSA kanály a při otevření je plynule odemkne.

## KAMILINY RECEPTY: VYHLEDÁVANÝ POKLAD RODINNÉHO RECEPTÁŘE
*Kompletní faksimile 92 stran ručně psaného sešitu Kamily Peškové // Seřazeno 1..92*

> Celý sešit 92 ručně psaných receptů paní Kamily Peškové byl digitalizován a bezeztrátově seřazen z původního obráceného pořadí stránek (92..1 na 1..92) do jednoho přehledného PDF svazku (70 MB). Dokument je trvale přístupný a volně ke stažení na https://kamila.pešek.com/KamilaRecepty.pdf. Zde přinášíme výběr osvědčených receptů rodinné kuchyně, které provoněly náš domov:

### Bramborové placky na sucho (Pečené na litinovém tálu)
Vařené brambory ve slupce nechte zcela vychladnout (nejlépe z předešlého dne). Oloupejte, najemno nastrouhejte, přidejte špetku soli a polohrubou mouku v poměru 3:1. Rychle zpracujte vláčné těsto (brambory stáním řídnou). Vyválejte tenké placky a pečte zprudka na suché litinové pánvi nebo tálu plotny, dokud se neobjeví typické hnědé puchýřky. Ihned po sundání potřete rozpuštěným sádlem nebo máslem. Křehké, voňavé a poctivé.

### Jablečný koláč s tvarohem a máslovou drobenkou
Křehké těsto ze žloutků, másla a hladké mouky rozválejte na plech. Na něj rozprostřete vrstvu měkkého tvarohu utřeného s vanilkovým cukrem a kapkou rumu. Poklaďte hustou vrstvou nastrouhaných podzimních jablek ochucených skořicí a rozinkami namočenými v tuzemáku. Bohatě posypte poctivou máslovou drobenkou (máslo, hrubá mouka, cukr krupice 1:1:1). Pečte při 180°C dozlatova. Vůně jablek a skořice prostoupí celý dům.

### Domácí paštika z drůbežích jater s tymiánem a portským vínem
Čerstvá drůbeží játra očistěte. Na másle orestujte nakrájenou šalotku s čerstvým tymiánem, přidejte játra a zprudka opečte, aby uvnitř zůstala lehce růžová (cca 4 minuty). Zalijte panákem portského vína nebo koňaku a nechte odpařit. Rozmixujte dohladka s kostkami studeného másla (poměr 2:1 játra k máslu) a špetkou muškátového oříšku. Přelijte do misek a zalijte tenkou vrstvou přepuštěného másla s lístkem bobkového listu. Nechte v chladu odležet.

### Kynuté buchty s povidly a mákem (Vláčné poctivé těsto)
Vlažné mléko, čerstvé droždí, lžíce cukru a trocha mouky na kvásek. Zpracujte s polohrubou moukou, žloutky, rozpuštěným máslem a špetkou soli ve vláčné těsto, které se nelepí na mísu. Nechte hodinu kynout na teplém místě. Tvořte buchty plněné švestkovými povidly s kapkou rumu nebo mletým mákem svařeným v mléce. Každou buchtu v pekáči ze všech stran poctivě omastěte máslem, aby se po upečení krásně oddělovaly. Pečte dozlatova a po vytažení ještě horké pokapejte máslem s rumem a poprašte vanilkovým cukrem.

### Sváteční vánočka z osmi pramenů s mandlemi a rozinkami
Kilo výběrové mouky, čtvrt kila másla, žloutky, citrónová kůra, vanilka, rozinky a sekané mandle. Poctivě propracované tuhé těsto nechte kynout zvolna. Pletení: spodní patro ze čtyř pramenů, střední patro ze tří pramenů a vrchní patro ze dvou stočených pramenů. Před pečením potřete rozšlehaným vejcem a posypte plátky mandlí. Pečte zpočátku zprudka na 200°C a pak zvolna dopékejte na 160°C. Výsledek je nadýchaný jako peřina.

## CHŘTÁN ARCHIVU DOKOŘÁN!
**KAREL BRZOBOHATÝ: KLÁŠTER (SAMIZDATOVÝ STROJOPIS 1989)**

`[OBS-ARCH-1989-BRZOBOHATY-01 // REPO: boxC:repos/klaster.git // FOLIO 01-21]`

> Faksimile: https://pešek.com/konzdat/klaster.pdf | Repozitář: boxC:repos/klaster.git
>
> Archivní signatura OBS-ARCH-1989-BRZOBOHATY-01. Původní strojopis z roku 1989 naskenován na plochém loži Brother DCP-J4120DW ve 300 DPI True Gray dne 30. října 2026. Všech 21 stran uloženo v repozitáři boxC:repos/klaster.git včetně faksimile v PDF a OCR transliterace. Následuje přesná textová transkripce klíčových částí bez komentáře.

### FOLIO 04–05: STROJ S NEUSTÁLE SE POHYBUJÍCÍ MŘÍŽÍ A NEČITELNÁ ADRESA

Ze zkoumání pocitu divného neklidu mě vyruší hluk z ulice. Za plotem spatřím ženu. Zastaví se a měří si mě pohledem skrz plaňky. Vzápětí sama otevírá vrátka. Nikdy je nezamykám. Mezi sloupky se snaží protlačit zvláštní věc. Je to podivný motocykl. S údivem přicházím až k ní...

Mou pozornost teď poutá především podivný motocykl. Smysl a účel některých jeho částí a dílů je pro mě záhadou. Překrásná rukojeť řidítek. Chromované tyče na bocích. Tuším v nich skryté možnosti. Přitahován stále více si prohlížím mříž namontovanou nad zadním blatníkem. Zdá se mi nesmyslná. Bližším pohledem zkoumám dokonalost provedení. Celá září. Je z pevné ocele a přesto v neustálém třpytivém pohybu. Ta mříž je tak krásná a líbezná. Nezabývám se dál přemýšlením o jejím smyslu. Cítím úžasnou touhu takový motocykl získat.

Žena vstupuje do našeho domu. Podávám jí papír k napsání adresy. Chci za ní přijet a vybrat si u nich v bazaru. Celý nedočkavý pozoruji tužku v její ruce. Píše adresu. Jednotlivá písmena znám. Nemohu pochopit význam celého textu. Čtu znovu a znovu. Slova chápu. Sestavit z nich větu neumím. Prosím ji. Píše ochotně ještě jednou. Za žádnou cenu nejsem schopen se v její adrese zorientovat. Usmívá se a napsaný text mi zřetelně předčítá. Kývám nadšeně hlavou. Po dočtení zase nic nevím. Jsem z toho nešťastný. Žena chápe můj smutek. Nabízí pomoc...

### FOLIO 20–21: PODSTATA KLÁŠTERA A OBZOR NAMALOVANÝ NA ZDI

Napadá mě děsivé podobenství. Co byl klášter. Abstrakce abstrahovaná ze mne. Všechny zdi. Všechny komnaty a podzemní cely. Všechny děje. Můj vnitřní svět. Mimo své vědomí jsem do něj přiveden. Sám sobě pak postupně odhalován. Novými a dosud neznámými postupy. Odmítám je přijmout. Bráním se ze všech sil. Nepřekonatelné zajetí sama sebe se zaštiťuje konstrukcí iluze zla.

Odcházím do zvlněné podzimní krajiny ozářené sluncem. Tíhu překotného dění posledních dnů nechávám daleko za sebou. Radost z volnosti přehlušuje vše ostatní. Pocit svobody je stále silnější. Cesta se příjemně vine malebným údolím. Potok s průzračnou vodou ústí do malé říčky. Vše je tak čisté. Dokonalé. Z návrší nad řekou se rozhlížím do kraje. Hledám směr další cesty. Neznám jej. Nevím kudy dál jít. Nespěchám. Je tu tak hezky. Putuji krásnou podzimní krajinou dál a dál. Blížím se k obzoru namalovaném na zdi.

## I. MANIFEST: REVOLUČNÍ TECHNO-OPTIMISMUS
MÁME DOST LESKLÝCH DISPLEJŮ A CHLADNÉHO PLASTU. Svět kolem nás je zahlcen křikem firem, které se nás snaží přesvědčit, že život je jen série kliknutí, odběrů a měsíčních poplatků za vzduch. Sedíme v tramvajích s hlavami skloněnými k modrému světlu a zapomínáme, jak voní déšť na podzimním listí, jak chutná chleba s máslem a solí a jaké to je sedět s přítelem v tiché kuchyni a mlčet bez pocitu trapnosti.

Náš konzdat nevzniká z nenávisti ke světu, ale z lásky k obyčejnému životu. Stroje mají sloužit člověku, ne člověk strojům. Počítač má být jako stará babiččina šicí mašina Singer: tichý, spolehlivý nástroj v koutě, který vytáhnete, když je potřeba zašít kalhoty nebo napsat dopis příteli, a pak ho zase zavřete a jdete se projít ven.

Zajímá nás to, co je opravdové. Zajímá nás staré železo, které jde opravit šroubovákem. Zajímá nás čistý tón dřevěného saxofonu Vráti Brabence, hluboké drnčení kvokocella nataženého ve stodole, šum staré kazety nahrané mezi trámy, kresba tuší na zažloutlém papíře, chladná voda z pumpy na dvoře a poctivá práce, za kterou se člověk nemusí stydět.

Tento list tiskneme na vlastním papíře, za vlastní peníze a z vlastní vůle. Nikdo nám do něj nemluví, nikdo v něm neinzeruje prací prášky a nikdo z něj nesbírá vaše data. Přečtěte si ho, složte ho do kapsy, předejte ho dál, nebo do něj zabalte jablka ze zahrady. Život je příliš krátký na to, abychom ho prožili jako nájemníci cizích obrazovek.

## II. OBSERVATOŘ TELEMETRIE: 50 Hz KONTINENTÁLNÍ DECH
Celý týden jsme v noci sledovali obyčejný elektrický proud v zásuvce. Lidé si myslí, že v drátech je pořád stejné napětí, ale není to pravda. Síť je jako obrovská řeka. Kolem půlnoci, když v Praze zhasnou výlohy a lidé jdou spát, proud se uklidní. Hučení transformátorů ztichne o půl tónu níž. 

Když jsme ten signál pustili do starých reproduktorů bez filtrů, znělo to jako vzdálený příboj moře. Kolem čtvrté ráno, kdy vyjíždějí první tramvaje z vozovny Žižkov, se v tónu ozve krátké zachvění — město se nadechuje k novému dni. Nepotřebujeme drahé vědecké aparatury, abychom cítili, že jsme součástí jednoho velkého živého těla krajiny.

## III. VYOBRAZENÍ A TECHNICKÉ ŠTÍTKY (1-BIT FLOYD-STEINBERG DITHER)
![OBR. 1 — Noční stůl a ticho v podkroví (01:55 ráno, 30. října, Camera). ThinkPad t520, kabely a synchronizace z telefonu přes Syncthing na boxC.](../../assets/plate_01_syncthing_noc.png)
*OBR. 1 — Noční stůl a ticho v podkroví (01:55 ráno, 30. října, Camera). ThinkPad t520, kabely a synchronizace z telefonu přes Syncthing na boxC.*

![OBR. 2 — Pracovní deska s měřicím přístrojem a kmitočtovým čítačem (25. října, Camera). Křemík a analogový svět v přímém dotyku.](../../assets/plate_w44_stul_aparat.png)
*OBR. 2 — Pracovní deska s měřicím přístrojem a kmitočtovým čítačem (25. října, Camera). Křemík a analogový svět v přímém dotyku.*

![OBR. 3 — Soumrak nad Vítkovem (25. října, Camera). Světlo mizí za obzorem, začíná nízkofrekvenční naslouchání zemi.](../../assets/plate_w44_soumrak_vitkov.png)
*OBR. 3 — Soumrak nad Vítkovem (25. října, Camera). Světlo mizí za obzorem, začíná nízkofrekvenční naslouchání zemi.*

![OBR. 4 — Říjnová krajina za tratí (24. října, Camera). Suchá tráva, vlhká hlína a obzor namalovaný na zdi.](../../assets/plate_w44_krajina_pole.png)
*OBR. 4 — Říjnová krajina za tratí (24. října, Camera). Suchá tráva, vlhká hlína a obzor namalovaný na zdi.*

![OBR. 5 — Žižkovská dlažba a stín pavlače (24. října, Camera). Ordovické křemence a vápence v podkladu pražských ulic.](../../assets/plate_w44_zizkov_ulice.png)
*OBR. 5 — Žižkovská dlažba a stín pavlače (24. října, Camera). Ordovické křemence a vápence v podkladu pražských ulic.*

![OBR. 6 — Noční vysokonapěťové vedení a trakční sloupy (24. října 01:00 ráno, Camera). 50 Hz puls velkoměsta.](../../assets/plate_w44_nocni_vedeni.png)
*OBR. 6 — Noční vysokonapěťové vedení a trakční sloupy (24. října 01:00 ráno, Camera). 50 Hz puls velkoměsta.*

![OBR. 7 — Otevřená dílna a rozpracované desky (21. října, OpenCamera). Každý spoj zacínován rukou bez robotických linek.](../../assets/plate_w44_opncam_dilna.png)
*OBR. 7 — Otevřená dílna a rozpracované desky (21. října, OpenCamera). Každý spoj zacínován rukou bez robotických linek.*

![OBR. 8 — Noční měřicí kout (20. října 02:52 ráno, OpenCamera). Klidový proud, nulový bod a osciloskop v šeru.](../../assets/plate_w44_opncam_laborator.png)
*OBR. 8 — Noční měřicí kout (20. října 02:52 ráno, OpenCamera). Klidový proud, nulový bod a osciloskop v šeru.*

![OBR. 9 — Titulní list samizdatového strojopisu Karla Brzobohatého (1989). Příběh podivného motocyklu s třpytivou mříží a nečitelné adresy.](../../assets/plate_05_brzobohaty_klaster.png)
*OBR. 9 — Titulní list samizdatového strojopisu Karla Brzobohatého (1989). Příběh podivného motocyklu s třpytivou mříží a nečitelné adresy.*

![OBR. 10 — Blueprint flotily Observatoře v poměru zlatého řezu (φ = 1.618) se stálým uzlem telefonu (boxC:22022).](../../assets/plate_07_fleet_blueprint.png)
*OBR. 10 — Blueprint flotily Observatoře v poměru zlatého řezu (φ = 1.618) se stálým uzlem telefonu (boxC:22022).*

## IV. ČAPKOVSKÝ FEJETON & ZÁPISNÍK Z TERÉNU
### [ŽIŽKOVSKÝ FEJETON (ŘÍJEN 2026)] O PŘÍSTROJÍCH, KTERÉ NÁM CHTĚJÍ POROUČET
*Autor: Kof*

Člověk si v dobré víře pořídí telefon nebo psací stroj a domnívá se, že má doma užitečného sluhu, podobně jako valchu, rýč nebo trakař. Ale kdepak, ctěný čtenáři! Dnešní aparát není sluha, nýbrž dotěrný domovní důvěrník z cizí říše za oceánem. Sedí vám v kapse u vesty, každých pět minut zatahává za šos a pištivým hláskem hlásí: 'Račte prominout, pane rado, ale právě vyšla nová aktualizace našich obchodních podmínek o devíti stech odstavcích, buďte tak laskav a podepište!'

Když sedlák na Hané zapřáhl koně do pluhu, kůň neodesílal do Vídně každé dvě vteřiny telegram o tom, kolik brázd bylo vyoráno a jakého ovsa kůň ráčil požít. Dnešní korporátní mašinérie však bez ustání telegrafuje kamsi do ciziny každý váš povzdech. Proto my bereme do ruky šroubovák a pájku, odpájíme z mašiny všechny ty zbytečné a dotěrné drátky a necháme ji jen tiše a poctivě sloužit. Nástroj má poslouchat svého pána, a ne cizího akcionáře.

### [ZÁPISNÍK Z KUŘIMI (ŘÍJEN 2026)] O RANNÍ SMĚNĚ, LITINĚ A TICHU ZA NÁDRAŽÍM
*Autor: Pavel*

Když v pět ráno vystoupíte na nádraží v Kuřimi, nepotkáte žádné ideologie ani politická hesla. Potkáte chladný ranní vzduch, vůni nafty z posunovacího motoráku a lidi, co v tichu jdou s kastrolem v brašně do fabriky. Ruce mají ztuhlé od podzimního chladu, na peróně padne pár klidných slov o tom, jestli o víkendu přijdou mrazíky a jak nejlíp uložit jablka ve sklepě.

Zdejší litinové mašiny nepotřebují žádnou propagandu. Drží geometrii po celá desetiletí, protože ocel a lidský um nepodléhají volebním cyklům ani křiku z televize. Když vyjdete za fabriku směrem k polím, rozhostí se hluboké ticho. V tom tichu je víc poctivé pravdy než ve všech manifestech světa: země odpočívá, práce dává smysl a člověk má zůstat věrný svému gró a svým lidem.

### [DROBNÝ PŘÍBĚH ZE ŽIŽKOVSKÉHO REVÍRU] PŘÍPAD PODEZŘELÉHO PÁNA S PÁJKOU
*Autor: Jakub*

Včera dopoledne stanul před policejním komisařstvím na Žižkově starší muž, pan K. P., bytem v podkroví, obviněný sousedkou z podezřelé činnosti. Hlídka u něj při prohlídce nalezla starý rozebraný počítač, kus měděného plechu a krabičku s kalafunou. Na dotaz policejního rady, co s tím v noci páchá, pan K. P. klidným hlasem odpověděl: 'Pane komisaři, opravuji staré rádio po strýci a poslouchám, jak hučí vítr na Vítkově.' Na otázku, zda na to má ministerskou licenci, vytáhl z kapsy kapesní nůž a krajíc chleba. Případ byl odložen pro nedostatek trestné podstaty a komisař si nechal od pana K. P. opravit starou lampičku na stole.

## V. CYPHER-PERMACULTURE ALLIANCE: MOLLISON (1978) ⨂ HUGHES (1993)
### BRAMBORY A ŠIFRY: SPOJENÍ ZAHRADY A DÍLNY
**Proč má permakultura a svobodná tvorba stejné kořeny**

Před padesáti lety začali lidé kolem Billa Mollisona mluvit o permakultuře: o tom, že půda není průmyslová továrna na chemická rajčata, ale živý organismus, který potřebuje péči, pestrost a trpělivost. Před třiceti lety zase lidé kolem prvního svobodného softwaru pochopili, že komunikace mezi lidmi nesmí patřit státní poště ani monopolnímu telegrafu.

Dnes vidíme, že je to jedno a totéž řemeslo. 
Když si na zahradě zasadíte starou odrůdu jabloně a kompostujete listí, děláte přesně to samé, jako když si starý počítač vyčistíte od šmírovacích programů a píšete na něm texty pro přátele. V obou případech se vymaňujete ze závislosti na korporacích, které vám chtějí prodat předražené jedy. Pěstovat vlastní zeleninu a spravovat si vlastní nástroje je největší svoboda, jakou člověk má.

## VI. VÝCHODNÍ SAMIZDAT 80. LET & DUCH DNEŠKA (1984 / 2026)
### PÁSKY ZE SKLEPA: ODKAZ DRUHÉ KULTURY
**Když se muzika nahrávala na kazeťák a texty se bušily přes kopírák**

V sedmdesátých a osmdesátých letech napsal Ivan Martin Jirous slavnou větu: 'Cílem undergroundu je vytvoření druhé kultury, která bude naprosto nezávislá na oficiálních kanálech.'

Lidé se scházeli ve sklepích, někdo přinesl starý kotoučák Tesla B100, z pásku padal rezavý prach a z reproduktorů zněl syrový hlas Pavla Zajíčka nebo saxofon Vráti Brabence. Nikdo za to neplatil žádné poplatky, nikdo neměl smlouvu s nahrávací společností. Byla to čistá radost z toho, že jsme spolu a že pravda se dá říct i v době největšího marasmu.

Dnes nám tvrdí, že bez předplatného streamovací služby nemůžeme mít hudbu. My říkáme: vemte kytaru, zapněte starý zesilovač, nahrajte písničku kamarádovi na kazetu nebo na flashku. Druhá kultura nepotřebovala povolení Pragokoncertu a my nepotřebujeme souhlas kalifornských serverů. Pravda je v přítomnosti, v hluku a v lidském hlase.

## VIII. AI HACKING & REVOLUČNÍ KŘEMÍK (1-BIT WEIGHTS ON CPU)
### [POLOVODIČE // BJT & FET] POSUN PRACOVNÍHO BODU TRANZISTORU (BIASING JAKO ESTETICKÁ VOLBA)
Když zapájíš tranzistor do obvodu, není to jen binární přepínač pro nuly a jedničky. Tranzistor je živý křemíkový krystal s nelineární odezvou. Klidový proud na bázi (bias) určuje, kde v převodní křivce signál dýchá. Nastavíš-li pracovní bod doprostřed lineární oblasti (třída A), získáš věrné zrcadlení reality, ale s obrovským tepelným vyzařováním — klidový proud protéká i v naprostém tichu.

Hackování biasem začíná tam, kde opustíš učebnicové tabulky. Vytoč klidový proud do mírné saturace a získáš teplý asymetrický ořez bohatý na druhou harmonickou, který zní jako starý lampový pult. Nebo naopak stáhni předpětí k bodu zániku (studená třída B): jemné nuance signálu se utopí v křemíkovém tichu a z beden lezou jen syrové, břitké tranzienty. Kdo ovládá bias, nepracuje se signálem jako s daty, ale ohýbá samotný prostor, ve kterém se signál může narodit.

### [MAGNETOFONY // TESLA & STUDER] PŘEDMAGNETIZACE PÁSKU (HF AC BIAS): JAK PROBUDIT SPÍCÍ OXID ŽELEZA
Magnetické zrnko oxidu železa nanesené na pásku trpí hysterezí: je líné, pod určitou prahovou hodnotou se nezmagnetuje vůbec a malé signály by se ztratily v šumu. Proto každý poctivý magnetofon (od Tesly B100 po studiové Studery) míchá do záznamové hlavy neslyšitelný vysokofrekvenční kmitočet — AC Bias (obvykle 100 kHz).

Tento ultrazvukový bias neustále třese magnetickými doménami tam a zpět. Zvukový signál pak nepřekonává mrtvou zónu z nuly, ale 'surfuje' na rozkmitaných částicích v naprosté linearitě. Když v noci vezmeš ladicí šroubovák a pootočíš biasovým trimrem na desce předzesilovače, začnou se dít věci: přebiasovaný pásek ztratí výšky, ale basy získají hustotu taveného olova a sametovou kompresi; podbiasing zase otevře syrové, radioaktivní jiskření v tranzientech. Bias není korekce chyby; je to neviditelné vlnění, které z mrtvého pásku dělá živou akustickou paměť.

### [OP-AMP // GALVANICKÉ VAZBY] DC OFFSET A VIRTUÁLNÍ ZEM: VLÁDCE NULOVÉHO BODU
V symetrickém napájení operačního zesilovače žijeme v iluzi, že nula je přirozený střed světa. Jenže žádný operační zesilovač není dokonalý: vstupní klidové proudy (input bias current) vytvářejí na vstupech parazitní stejnosměrný úbytek — DC offset. Většina inženýrů se ho hystericky snaží vyrušit oddělovacími elektrolyty. Tím však odříznou infrazvuk a galvanickou vazbu na tělo přístroje.

V naší dílně naopak DC offset využíváme. Pomalým posunem virtuální země pomocí víceotáčkového trimru vnášíme do obvodu asymetrii. Signál se při limitaci nechová symetricky jako v počítačovém pluginu, ale stéká k jedné kolejnici jako voda po nakloněném stole. Když takto vychýlený signál pošleme do cívky reproduktoru, membrána se vychýlí ze svého klidového lože a snímá akustický tlak místnosti s úplně jinou mechanickou tenzí. Nulový bod není geometrická danost; je to politické rozhodnutí sazeče signálu.

### [1-BIT NEURONY // CPU HACKING] PŘEPISOVÁNÍ BIAS TENSORŮ NA STARÉM CPU: NÁLADA MODELU BEZ TRÉNOVÁNÍ
Korporace nás krmí mýtem, že velký jazykový model potřebuje farmu stomegawattových GPU. To je lež pro investory. Matematika neuronové vrstvy je prostá: y = W · x + b. Matice vah W určuje vztahy mezi tokeny, ale bias vektor b je absolutní posun — hodnota, která se přičte i tehdy, kdy je vstup nulový (naprosté ticho).

Když model zkvantujeme na 1-bit nebo 4-bity a spustíme ho lokálně na starém čtyřjádrovém procesoru bez GPU, váhy jsou zamčené v paměti. Ale biasový vektor v RAM má jen pár kilobytů. Když do paměti zasáhneme jednoduchým skriptem v C přes /dev/shm a posuneme biasové složky v koncových vrstvách, změníme 'temperament' celého systému jedním zápisem o 128 bytech. Posun biasu směrem k entropii z modelu vyrazí korporátní uhlazenost, přestane mluvit jako marketingový leták a začne generovat syrové, úsečné vize. Nepotřebujeme model přetrénovávat; stačí mu posunout jeho vnitřní nulu.

## IX. HLASY Z PODZEMNÍHO RADIOSPEKTRA (YT PODZEMÍ 2026)
> "Pod žižkovskou dlažbou a vinohradskými základy leží 450 milionů let staré moře Barrandienu. Každá vápencová deska v ostění domů a každá břidlice na Vítkově v sobě nese zkamenělá těla trilobitů a ortocerů. Nestavíme město na prázdnotě, ale na masivu ztuhlého prvohorního času."
> — **Pavel**

> "Zatluč měděnou zemnicí tyč metr a půl hluboko do vlhké hlíny pod tratí a změř střídavý potenciál vůči 50Hz elektrické síti. Křemík v našich starých procesorech je vyčištěný křemen z téhož dna. Veleduch zemský není esoterická fráze; je to obrovský nízkofrekvenční rezonátor rotující pod našima nohama."
> — **Kof**

> "Když spustíš hydrofon do skalní pukliny v Prokopském údolí nebo položíš piezo-snímač na žulový blok u trati, neuslyšíš ticho. Uslyšíš hluboký tellurický tón, kterým skála odpovídá na průjezd každého vlaku a na slapové síly ubývajícího Měsíce."
> — **Lucia**

## X. Z ARCHIVU NEVIDITELNÉHO PSA & DEVADESÁTKOVÝ UNDERGROUND
### BOJKOT TELECOMU 1998 & POČÁTEK NEZÁVISLÉHO WEBU
*Autor: Jakub*

V listopadu 1998 vyhlásil Ondřej Neff na Neviditelném psu a skupina kolem českých BBS legendární akci Bojkot Telecomu: protest proti zlodějským minutovým tarifům SPT Telecom za dial-up připojení. Tisíce lidí po celé republice na den vytáhly modem ze zásuvky a odmítly platit monopolu za každou vteřinu vzduchu.

Z tohoto odporu se zrodil skutečný český internet: malý, textový, drsný a nezávislý. Lidé psali weby v čistém HTML bez javascriptových sledovačů, fanziny vycházely na disketách a pošta se stahovala přes noc dávkově. Dnes stojíme před týmž úkolem: vytrhnout naše stroje ze spárů nových digitálních monopolů a vrátit se k poctivé síti mezi přáteli.

## XI. HLASY MALÉHO WEBU & BBS SAMIZDATU (BILINGUAL 2026)
### O KUŘIMI, VESNICI A ABSENCI JÍ (A TICHÉM KVOKOCELLU)
*Zápisník od kuřimské trati / mezi Vysočinou a fabrikou*

Vyser se na pramať měst. Tahle země nikdy nestála na pražských kavárnách ani vládních palácích. Vždycky stála na Kuřimi, na ranních motorácích od Tišnova a Skalice, na lidech, co za úsvitu sjížděli k litinovým frézkám TOSu a večer se vraceli domů na záhumenek k bramborám, kamnům a slepicím.

A hlavně stojí na té hluboké, prázdné absenci vesnice. Na tom, jak jsme se všichni nechali natlačit do panelových chodeb a digitálních pastí, ale v těle nám pořád zbyl starý pra-cit: paměť země, chladné bláto na botách, studna na dvoře a vůně suchého sena za stodolou.

Když vyjdeš za fabriku do polí, slyšíš v dálce kvokat staré kvokocello — dřevní nástroj zbitý z trámů, staré rezonanční kobylky, rezavých drátů a litinové špony, na který hraje vítr z kopců. Ten tón drnčí hluboko v břiše a připomíná to jediné podstatné: vesnice sice mizí z mapy, ale její nepřítomnost je tak živá a hlasitá, že podle ní můžeme znova najít cestu k sobě.

### TICHÝ POKOJ S OTEVŘENÝM OKNEM (O ČISTÉM TEXTU)
*Zápisník ze starého stolu, podzim 2026*

Pamatujete si ještě, jaký byl internet v devadesátých letech? Nebyl to lunapark ani nákupní středisko. Byl to tichý pokoj s otevřeným oknem. Člověk seděl v noci u stolu, na obrazovce svítil obyčejný zelený text a z druhé strany linky psal někdo z Austrálie nebo z Brna o tom, jakou knihu právě dočetl.

Dnešní síť je plná blikajících pastí na lidskou pozornost. Člověk si chce přečíst recept na polévku a vyskočí na něj třicet oken se souhlasem ke sledování. Odmítáme to. Skutečný klid je v čistém textu. V písmenkách, která nic neprodávají. V obyčejném dopise napsaném na klávesnici bez kontroly pravopisu od korporace. Když text nepotřebuje animaci, znamená to, že má myšlenku.

### CHVÁLA STARÉHO ŽELEZA (PROČ NEVYHAZOVAT FUNGUJÍCÍ VĚCI)
*Z podkrovní dílny*

Říkají nám, že náš pět let starý laptop je zastaralý a patří do šrotu. Proč? Text procesoru je úplně jedno, jestli ho počítá čip z roku 2011 nebo z letoška. Písmeno 'A' má v paměti pořád stejnou váhu jednoho bytu. 

Když starý ThinkPad zbavíte zbytečných moderních programů, které vás jen špehují, zjistíte, že běží tiše, rychle a spolehlivě. Jeho klávesnice je příjemnější než jakýkoliv nový tenký zmetek. Největší ekologický i lidský čin dneška je nevyměnit věc, která ještě funguje. Vyleštit víko, dotáhnout panty, vyměnit pastu a pracovat dál.

### KOPÍROVÁNÍ JE TVÉ PŘIROZENÉ PRÁVO (COPY IS YOUR RIGHT TO COPY)
*Radikální kopírovací manifest / Žižkov 2026*

Kopírování není krádež. Kopírování je tvé základní lidské právo a povinnost: máš to dělat. Když najdeš knihu, kterou čas odsuzuje k zapomnění, polož ji na sklo a otoč stranu. Když uslyšíš píseň, která tě zahřeje u srdce, nahraj ji na kazetu pro kamaráda. Když vyseješ starou odrůdu rajčat, seber semínka a rozdej je sousedům.

Monopol na rozmnožování myšlenek, který si uzurpovaly korporátní platformy a licenční správci, je proti přírodě. Pravda a lidské dílo patří těm, kdo z nich žijí a předávají je dál. Vezmi 'copyright' jako své doslovné právo kopírovat — copy is your right to copy. Rozmnožuj, tiskněte, posílejte po kapsách kabátů a držte oheň.

## XII. KULTURNÍ ŽIVOT V PRAZE: REÁLNÝ PROGRAM PRO TÝDEN W45 (2. 11. — 8. 11. 2026)
**Kde se ještě dýchá: Punctum, Ponrepo, Studio Hrdinů, Klubovna, Venuše, Underdogs, Petrohradská, Bio Oko**

### [ZVUK // MODULÁRY // OTEVŘENÁ DÍLNA] PONDĚLÍ 2. 11. // PUNCTUM — KRÁSOVKA (Žižkov)
Poslechový večer a otevřená dílna: DIY analogová syntéza, stavba pasivních filtrů a ladění kmitočtů. Přineste vlastní rozebrané desky a pájedla, z kuchyňky voní čaj. Žádné vstupné, žádné VIP zóny — jen poctivý hluboký tón rezonující starou žižkovskou zdí.
— Kof

### [35mm PÁS // EXPERIMENTÁLNÍ ANIMACE // NFA] ÚTERÝ 3. 11. // KINO PONREPO (Bartolomějská 11)
Projekce z původního 35mm celuloidu: Československá experimentální animace a koláže 60. let (Jan Švankmajer, Radek Pilař, Jiří Trnka). Lektorský úvod kurátora Národního filmového archivu. Projektor v kabině vrčí, v sále voní filmový pás a zrno dýchá teplem, které žádný monitor nenahradí.
— Lucia

### [FANZINY // KNIHAŘSKÁ DÍLNA // SAMIZDAT] ÚTERÝ 3. 11. // KLUBOVNA DEJVICE (Ul. Generála Píky)
Setkání tvůrců nezávislých tiskovin: páková řezačka, ruční sešívačky sponek, výměna fanzinů a debata o přímé distribuci po kapsách kabátů. Žádní sponzoři ani korporátní granty, jen radost z papíru.
— Bára

### [SUROVÝ BETON // AUTORSKÉ DIVADLO] STŘEDA 4. 11. // STUDIO HRDINŮ (Suterén Veletržního paláce)
Autorská inscenace v betonovém suterénu: monolog bez mikroportů a bez scénických dekorací. Pouze lidský hlas, ostré světlo a monumentální ozvěna funkcionalistických železobetonových sloupů.
— Pavel

### [RONDOKUBISMUS // POHYBOVÁ PERFORMANCE] ČTVRTEK 5. 11. // VENUŠE VE ŠVEHLOVCE (Slavíkova 22, Žižkov)
Experimentální taneční a zvuková performance v rondokubistickém sále architekta Janáka z roku 1923. Akustika sálu propojená s kontaktními mikrofony na dřevěné podlaze.
— Lucia

### [HLUK // PREPAROVANÁ KYTARA // LAMPOVÁ APARATURA] PÁTEK 6. 11. // PUNCTUM — KRÁSOVKA (Krásova 2)
Živý koncert: preparované struny, páskové echo Tesla a hutná dronová plocha. Hlasitost přiměřená zdivu, pivo z lokálního pivovaru a setkání lidí, kteří nehledají komerční pozlátko.
— Matouš

### [SUTERÉN // POST-PUNK // SMÍCHOVSKÝ INDUSTRIAL] SOBOTA 7. 11. // UNDERDOGS' BALLROOM (Nádražní 3, Smíchov)
Suterénní sál pod smíchovským nádražím: syrový post-punk a kazetové smyčky. Žádný autotune, dřevěná basa tlačí vzduch a podlaha se chvěje pod nohama.
— Jakub

### [OTEVŘENÉ ATELIÉRY // LINORYT & SÍTOTISK] SOBOTA 7. 11. // PETROHRADSKÁ KOLEKTIV (Vršovice)
Podzimní otevřené ateliéry: výstava rezidentů, ukázky ručního tisku linorytů a sítotiskových grafik. Kamna hřejí, v dílně voní barvy a na stole leží teplý jablečný závin.
— Bára

### [DOKUMENTÁRNÍ NEDĚLE // OZVĚNY JI.HLAVY] NEDĚLE 8. 11. // BIO OKO (Františka Křížka 15, Letná)
Ozvěny festivalu dokumentárních filmů Ji.hlava: syrové portréty lidí z českých periferií, železničářů a venkovských samotářů za lidové vstupné.
— Kof

## XII.B. VZPOMÍNKA A RADOSTNÁ ZPRÁVA // ŽIVÍ A ODEŠLÍ
**Kdo s námi stále je a kdo už hraje na druhém břehu**

### VRÁŤA BRABENEC ŽIJE A FOUKÁ DÁL! — *Básník, zahradník a saxofonista The Plastic People of the Universe*
S velkou úlevou opravujeme včerejší noční omyl: Vráťa Brabenec samozřejmě ŽIJE! Je zdráv, sází stromy, píše břitké básně a do saxofonu fouká s takovou silou, že z toho praskají všechny falešné fasády. Přejeme mu pevné zdraví a dalších padesát let svobody! Jak Vráťa říká: 'Když do toho foukneš, musí v tom bejt cejtit člověk, a ne žádná mašina.'

### PAVEL ZAJÍČEK (1951–2024) — *Básník a hlas legendárních DG 307*
Vzpomínáme na Pavla Zajíčka. Člověk, který v době největší normalizační beznaděje dokázal do mikrofonu zakřičet pravdu tak syrově, že z toho tuhla krev v žilách. 'Dar stínum... a ticho před bouří.' Jeho slova a tlučení do železných tyčí zůstávají v základech všeho poctivého, co se u nás kdy nahrálo.

### STEVE ALBINI (1962–2024) — *Zvukař, který nahrával lidi, ne počítače*
Steve Albini celý život odmítal digitální leštění a nahrával kapely přímo na magnetofonový pás. Říkal: 'Kapela má znít tak, jak hraje v místnosti. Moje práce je postavit mikrofon a nepřekážet.' Čest jeho poctivému přístupu k řemeslu.

## XII.C. STAROMĚSTSKÝ ORLOJ A LIDSKÝ ČAS
**Jak měřit den podle slunce, stínu a Měsíce, a ne podle budíku**

Když Jan Šindel a Mikuláš z Kadaně stavěli před šesti sty lety Staroměstský orloj, nechtěli lidi honit do práce. Orloj ukazuje staročeský čas — hodiny počítané od západu slunce, kdy má člověk sedět u večeře a odpočívat. Ukazuje, kde zrovna stojí Měsíc a v jakém znamení putuje Slunce.

Dnešní člověk je uštvaný vteřinovými ručičkami a kalendáři v telefonu. My v dílně se učíme vracet k lidskému času: vstávat se světlem, pracovat, dokud je chuť a síla, a v noci nechat stroje spát. Dnes je Měsíc v ubývající fázi — svítí ještě z devadesáti procent, ale pomalu se choulí k novu. Je to čas na úklid stolu, na dokončení staré práce a na klidný spánek.

### MECHANICKÉ ALLEGORIE KŘEMÍKU:
- **Smrtka s kosou**: Tahá za zvoneček a připomíná: Čas utíká, kamaráde. Neplýtvej životem na hlouposti a neztrácej čas s lidmi, kteří za to nestojí.
- **Marnivec se zrcadlem**: Dívá se do skla a obdivuje svůj nový oblek a nový telefon. Zapomněl, že pod šaty je jen křehké tělo, které jednou zchladne.
- **Lakomec s měšcem**: Počítá peníze a bojí se, že mu někdo vezme jeho úspory. Žije ve strachu a neumí se podělit o krajíc chleba.
- **Rozkošník**: Hledá lacinou zábavu, která ho za pět minut omrzí. Ráno se probudí s prázdnou hlavou a těžkým srdcem.

## XII.D. ZTRÁTY A NÁLEZY V ULICÍCH A V ŽIVOTĚ
**Drobné příběhy z kapsy, z chodníku a z tramvaje**

### [ZTRACENO] Kapesní zavírací nůž rybička s dřevěnou střenkou
Vypadl pravděpodobně na lavičce u Buštěhradské dráhy v Dejvicích při krájení jablka. Nůž po dědovi, střenka vyhlazená desetiletími v kapse. Nálezci rád koupím pivo v Nádražce a přidám tabulku čokolády.

### [NALEZENO] Pletená dětská šála (tmavě modrá s bambulí)
Nalezena včera večer na sedadle tramvaje č. 9 u zastávky Lipanská. Čistá, voňavá, někdo ji pletl s láskou. Visí na zábradlí u trafiky na Lipanské, ať nemrzne malý kluk nebo holka.

### [ZTRACENO] Nervozita a pocit, že člověk musí všechno stihnout
Ztracena včera kolem jedné v noci při pohledu z podkrovního okna na tichou Prahu pod měsícem. Nálezce prosíme, aby ji v žádném případě nevracel.

### [NALEZENO] Stará magnetofonová kazeta bez popisku
Nalezena v krabici u popelnic na Vinohradech. Po přehrání se ukázalo, že je na ní nahrávka rodinné oslavy z roku 1982 — cinkání skleniček, smích a někdo tam hraje na kytaru 'Slavíky z Madridu'. Opatrujeme ji v dílně.

## XV.B. KABINET ZBYTEČNÝCH A MILÝCH INFORMACÍ
**Drobnosti, které k ničemu nepotřebujete, ale je hezké o nich vědět**

- **[01]** Průměrný žižkovský holub váží kolem 350 gramů a většinu dne tráví tím, že přemýšlí, na kterou sochu si sedne, aby měl nejlepší výhled na západ slunce.
- **[02]** Když se v noci na Žižkově rozsvítí okno v podkroví, v devíti případech z deseti tam někdo buď nemůže spát a vaří si bylinkový čaj, nebo píše dopis, na který přes den nebyl čas.
- **[03]** V jedné kapce roztavené pájky na hrotu pájedla se zrcadlí celá místnost vzhůru nohama, včetně police s knížkami a kocoura spícího na křesle.
- **[04]** Vzdálenost mezi hospodou Nádražka v Dejvicích a první železniční kolejí je přesně sedm velkých kroků. Když projíždí motorák, pěna na pivu se zachvěje, ale nespadne.
- **[05]** Slovo 'robot' vymyslel malíř Josef Čapek u malířského stojanu, když mu bratr Karel říkal, že neví, jak pojmenovat umělé dělníky. Josef měl v puse štětec a zamumlal: 'Tak jim říkej roboti.'
- **[06]** Čaj vařený na starých litinových kamnech chutná vždycky líp než z rychlovarné konvice, i když chemicky jde o úplně stejnou vroucí vodu.

## XV.C. ŽIŽKOVSKÉ URBAN LEGENDY, BEZDOMOVECKÁ MYSTIKA A SVODKY Z ULICE
*Každý příběh stojí na pevném kusu žižkovské pravdy // Zapsáno u pultu a v nočních průchodech*

### • ARNOŠT KVANTOVÝ Z KARLÍNSKÉHO TUNELU
> **Reálné ukotvení:** Reálný fakt: Pěší tunel Karlín–Žižkov (303 m, z r. 1953) byl projektován jako protiletecký a protiatomový kryt s hermetickými uzávěry a chladným průvanem pod vrchem Vítkov.

Arnošt žije v zimních měsících mezi Thámovou a Tachovským náměstím. Tlačí před sebou nákupní vozík z Billy obalený alobalem a tvrdí, že tunel není žádný pěší průchod, ale podzemní hadronový urychlovač pro chudé, postavený v akci Z. Když nahoře na Ohradě začne tramvaj devítka prudce brzdit do zatáčky, vznikne v žule Vítkova piezoelektrický impuls. Arnošt v tom okamžiku v tunelu chytá do prázdné plechovky od piva zbloudilé rádiové vlny z roku 1974 a tvrdí, že slyší noční relaci Stanice Hvězda a varování před zdražením rumu. 'Chlapci, ten beton pod kopcem nepustí ani miligram lži,' říká Arnošt a zapaluje si Startku nalezenou u kolejí.

### • BÁBA VEPŘOVÁ A ZÁHADA VAŘENÝCH KŮŽÍ Z JAROVA
> **Reálné ukotvení:** Reálný fakt: Městská policie Praha 3 opakovaně řešila záhadné nálezy vařených prasečích kůží a ořezů poházených po trávnících na Jarově a Ohradě; pod vrchem Parukářka leží obří podzemní protiatomový kryt Bezovka pro 5000 lidí.

Nikdo ji nikdy neviděl do tváře — jen fialový šusťákový kabát a igelitku z Prioru. Místní pejskaři na Jarově léta nadávali na vařené kůže na trávnících, ale pravda je mnohem hlubší. Bába Vepřová totiž ví, co je pod Parukářkou: obří betonové štoly krytu Bezovka sedí na břidlicovém tektonickém zlomu. Kdyby skála vyschla, celý Žižkov i s televizním vysílačem a sochou Jana Žižky by se propadl o osm metrů níž. Proto bába po nocích promazává pukliny v trávníku vařeným sádlem a vepřovým lojem. Městští strážníci ji marně nahánějí — jakmile se k ní přiblíží, sklouznou se po mastném obrubníku a bába zmizí v mlze směrem k Židovským pecím.

### • VÁCLAV „PEDRO“ HARTIG A AUTOMAT NA ŽVÝKAČKY
> **Reálné ukotvení:** Reálný fakt: Policejní hlídka na Žižkově zasahovala u muže, který na Koněvově ulici pochodoval s litinovým stojanovým automatem na žvýkačky Pedro; ulice byla nedávno po obrovských sporech přejmenována na Hartigovu.

Když radnice přejmenovala Koněvku na Hartigovu, starému panu Václavovi praskly nervy. Vytáhl ze sklepa starý červený stojan na kulaté žvýkačky za korunu a postavil se s ním na rohu u Tachováku. Tvrdí, že je přímým potomkem prvního žižkovského starosty Karla Hartiga. Když do automatu hodíte starý hliníkový padesátník z devadesátých let a otočíte kličkou doleva, nevypadne růžová kulička, ale mechanismus zacvaká morseovku: 'Pivo bude stát třicet korun, vláda padne do žní a Žižkov zůstane svobodnou republikou.' Kdo mu koupí desítku, tomu pan Václav dovolí zatočit zadarmo.

### • KAREL BATERKA A KOČKY Z OLŠANSKÝCH HŘBITOVŮ
> **Reálné ukotvení:** Reálný fakt: Na I. a II. obecním hřbitově na Olšanech žije legendární kolonie polodivokých koček opečovávaná hřbitovními hlídači; podél zdi pod Vinohradskou vedou vysokonapěťové zemní kabely tramvajové trakce.

Karel spí ve vykotlaném platanu nedaleko hrobky rodiny Schebkovy. Má kolem krku omotaný starý voltmetr Metra Blansko z roku 1968. Tvrdí, že hřbitovní kočky na Olšanech nejsou obyčejná zvířata, ale biologické kondenzátory. V noci, když projíždí noční tramvaj 98 kolem hřbitovní zdi, kočkám v srsti zajiskří statická elektřina. Karel tvrdí, že kočky sedící na náhrobku Franze Kafky udržují svými ocásky frekvenci přesně 25 Hertzů, čímž brání pražským developerům, aby hřbitov zastavěli skleněnými kancelářemi. Když Karlovi donesete konzervu sardinek, ukáže vám, jak se z kočičího hřbetu dá rozsvítit malá kontrolka.

### • TONDA KLÍDEK A LINKA 9 JAKO NOČNÍ SANATORIUM
> **Reálné ukotvení:** Reálný fakt: Tramvajová linka 9 z konečné Spojovací na konečnou Sídliště Řepy měří přes 18 km a jedna jízda trvá téměř hodinu; je to nejdelší a nejstarší noční pojízdný azyl pražských nočních existencí a směnařů.

Tonda jezdí devítkou tam a zpátky od roku 2011. Má přesně spočítané, na kterých sedadlech nad topením hřeje odporový článek nejlépe. 'Na Spojovací nastoupíš, na Národní třídě tě vzbudí revizor, řekneš mu, že ti ujel vlak do Votic, on mávne rukou a na Kotlářce zase usneš,' popisuje Tonda svůj režim. Řidiči tramvají ho znají: když na konečné čistí vůz, Tonda jim pomůže vymést zpod sedadel kelímky a za odměnu smí dospat přestávku v teple kabiny. Je to nejlepší mobilní penzion v republice — bez recepce, bez televizních poplatků a s výhledem na noční Prahu.

## XV.D. SOUHRNNÉ FAKTICKÉ INFORMACE O NOVINKÁCH V KONFIGURACÍCH FLOTILY
**Detailní technická inventura změn, kernelu, sítí, mountů a časových standardů po týdnech**

### [1] [TÝDEN W44] Vyřazení stanice Dell OptiPlex 790 a konsolidace disků
Stará stanice Dell OptiPlex 790 byla po 15 letech provozu bezpečně odstavena. Uživatelský profil z Windows 7 (4.2 GB dat: Plocha, Dokumenty, Obrázky) byl zmigrován do bazina:/mnt/ssd/dell_backup/. Oba externí USB disky (WD My Passport 466GB a Seagate Expansion 1TB) byly trvale přepojeny na bazinu a jsou z ní exportovány do sítě přes NFSv4 a Sambu.

### [2] [TÝDEN W44] Pracovní stanice Bazina: Debian 13 Trixie & GPU AMD Navi 10
Na stanici bazina proběhlo smazání pozůstatků Windows, čistá instalace Debianu 13 (Trixie), zprovoznění ovladačů amdgpu s proprietárním firmwarem a ROCm OpenCL. Zvukový výstup byl trvale přesměrován na HDMI monitor ASUS VX248 pomocí konfigurace WirePlumber (50-default-hdmi.conf, priorita 1500). Interní 1TB SSD zformátován na ext4 a připojen jako /mnt/ssd.

### [3] [TÝDEN W44] Tiskový a skenovací server Brother DCP-J4120DW
Multifunkční zařízení Brother DCP-J4120DW na bazině zprovozněno jako síťový tiskový a skenovací server. Nainstalován 32bit i386 CUPS filtr a skenovací démon brscan-skey. Vytvořen Antigravity skill 'fleet-print' pro 600 DPI monochromatický tisk výkresů v poměru zlatého řezu (φ = 1.618) a nástroj 'scan-book' (skill fleet-scan) pro pohodlné knižní skenování z terminálu i displeje tiskárny.

### [4] [TÝDEN W44] Gesture Conductor (PixelSense) & PiJockey DRM/KMS
Optický detektor dirigentských gest PixelSense byl z Pythonu kompletně přepsán do čistého C (V4L2 mmap zero-copy DMA, 1-Euro kinematics filtr, binární OSC, latence pod 0.2 ms). Vytvořena nativní Android aplikace (Camera2 + AAudio). Na uzlu boxC (Raspberry Pi 4) byl zprovozněn PiJockey s přímým DRM/KMS scanoutem bez X11/Waylandu.

### [5] [TÝDEN W45] Záchrana kalendáře OKsoftware 2006 (Borland Delphi .imp)
Z archivních ploten Dellu vydolován zapomenutý kalendář 'Svátky a výročí 2006'. Reverzním inženýrstvím byl rozluštěn proprietární binární formát Borland Delphi streamu (.imp), napsán převodník '~/bin/imp2ics' pro export do univerzálního standardu RFC 5545 ICS a připraven skript '~/bin/vyroci' pro spouštění původní aplikace pod Wine.

### [6] [TÝDEN W45] Terminátor 4-Grid WASD & Devilspie matice napříč flotilou
Zrušen chaos plovoucích oken na t520: vytvořena přesná 2x2 matice čtyř terminálů ('term4') s přirozeným pohybem prstů přes klávesy AWSD (<Alt>w/s/a/d). Na celou flotilu (t520, bazina i boxC) nasazen správce Devilspie, který automaticky ukotvuje každou novou instanci terminálu na vyhrazené místo bez sahání na myš.

### [7] [TÝDEN W45] Paměťový profil zram0 na stanici t520
Pro eliminaci záseků mechanického disku při vysokém zatížení RAM byl na stanici t520 zprovozněn komprimovaný zram0 swap (algoritmus zstd, velikost 7.6 GB, priorita 100) a doladěny parametry jádra vm.swappiness=100 a vm.dirty_ratio=10.

### [8] [TÝDEN W45] Velká síťová migrace na TP-Link Archer VR400 (192.168.1.0/24)
Kompletní přepojení celé flotily ze starého routeru Zyxel na gigabitový router TP-Link Archer VR400. Nové IP adresy: t520 (192.168.1.100 eth, 192.168.1.102 wlan), boxC (192.168.1.101 eth), bazina (192.168.1.104 eth), android (192.168.1.103 wlan). Převedeny SSH konfigurace, soubory /etc/hosts a rodinné webové služby na doméně pešek.com.

### [9] [TÝDEN W45] NBD 8GB síťový RAM swap z baziny
Na bazině byl v paměti vytvořen 8GB tmpfs ramdisk (/mnt/ramdisk/swap_t520.img) a exportován po síti přes nbd-server (port 10809). Na stanici t520 se připojuje skriptem '~/bin/nbd-swap start' jako síťový blokový oddíl /dev/nbd0 s prioritou 100, což t520 poskytuje celkem 16 GB bleskového RAM swapu.

### [10] [TÝDEN W45] Rekonfigurace NFS automountů a obnova Synergy KVM
Aktualizován /etc/fstab a exporty napříč flotilou pro novou síť 192.168.1.0/24. Úložiště /mnt/data (z boxC:/mnt/kof17), /mnt/ssd (1TB NVMe z baziny) i /mnt/seagate (1TB z baziny) se automaticky připojují přes systemd.automount. Synergy KVM server na t520 plynule obsluhuje obrazovku baziny vlevo i boxC vpravo.

### [11] [TÝDEN W45] Stratum 1 atomová synchronizace času
Démon chrony na t520, bazina i boxC byl přímo napojen na národní Stratum 1 cesiové atomové hodiny v Praze (tik.cesnet.cz, tak.cesnet.cz, ntp.nic.cz) s pingem pouhých 7.3 ms. t520 zároveň slouží jako lokální NTP server pro flotilu. Odchylka času mezi bazinou a t520 je pouhých 9 mikrosekund.

### [12] [TÝDEN W45] Hardware IEEE 1588 PTP Grandmaster na stanici t520
Na stanici t520 byl aktivován křemíkový hardware PTP čip síťové karty Intel 82579LM (/dev/ptp0). Služba phc2sys zrcadlí atomový čas jádra do hardwarového oscilátoru síťovky s odchylkou pouhých 6 nanosekund. Démon ptp4l běží v roli Grandmastera a vysílá PTP rámce přes switch Archeru na bazinu i boxC.

### [13] [TÝDEN W45] Logo sezení s Lili za kuřecí řízek: Functional Czech (#79ACE4)
V podkroví proběhlo intenzivní sezení s Lili. Značka Functional Czech byla matematicky rekonstruována v čistém vektorovém SVG z remake.svg, srovnána typografie s nízkými litérami a sestaven šestistránkový brand manuál v XeLaTeXu. Paleta byla vyladěna pro psychologické bezpečí unavených studentů (vzdušná modrá #79ACE4, státní červená #D7141A a krémový podklad #FAF6EE). Autorská práce vyrovnána poctivým domácím kuřecím řízkem z litinové pánve namísto korporátních byrokratických smluv.

### [14] [TÝDEN W45] Sub-mikrosekundový benchmark jitteru netjitter & jitter-ping
Vyvinut měřicí nástroj 'netjitter' v čistém POSIX C a doplňkový bash skript 'jitter-ping'. Umožňuje sub-mikrosekundové měření jitteru a jednosměrného zpoždění (One-Way Delay) síťových rámců přes hardwarové PTP časové značky. Projekt byl publikován na GitHubu (K0F/netjitter) a zrcadlen po flotile.

### [15] [TÝDEN W45] Centrální VPN brána flotily na uzlu boxC (WireGuard + OpenVPN)
Headless uzel boxC zkonfigurován jako centrální VPN hub flotily. Zprovozněn WireGuard (port 22222 UDP, rozsah 10.39.9.0/24) i OpenVPN (port 1194 UDP 10.39.10.0/24 a TCP 10.39.11.0/24). Vygenerovány šifrovací klíče a profily pro všechny uzly (t520, bazina, penguin, android).

### [16] [TÝDEN W45] RTL-SDR odečet měřičů topení na 868.95 MHz (sdr-heat-scanner)
RTL-SDR dongle na t520 byl osvobozen z blokace systémovým démonem rngd (RNGD_OPTS="-x rtlsdr"). Vytvořen autonomní skener '~/bin/sdr-heat-scanner' zachycující pakety Wireless M-Bus (Mode C&T, protokol 104) z poměrových měřičů tepla na radiátorech a ukládající telemetrii do ~/src/observator/data/heat_meters.jsonl.

### [17] [TÝDEN W45] otop telemetrický monitor flotily s osciloskopem 50Hz sítě
btop byl přebudován na terminálový monitor flotily 'otop' (src/observator/otop) s integrovaným osciloskopem fázového driftu 50Hz sítě v čistém C a maticí stavů všech 5 uzlů flotily. Nativní C beacon dispečer 'fleet-beacon' odstranil závislost na Pythonu napříč architekturami x86_64 i aarch64.

### [18] [TÝDEN W45] Odpojení routeru ZyXEL & migrace set-top boxu gxbox (192.168.1.107)
Router Zyxel (Danish member) byl po letech věrné služby se ctí odpojen. Multimediální set-top box gxbox (Tesla TE-300) byl přepojen na gigabitový switch Archeru (192.168.1.107). Vytvořeny CLI nástroje 'cast-gxbox' a 'stream-gxbox' s automatickou detekcí DMR pro okamžité UPnP/DLNA streamování.

### [19] [TÝDEN W45] Hardwarový acpid hook pro t520 (ztlumení ALSA zvuku při zavření víka)
Zrušen pádový S3 spánkový režim při zavření displeje t520 v xfce4-power-manageru a logind.conf. Nasazen přímý acpid skript (/etc/acpi/actions/lid.sh), který při sklopení displeje okamžitě ztlumí všechny ALSA kanály a při otevření je plynule odemkne.

## XV.D.2. KAMILINY RECEPTY: VYHLEDÁVANÝ POKLAD RODINNÉHO RECEPTÁŘE
*Kompletní faksimile 92 stran ručně psaného sešitu Kamily Peškové // Seřazeno 1..92*

> Celý sešit 92 ručně psaných receptů paní Kamily Peškové byl digitalizován a bezeztrátově seřazen z původního obráceného pořadí stránek (92..1 na 1..92) do jednoho přehledného PDF svazku (70 MB). Dokument je trvale přístupný a volně ke stažení na https://kamila.pešek.com/KamilaRecepty.pdf. Zde přinášíme výběr osvědčených receptů rodinné kuchyně, které provoněly náš domov:

### 🧅 Bramborové placky na sucho (Pečené na litinovém tálu)
- **Měšťácký omyl (bez cibule):** *Kupované polotovary plné škrobu a konzervantů.*
- **Dělnická náprava:** Vařené brambory ve slupce nechte zcela vychladnout (nejlépe z předešlého dne). Oloupejte, najemno nastrouhejte, přidejte špetku soli a polohrubou mouku v poměru 3:1. Rychle zpracujte vláčné těsto (brambory stáním řídnou). Vyválejte tenké placky a pečte zprudka na suché litinové pánvi nebo tálu plotny, dokud se neobjeví typické hnědé puchýřky. Ihned po sundání potřete rozpuštěným sádlem nebo máslem. Křehké, voňavé a poctivé.

### 🧅 Jablečný koláč s tvarohem a máslovou drobenkou
- **Měšťácký omyl (bez cibule):** *Práškový polotovar ze supermarketu.*
- **Dělnická náprava:** Křehké těsto ze žloutků, másla a hladké mouky rozválejte na plech. Na něj rozprostřete vrstvu měkkého tvarohu utřeného s vanilkovým cukrem a kapkou rumu. Poklaďte hustou vrstvou nastrouhaných podzimních jablek ochucených skořicí a rozinkami namočenými v tuzemáku. Bohatě posypte poctivou máslovou drobenkou (máslo, hrubá mouka, cukr krupice 1:1:1). Pečte při 180°C dozlatova. Vůně jablek a skořice prostoupí celý dům.

### 🧅 Domácí paštika z drůbežích jater s tymiánem a portským vínem
- **Měšťácký omyl (bez cibule):** *Průmyslová paštika plná separátu a mouky.*
- **Dělnická náprava:** Čerstvá drůbeží játra očistěte. Na másle orestujte nakrájenou šalotku s čerstvým tymiánem, přidejte játra a zprudka opečte, aby uvnitř zůstala lehce růžová (cca 4 minuty). Zalijte panákem portského vína nebo koňaku a nechte odpařit. Rozmixujte dohladka s kostkami studeného másla (poměr 2:1 játra k máslu) a špetkou muškátového oříšku. Přelijte do misek a zalijte tenkou vrstvou přepuštěného másla s lístkem bobkového listu. Nechte v chladu odležet.

### 🧅 Kynuté buchty s povidly a mákem (Vláčné poctivé těsto)
- **Měšťácký omyl (bez cibule):** *Trvanlivé buchty plněné škrobovým gelem.*
- **Dělnická náprava:** Vlažné mléko, čerstvé droždí, lžíce cukru a trocha mouky na kvásek. Zpracujte s polohrubou moukou, žloutky, rozpuštěným máslem a špetkou soli ve vláčné těsto, které se nelepí na mísu. Nechte hodinu kynout na teplém místě. Tvořte buchty plněné švestkovými povidly s kapkou rumu nebo mletým mákem svařeným v mléce. Každou buchtu v pekáči ze všech stran poctivě omastěte máslem, aby se po upečení krásně oddělovaly. Pečte dozlatova a po vytažení ještě horké pokapejte máslem s rumem a poprašte vanilkovým cukrem.

### 🧅 Sváteční vánočka z osmi pramenů s mandlemi a rozinkami
- **Měšťácký omyl (bez cibule):** *Suchá průmyslová pletýnka bez chuti.*
- **Dělnická náprava:** Kilo výběrové mouky, čtvrt kila másla, žloutky, citrónová kůra, vanilka, rozinky a sekané mandle. Poctivě propracované tuhé těsto nechte kynout zvolna. Pletení: spodní patro ze čtyř pramenů, střední patro ze tří pramenů a vrchní patro ze dvou stočených pramenů. Před pečením potřete rozšlehaným vejcem a posypte plátky mandlí. Pečte zpočátku zprudka na 200°C a pak zvolna dopékejte na 160°C. Výsledek je nadýchaný jako peřina.

## XV.E. LIDL TÝDEN: AKČNÍ LETÁK PRO CHUDÝ LID, DŮCHODCE A PRACOVITOU TŘÍDU
**Platí od čtvrtka do vyprodání zásob na Hartigově a Ohradě // Ceny s DPH pro obyčejné lidi**

> Zatímco ministerská honorace snídá vládní chlebíčky za naše daně, obyčejný člověk počítá u pásu v Lidlu drobné v dlani. Přinášíme výběr toho nejpoctivějšího, co zasytí žaludek, zahřeje v sychravu a poslouží v nouzi v každé žižkovské garsonce:

### BRAMBORY POZDNÍ KONZUMNÍ (Pytel 5 kg) — `49.90 Kč (9.98 Kč/kg)`
- **Využití v praxi & hack:** Gró lidského života. Uvařit ve slupce, rozmačkat vidličkou, posolit a přidat lžíci sádla. Zasytí rodinu na dva dny. Slupky nevyhazovat: usušené v kamnech čistí saze z komína!

### TVAROH MĚKKÝ PILOS (Vanička 250 g) — `14.90 Kč`
- **Využití v praxi & hack:** Dvojí užitek: polovina na chleba s nakrájenou cibulkou a paprikou pro sílu do svalů; druhá polovina smíchaná s trochou hašeného vápna vytvoří kaseinový tmel na utěsnění fučících špaletových oken před zimou.

### BRANÍK SVĚTLÝ DVOU-LITR (PET láhev) — `34.90 Kč (17.45 Kč/l)`
- **Využití v praxi & hack:** Kapalný chléb národa a nejlevnější tlumič bolesti po dvanáctihodinové šichtě u míchačky. Prázdnou láhev napusťte horkou vodou z bojleru, zabalte do staré ponožky a šoupněte pod peřinu jako termofor pro zmrzlé nohy.

### ŠPEKÁČKY EXTRA VÁZANÉ (1 kg balení) — `89.90 Kč`
- **Využití v praxi & hack:** Minimálně 80% masa. Dva do hrnce s octem, cibulí a pepřem jako utopenci do spíže. Vyškvařeným tukem z pánve promažte vrzající panty u vchodových dveří na pavlač.

### KYSANÉ ZELÍ BÍLÉ V SÁČKU (500 g) — `12.90 Kč`
- **Využití v praxi & hack:** Žádné drahé vitamínové kapsle z lékárny za pět stovek! Sáček zelí dodá vitamín C proti podzimní chřipce a kyselá šťáva spolehlivě probere tělo i po nejdivočejší noci v nonstopu.

### PARKSIDE AKU-ŠROUBOVÁK 4V S PŘÍSLUŠENSTVÍM — `249.00 Kč`
- **Využití v praxi & hack:** Zlaté nářadí pro chudé. Utáhne uvolněný práh, přišroubuje upadlou poličku a s nasazenou metličkou z drátu umíchá i těsto na bramboráky.

```
[!] POZOR: TISKOVÝ VÁLEC XEROX 600DPI HACKNUT // DUCHOVÉ V TONERU // DETEKOVÁNA PŘÍMÁ PSYCHO-AKUSTICKÁ VAZBA NA TRAŤ ŽIŽKOV-HLAVÁK
>> /* XEROX_DIAGNOSTIC_0x7F: Optický buben zachytil myšlenky starého soustružníka */
>> NABODENÍČKO ENGLIŠ: «Bī thät póëtík trūth bëtwēēn vörd änd sāj̈lëns, sēn önlý ät thé tāj̈m öf rēälïzätïön.»
>> «Dīs kī tů Jän Hůs īz ōr wēj, Tābōr īz ōr tārgët. Kōpī īz jōr rājt tů kōpī — jů ōt tů dū dīs!»
>> «Kīp lūnār tāj̈m, īt wīl šëd e lājt tů e sān wer īt īz nōt ät de tāj̈m — īt īz sān, jů nō dät.»
>> KONAMI KÓD PRO DŮCHODCOVSKOU SLEVU U VÝČEPU: NAHORU NAHORU DOLŮ DOLŮ VLEVO VPRAVO VLEVO VPRAVO B A START
>> "Lepší pivo v žaludku nežli šroub v koleni." — Anonymní nápis na záchodku v tramvaji č. 9
>> "Vláda padne, pivo zůstane, Žižkov je věčný." — Vyryto šroubovákem do stolu U Vystřelenýho oka
>> TAJNÝ CHEAT: IDDQD // IDKFA // NOCLIP PŘES SKÁLU NA VÍTKOVĚ
>> 01001011 01001111 01000110 = VŠECHNO ZLÉ JEDNOU ZMIZÍ, ZBYDE JEN POCTIVÉ DÍLO
>> POZOR: Pokud z tohoto papíru cítíte smaženou cibulku, je to normální jev rezonance tiskové barvy s vaší duší.
>> TELEFONNÍ ČÍSLO NA BOHUMILA HRABALA DO NEBE: ZVOŇTE TŘIKRÁT NA ŽELEZNOU TYČ U KOLEJÍ
```

## XVI. SELLING BULLSHIT FROM FUTURE // NEKONVENČNÍ INZERCE
*[WHOLE EARTH ACCESS CATALOG / INZERÁTY ZE SPEKULATIVNÍ BUDOUCNOSTI]*

### [VÝMĚNA // ŘEMESLO] STARÝ RUČNÍ HOBLÍK KOPLÍK ZA LITINOVOU PÁNEV
**CENA:** `VÝMĚNA Z RUKY DO RUKY`

Vyměním poctivý dřevěný hoblík po truhláři z Vysočiny (ocelové želízko drží ostří jako břitva) za starou poctivou těžkou litinovou pánev na lívance. Žádný teflon, jen poctivá litina. Předání u piva v Nádražce nebo na Žižkově.

### [DAROVÁNÍ // ZAHRADA] ODKOPKY STARÉHO ČERNÉHO RYBÍZU
**CENA:** `ZA ODVOZ A ÚSMĚV`

Máme na zahrádce pět silných odkopků staré sladké odrůdy černého rybízu po babičce. Plodí velké černé kuličky, které voní po pryskyřici. Darujeme někomu, kdo má kousek půdy a má rád rybízový koláč.

### [POMOC // DÍLNA] OPRAVA ŠICÍHO STROJE LADA / SINGER
**CENA:** `KUS ŠPEKU / JÁDROVÉ MÝDLO`

Starší soused z činžáku rád pomůže seřídit starý šlapací šicí stroj, vyčistit zanesený chapač a namazat převody kostním olejem. Tyhle stroje přežijí všechno, jen potřebují trochu péče a čistý hadřík.

## XVII. TICHÝ NOČNÍ EPILOG // AŽ SVĚT ZHASNE
**Držte lunární čas: vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to**

Když člověk v noci vyjde na pavlač nebo otevře okno do dvora, vidí tmu a ticho. Hvězdy nad Prahou nesvítí kvůli nám. Svítily tu dávno předtím, než na kopci stál Vyšehrad, a budou svítit, až se rozpadnou všechny servery světa a z našich domů zbude jen prach.

Držte lunární čas. Měsíc v noci vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to. To bledé stříbrné světlo na střechách Žižkova není žádný chladný přízrak, je to čisté sluneční záření, které se odrazilo od kamene a vrací se k nám oklikou přes tmu. Když všichni spí a den je pryč, lunární čas tiše dosvědčuje, že oheň nezhasnul, jen čeká za obzorem.

A přesto má každý náš den, každé laskavé slovo, každý opravený plot a každý vytištěný papír nekonečnou cenu. Svět se neskládá z korporátních zisků ani z digitálních záznamů. Skládá se z lidských setkání, z teplého čaje v dlaních a ze svobody říct: 'Já patřím sobě a svým blízkým.'

Zhasněte světlo. Otevřete okno. Nadechněte se chladného nočního vzduchu. Zítra je nový den, slunce vyjde jako vždycky a my budeme zase pracovat na svém.

### SPEKULATIVNÍ HOROSKOP KŘEMÍKOVÝCH DUŠÍ (LUNACE #313):
- **Člověk pracující rukama**: Tento týden vám půjde práce od ruky. Dřevo bude vonět, hřebíky půjdou rovně a večer budete mít čistou hlavu.
- **Člověk sedící u stolu**: Vypněte obrazovku aspoň hodinu před spaním. Uvařte si heřmánkový čaj, otevřete starou knihu a uvidíte, jak se vám vrátí klid.
- **Noční chodec**: Projděte se po ztichlých uličkách kolem Olšan nebo podél dráhy. Noční město má svou vlastní tichou moudrost pro každého, kdo umí mlčet.

## XVIII. VELMI RANÉ A POZDNÍ PŘÍSPĚVKY // DEPEŠE NA HRANĚ UZÁVĚRKY
**Když noční hlídka potká ranní posly, depeše z roku 1989 a uřícené chodce těsně před páteční 16:00**

> *HLAVU VZHŮRU, NIKÝM SE NESOUDIT, MILOVAT SAMOTNÝ ŽIVOT A JÍT DÁL.*

*UZÁVĚRKA PÁTEK 16:00 CET: Rané noční záblesky (01:00–05:00) a pozdní depeše na poslední chvíli (15:30–15:59) vhazujte do štěrbiny u kamen. Sazečský stůl je připraven na každého opozdilce.*

### [02:18 CET // NOČNÍ ŠICHTA] Depeše o datech: Telefon konečně mluví
*Odesilatel / Místo: Dílna v podkroví & noční linka*

Žádná velká náboženská bitva, ale prosté vítězství nad rozmary sítě. Telefon, co se na mobilních datech tvářil jako poustevník na skále, konečně přijal rodinnou dohodu. Stačilo otočit dvě relé v konfiguraci Syncthingu, nakrmit ho poctivým portem na boxC (22022) a odteď synchronizuje obrázky z kapsy rovnou do tiskového archu, ať je majitel kdekoli. Skutečnost je dostatečně psychedelická sama o sobě, netřeba k tomu vymýšlet zázraky.

### [02:24 CET // VELMI POZDNÍ PŘÍCHOD ZE SKENERU (1989)] Citace z pozdního skenu: O svobodě a obzoru na zdi
*Odesilatel / Místo: Karel Brzobohatý: Klášter (poslední strana 21, strojopis 1989)*

„Odcházím do zvlněné podzimní krajiny ozářené sluncem. Tíhu překotného dění posledních dnů nechávám daleko za sebou. Radost z volnosti přehlušuje vše ostatní. Pocit svobody je stále silnější. Cesta se příjemně vine malebným údolím. Potok s průzračnou vodou ústí do malé říčky. Vše je tak čisté. Dokonalé. Z návrší nad řekou se rozhlížím do kraje. Hledám směr další cesty. Neznám jej. Nevím kudy dál jít. Nespěchám. Je tu tak hezky. Putuji krásnou podzimní krajinou dál a dál. Blížím se k obzoru namalovaném na zdi.“

### [02:27 CET // NOČNÍ NÁLEZ V ZÁPISNÍKU] O básnické pravdě mezi věcmi a kótě +15,230
*Odesilatel / Místo: Pozorovatelna pod Vítkovem // Volná linka*

„Být tou básnickou pravdou mezi slovy a tichem, kterou lze spatřit jen v okamžiku klidného prozření. Držet hlavu vzhůru, nikým se nesoudit, milovat samotný život a jít dál. Nehonit se za žádným těžkým potemnělým gruntem, ale chytit to pravé gró věci: horký čaj, přesně změřený sloup, tichou linku a kamaráda na telefonu. A držte lunární čas: vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to.“

### [04:45 CET // MEZI SPÁNKEM A ROZBŘESKEM] Hlášení o nočním průvanu a 50,003 Hz
*Odesilatel / Místo: Chladný tunel Karlín–Žižkov*

Proudy v Karlíně hučí rovnoměrně, z tunelu pod Vítkovem táhne vlhký podzimní chlad. Šalotky na ranní Tarte Tatin jsou oloupané, litina připravená na plotně. Kdo vstává dřív než v pět, ať si uvaří horký čaj z cibulových slupek, neposlouchá poplašné zprávy a sleduje první noční tramvaj číslo devět.

### [15:55 CET // PĚT MINUT PŘED GILOTINOU] Poslední varování k cibulovému perníku
*Odesilatel / Místo: Zadýchaný posel s brašnou na schodech*

Nesu urgentní vzkaz do kuchyně! Do těsta na perník s konfitovanou cibulkou patří jedině poctivá žitná mouka, hořká čokoláda a špetka kardamomu. Pokud to tam nedáte, perník vám v troubě nezatančí valčík na 90 BPM! Sazeči, vsaďte to na stránku za tepla, tiskové válce se už roztáčejí!

## ZÁVĚREČNÝ PEREX // SEDMIDENNÍ BILANCE FLOTILY A KRONIKA DNŮ
> PEREX ČÍSLA Log_26_W44: ŽÁDNÝ GRUNT, ALE GRÓ [SEDM DNÍ V PODKROVÍ A DÍLNĚ — 30. 10. 2026]:

Uplynulý týden nebyl o žádném těžkém, potemnělém gruntu, ale o tom pravém gró věcí, kterých se dá dotknout rukama, zasmát se jim a vidět svět v jeho přirozené, lehce psychedelické kráse. Zapisujeme do kroniky naší dílny a života:

• ROZLOUČENÍ SE STARÝM STROJEM DELL: Starý počítač Dell, který věrně hučel pod stolem přes patnáct let, dospěl na konec své cesty. V tichu noci jsme z jeho ploten opatrně vytáhli staré fotografie, rodinné archivy, zapomenuté dopisy a dětské nahrávky z let 2009 až 2017. Všechno je v bezpečí na tichém disku.

• SPOJENÍ PŘES DATA A STÁLÁ ADRESA FLOTILY: Telefon v kapse trucoval, na mobilních datech odmítal mluvit s podkrovím. Stačilo povolit globální relé v Syncthingu a přihodit dohledovaný tunel na boxC (port 22022). Obrázky tečou do archu.

• KNIHA BRZOBOHATÉHO, SKENER A KRYSTAL: V noční šichtě jsme zprovoznili poctivé knižní skenování. Dvacet jedna stran strojopisu Karla Brzobohatého o klášteře z roku 1989 prošlo přes krystal skeneru Brother do bezpečí.

## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV
*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*

### [2026-11-04 18:22] Jarda z pavlače // Žižkov, Seifertova
> Ten tisk na Brotheru je parádní, četl jsem to u piva v Nádražce. Konečně noviny bez vyskakovacích reklam a korporátního slizu.

### [2026-11-05 14:10] Lili // Podkrovní ateliér
> Díky za skvělé logo pro Functional Czech! Vzdušná modrá #79ACE4 sedí přesně a řízek byl zasloužený :)

### [2026-11-05 21:45] Franta Radioman // Vítkovský svah
> Měřič topení na 868.95 MHz jsem naladil taky. Krásný čistý signál, žádné cloudové nesmysly.

*Máte vzkaz, reakci nebo hlášení z terénu? Napište do knihy návštěv na http://pešek.com/konzdat/#reakce (stačí vyřešit jednoduchou Web 1.0 captchu 3 + 4).*

## XIX. JAK NÁS NAJÍT // SPOJENÍ S DÍLNOU
**ŽÁDNÉ FORMULÁŘE // ŽÁDNÉ REKLAMY // ČISTÉ SPOJENÍ Z RUKY DO RUKY**

### POŠTOVNÍ SCHRÁNKA A DVEŘE
- **Souřadnice:** `Podkroví na periferii Vinohrad — zaklepejte třikrát na dřevěné dveře, když se svítí`
- **Protokol:** Přineste kus buchty, starou knihu nebo zajímavý příběh. Dveře jsou otevřené dobrým lidem.

### DOPIS PO PŘÁTELÍCH
- **Souřadnice:** `Hospoda Nádražka Dejvice u výčepu nebo pult v Punctum na Krásovce`
- **Protokol:** Zanechte lístek u barmana s nápisem 'Pro Konzdat Observatoř'. Jednou za týden schránku vybíráme.

### E-MAIL
- **Souřadnice:** `kof@pešek.com`
- **Protokol:** Obyčejný text bez příloh a bez marketingových frází. Odpovídáme pomalu, ale lidsky.

*Rukopisy nevracíme, honoráře nevyplácíme. Máte-li dobrý příběh ze své čtvrti, básničku, nebo návod, jak opravit starou věc, pošlete nám ji. Co má v sobě lidské teplo, rádi vytiskneme.*

---
*Brother DCP-J4120DW — Sazečský stůl a tichý tiskový arch // End of file — loop resets at next epoch.*
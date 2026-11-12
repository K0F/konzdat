# PEREX. KRONIKA ŽIVÉHO ČASU A METABOLISMU FLOTILY: SEDM DNÍ MEZI KŘEMÍKEM A CHLEBEM
> *Zápis o páteční uzávěrce, propojování pěti uzlů, záchraně rodinné paměti v Pascalu, 50Hz tepu sítě, úklidu devíti kopií jedné doktríny a noci, kdy se na úložišti objevily soubory .want_to_cry*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

### 1. Páteční uzávěrka a klid na stole

Vážení čtenáři, tento zápis by měl sloužit jako stručný přehled toho, čím naše dílna na periferii Vinohrad žila v uplynulých sedmi dnech. Minulé číslo jsme uzavřeli v pátek v šestnáct hodin. Z tiskárny `Brother DCP-J4120DW` tehdy vyjely poslední teplé archy papíru a nastalo krátké ticho, které provází každou dokončenou práci. Venku se mezitím synodický čas přehoupl do **332. lunace** našeho listu; Měsíc dorůstá do srpku s osvětlením pouhých 8,8 % a fází 0,096. Čas v dílně se tím ale pochopitelně nezastavil; spíše se proměnil v klidnější zkoumání toho, jak naše stroje vlastně spolupracují a kde zbytečně ztrácejí sílu.

Hovořím-li zde o strojích, mám na mysli pět vcelku obyčejných počítačů, které postupem let srostly v jednu společnou síť. Termín *stroj* používám záměrně, abych připomněl, že nejde o žádné nehmotné úložiště v oblacích, nýbrž o konkrétní skříně z plechu a křemíku, které vrní pod stolem, hřejí a občas také chybují.

### 2. Pět uzlů jedné sítě a zbytečné zápisy na disk

Základní kostru naší práce dnes tvoří přenosný počítač `t520` jako řídicí středobod, pracovní stanice `bazina` s grafickou kartou AMD po levé ruce, tichý malinový server `boxC` s připojeným diskem `kof17` po pravé ruce, znovuzrozený `dell` s čistým Debianem a malý terénní terminál `crostini`. Všechny tyto stroje sdílejí jedinou klávesnici a myš pomocí programu `synergy-fleet` a jediný pracovní kontext.

Podíváme-li se na provoz takové sítě zblízka, zjistíme zajímavou věc: počítače si často přidělávají práci samy. Na hlavním stroji `t520` jsme si všimli, že pevný disk v adresáři `/home/kof` neustále tiše zapisuje, i když u klávesnice nikdo nesedí. Běžným pozorováním pomocí nástroje `iotop` vyšlo najevo, že za tím stojí drobné skripty (`gensign` a telemetrie `grid50_remote.py`), které každou minutu přepisovaly stavové soubory přímo na fyzické plotně disku.

Řešení bylo ve své podstatě docela prosté: přesměrovat tyto prchavé záznamy do operační paměti `/dev/shm`, tedy do prostoru, který existuje jen v elektrickém náboji RAM. Disk se okamžitě ztišil. Podobným způsobem jsme ošetřili i domácí směrovač `Archer VR400` na lince VDSL2, která trpí útlumem 31,2 dB. Místo abychom čekali, až spojení zamrzne a někdo bude muset vstát a vytáhnout kabel ze zásuvky, napsali jsme krátký skript `archer-watchdog`. Ten linku v tichosti sleduje a při výpadku ji nejprve jemně oživí přes protokol Telnet, aniž by shazoval celou domácí síť.

### 3. Empirický přístup, staré sešity a otevřené nástroje

Velkou část týdne jsme věnovali také čištění starších knihoven a přepisu rodinného sešitu receptů Heleny Heroutové a Kamily Peškové do jazyka *Free Pascal*. Může se to zdát jako podivná kombinace — míchat dohromady síťové protokoly, elektrickou frekvenci 50 Hz a kynuté buchty. Ze své zkušenosti ale mohu říci, že organizace poznatků do jednoduché, čitelné struktury má vždy smysl, ať už jde o zdrojový kód, nebo o rodinnou kuchařku.

### 4. Devět kopií jedné doktríny a noc, kdy se na úložišti objevily soubory .want_to_cry

Když se tři počítače domlouvají o tom, jak vypadá svět, nemusí to být hádka. Stačí, aby každý z nich měl o tom světě vlastní soubor. Ukázalo se to při generálním úklidu konfigurací v pátek 11. listopadu. V souboru `/etc/hosts` na `bazině` i na `boxC` zůstala pro `t520` mrtvá adresa `192.168.1.100`, kterou mezitím dostal telefon. Příkaz `ssh t520` se tak dovolával na mobil, a když neodpověděl, chybová hláška poslala člověka hledat závadu do firewallu, do sshd a do oprávnění. Zapsali jsme správnou adresu `192.168.1.103`, srovnali klíče v `known_hosts` a původní soubory uložili pod příponou `.bak-20261111`. Zároveň jsme zjistili, že doktrína flotily `AGENTS.md` existovala ve třech kopiích na každém ze tří uzlů. Devět souborů, z nichž každý měl ambici být tím kanonickým. Sjednotili jsme je na jediný text o velikosti 14 228 bajtů a otiskem `ca8b65ba`. Podrobnou anatomii tohoto driftu přináší traktát XVI.

Druhá polovina téhož týdne byla méně uklizená. Ve středu 12. listopadu jsme na diskovém poli `/mnt/kof17` serveru `boxC` napočítali **212 160 souborů** s příponou `.want_to_cry` a vyděračský text `!want_to_cry.txt`. Časová razítka ukázala, že šifrování proběhlo už 4. listopadu mezi 08:19 a 09:13, tedy několik dní předtím, než si ho někdo všiml. Vstupní branou nebyla žádná zázračná zranitelnost. Bylo to sdílení Samba s položkami `[kof17]` a `[usb]`, nastavenými jako `guest ok = yes` a zapisovatelné, s portem `445` vystaveným do internetu. V protokolech zůstaly stovky adres z celého světa, které se o ten port zajímaly. Zavřeli jsme hosty (`guest = no`, `map to guest = never`, `read only`, `valid users = kof`), omezili exporty NFS na adresy `192.168.1.103–105` a `10.39.10.3–4` s `root_squash` a původní konfigurace uložili jako `smb.conf.pre-wtc-2026-11-12` a `/etc/exports.pre-wtc-2026-11-12`. Seznam nálezů leží v `/mnt/kof17/backupBoxC/wtc_hits-2026-11-12.txt`, archiv na USB. Zbývá zavřít přesměrování portů `445`, `139` a `2049` na routeru, nastavit heslo přes `smbpasswd` a ověřit zálohy. Výkupné neplatíme. Data, která přežila, jsou důležitější než data, která nám někdo slibuje vrátit.

Poučení z obou událostí je stejné a není technické. Každý údaj, který existuje ve více kopiích, potřebuje jediný zdroj pravdy, nebo pravidelnou kontrolu. Každá veřejná služba potřebuje zavřené dveře, i když je to jen starý port, na který si už nikdo nevzpomněl. A co není v commitu nebo v záloze, jako by neexistovalo. Síť, která patří nám, není bezpečnější tím, že je naše. Je bezpečnější jen tehdy, když ji někdo pravidelně prochází očima.

Programování ani psaní těchto archů totiž nepovažuji za uzavřenou vědu pro zasvěcené. Je to spíše neustálý pokus zformulovat myšlenku tak jasně, aby přežila jak ve stroji, tak na papíře. Odložte proto klidně tento úvodní přehled a začtěte se přímo do jednotlivých textů nového vydání.

--τέχνη & kof

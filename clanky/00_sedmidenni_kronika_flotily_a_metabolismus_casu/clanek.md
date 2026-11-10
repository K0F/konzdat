# PEREX. KRONIKA ŽIVÉHO ČASU A METABOLISMU FLOTILY: SEDM DNÍ MEZI KŘEMÍKEM A CHLEBEM
> *Zápis o páteční uzávěrce, propojování pěti uzlů, záchraně rodinné paměti v Pascalu, 50Hz tepu sítě a čistotě lidského slova*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

### 1. Páteční uzávěrka a klid na stole

Vážení čtenáři, tento zápis by měl sloužit jako stručný přehled toho, čím naše dílna na periferii Vinohrad žila v uplynulých sedmi dnech. Minulé číslo jsme uzavřeli v pátek v šestnáct hodin. Z tiskárny `Brother DCP-J4120DW` tehdy vyjely poslední teplé archy papíru a nastalo krátké ticho, které provází každou dokončenou práci. Venku se mezitím přehoupl čas do 2. měsíčního cyklu a do novoluní. Čas v dílně se tím ale pochopitelně nezastavil; spíše se proměnil v klidnější zkoumání toho, jak naše stroje vlastně spolupracují a kde zbytečně ztrácejí sílu.

Hovořím-li zde o strojích, mám na mysli pět vcelku obyčejných počítačů, které postupem let srostly v jednu společnou síť. Termín *stroj* používám záměrně, abych připomněl, že nejde o žádné nehmotné úložiště v oblacích, nýbrž o konkrétní skříně z plechu a křemíku, které vrní pod stolem, hřejí a občas také chybují.

### 2. Pět uzlů jedné sítě a zbytečné zápisy na disk

Základní kostru naší práce dnes tvoří přenosný počítač `t520` jako řídicí středobod, pracovní stanice `bazina` s grafickou kartou AMD po levé ruce, tichý malinový server `boxC` s připojeným diskem `kof17` po pravé ruce, znovuzrozený `dell` s čistým Debianem a malý terénní terminál `crostini`. Všechny tyto stroje sdílejí jedinou klávesnici a myš pomocí programu `synergy-fleet` a jediný pracovní kontext.

Podíváme-li se na provoz takové sítě zblízka, zjistíme zajímavou věc: počítače si často přidělávají práci samy. Na hlavním stroji `t520` jsme si všimli, že pevný disk v adresáři `/home/kof` neustále tiše zapisuje, i když u klávesnice nikdo nesedí. Běžným pozorováním pomocí nástroje `iotop` vyšlo najevo, že za tím stojí drobné skripty (`gensign` a telemetrie `grid50_remote.py`), které každou minutu přepisovaly stavové soubory přímo na fyzické plotně disku.

Řešení bylo ve své podstatě docela prosté: přesměrovat tyto prchavé záznamy do operační paměti `/dev/shm`, tedy do prostoru, který existuje jen v elektrickém náboji RAM. Disk se okamžitě ztišil. Podobným způsobem jsme ošetřili i domácí směrovač `Archer VR400` na lince VDSL2, která trpí útlumem 31,2 dB. Místo abychom čekali, až spojení zamrzne a někdo bude muset vstát a vytáhnout kabel ze zásuvky, napsali jsme krátký skript `archer-watchdog`. Ten linku v tichosti sleduje a při výpadku ji nejprve jemně oživí přes protokol Telnet, aniž by shazoval celou domácí síť.

### 3. Empirický přístup, staré sešity a otevřené nástroje

Velkou část týdne jsme věnovali také čištění starších knihoven a přepisu rodinného sešitu receptů Heleny Heroutové a Kamily Peškové do jazyka *Free Pascal*. Může se to zdát jako podivná kombinace — míchat dohromady síťové protokoly, elektrickou frekvenci 50 Hz a kynuté buchty. Ze své zkušenosti ale mohu říci, že organizace poznatků do jednoduché, čitelné struktury má vždy smysl, ať už jde o zdrojový kód, nebo o rodinnou kuchařku.

Programování ani psaní těchto archů totiž nepovažuji za uzavřenou vědu pro zasvěcené. Je to spíše neustálý pokus zformulovat myšlenku tak jasně, aby přežila jak ve stroji, tak na papíře. Odložte proto klidně tento úvodní přehled a začtěte se přímo do jednotlivých textů nového vydání.

--τέχνη & kof

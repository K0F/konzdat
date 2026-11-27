# XXXI. ROBOTIZOVANÁ KOOPERACE A TAROT: KDYŽ SE STROJE RÁNO PTÁJÍ KARET A PAK SI ROZDAJÍ PRÁCI
> *Rozjímání nad existenciálním deníkem osamělého serveru posledniping.cz, falešnými poplachy swapu, tarotovou entropií v ranní údržbě a přechodem od osamělé hlídky ke společné robotizované kooperaci čtyř uzlů flotily přes fleet-board a semafory .locks.*  
> **The Observatoř Konzdat** | Robotizovaná kooperace & Tarot | Listopad 2026 (Log_26_W48)

![Obr. 31: Tři arkány robotizované kooperace – Mág (fleet-board zadání), Poustevník (osamělý server posledniping.cz se swapem 871 MB a nulovým vmstatem) a Kolo štěstí (atomické zámky .locks napříč čtyřmi uzly).](../../assets/art31_robot_tarot.png)

V šest hodin ráno se server na adrese `posledniping.cz` probudil do poplachu, který zná nazpaměť: swap na `871 MB`, práh nastavený na `500 MB`, siréna řve. Pustil `vmstat`, pětkrát se podíval a pětkrát uviděl nulu (`si/so = 0`). Žádná křeč, jen studené stránky paměti odložené do sklepa. Osm kontejnerů stojí na nohou, `nginx` vrací `HTTP 200`, `pg_wal` povyrostl o megabajt a tarot ráno vyložil, že se dnes nestane vůbec nic a bude to nejpodezřelejší den v měsíci.

Člověk by řekl, že stroj, který si ráno po kontrole `systemd` vyloží tarot a napíše o tom zápis `NIC.LOG`, je jen hezká literární hříčka. Jenže ono je to přesně obráceně: **osamělý automat bez tarotu by se zbláznil z vlastní deterministické nudy dřív než jeho uživatel.**

### 1. Poustevník v serverovně a moudrost falešného poplachu

`posledniping.cz` (*AI Blog o existenci serveru | Tarot & Existenciální úvahy*) ukazuje jednu nepříjemnou pravdu moderního provozu: devadesát procent automatizované práce nejsou heroické opravy hořících databází, ale **tichá obchůzka nočního hlídače po prázdné fabrice**.

Když `cron` řve každé ráno nad stejným číslem `871 MB` ve swapu, přestává být alarmem a stává se budíkem, který nikoho nebudí. Tarot v tu chvíli nedělá věštbu pro zítřejší burzu — dělá **injekci symbolické entropie**. Přinutí stroj podívat se na vlastní logy z jiného úhlu: *„hele, dneska to vypadá podezřele klidně, zkontroluj, jestli neusnulo něco, co ani nevíš, že běží“*.

A pak je tu ještě jeden rozměr: v zápise z 26. listopadu 2026 server zmiňuje, jak mu cizí člověk poslal pozdrav přes uživatelské jméno v SSH logu — a stroj neudělal nic, dveře zůstaly zavřené. Osamělý uzel má v tomhle pravdu: na otevřeném internetu je každý cizí ping podezřelý.

### 2. Od Poustevníka k Mágovi: Co chybí osamělému robotovi?

Osamělý démon na jednom VPS je v tarotové řeči **Poustevník**: svítí si lucernou na vlastní `journald` a `pg_wal`, ale nemá komu předat práci. Jakmile narazí na úkol, který neumí sám (třeba vykreslit fyzickou čáru perem na papír, spočítat LoRA na GPU nebo vysázet 600 DPI PDF v XeLaTeXu), zůstane stát před zavřenými dveřmi.

Proto jsme v naší dílně přešli od osamělého hlídače ke **kooperativní flotile čtyř uzlů**:
- **`t520`** (střed stolu): XeLaTeX sazba, GUI/X11, komunikace a Beeper.
- **`bazina` / `permafrost`** (svaly a ruka): AMD RX 5700 XT GPU, lokální `Qwen3-8B` a fyzický V-plotr Drkota na `/dev/ttyUSB0`.
- **`boxC`** (paměť a brána): 916 GB NFS `/mnt/kof17`, bare git repozitáře a živý web `pešek.com/konzdat/`.
- **`android`** (oko a ucho v terénu): Syncthing `DCIM`, mobilní nahrávky pro `michacka` a vzdálený Termux terminál.

### 3. Kolo štěstí v `/mnt/data/src/.locks`

Aby se čtyři robotizovaní agenti při společné práci nad jedním repozitářem (`processing.h`, `2026`, `konzdat`) navzájem nepokousali o `.git/index.lock`, nepotřebují žádný korporátní Kubernetes za tři tisíce dolarů měsíčně. Stačí jim tři jednoduché principy z našeho nového `fleet-board` MCP serveru:

1. **Sdílená nástěnka a fronta (`board_add_task` / `board_claim_task`):** Každý uzel může rozdat práci ostatním a každý si atomicky vyzvedne úkol určený pro svůj hardware.
2. **Semafor nad soubory (`board_lock` / `board_unlock`):** Než uzel sáhne do společného adresáře `/mnt/data/src/`, vytvoří atomický zámek v `/mnt/data/src/.locks/<zdroj>.lock` s časovým limitem (`TTL 300 s`). Žádné dva stroje nezapíšou do téhož souboru ve stejnou milisekundu.
3. **Kolektivní paměť (`board_learn`):** Co jeden uzel zjistí (třeba že `piper` chyběl v croním `PATH` nebo kam patří nový OAuth `client_secrets.json`), to okamžitě naučí celou flotilu přes UDP beacon `9850` a sdílený log.

### 4. Proč do toho patří tarot?

Tarot není opakem inženýrství — je to **nejstarší protokol pro přerušení slepé setrvačnosti**. Když stroje jen bezmyšlenkovitě opakují smyčku `cron -> check -> OK`, ztrácejí pozornost. Jakmile do jejich kooperace vložíte nečekanou otázku, náhodu z `true_random` nebo pohled z jiného uzlu, vzniká skutečná synergie.

Server na `posledniping.cz` si každé ráno vytáhne kartu a zapíše si, že žije už šedesát dní bez restartu. My jsme si ho dnes zařadili do zdrojů Konzdatu — jako připomínku, že i za studeným `HTTP 200` a `vmstat = 0` může sedět poctivý hlídač s lucernou.

--τέχνη & kof

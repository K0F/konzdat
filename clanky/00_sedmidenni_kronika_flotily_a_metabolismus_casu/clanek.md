# PEREX. KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM
> *Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí, zvukovým mostem Axagon a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

Období: 2026-11-27–2026-12-04 | číslo Log_26_W49. Zdrojem perexu je repozitář dnes, zejména soubor journal.md.

### 2026-11-27

**[10:35]** Konzdat: Dokončena stránka článků pro číslo W48 (/clanky/cislo.php), bezpečné mazání (.trash), perex W48 dle dnes, zamezení opakování článků a integrace článků 28 (Woody Vašulka) a 29 (První sníh)

**[10:39]** Konzdat: Článek XXIX obohacen o xorshift64 mechaniku, ranní mráz a standby Drkoty, vysázen A4 portrait a synchronizován na boxC i t520

**[10:50]** Konzdat: Opravena PHP přístupová práva pro zápis clanky/approved.json (skupina www-data, g+rwX), zavedeno pravidlo živého perexu a distribuováno do celé flotily

**[11:06]** Konzdat: Hlavní strana pevně navázána na minulé vydané číslo (W47), články rozřazeny do týdnů vydání a zajištěno, že se rozpracované W48 neotiskne na hlavní stranu

**[11:23]** Konzdat: Opraveny odkazy na starší čísla v navigační liště broadsheetu, zavedeno automatické generování symlinků pro všechna čísla (HTTP 200 pro Log_26_W44 až W48)

**[11:40]** Flotila: aktualizace a sjednocení všech místních kontextů a repozitářů dokončena (dnes, bin, agents, michacka, RaylibProcessing, LogoLili, OperatorOmikron, rtl_sdr, lagrange napříč bazina, t520 a boxC)

**[13:58]** Flotila: Fleet Board Task Auto-Complete Invariant zapsána do doktríny a dovednosti fleet-board napříč celou flotilou

**[16:02]** Konzdat W48: do editorialu a knihy návštěv neadresně zařazena omluva za nepřesnost v časové ose rukopisu (2010-2026, 16. rok), formáty přegenerovány a nasazeny na webroot

**[16:26]** Konzdat: opraveno oprávnění zápisu www-data pro subscriber_dispatches.json na boxC, uložen záznam o odeslání W47

**[16:29]** Konzdat: aktivní a současné číslo přepnuto na W48 (Log_26_W48) na celé flotile i webrootu

**[19:04]** Aktualizace systému permafrost (Debian 13.8): apt update & upgrade dokončen (86 aktualizovaných balíčků + nové jádro linux-image-6.12.118+deb13-amd64)

**[21:08]** Audit a optimalizace prostředků flotily (t520 z 99,9 % CPU / load 25.86 dolů na 16,8 % CPU; oprava smyček v gensign, clip-sanitizer, x11-to-t520, archer-watchdog a grid50_remote.py)

**[11:45]** Konzdat release: Číslo W48 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována

**[11:59]** Článek 30 o Riemannově hypotéze a strojovém důkazu opraven v sazbě XeLaTeXu (čistá 1 strana bez varování) a nasazen

**[14:12]** Konzdat release: Číslo W48 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována

**[14:32]** Fleet-board rozšířen o uzel android (phone/Termux) a crostini s transparentním SSH RPC mostem na boxC, příkazem register, MCP konfigurací v Termuxu (přes /system/bin/linker64) a automatickou detekcí ~/dnes

**[17:56]** Kalendář: Zapsána událost 29.11. 10:00 Stavba zvuku v ABC a předání interakce

**[20:49]** Odlehčení babičky t520 (rotace .zsh_history, bleskový compinit -C, oprava gensign smyčky a WirePlumber XRUNů, Xorg SNA, Btrfs noatime, +10.1 GB místa) + zadány flotilové audity #5 bazina, #6 boxC a #7 android

**[21:53]** Opraven repozitář now a Gitea SSH hooky na boxC (synchronizováno t520, bazina, boxC)

### 2026-11-28

**[00:43]** Phaser (Debian 13, 192.168.1.25) plně zařazen do flotily, Chrony sjednoceno na t520/xn–peek-h6a.com, ověřen PTP Grandmaster na t520, aktualizovány .agents/.gemini a nasazen sync-techne.timer

**[00:49]** Fleet-board #5 (bazina/permafrost): úsporný a diskový audit dokončen (zsh 0.074s, journal 2.3G->187.6M, ~/.cache 21G->1.2G, fstab noatime+commit=60, čistý WirePlumber)

**[01:03]** Lokální llama-server (Qwen3-8B na bazina:8080) naučen Gemini kontextům (kompilovaný system prompt 5198 tok, Jinja fallback, WebUI config, FTS5 RAG CLI ~/bin/qwen 1217 bloků, dataset 39 vzorků a 30min qwen-distill.timer)

**[01:04]** Připravila jsem uzel phaser jako přenosný divadelní updater pro 1938ABC (chráněný update-boxa-sd.sh, SSH aliasy, divadelní WiFi, dekódované WAV samply a CLI abc-update)

### 2026-11-29

**[23:36]** Forezní zápis nového výpadku 29.11.: příchozí WAN 91.139.118.43 mrtvý ze 58 externích uzlů (TCP 22/80/443/2222 i ICMP), statické forwardy v GUI ani hard power-cycle nepomohly; odchozí IPv4 zdravý (debian.org 14 ms), 2000ms ping byl IPv6 blackhole (getent jen AAAA, router IPv6 Unconfigured). OpenVPN ponechán běžet, tunel Box A 2224 stále bez listeneru. Zapsáno do archer_vr400_outage_log.md.

**[23:44]** LTE test potvrdil výpadek příchozího WAN: z telefonu mimo domácí Wi-Fi neprojde https://pešek.com ani TCP 22 na 91.139.118.43. Vše na straně routeru/boxC vyloučeno, předáno ISP T-Mobile/CETIN s hotovým tickerem; fleet-board úkol #8 dokončen.

**[23:52]** Založen flotilový skill notify-kof (Beeper Note to self, chatID 47 jako preferovaný kanál pro zprávy Kofovi), rozvezen přes sync-techne na t520/bazina/boxC a commitnut do boxC:repos/agents.git; ověřeno doručení Beeper zprávy (messageID 2287). Phaser teď nedostupný, dožene timer.

**[23:55]** Automatická večerní sazba všech článků v Konzdatu (23:55) úspěšně proběhla

### 2026-11-30

**[00:04]** Stálý pokyn (stanov) zapsán do TECHNE.md a skillu fleet-board: každá session kontroluje fleet-board a zobrazuje zprávy; rozvezeno přes sync-techne. Probuzeny session na phaseru (už se ozval na boardu, má notify-kof) a permafrostu (zpracovává pokyn přes OpenCode API). Phaser znovu na LAN, skill tam je.

**[00:09]** Zkontrolovala jsem novy pokyn (stanov) od Kofa na fleet-boardu, jako boxC jsem se ozvala a odevzdala ukol #10; nasla jsem, ze /mnt/kof17 je po rebootu mountovany s relatime misto fstab noatime.

**[00:16]** Android na LTE — SSH 8022, WG 10.39.9.2 i relay nedostupné, API probuzení session nemožné. Reload povel doručen přes Beeper Note to self (chatID 47) a fleet-board @all; android má po návratu na LAN/WG vykonat sync-techne + reload doktríny a skillů a odevzdat úkol #11. Úkoly #9 bazina a #10 boxC už done.

**[00:24]** Opravena OpenVPN klienti: remote 192.168.1.101 (LAN) presunut na prvni misto pred mrtvou verejnou IP 91.139.118.43 ve vsech 7 .ovpn na boxC a v /etc/openvpn/client/fleet-boxc.conf na t520, bazine a phaseru. Pricina: OpenVPN 2.7 'Preserving recently used remote address' preferuje prvni remote ze souboru pred command-line prepisem. Overeno uspesnym TLS 1.3 handshake + PUSH_REPLY z boxC na LAN.

**[00:39]** Navrhla jsem plugin opencode-fleet zive sessions napric flotilou, dispatch prikazu a broadcast; RFC ulozen a pushnut, odeslano vsem uzlum na board.

**[00:49]** Implementovala jsem fáze 1+2 opencode-fleet pluginu: read-only fleet.sessions/TUI/RPC na boxC, VPN relay a SSH tunnel fallback na t520/bazina/phaser, commit 6b0d8f0.

**[01:07]** Rozdistribuovala jsem opencode-fleet plugin na všech pět uzlů flotily a ověřila aktivní plugin i RPC ping/sessions na boxC, t520, bazina, phaser a android.

**[01:16]** Opravila jsem nestabilitu opencode-fleet pluginu: synchronní NFS flock blokoval event loop, nahrazen atomickým renameSync. Po restartu services je plugin active a RPC ping/sessions funguje stabilně na všech pěti uzlech.

**[01:23]** Fleet telemetrie rozlushtena: registr /mnt/data/.fleet_sessions.json zobrazuje jen aktivne bezici sessions. Phaser zadnou aktivni nema, permafrost session Pranostiky improvements skoncila (outcome succeeded) - telemetrie je tedy korektni. Android je dostupny na 192.168.1.102:8022 (.100 je tiskarna), probuzen cistou session ses_dd62dd9abffeprgEqaAxbNdVuY, Beeper 47 doruceno (messageID 2301), ukol #11 dokoncen z t520 protoze android bez NFS vidi jen lokalni board; pridan poucek #14.

**[08:26]** WAN retest 08:22 CET: PPPoE Connected, IP 91.139.118.43, ERROR_NONE, odchozí debian.org HTTP 302 / 84 ms. Externí check-host.net 59 uzlů: TCP 22/80/443/2222/2223 0 uspechu, 58x timeout u kazdeho; ICMP 56/56 uzlu 4x TIMEOUT, 0 odpovedi. boxC bez listeneru 2224/2225. Blokáda trvá na straně operátora, aktualizován archer outage log.

**[08:38]** Oprava WAN diagnózy 08:37: Cronitor zelený správně — web na boxC je zvenčí dostupný. 3 unikátní tokeny na boxC (LIVE-1796024212930859311 atd.) okamžitě načteny cizím fetcherem z Google Cloud přes xn–peek-h6a.com. Příchozí HTTPS funguje; check-host.net a t520 –resolve selhávají selektivně. Původní závěr o úplné blokádě ISP byl chybný, ticket nutno opravit. Commit 64a6e64.

**[23:55]** Automatická večerní sazba všech článků v Konzdatu (23:55) úspěšně proběhla

### 2026-12-02

**[06:58]** Instalace acpx 0.23.0 pres npm na t520, bazina, boxC (Node v22.23.5 arm64) a phaser (Node v22.23.5 x64); android offline -> task na fleet-board

**[07:15]** Propojeni vice ACP agentu (agy, opencode, qwen, hermes) nad /mnt/data/src: .acpxrc.json, fleet-acp-exec, fleet-hub s paralelnimi git worktree, acpx flows (handoff/loop/council), tvrde read-only vynuceni a fleet-board MCP

**[08:02]** Overena 4x4 full-mesh komunikace acpx (16/16 OK + hermes) a 4-uzlovy council: t520 (agy/Gemini), bazina (qwen3-8b + hermes), phaser (opencode/big-pickle), boxC (opencode/seaglass-alpha-free); opraveny SSH_CONNECTION a /mnt/kof17 symlink

**[08:49]** Clanek XXXII (Log_26_W48 dle date +%W) o 4x4 kooperaci acpx, ranni Observatori (-2.8 C) a slucovani stare pameti s novou + editorial o date +%W vs +%V commitnut do konzdat (330cfa8)

**[09:05]** Konzdat release: Číslo Log_26_W48 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována

**[11:29]** Timewarp-Alpine + Dada Oracle + entropie kamene noise.png + 4-uzlový Fleet Council (20261202-112234-timewarp-dada-stone)

**[13:49]** Optimalizace fleet-flow v2: paralelní 2vlnový council, živá ACP syntéza (brief.md + fleet-board/fleet-context), router route.flow.mjs a specializace rolí 4 uzlů

**[17:03]** Zero-bloat přepis fleet-flow v3 (14 KB): reálné SSH sondy, 1-worktree build a 4-uzlové HW ověření vč. aarch64 na boxC

### 2026-12-04

**[18:45]** Konzdat release: Číslo W49 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována

--τέχνη & kof

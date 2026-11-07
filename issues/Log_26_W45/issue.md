# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W45 (2026)
### O TICHÉM VĚTRU POD VÍTKOVEM A KAMENNÝCH DOMECH // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W45 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 🌘 Ubývající srpek (Waning Crescent) | Phase: 0.9296 | Illumi ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako přímá, faktická a necenzurovaná kronika naší flotily, svobodné dílny a lidského úsilí. Žádný balast, žádný korporátní cloud, jen čisté železo, lidská setkání a svobodná data.

— Redakce The Observatoř Konzdat.

## PEREX // SOUPIS UDÁLOSTÍ A MILNÍKŮ Z GITU DNES

ZÁVĚREČNÝ PEREX ČÍSLA Log_26_W45 [SOUPIS MILNÍKŮ Z GITU DNES — 07. 11. 2026]:

Věcná a faktická kronika práce dílny, správy flotily a lidského úsilí zaznamenaná v repozitáři ~/src/dnes:

• LOGO SEZENÍ S LILI ZA KUŘECÍ ŘÍZEK (FUNCTIONAL CZECH FCZ): V podkroví proběhlo intenzivní logo sezení s Lili. Značka Functional Czech byla matematicky rekonstruována v čistém vektorovém SVG z remake.svg, srovnána typografie s nízkými litérami a sestaven šestistránkový reprezentativní brand manuál v XeLaTeXu. Paleta byla vyladěna pro psychologické bezpečí unavených studentů (vzdušná modrá #79ACE4, státní červená #D7141A a krémový podklad #FAF6EE). Autorská práce vyrovnána poctivým domácím kuřecím řízkem z litinové pánve namísto korporátních byrokratických faktur.

• VELKÁ SÍŤOVÁ MIGRACE FLOTILY NA TP-LINK ARCHER VR400 (192.168.1.0/24): Úspěšný přesun celé flotily ze starého routeru Zyxel na gigabitový router TP-Link Archer VR400. Stabilizováno nové adresní schéma napříč fyzickými i virtuálními rozhraními: t520 (centrála 192.168.1.100 eth, 192.168.1.102 wlan), boxC (úložiště a server 192.168.1.101 eth), bazina (grafická a výpočetní stanice 192.168.1.104 eth), telefon Termux (192.168.1.103) a terénní Chromebook penguin/crostini (192.168.1.105). Aktualizovány SSH konfigurace (~/.ssh/config), lokální DNS záznamy v /etc/hosts a rodinné weby pod doménou pešek.com.

• STRATUM 1 ATOMOVÝ ČAS A IEEE 1588 PTP GRANDMASTER: Celá flotila (t520, bazina, boxC) byla přímo napojena na národní Stratum 1 cesiové atomové hodiny v Praze (tik.cesnet.cz, tak.cesnet.cz, ntp.nic.cz) s latencí pouhých 7.3 ms. Na síťové kartě Intel 82579LM na t520 byl spuštěn hardware PTP Grandmaster (/dev/ptp0 + linuxptp ptp4l/phc2sys) — hardwarový oscilátor síťovky sleduje atomový čas jádra s odchylkou pouhých 6 nanosekund.

• SUB-MIKROSEKUNDOVÝ BENCHMARK NETJITTER & JITTER-PING: Vyvinut a do ostrého provozu nasazen nízkoúrovňový nástroj 'netjitter' v čistém C a bash skript 'jitter-ping' pro sub-mikrosekundový benchmark síťového jitteru a jednosměrného zpoždění (One-Way Delay) přes PTP rámce. Kód byl publikován jako svobodný repozitář K0F/netjitter na GitHubu a zrcadlen na boxC i home.

• PĚTIBODOVÁ MATICE KVM SYNERGY & DYNAMICKÉ PŘIPOJENÍ: Ukotvena nová fyzická geometrie monitorů na stole: t520 (centrální server / střed), bazina (levý horní monitor), penguin (levý dolní Chromebook), boxC (pravý monitor úložiště) a mobilní telefon Termux pod stolem vlevo. Vyvinut inteligentní spojovač 'synergy-client-connect', který dynamicky testuje aktivní server na rozhraních (Ethernet 192.168.1.100, WiFi 192.168.1.102 i WireGuard 10.39.9.100) a ošetřuje absenci crypto přepínače na Debianu.

• CENTRÁLNÍ VPN BRÁNA NA BOXC (WIREGUARD & OPENVPN): Headless uzel boxC zkonfigurován jako centrální VPN host flotily. Na veřejné bráně 91.139.118.43 byl otevřen WireGuard (port 22222 UDP, rozsah 10.39.9.0/24) s kryptografií ChaCha20-Poly1305 a OpenVPN (port 1194 UDP 10.39.10.0/24 i nouzový TCP fallback 10.39.11.0/24). Vygenerovány certifikáty a profily pro všechny členy flotily.

• OTOP TELEMETRICKÝ MONITOR S OSCILOSKOPEM 50 HZ V PURE C: Monitorovací nástroj btop byl forknut na 'otop' v src/observator/otop. Přímo do vykreslovací smyčky terminálu byl integrován živý osciloskop fázového driftu 50Hz elektrické sítě (49.970–50.030 Hz) a telemetrická matice všech 5 uzlů flotily. Nativní C beacon dispečer 'fleet-beacon' plně nahradil předchozí Python skript.

• RTL-SDR ODEČET MĚŘIČŮ TOPENÍ NA 868.95 MHz: RTL-SDR USB dongle na t520 byl osvobozen z blokování systémovým démonem rngd. Vytvořen autonomní skener 'sdr-heat-scanner' nepřetržitě zachycující pakety Wireless M-Bus (Mode C&T, protokol 104) z poměrových měřičů tepla a ukládající telemetrii do lokálního JSONL archivu ~/src/observator/data/heat_meters.jsonl.

• ODPOJENÍ DÁNSKÉHO VETERÁNA (ZYXEL) & INTEGRACE STB GXBOX: Starý router Zyxel (Danish member) byl po letech neúnavného routování, tichého blikání diod a poctivé služby definitivně odpojen s plnými poctami flotily. Multimediální set-top box gxbox (Tesla TE-300) byl přepojen na gigabitový switch (192.168.1.107) a vytvořeny nástroje 'cast-gxbox' a 'stream-gxbox' pro okamžité UPnP/DLNA streamování.

• NBD 8GB SÍŤOVÝ RAM SWAP Z BAZINY A ZRAM0: Pro eliminaci prodlev mechanického disku při nedostatku operační paměti na t520 byl na bazině vytvořen 8GB tmpfs ramdisk (/mnt/ramdisk/swap_t520.img) a exportován přes nbd-server (port 10809). Na t520 je swap připojen jako /dev/nbd0 s prioritou 100 vedle komprimovaného zram0 (8GB zstd).

• ZÁLOHA 64GB USB DISKU MIREK NA 1TB SEAGATE BAZINY: Z externího disku Mirek (NTFS, 45 GB multimédií a archivu) byla zahájena a zajištěna kompletní bezeztrátová záloha po lokální gigabitové síti na 1TB plotnové úložiště baziny (/mnt/seagate/MIREK_64GB_backup_20261105/).

• ACPI HARDWAROVÝ HOOK PRO T520 (ZTLUMENÍ ZVUKU PŘI ZAVŘENÍ VÍKA): Vyřešena stabilita t520: zakázán pádový S3 spánkový režim při zavření víka displeje a nasazen přímý acpid hardware hook, který při sklopení displeje okamžitě ztlumí všechny ALSA audio kanály a při otevření je plynule odemkne.

• TERMINÁTOR 4-GRID WASD & DEVILSPIE MATICE: Zaveden pořádek do oken terminálu: přesná matice 2x2 ('term4') s přirozenou navigací <Alt>w/s/a/d a nasazen démon Devilspie pro automatické usazování oken napříč celou flotilou.

• ZÁCHRANA VINTAGE KALENDÁŘE OKSOFTWARE 2006: Z archivních ploten Dellu vydolován proprietární kalendář Borland Delphi (.imp), zreverzován formát, napsán převodník 'imp2ics' a vygenerovány standardní RFC 5545 ICS soubory i Wine spouštěč 'vyroci'.

• VYČIŠTĚNÍ ÚLOŽIŠTĚ BOXC PO ZÁLOZE TELEFONU: Odstraněno 143 hudebních duplicit po velkém zálohování a získány 2 GB místa na disku kof17.

----------------------------------------------------------------------
DETAILNÍ CHRONOLOGICKÝ DENÍK FLOTILY (REPOZITÁŘ DNES JOURNAL — TÝDEN W45):
----------------------------------------------------------------------
• 2026-11-02 [1 záznamů z terénu]:
  - [15:22] Inicializováno repo ~/src, zaznamenány stavy/kontexty (.agents, actors.md, stavy.md) a pushnuto do boxC:repos/src.git
• 2026-11-03 [17 záznamů z terénu]:
  - [09:30] Techné budíček: zazněl analogový zvon Western Electric 500 z ~/phone-Alarms, fleet probuzena do úterního rytmu (komunální svoz odpadu v ulicích, 50Hz grid drží kmitočet)
  - [09:50] Stav po řádění veliké okurky z Číny (Xiaomi 22101316G): Syncthing mesh natlačil do boxC:/mnt/kof17 DCIM a data až po okraj — disk visí na pouhých 15.8 MB (100% plno, 870 GB ze 916 GB), zatímco bazina dýchá na /mnt/ssd s 609 GB a t520 drží 179 GB
  - [09:55] Inventura a zřetězení všech inicializovaných .agents souborů flotily pod sebou v ~/src/AGENTS.md (Techné doktrína, samizdatový kompas, manifest a rubriky) a inicializace zrcadleného repozitáře agents.git na boxC i home
  - [09:53] AGENTS manifest sestaven v ~/src/AGENTS.md a zrcadlen repos/agents.git na boxC i home
  - [10:57] Vyčištěno 143 duplicit a incomplete souborů v hudbě (+2.0 GB na boxC:/mnt/kof17)
  - [12:25] Vyřešena rekonstrukce kalendáře ze záloh z Dellu (OKsoftware Svátky a výročí 2006). Zrekonstruován formát Borland Delphi streamu (.imp), napsán převodník ~/bin/imp2ics a exportovány .ics soubory pro Google Calendar i Wine launcher ~/bin/vyroci
  - [12:46] Nakonfigurována navigace AWSD (<Alt>w/a/s/d) pro 4 terminály v Terminatoru (~/bin/term4), nainstalován a aktivován devilspie na celé flotile (t520, bazina, boxC) a uložen detailní snapshot všech otevřených session a logů do dnes.
  - [13:48] Restrukturalizován ~/src/.agents z chybného souboru na čistý adresář, vytvořena operační vrstva actors.sh a commands.log, rozšířen actors.md o propojení na flotilu a uložen roční cíl 2027 CIL_2027_JIHLAVA_DH.md.
  - [13:56] Průzkum eldar.cz: přidán do konspiscény v now a zaznamenán kontext (archiv Jitro kouzelníků, megality, Blažek, YaCy)
  - [17:08] Konzdat Log_26_W45: nasazeny permalinky, závěrečný perex, hlasy autorů ze spekulativních prostředí městské vesnice na http://pešek.com/konzdat
  - [19:37] Nasazen autonomní OSC recorder na bazina (/mnt/ssd/recordings/osc) pro Android Sensors2OSC (porty 9000, 8000, 57120, automatické datované CSV relace)
  - [20:06] Konfigurace a reboot baziny: 8GB RAM disk exportován přes NBD jako prioritní síťový swap pro t520 (řešení swappiness), záložní cíl /mnt/ssd/kof17_backup připraven
  - [20:17] Sepsán a publikován kompletní manuál posledních nástrojů flotily do dnes/README_COMMANDS.md (nbd-swap, backup-kof17, osc-recorder, synergy-fleet, term4)
  - [20:30] Stabilní setup flotily uložen do src/.agents a synchronizován na celou flotilu (t520, bazina, boxC, home na commitu 108348f)
  - [23:28] Configured zram0 (zstd, 7.6GB, prio 100) and tuned vm.swappiness=100, vm.dirty_ratio=10 on t520 to eliminate mechanical HDD swap stalls
  - [22:00] Letraset & Bauer Folio (1957) font family (42 TTF/OTF cuts: Folio BT/T EE, Compacta BT/P EE, Univers LT Std, Plantin Std, Futura BT, Alte Haas Grotesk) installed & cached on bazina and boxC, and mirrored to /mnt/data/fonts/letraset for the entire fleet
  - [23:59] Konzdat Log_26_W45 vysázen s novými fonty Letraset Folio/Compacta (včetně Unicode české diakritiky) a kompletní sítí 36 přispěvatelů a 36 stromů z actors.md; nasazeno na pešek.com/konzdat
• 2026-11-04 [13 záznamů z terénu]:
  - [06:53] Sestavena 24h svodka flotily, ulozena do ~/src/SVODKA_24H_2026-11-04.md a pushnuta do boxC:repos/src.git
  - [07:58] Publikovany recepty: KamilaRecepty.pdf (67 MB) nahrano na boxC do /var/www/html/kamila/, dostupne na https://kamila.pešek.com/KamilaRecepty.pdf
  - [08:16] Opraveno poradi stran v KamilaRecepty.pdf (otoceno z 92..1 na 1..92 bezeztratove pres qpdf), nahrano na boxC: https://kamila.pešek.com/KamilaRecepty.pdf
  - [11:22] Archer LAN migrace: t520 (192.168.1.100), boxC (192.168.1.101), NFS /mnt/data, Synergy KVM a webove sluzby (pešek.com) plne prepojeny a funkcni
  - [12:05] Dokoncena migrace site na TP-Link 192.168.1.0/24: zprovozneny NFS mounty (/mnt/data, /mnt/ssd, /mnt/seagate), Synergy KVM a NBD 8GB ramdisk swap z baziny
  - [12:27] Zprovoznen IEEE 1588 PTP Grandmaster na t520 (/dev/ptp0 Intel 82579LM + linuxptp ptp4l/phc2sys) - odchylka HW hodin site 6 nanosekund
  - [12:58] Refaktoring a nasazení Konzdatu Log_26_W45: redukce na faktický perex z dnes, týdenní konfigurace flotily (W44/W45), Kamiliny recepty a Klášter Karla Brzobohatého
  - [14:48] Export zrekonstruovaného kalendáře (Svátky a výročí 2006) do RFC 5545 iCalendar (.ics) a Google CSV (.csv), nasazeno na https://pešek.com/konzdat/kalendar/
  - [16:36] Vyvinut a nasazen nástroj netjitter (čisté C) a jitter-ping (bash) pro sub-mikrosekundový benchmark jitteru a One-Way Delay přes PTP flotilu
  - [19:30] Inicializován a zrcadlen samostatný repozitář netjitter.git na boxC i home obsahující C benchmark netjitter, bash skript jitter-ping, Makefile a dokumentaci
  - [19:37] Vytvořen veřejný GitHub repozitář K0F/netjitter a synchronizován se všemi remotes (GitHub, boxC, home)
  - [19:48] Android připojen přes USB/Wireless ADB (port 5555), nastaven jako NTP slave na t520 (192.168.1.100), vytvořen nástroj ~/bin/phone-timesync
  - [21:40] Instalace Processing 4.5.6 na bazina přes snap (snapd, classic confinement, desktop launcher)
• 2026-11-05 [48 záznamů z terénu]:
  - [03:39] Refaktoring gram na metodologicky konzistentní toolkit (streamy, stdin/file dispatch, help, --limit fix, dynamické buffery)
  - [08:41] Implementace 36hodinového cyklu v src/metricTime (36-Decan Harmonic Day, Siffre circabidian engine, multi-scale dashboard, test suite)
  - [08:43] Sestavena a publikována 24h svodka flotily (~/src/SVODKA_24H_2026-11-04.md), pushnuto do boxC:repos/src.git
  - [10:07] fork btop to otop with live 50Hz grid drift oscilloscope and fleet telemetry matrix in src/observator/otop
  - [11:02] LogoLili: Traced both FCZ raster logos to clean SVG and created parametric Processing deconstruction sketch
  - [11:48] LogoLili: Reconstructed pure mathematical vector SVGs (Czech flag blue/red, #FAF6EE bg), compiled 6-page color & B&W brand manuals (PDF), and synchronized to boxC:/var/www/html/LogoLili/
  - [12:07] LogoLili: Exported 104x82px header logo variants and dispatched email package with manuals to krystof.pesek@gmail.com
  - [12:41] Identified and synchronized sonoro1234/DWGReverb in src/sc/utils/DWGReverb; built DWGReverb.so with C++17 against SC 3.14
  - [12:58] LogoLili: Regenerated all vector SVGs, 104x82px web PNGs, and 6-page XeLaTeX manuals with lowercase 'functional czech' typography from remake.svg (#11457E / #D7141A / #FAF6EE). Pushed to boxC:repos/LogoLili.git, deployed to /var/www/html/LogoLili/, and emailed package to krystof.pesek@gmail.com.
  - [13:12] Synchronized Evolution account, sources, databases, keyrings, and dconf settings across fleet (bazina, boxC); created ~/bin/sync-evolution
  - [13:28] LogoLili: Updated brand blue to #79ACE4 across all SVG assets, 104x82px PNGs, Go server, Processing sketch, and 6-page XeLaTeX manuals. Pushed to boxC:repos/LogoLili.git, deployed to /var/www/html/LogoLili/, and emailed to krystof.pesek@gmail.com.
  - [13:44] LogoLili: Embodied psychological safety and airy design philosophy for overworked learners (#79ACE4 & #BD6656 on #FAF6EE). Created dedicated printable A4 study worksheet (fcz_poznamkovy_list_a4.pdf) with dot-grid and freedom margin. Pushed to boxC and emailed to krystof.pesek@gmail.com.
  - [13:52] LogoLili: Generated high-resolution brand palette PNG (2400x1350px, fcz_palette.png) showing complete color harmony, exact codes (HEX/RGB/CMYK/Pantone), and pedagogical philosophy. Pushed to boxC and emailed to krystof.pesek@gmail.com.
  - [14:49] Installed and verified Odin programming language across entire fleet (t520, bazina, boxC); completed full KDE Plasma environment installation on bazina; fixed Evolution Google OAuth2 account credentials across fleet
  - [16:42] Fleet Beacon & Otop: added penguin (Chromebook) as 4th node; configured NTP bootstrap and remote telemetry targets
  - [16:54] Bootstrap & Techne: added zsh and /bin/zsh symlink into penguin.sh; made techne seamlessly fall back to af on remote nodes
  - [17:04] Otop Deployment: compiled x86_64 otop on bazina with 4-node fleet matrix; deployed binary to web root and updated ~/bin/otop launcher
  - [17:08] Android (phone-termux) logged into fleet: Syncthing online via 89.24.56.152, SSH/af unified session active on boxC
  - [17:16] Observator Otop & Fleet Beacon: added 5-node support (t520, bazina, boxC, penguin, phone); established HTTP telemetry bridge for Staroměstská field nodes
  - [17:20] OpenVPN server deployed on boxC as fallback to WireGuard (dual UDP/TCP 1194 channels, persistent iptables NAT/forwarding, client profiles in ~/openvpn and ~/Sync/openvpn)
  - [18:01] Penguin (Chromebook field node) offline: vypnutí kvůli vybité baterii (poslední telemetrický beacon v 18:00:12 CET)
  - [18:03] feat(bin): multi-architecture separation arch/{x86_64,aarch64,armv6l,i386} with bin-env PATH loader and arch-dispatcher
  - [19:26] Investigated t520 downtime: isolated hard freeze during S3 resume at 15:00:13 CET triggered by lid close/open suspend; verified t520 recovered at 18:59:15 with active Synergy server
  - [19:38] Configured t520 power and audio behavior: disabled S3 suspend on lid close in xfce4-power-manager and logind; deployed acpid hardware hook to mute all ALSA outputs on lid close and unmute on open
  - [20:06] Redirected af unified session to bazina (Debian/Ryzen/RX 5700 XT) with automatic -c (continue previous session); synced antigravity state, conversations, and ~/bin across fleet
  - [20:13] Fleet alignment: made bazina default session for af; assigned unique identifier and architecture sign across all nodes (boxC, bazina, t520, android, penguin) in bin-env and fleet-id; fully synchronized ~/bin git parity across all active nodes
  - [20:27] Zpracována a do deníku integrována svodka dokumentů (blank.pdf): SOC L1 T-Mobile požadavky, gamedev/creative tech příležitosti (C/SC/Processing pro FAMU/AVU), retro triáda a FCZ paleta (#79ACE4), 4-monitorová geometrie Synergy KVM
  - [20:33] Skipped penguin Chromebook partition resizing for now; fleet cluster operating smoothly with bazina, t520, boxC, and android fully synchronized
  - [20:35] Fleet naming update: adopted crostini as canonical node identifier for Chromebook ([crostini:x86_64]); deployed provision-crostini and synced c55b114 across fleet
  - [20:51] Synergy KVM: zprovozněna dynamická multi-interface detekce (WiFi/Ethernet/VPN) pro celou flotilu; bazina a boxC aktivně připojeni k t520; opraveny screen linky s penguinem
  - [20:52] Aktualizován otop pro registraci všech 5 uzlů flotily (t520, bazina, boxC, penguin, phone) s dynamickou lokální telemetrií, rozšířeným beaconem a nasazením binárky
  - [21:05] boxC VPN Host: zprovozněn centrální WireGuard (10.39.9.0/24) i OpenVPN (10.39.10.0 UDP / 10.39.11.0 TCP); vygenerovány klíče, certifikáty a profily pro všechny členy flotily (t520, bazina, penguin, android)
  - [21:10] Installed uniform Go 1.27.1 across fleet Linux nodes (boxC, bazina, t520)
  - [21:10] Adopted native C beacon dispatcher with Bash fallback in ~/bin/fleet-beacon, eliminating Python dependency across all nodes
  - [21:10] Updated otop sources to adopt crostini node naming and architecture signature badges; rebuilt and deployed arch/x86_64/otop
  - [21:17] SDR odečet topení: uvolněn RTL-SDR dongle z rngd zámku; nasazen nástroj ~/bin/sdr-heat-scanner pro 868.95 MHz Wireless M-Bus odečet indikátorů topení do ~/src/observator/data/heat_meters.jsonl
  - [21:28] Synergy KVM ověření: restart a znovupřipojení ověřeno, t520, bazina i boxC aktivní a spojení ESTAB; penguin integrován do synergy-fleet
  - [21:38] TESLA set-top box: t520 propojeno se Zyxel WiFi (10.0.0.1/24), ověřena dostupnost TESLA TE-300 (10.0.0.11); streamování připraveno přes ~/bin/cast-tesla (UPnP/DLNA)
  - [23:07] gxbox připojena do flotily: Zyxel definitivně odpojen, gxbox nalezena na 192.168.1.107; vytvořeny CLI nástroje ~/bin/cast-gxbox a ~/bin/stream-gxbox s automatickou detekcí DMR
  - [23:07] Čest veteránovi: ZyXEL (Danish member) po letech neúnavného routování, tichého blikání diod a spolehlivé služby definitivně odpojen s plnými poctami flotily.
  - [23:27] Konzdat W45 synchronizován: přidáno sezení LogoLili za kuřecí řízek, Xerox přílohy OBR 9-12, Web 1.0 reakce čtenářů s captchou a automatický post-commit hook
  - [23:29] Test automatického propojení dnes a Konzdatu přes git hook
  - [23:32] Ověření řetězu dnes -> git commit -> post-commit hook -> samizdat build -> boxC deploy
  - [23:35] Test automatického řetězce dnes -> Konzdat po čisté synchronizaci repositáře
  - [23:46] Fyzické plátno flotily: zachycení obrazovek přes scrot, sesazení dle geometrie stolu v fleet-canvas, uložení do ~/.agents napříč flotilou a publikace na web
  - [20:14] Synchronized ~/bin (668295e) and otop (5ad1f75, 5-node matrix + battery telemetry) across bazina, t520, and boxC; enabled fleet-beacon.service on all nodes
  - [22:03] Compiled, deployed, and verified otop + native C fleet-beacon across all 5 fleet targets (t520, bazina, boxC, crostini/penguin, android) with make deploy & make test
  - [22:09] Fix GPU rendering and restore window decorations on bazina: installed kwin-x11, restored VT2 Xorg session, configured Breeze decorations
• 2026-11-06 [19 záznamů z terénu]:
  - [00:03] android-cast & cast-tesla android live/latest/watch screencast modes deployed across bazina, t520, boxC, and android (192.168.1.103) with Termux android-tools
  - [01:20] Recreate Functional Czech brand manuals (color & B&W) from new line-art vector model (author: Kof)
  - [01:25] Terénní mise Staroměstské náměstí & sjednocení archivů: kof17 odlehčen v 1. fázi na 16 GB volného místa, běží odsun 2K balíku AsTheCrowFlies (8.2 GB) a záloha USB /mnt/mirek; opraveny staré 10.0.0.14 git remote a /etc/hosts na bazině; vytvořen /mnt/ssd/archive -> /mnt/ssd/kof17_backup
  - [01:28] Odečet radiátorů 868.95MHz: nasazen sdr-heat-daemon a CLI nástroj ~/bin/heat; ověřen příjem z Qundis indikátorů v domě, SQLite archivace a OSC pro SuperCollider
  - [02:06] Cloned, ported, and compiled last 14 projects from t520 to bazina (rtl_sdr-heat_wmbus_parser/heat_graph, metricTime/dh+dh36, gram+dada, netjitter, player/mpdplayer, chessmaster0thEdition, observator/otop+grid50_pll, sc/DWGReverb.so, mocp, processing.h/pde2c+pdeide+sketch, palStreamer, gestureConductor, pijockey-sound, Shem)
  - [02:31] Unified SuperCollider (sclang, scsynth, PipeWire-JACK, DWGReverb.so, XYScope.so, NetProxy, scvim, KOLEKTIV startup.scd) across t520, bazina, boxC, and crostini (setup-sc-node + sc-crostini.tar.gz)
  - [03:32] Záloha Mirek 64GB USB dokončena a 100% ověřena (45 GB, 21961 souborů na bazina:/mnt/seagate/MIREK_64GB_backup_20261105/), disk bezpečně odpojen
  - [04:56] Přesun souboru Vasulka synchro.mov (23 GB) na bazina SSD dokončen a ověřen, volné místo na boxC:/mnt/kof17 vzrostlo na 47 GB
  - [05:45] Cíl uvolnění 50+ GB na kof17 splněn: kof17 má nyní 53 GB volného místa (uvolněno 51.8 GB celkem)
  - [10:24] OpenVPN Fleet Mesh: zprovozněno propojení t520 a bazina na centrální OpenVPN boxC (10.39.10.x); vyřešen konflikt Archer DMZ vs OpenVPN; přidány aliasy boxc.vpn, t520.vpn, bazina.vpn
  - [10:24] Tesla TE-300: dokončen technický manuál doc/TESLA_TE300_GXBOX.md (Alma 2820, čipset ALi M3821, teletext, raw TS demux, UART, servisní kódy) a rozšířen gxbox-cli o UPnP RenderingControl hlasitost/mute
  - [10:24] Chromebook Liberation: vytvořen plán přechodu z restriktivního ChromeOS/Crostini na nativní Debian GNU/Linux (MrChromebox UEFI, Intel SOF audio, keyd)
  - [12:20] IndieAuth.com endpoints and OpenPGP keyring deployed on boxC (pešek.com) with full diacritics support, PGP keys for all 11 family members, and pgp-mail RFC 3156 signer
  - [16:53] Gitea local repository integration on boxC: 75 bare repos migrated to /mnt/kof17 (liberated 1.6GB on root SD card), adopted in Gitea under user kof, symlinks preserved with safe.directory for seamless fleet git push/pull, local Nginx proxy on http://boxc.vpn / http://10.39.10.1 and HTTPS on https://git.xn--peek-h6a.com
  - [18:00] Restored 50Hz continental grid telemetry in otop: resolved Fraunhofer 404 with live netzfrequenz stream, offline Markov synthesis, and otop REF fallback
  - [22:22] Cleaned up stale/disconnected CUPS printer queues across fleet (purged dead 10.0.0.15 queues on t520/boxC and duplicate USB queue on bazina)
  - [22:55] Samizdat typesetting fix: restored IBM Plex Mono and eliminated parbox page overflows; synchronized across bazina and t520
  - [23:36] Tisk Samizdatu W45: opravená sazba (12 stran, IBM Plex Mono, bez přetékání) odeslána na tiskárnu Brother DCP-J4120DW
  - [23:48] Vyčištěny staré tiskové úlohy, obnovena nativní CUPS fronta DCPJ4120DW s Brother 32-bit filtrem a odeslán tisk Samizdatu W45
• 2026-11-07 [10 záznamů z terénu]:
  - [00:26] Made clip-sanitizer fleet-wide: compiled clipnotify on bazina and boxC, hardened clip-sanitizer.sh with X11 wait loop, enabled and started persistent systemd user services on t520, bazina, and boxC with reboot persistence (WantedBy=default.target + Linger=yes)
  - [02:13] Vysazeni 11 samostatnych redakcnich clanku v Konzdatu: sazba do bloku, program vlna, historicke slitky, rekonstrukce kucharky v Pascalu s recepty Kamily
  - [05:05] Archeologie kuchařky: objeven původní Delphi program KUCHARKA.EXE a 510 záznamů JIDLA-bohnice.TXT z let 1998-2021, zrekonstruován modul vaření podle surovin v Free Pascalu (kucharka.pas)
  - [05:27] Publikovan 12. redakcni clanek: Sonifikace po ranu - akusticka telemetrie probouzeni site a mesta v SuperCollideru (5 formatu, 600 DPI PDF, nasazeno na boxC)
  - [05:44] Vektorizace a geometrická dekonstrukce nového loga functional czech z WhatsApp (05:07): lowercase f+c+z v azurové #32AEE3 a korálové #FD5F54, upraven Processing sketch LogoLiliDeconstruct.pde, přegenerovány PDF manuály XeLaTeXem a nasazen interaktivní web na boxC (https://10.0.0.14/logolili/)
  - [08:49] Příprava Synergy/KVM klienta pro Android (Input Leaf & Deskflow): APK nahrány do telefonu i na boxC, synergys nakonfigurován pro obrazovku android (pod t520)
  - [09:33] Zavedena redakční doktrína pro všechny články: povinný autorský podpis --τέχνη & kof na konci
  - [09:59] Nalezen Processing sketch MarkovSpeech.pde (One-Button Presidential Speech) a sepsán článek XIII o Markovových řetězcích, vnímání legrace v roce 2014 a prázdnotě pravděpodobnostních map bez obsahu
  - [10:36] Sepsán a vysázen článek XIV: 900 smluv jedním klikem 148 dodavatelům (analýza IAB TCF, dark patterns, rozsudek CJEU C-604/22 a chystané regulace GPC)
  - [11:04] Všech 14 redakčních článků integrováno do připravovaného čísla Konzdatu Log_26_W46 (W46), vysázeno ve všech 5 formátech a nasazeno na boxC

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W45

> Kompletní soubor čtrnácti samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT I] NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*

![Obr. 1: Znak Kritického inženýrství – ochrana sémantické suverenity proti neviditelné syntetické manipulaci.](../../assets/ce_logo_mono.png)
*Obr. 1: Znak Kritického inženýrství – ochrana sémantické suverenity proti neviditelné syntetické manipulaci.*

V posledních měsících jsme svědky tiché, ale zásadní strukturální proměny digitálního písma. Běžný uživatel, novinář či programátor stále vnímá text jako prostou a čitelnou sekvenci viditelných glyfů – písmen, číslic a interpunkčních znamének. Pod tímto zdánlivě klidným povrchem se však rozprostírá rozsáhlé a nebezpečné spektrum tzv. neviditelných znaků standardu Unicode. Původně vznikly s bohulibým záměrem: měly řešit jemnou mikrotypografii, vícejazyčnou sazbu arabského či indického písma nebo řízení dvousměrného toku textu. Dnes se však staly primárním nástrojem pro neviditelnou steganografii, skryté sledování původu textu a utajenou komunikaci mezi autonomními boty za zády člověka.

**Anatomie neviditelného spektra Unicode**
Standard Unicode definuje celou řadu znaků, které při běžném vykreslení nezabírají žádnou šířku nebo dokonale napodobují běžnou mezeru:
\begin{itemize**
- **ZWSP (U+200B, Zero Width Space):** Nulová mezera (UTF-8 bajty `0xE2 0x80 0x8B**). Slouží jako neviditelný oddělovač slov.
- **ZWNJ (U+200C, Zero Width Non-Joiner):** Zabraňuje slití ligatur (`0xE2 0x80 0x8C**).
- **ZWJ (U+200D, Zero Width Joiner):** Vynucuje spojení glyfů (`0xE2 0x80 0x8D**), masivně zneužívaný u složených emoji.
- **WJ (U+2060, Word Joiner):** Zabraňuje zalomení řádku v daném bodě bez jakékoli viditelné mezery.
- **BOM / ZWNBSP (U+FEFF):** Byte Order Mark, v textu fungující jako neviditelná nezlomitelná mezera nulové šířky (`0xEF 0xBB 0xBF**).
- **NBSP (U+00A0):** Nezlomitelná mezera (`0xC2 0xA0**), která má viditelnou šířku, ale jiný bajtový kód než ASCII mezera (`0x20**).
- **Tag Characters (Plane 14, U+E0001–U+E007F):** Sada 128 neviditelných řídicích znaků zrcadlících celou ASCII tabulku.
- **Bidi Overrides (RLO U+202E, LRO U+202D):** Řídicí znaky pro změnu směru toku textu zleva doprava a zprava doleva.
\end{itemize**

**Steno-komunikace a skryté kanály syntetických agentů**
Propojením těchto neviditelných entit vznikají tzv. covert channels (skryté komunikační kanály). Dva autonomní softwaroví boti si mohou vyměňovat binární data přímo v těle veřejného tweetu, git commitu, komentáře na sociální síti nebo e-mailu. Stačí prostá binární modulace: ZWSP představuje logickou nulu a ZWNJ logickou jedničku. Do zdánlivě nevinné věty o počasí tak lze bez vědomí lidského čtenáře vložit zašifrovaný hash, exfiltrovaný privátní klíč nebo instrukci pro koordinovaný útok botnetu. Při použití čtyřstavové modulace (ZWSP, ZWNJ, ZWJ, BOM) lze na jediný neviditelný znak zakódovat rovnou dva bity informace.

Korporátní laboratoře vyvíjející velké jazykové modely (LLM) tuto techniku cynicky adoptovaly pro tzv. *LLM watermarking**. Každý odstavec textu vygenerovaný komerční neuronovou sítí je nepozorovaně proložen matematicky spočítaným vzorcem nulových mezer. Tento digitální cejch slouží korporacím k detekci syntetického obsahu a sledování jeho šíření po síti, aniž by uživatel tušil, že přenáší skrytý tracker. Stejně tak útočníci používají nulové mezery k rozbíjení detekčních regexů (např. řetězec `s\textbackslash{**u200be\textbackslash{**u200bl\textbackslash{**u200be\textbackslash{**u200bc\textbackslash{**u200bt** projde přes bezpečnostní filtr hledající SQL injection, ale cílový interpret jej po normalizaci vyhodnotí jako platný příkaz).

**Kataklyzma pro kompilátory a lexikální analyzátory**
Počítačové překladače, linkery a systémové shelly jsou striktně deterministické automaty stavěné na čisté ASCII nebo striktně specifikované UTF-8 gramatice. Když se neviditelný znak dostane do zdrojového kódu přes schránku (clipboard) při kopírování z webového prohlížeče, nastává totální kolaps lexikální analýzy:
\begin{itemize**
- **GCC a Clang v C/C++:** Kompilátor narazí na neočekávaný bajt a vygeneruje kryptickou chybu: `error: stray '\textbackslash{**302' in program**. Číslo 302 je osmičkový zápis hexadecimálního bajtu `0xC2**, což je první polovina dvoubajtové sekvence pro nezlomitelnou mezeru NBSP (`0xC2 0xA0**). Vývojář vidí na obrazovce naprosto bezchybný kód s mezerami, ale překladač jej odmítá zpracovat.
- **Python a whitespace sémantika:** Python definuje blokovou strukturu programu pomocí odsazení řádků. Pokud se mezi standardní mezery (`0x20**) vloudí nezlomitelná mezera (`0xC2 0xA0**) nebo ZWSP, interpret selže s chybou `IndentationError: unindent does not match any outer indentation level** nebo `SyntaxError: invalid non-printable character U+200B**. Hledání takové chyby v rozsáhlém skriptu představuje hodiny marné frustrace.
- **POSIX Shell a globbing:** V bashi způsobí neviditelný znak rozpad proměnných. Příkaz `[\ "\$a"\ =\ "b"\ ]** selže, protože skrytý znak způsobí neshodu řetězců. Znak ZWSP na konci shebangu (`\#!/bin/bash\textbackslash{**u200b**) způsobí, že jádro Linuxu ohlásí: `no such file or directory**, protože hledá binárku `bash** s neviditelným ocáskem.
- **Zranitelnost Trojan Source (CVE-2021-42574):** Zneužitím znaků pro změnu směru toku textu (RLO/LRO) lze v textovém editoru opticky prohodit pořadí tokenů. Kód, který se lidskému recenzentovi jeví jako bezpečný komentář, je kompilátorem přeložen jako kritická bezpečnostní zadní vrátka.
\end{itemize**

**Etická podlost a zrada principu WYSIWYG**
Proč musíme tuto techniku označit za ze své podstaty *podlou**? Písmo je nejstarší společenskou smlouvou lidstva. Po tisíciletí platil základní etický axiom: *Co vidíš, to čteš**. Princip WYSIWYG (What You See Is What You Get) není jen sloganem prvních grafických textových procesorů Xerox PARC, ale fundamentálním pilířem kognitivní důvěry mezi člověkem, textem a strojem.

Použití neviditelných znaků zakládá hlubokou mocenskou asymetrii. Autonomní algoritmy, dohledové platformy a korporátní monopoly vidí a manipulují celou skrytou dimenzi dat, zatímco lidský operátor zůstává záměrně slepý a bezbranný. Je to digitální obdoba neviditelného inkoustu tajné policie, zákeřná forma sémantického znečištění společného prostoru.

Obrana samizdatu je proto jednoznačná a radikální: musíme odmítnout tichou infiltraci. Náš démon `clip-sanitizer**, nasazený napříč celou flotilou, zachytává schránku X11 a nemilosrdně čistí veškeré neviditelné paznaky. Text musí zůstat poctivý, transparentní a lidský.

--τέχνη & kof
---

### [TRAKTÁT II] STUDENTSKÉ ULICE, BITVA O VEŘEJNOPRÁVNÍ VYSÍLAČE A SITUAČNÍ KOMEDIE NEDĚLNÍ OBRAZOVKY
> *Kavčí hory a Národní třída v listopadu 2026, paměť let 1968 a 1989, setrvačnost aparátu ANO a televizní rituál u rodičů*

![Obr. 2: Noční ulice Prahy v odlesku tramvajových kolejí – prostor občanského odporu a střetu generací.](../../assets/plate_w45_06_malostranske_noc.png)
*Obr. 2: Noční ulice Prahy v odlesku tramvajových kolejí – prostor občanského odporu a střetu generací.*

Listopadový vzduch nad Prahou je ostrý, vlhký a nese v sobě povědomou vůni dýmovnic, parafínu ze svíček a lidského odhodlání. Na Národní třídě, pod podloubím Kaňkova paláce a ve strmém stoupání z Podolí na Kavčí hory se v těchto dnech shromažďují tisíce studentů, pedagogů a občanů. V rukou drží narychlo vyrobené transparenty z vlnité lepenky od banánů, na nichž tlustý černý fix hlásá: *„Vysílače patří všem, ne holdingu!“**, *„Koncesionáři nejsou poddaní!“** a *„Ruce pryč od Kavčích hor!“**. Ostrý svist kovových píšťalek a rytmický cinkot svazků klíčů se odrážejí od chladných fasád činžovních domů.

**Fronta odporu: Kdo všechno stojí v ulicích**
Pokus o politické ovládnutí Rady České televize a Rady Českého rozhlasu ze strany populistické a oligarchické moci vyvolal reakci, která překvapila i samotné strůjce mediálního převratu. Do ulic nevyšla jen hrstka aktivistů, ale ucelená fronta kulturní a akademické obce:
\begin{itemize**
- **Studentské hnutí a akademické senáty:** Spolek *Díky, že můžem**, Studentská komora Rady vysokých škol (SK RVŠ), stávkové výbory a iniciativy z Divadelní fakulty AMU (DAMU), Filmové a televizní fakulty AMU (FAMU), Fakulty sociálních věd (FSV UK) a Filozofické fakulty UK. Přidaly se také umělecké akademie UMPRUM a AVU i zástupci středoškolských sněmů.
- **Profesní a novinářské cechy:** Syndikát novinářů ČR, Český filmový a televizní svaz FITES, Asociace nezávislých producentů a reportéři odmítající normalizační poslušnost.
- **Občanská společnost a nezávislá kultura:** Hnutí Milion chvilek pro demokracii, pražská nezávislá divadla a kulturní fóra (Studio Hrdinů, Divadlo Archa, Dejvické divadlo, Punctum Krásovka).
\end{itemize**

**Historická paměť: Duchové Vinohradské '68 a Kavčích hor '89**
Český národ má v genech hluboce zakódovanou pravdu: každý boj o svobodu a nezávislost v této zemi vždy začíná a končí bitvou o vysílače. V srpnu 1968 na Vinohradské třídě 12 neváhali neozbrojení občané stavět barikády z převrácených tramvají, autobusů a vlastních těl proti sovětským okupačním tankům T-55. Z rozhlasového éteru se tehdy za ohlušujícího praskotu kulek provrtávajících omítku budovy ozývalo nesmrtelné poselství: *„Jsme s vámi, buďte s námi! Svobodu si vzít nedáme!“**.

O jednadvacet let později, v mrazivém listopadu 1989, to byli právě studioví technici a vzbouření redaktoři Československé televize na Kavčích horách, kteří vypověděli poslušnost komunistickému aparátu. Odmítli vysílat cenzurované lži ÚV KSČ a pustili do celostátního vysílání autentické záběry ze surového zmlácení studentů na Národní třídě. V momentě, kdy totalitní moc ztratila kontrolu nad televizní obrazovkou, se režim zhroutil jako domeček z karet.

**Setrvačnost 20. století a hlad po voličstvu ANO**
Proč se politická oligarchie v čele s hnutím ANO a jeho satelity tak zoufale snaží podmanit si veřejnoprávní média? Odpověď leží v hluboké mentální setrvačnosti 20. století. Političtí stratégové, marketéři a post-normalizační apparátčíci jsou myšlenkově uvězněni v éře televizního monopolu. Věří iluzi, že kdo ovládá hlavní zprávy v 19:00 na ČT1 a Události, komentáře, ten automaticky drží moc nad celým státem.

Televizní obrazovka je pro ně kritickým kanálem k ovládání jejich jádrového voličstva – starších generací a seniorů, pro které zůstává televizor ústředním oltářem obývacího pokoje a jediným garantem „oficiální pravdy“. Snaha o politické dosazení poslušných radních do mediálních rad není ničím jiným než pokusem monopolizovat tento mentální prostor pro volební zisk.

**Totální imunita mladé generace a konec linearity**
Tento mocenský plán má však fatální trhlinu: mladá generace pod třicet let lineární televizní vysílání vůbec nesleduje. Mladí lidé se stali vůči tradičním televizním manipulacím absolutně imunní. Jejich mediální ekologie je decentralizovaná, asynchronní a síťová – skládá se z podcastů, YouTube kanálů, šifrovaného Telegramu, Discordových serverů, fanzinů a malých webů. Pokoušet se ovládnout společnost v roce 2026 skrze ovládnutí televizních Kavčích hor je stejně tragikomické jako pokoušet se kontrolovat národní komunikaci obsazením stanic s poštovními holuby v době satelitního internetu.

**Situační komedie: Nedělní sledování TV u rodičů**
Z tohoto civilizačního zlomu vyvěrá nepřekonatelná situační komedie nedělních rodinných návštěv. Přijedete na návštěvu k rodičům. Byt voní poctivým hovězím vývarem, pečeným kuřetem a kávou podávanou ve skle s plastovým podšálkem. Na stole leží bábovka – a v rohu obývacího pokoje nepřetržitě burácí obrovská plochá obrazovka jako třetí, autoritativní a věčně mrzutý člen rodiny.

Dálkový ovladač je pro jistotu stále pečlivě zataven v igelitovém sáčku, aby se nezamastil a neošoupala se tlačítka. Hlasitost je vytočena na stupeň 38. Na obrazovce rotuje nekonečná politická debata, dramatické znělky s basovým duněním a svítivě žlutá lišta hlásající „MIMOŘÁDNÁ ZPRÁVA: ZDRAŽENÍ MÁSLA“.

Pokusíte se tátovi říct, co se děje v dílně na Žižkově, ale on vás rázně utne s rukou vytrčenou k obrazovce: *„Pst! Počkej chvíli, teď mluví premiér! Musíme vědět, co nám dají!“**. Sedíte tam se starým ThinkPadem na kolenou nebo rozečtenou knihou a tiše pozorujete tu propast dvou světů. Dva světy, které dělí třicet let svobody, ale spojuje je jeden obývák a nezlomná láska k rodičům, kterým člověk odpustí i ten igelitem obalený televizní hypnotizér.

--τέχνη & kof
---

### [TRAKTÁT III] MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA
> *Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)*

![Obr. 3: Vektorové logo The Critical Engineering Working Group (Berlin).](../../assets/ce_logo_mono.png)
*Obr. 3: Vektorové logo The Critical Engineering Working Group (Berlin).*

V říjnu roku 2011 zformulovala trojice mezinárodních inženýrů, umělců a hackerů v berlínské dělnické čtvrti Neukölln dokument, který se stal formativní doktrínou pro celou generaci tvůrců odmítajících přijímat technologie jako pasivní, poslušní spotřebitelé. Julian Oliver, Gordan Savičić a Danja Vasiliev založili The Critical Engineering Working Group a vyhlásili manifest, jehož platnost s nástupem korporátní umělé inteligence a všudypřítomného dohledu exponenciálně roste.

Přinášíme kompletní, autorizovaný překlad všech jedenácti bodů této nezlomné inženýrské charty:

**MANIFEST KRITICKÉHO INŽENÝRSTVÍ**
\begin{enumerate**
\setcounter{enumi**{-1**
- **Kritický inženýr považuje Inženýrství za nejvlivnější jazyk naší doby,** který formuje způsob, jakým se pohybujeme, komunikujeme a myslíme. Úkolem Kritického inženýra je tento jazyk zkoumat a využívat, a odhalovat tak jeho vliv.
- **Kritický inženýr považuje jakoukoli technologii, na níž jsme závislí, za výzvu i hrozbu.** Čím větší je závislost na technologii, tím větší je nutnost zkoumat a odhalovat její vnitřní mechanismy, bez ohledu na vlastnická práva či právní omezení.
- **Kritický inženýr zvyšuje povědomí o tom,** že s každým technologickým pokrokem je zpochybňována naše techno-politická gramotnost.
- **Kritický inženýr dekonstruuje a vyvolává podezřívavost vůči bohatým uživatelským rozhraním** (rich user experiences).
- **Kritický inženýr nahlíží za „úžas z realizace“** (awe of implementation), aby identifikoval metody vlivu a jejich konkrétní dopady.
- **Kritický inženýr si uvědomuje, že každé inženýrské dílo přetváří svého uživatele** úměrně tomu, jak moc je na něm uživatel závislý.
- **Kritický inženýr rozšiřuje pojem „stroj“,** aby obsáhl vzájemné vztahy zahrnující zařízení, těla, agenty, síly a sítě.
- **Kritický inženýr sleduje prostor mezi výrobou a spotřebou technologie.** Rychlým reagováním na změny v tomto prostoru odhaluje momenty nerovnováhy a klamu.
- **Kritický inženýr čerpá z historie umění, architektury, aktivismu, filozofie a vynálezectví,** kde nachází příkladná díla Kritického inženýrství. Strategie a myšlenky z těchto oborů přejímá a nově nasazuje.
- **Kritický inženýr si všímá, že psaný kód proniká do sociální a psychologické sféry,** kde reguluje chování mezi lidmi a stroji. Snahou je rekonstruovat tato omezení skrze digitální exkavaci.
- **Kritický inženýr považuje exploit (zranitelnost) za nejžádoucnější formu odhalení pravdy.**
\end{enumerate**

**Poslání Studia Weise7 a střety se státní mocí**
Fyzickou základnou hnutí se stalo Studio Weise7 na adrese Weisestraße 7 v Berlíně. Studio vzniklo jako nezávislý prostor fungující na pomezí hardwarové dílny, výzkumné laboratoře a otevřeného fóra. Jeho posláním bylo a je demystifikovat síťovou infrastrukturu – brát telekomunikační hardware, proprietární protokoly a proprietární čipy a rozebírat je v otevřených kurzech (Networkshop, UNIX CLI, Othernet) přímo před zraky veřejnosti.

Činnost skupiny se však záhy ocitla v hledáčku státních orgánů. Nejznámější incident proběhl na festivalu **Transmediale 2014** v berlínském Haus der Kulturen der Welt. Julian Oliver a Danja Vasiliev zde vystavili intervenci *PRISM: The Beacon Frame** (též známou jako PRISM: Tower). Šlo o funkční mobilní GSM odposlechovou buňku, postavenou na open-source softwaru a SDR rádiu, demonstrující techniky plošného šmírování NSA. Instalace zachycovala signály telefonů v sále a rozesílala návštěvníkům automatické SMS zprávy s varováním o zranitelnosti jejich přístrojů.

Vedení festivalu a technický dozor propadli panice. Kvůli stížnostem diváků pohrozili umělcům, že pokud okamžitě nevypnou napájení, nahlásí je německé federální kriminální policii (**BKA**). Vzhledem k tomu, že německé zákony trestají neoprávněné zachycení rádiového provozu několikaletým vězením a organizátoři odmítli poskytnout právní ochranu, muselo být dílo umlčeno.

Podobný rozruch vzbudil dřívější projekt *Newstweek** (cena Golden Nica na festivalu Prix Ars Electronica) – zařízení maskované jako běžná elektrická rozdvojka do zdi v kavárnách, které nepozorovaně provádělo man-in-the-middle útok na Wi-Fi a v reálném čase přepisovalo novinové titulky na obrazovkách hostů, či *The Transparency Grenade** – funkční odposlechová a útočná platforma uzavřená v průhledném pouzdře sovětského ručního granátu F1.

**Poslední intervence a vývoj (2021–2026)**
I po formálním uzavření desetiletého cyklu pracovní skupiny (2011–2021) zůstávají autoři v první linii technologického odporu:
\begin{itemize**
- **Science is Poetry (Julian Oliver, 2026):** Nejnovější softwarová past nasazená na webu. Využívá procedurální generátory k lapení agresivních web crawlerů a AI harvesterů korporací do nekonečného, rekurzivního labyrintu nonsensových básní a falešných sémantických struktur, čímž vyčerpává jejich servery.
- **WannaScry! (Danja Vasiliev, 2023/2026):** Intervence simulující kompromitaci videokonferenčních platforem. Demonstruje, jak strojové vidění tajně extrahuje nálady, mikrovýrazy a biometrické ukazatele účastníků firemních porad.
- **Professorship na Merz Akademie (2025/2026):** Danja Vasiliev byl jmenován profesorem nových médií na Merz Akademie ve Stuttgartu, čímž se doktrína Critical Engineering stává pevnou součástí akademického vzdělávání nové generace.
- **Phase Shift (Studio Weise7, 2023):** Rotující mechanická soustava antén měřící prostorové vyzařování a paprskové formování (beamforming) 5G vysílačů v Neuköllnu.
\end{itemize**

--τέχνη & kof
---

### [TRAKTÁT IV] ZPRÁVA Z ELDARU: CO KUTÍ KLOKÁNEK A JEDENÁCTÝ ROK NEBEZPEČNÉ KNIHY
> *Kamera pro film Voda pro život ve Viole, Politika rozkladu na ČT a finální aktualizace Nebezpečné knihy Shaddacka a Klokánka*

![Obr. 4: Otevřená samizdatová kniha – paměť digitálního disentu a technologické subverze.](../../assets/plate_w45_07_kniha_samizdat.png)
*Obr. 4: Otevřená samizdatová kniha – paměť digitálního disentu a technologické subverze.*

Server `eldar.cz** funguje v českém internetovém prostoru jako nezlomný maják už od konce devadesátých let. V době, kdy korporátní sítě polykají osobní weby a nutí uživatele do sterilních šablon, zůstává Eldar svobodným archivem indimédií, filmů, orální historie, filosofie a partyzánského disentu. Nahlédli jsme do digitální dílny jeho správce Jakuba „Klokánka“ Goldmanna (filmového dokumentaristy, fotografa a pedagoga FAMU Honzy Šípka), abychom zjistili, na čem v těchto podzimních dnech pracuje.

**Co Klokánek právě kutí v terénu**
Klokánkův tvůrčí rozptyl propojuje precizní vědecký dokument s citlivým lidským vhledem a angažovanou investigativou:
\begin{itemize**
- **Voda pro život (Světová premiéra v Divadle Viola, říjen 2026):** Režisérka Martina Spurná dokončila ve spolupráci s Akademií věd ČR rozsáhlý třídílný populárně vědecký cyklus (*Pitná voda**, *Znečištění vody** a *Voda v krajině**). Honza Šípek stál za kamerou celého projektu. Výsledkem je vizuálně poctivá freska shrnující mnohaleté výzkumy českých hydrologů, pedologů a hydrobiologů – od hlubinných vrtů přes lesní rašeliniště až po analytické laboratoře.
- **Nedej se: Politika rozkladu (Česká televize, 2026):** Investigativní dokumentární snímek z cyklu Nedej se (režie Vojta Koštíř, kamera Honza Šípek). Film bez příkras zmapoval systematickou likvidaci záchranných programů péče o přírodu a vzácné biotopy, paralyzování národních parků a škrcení ekologické výchovy pod současným politickým vedením resortu.
- **Černobílý film pro knihu Saši Uhlové:** V pražské literární kavárně Kafe nůžky papír byla uvedena kniha investigativní novinářky Saši Uhlové *„V pasti české pomoci: Ukrajinci mezi solidaritou, odmítáním a selháním státu“**. Klokánek doprovodil knihu souborem reportážních fotografií exponovaných postaru na klasický černobílý kinofilm s poctivou zrnitostí.
- **Dumaj, jak tam budeš žít (ČT2):** Dokumentární trojportrét režiséra Jakuba Fišera s Klokánkovou kamerou, který s mimořádnou citlivostí sleduje osudy a vnitřní zrání ukrajinských dospívajících uprchlíků žijících v Brně.
\end{itemize**

**Stav Nebezpečné knihy v nakladatelství Dokořán**
Největší legendou obestřený projekt serveru Eldar je bezpochyby *Nebezpečná kniha – umění digitální války**. Tuto monumentální příručku připravují Shaddack (legendární encyklopedista, chemik a hardwarový hacker z Křemencárny) a Klokánek pro prestižní nakladatelství Dokořán.

Na webové stránce `eldar.cz/kniha** svítí lakonická, ale odzbrojující odpověď na věčnou otázku čtenářů:
\begin{quote**
*„KDY UŽ KONEČNĚ VYJDE? Děláme na tom jedenáctý rok. Máme napsáno. Editujeme a updatujeme.“**
\end{quote**

Kniha je zamýšlena jako nekompromisní „průvodce praktického paranoika po vlastním soukromí“. Mapuje stopy, které moderní člověk zanechává od kapes s chytrým telefonem a platebními kartami přes fyzickou architekturu PC až po sociální grafy nad sítí, algoritmy Facebooku a sledovací mašinérii tajných služeb odhalené Edwardem Snowdenem.

Dobrou zprávou pro netrpělivou komunitu je fakt, že z knihy začaly do veřejného prostoru unikat první ucelené kapitoly. V kulturním čtrnáctideníku **A2 (číslo 9/2026)** vyšla Klokánkova esej *Podzemní knihovna knihoven**, detailně rozebírající fenomén stínové undergroundové digitální knihovny Anna's Archive, která zachraňuje světové literární dědictví před korporátními paywally. Současně v Deníku Alarm vyšel rozsáhlý text *Svobodný Mastodon ve svobodném Fediversu**.

Nebezpečná kniha tak po jedenácti letech zrání vstupuje do cílové rovinky. V době, kdy se internet mění v korporátní oplocenou past, bude její vydání pro český samizdat zásadní událostí.

--τέχνη & kof
---

### [TRAKTÁT V] PÁD BURZY V NEW YORKU: ŽIVÝ PŘENOS WALL STREET A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“
> *Krvavá čísla na NYSE po prohře Donalda Trumpa, kaskádový výprodej komodit a nezlomná realita lidské práce*

![Obr. 5: Elektrická transformační stanice – skutečná fyzická infrastruktura oproti finančním iluzím Wall Street.](../../assets/plate_04_substation_grid.png)
*Obr. 5: Elektrická transformační stanice – skutečná fyzická infrastruktura oproti finančním iluzím Wall Street.*

V přímém televizním a internetovém přenosu z Manhattanu sledoval svět v těchto dnech fascinující podívanou. Jakmile renomované zpravodajské agentury potvrdily volební porážku Donalda Trumpa, masivní obrazovky na parketu Newyorské burzy cenných papírů (NYSE) a burzy NASDAQ se zbarvily do ruda. Algoritmické vysokofrekvenční obchodní systémy (HFT) zareagovaly v řádu milisekund a spustily kaskádový výprodej akciových futures.

Během několika hodin se z globálních indexů S\&P 500 a Dow Jones vypařily stovky miliard dolarů nominální hodnoty. Globální televizní stanice okamžitě spustily panické vysílání: analytici ve střižených oblecích s vytřeštěnýma očima předpovídají zdražení ropy Brent, propad dolaru, skokové zdražení polovodičů, kolaps dodavatelských řetězců a zdražení základních potravin na celém světě.

**Anatomie spekulativního šílenství**
Z pozice naší samizdatové dílny na pražském Žižkově sledujeme tento burzovní cirkus s klidným pobavením. Naše diagnóza je prostá a neměnná: *Spekulanti budou spekulovat.**

Moderní finanční trhy už nemají prakticky nic společného s reálnou ekonomikou, výrobou zboží ani lidskou prací. Staly se gigantickým globálním kasinem, v němž automatizované neuronové sítě a hedgové fondy obchodují deriváty postavené na jiných derivátech, sázky na nálady na sociálních sítích a vteřinové výkyvy volatility. Když spekulativní bublina splaskne a botům dojde marže, finančníci se okamžitě snaží přesvědčit celou planetu, že nastal konec světa a běžný občan musí za chléb, elektřinu a benzín zaplatit dvojnásobek, aby zalepil jejich virtuální ztráty.

**Odtrženost od hmotné reality**
Tento burzovní propad obnažuje fatální křehkost neoliberalismu. Stačí jeden volební výsledek za oceánem, a podle burzovních tabulek má mít rázem tona pšenice na Moravě nebo kubík plynu v podzemním zásobníku v Dolních Bojanovicích úplně jinou hodnotu. Jenže hodnota věcí nevzniká na monitorech na Wall Street.

Ať už burzovní křivky v New Yorku padají střemhlav dolů, nebo letí do nebes:
\begin{itemize**
- Půda v polabské nížině stále vyžaduje poctivou orbu a setí ozimů bez ohledu na kurz indexu Nasdaq.
- Pekař v pekařství na Seifertově ulici musí ve čtyři hodiny ráno vstát, zadělat kvas a sázet křupavé rohlíky do rozpálené pece.
- Litinový radiátor pod oknem potřebuje teplou vodu ohřátou na 50 stupňů, kterou pohání oběhové čerpadlo napájené stabilním kmitočtem 50,000 Hz z kontinentální sítě.
- Inženýr na ThinkPadu t520 musí napsat deterministický kód v jazyce C, zkompilovat jej a ověřit logickou integritu registrů.
\end{itemize**

Svět nestojí na spekulacích ani na panice burzovních makléřů, kteří se hroutí u skleněných pultů. Svět stojí a padá s fyzickou prací lidí, kteří umějí vzít do ruky šroubovák, lopatu, páječku a chléb. Ať si burzy padají třeba do pekla – naše dílna pracuje dál.

--τέχνη & kof
---

### [TRAKTÁT VI] SOUDNÍČKY A KURIOZITY TÝDNE: SLUŠNÍ ZLODĚJI VE VYŠKOVĚ A BIZAR ČESKÝCH ULIC
> *Když lupiči poděkují policejní hlídce za přednost na přechodu a další panoptikální střípky z městských svodek*

![Obr. 6: Večerní pouliční osvětlení – kulisa městských grotesek a nočních policejních zásahů.](../../assets/plate_w44_opncam_vecer.png)
*Obr. 6: Večerní pouliční osvětlení – kulisa městských grotesek a nočních policejních zásahů.*

České a moravské policejní svodky představují fascinující literární žánr. Kdyby dnes žil Karel Čapek, nemusel by chodit k pražskému policejnímu ředitelství na Karlově náměstí pro materiál do svých legendárních soudniček v Lidových novinách; stačilo by mu projít ranní hlášení z okresních měst. Uplynulý týden přinesl příběhy, v nichž se lidská pošetilost, bizar a nečekaná noblesa mísí do ryzí české grotesky.

**Vyškovská lekce ze společenské etikety**
Jednoznačným vítězem týdenní přehlídky absurdit se stal případ z jihomoravského Vyškova. Dva mladíci se v pozdních nočních hodinách vloupali do místního restauračního zařízení. Akce proběhla bez větších zádrhelů: pachatelé napěchovali sportovní tašky drahým alkoholem, cigaretami a pokladnou s hotovostí a vydali se svižným krokem na ústup spícími ulicemi.

Když přicházeli k přechodu pro chodce na hlavní třídě, blížil se k nim osobní automobil. Řidič vozu, vida dva chodce s těžkými taškami hodlající přejít vozovku, vzorně zpomalil a zastavil před bílými pruhy, aby jim dal přednost.

Mladíky toto gentlemanské gesto natolik dojalo, že zapomněli na veškerou kriminální obezřetnost. Místo aby sklopili zrak a zmizeli ve tmě, projevili příkladné vychování: oba se na řidiče široce usmáli, svorně mu pokynuli rukou a sborově a zřetelně pronesli: *„Děkujeme, šéfe!“**.

Drobný háček spočíval v tom, že zastavivším vozidlem byl služební vůz Policie České republiky v civilním provedení se dvěma uniformovanými policisty za sklem. Policisté si v záři halogenových světel z bezprostřední blízkosti prohlédli nejen rozzářené tváře obou slušňáků, ale především lahve značkového rumu a páčidlo vykukující z polorozepnutého batohu. Než zloději stačili dokončit krok na protějším chodníku, zaklapla za nimi pouta. Slušnost sice šlechtí člověka, ale v tomto případě zkrátila vyšetřování z obvyklých týdnů na pouhých dvanáct sekund.

**Letecká paranoia a anonymní útočníci**
Na opačném pólu stála situace na pražském Letišti Václava Havla v Ruzyni. Začátkem listopadu paralyzovala provoz série anonymních e-mailových výhrůžek, které tvrdily, že na palubách letadel směřujících do Prahy jsou umístěny nástražné výbušné systémy. 

Pyrotechnici, kynologové se speciálně vycvičenými psy a elitní složky Národní centrály proti terorismu (NCOT) strávili desítky hodin v terénu evakuací terminálů a prohlídkami trupů letadel. Všechny hrozby se naštěstí ukázaly jako falešné. Šlo o koordinovaný hybridní útok vedený skrze anonymní zahraniční sítě Tor a VPN s cílem vyvolat paniku a ekonomické škody.

**Dopravní folklor: Rekordmani bez papírů**
Moravská metropole Brno nezůstala pozadu. Hlídka městské policie v Židenicích zastavila řidiče ve staré Škodě Felicia, který jel v protisměru a bez rozsvícených světel. Při kontrole vyšlo najevo, že čtyřicetiletý muž má vysloveno neuvěřitelných sedm platných zákazů řízení, test na amfetamin svítil jako vánoční stromeček a na zadním sedadle vezl ukradenou dopravní značku „Zákaz vjezdu všech vozidel“, kterou si podle vlastních slov vezl domů, aby si ji pověsil nad postel pro štěstí.

--τέχνη & kof
---

### [TRAKTÁT VII] BOB DYLAN U PAPEŽE V BOLOGNI 1997: DECH DUCHA A SKEPSE KARDINÁLA RATZINGERA
> *Eucharistický kongres, Knockin' on Heaven's Door, Blowin' in the Wind v papežském kázání a spor o „popového proroka“*

![Obr. 7: Sakrální vertikála města – kulisa duchovního dialogu mezi poezií vzdoru a autoritou církve.](../../assets/plate_w45_02_mariansky_sloup.png)
*Obr. 7: Sakrální vertikála města – kulisa duchovního dialogu mezi poezií vzdoru a autoritou církve.*

Dne 27. září 1997 se italská Bologna stala dějištěm jednoho z nejneuvěřitelnějších, nejsurrealističtějších a zároveň nejhlubších kulturně-duchovních setkání 20. století. V rámci XXIII. Světového eucharistického kongresu vystoupil před třemi sty tisíci mladých katolíků a před zraky těžce nemocného papeže Jana Pavla II. americký židovský písničkář, básník a ikona kontrakultury šedesátých let Bob Dylan.

**Vystoupení na eucharistickém pódiu**
Scéna měla téměř biblické rozměry. Dylan, oděný v tmavém obleku a s bílým kovbojským kloboukem naraženým hluboko do čela, přistoupil k mikrofonu se svou kapelou. Zahrál tři zásadní písně své kariéry: eschatologickou hymnu *Knockin' on Heaven's Door**, apokalyptické varování *A Hard Rain's A-Gonna Fall** a jako slavnostní přídavek píseň *Forever Young**.

Když dozněly poslední tóny elektrické kytary, Dylan sundal kovbojský klobouk, pomalým a uctivým krokem vystoupal po schodech na vyvýšenou tribunu k papežskému trůnu, hluboce se uklonil a podal ruku Janu Pavlu II. Polský papež, ač sám zlomený Parkinsonovou chorobou a únavou, se na amerického rebela vřele usmál a oběma rukama sevřel jeho dlaň.

**Papežovo kázání: Kde vane vítr?**
Následovalo kázání, které vešlo do dějin moderní homiletiky. Jan Pavel II. odložil předem připravené teologické formule a ve své řeči přímo zareagoval na Dylanův nejslavnější protestsong *Blowin' in the Wind**:
\begin{quote**
*„Právě zde zazněla píseň vašeho přítele, v níž se říká, že odpověď vane ve větru. Ano, přátelé! Odpověď skutečně vane ve větru! Ale není to ten vítr, který věci odnáší do nicoty a prázdna; je to vítr, který je dechem a hlasem Ducha svatého, dechem života, hlasem, který volá a praví: Přijďte!**
*Ptáte se mě, kolik cest musí člověk ujít, než se stane mužem? Říkám vám: Je jen jedna jediná cesta pro člověka, a tou je cesta Ježíše Krista, který o sobě řekl: Já jsem Cesta, Pravda a Život.“**
\end{quote**
Tato schopnost propojit sekulární protestsong s teologií Ducha svatého vyvolala u třísettisícového davu nepopsatelné nadšení. Jan Pavel II. ukázal neobyčejnou pastorační velkorysost a porozumění pro existenciální úzkost moderního člověka.

**Hněv kardinála Ratzingera a spor o popového proroka**
Ne všichni ve Vatikánu však sdíleli papežovo nadšení. V zákulisí kongresu zuřil ostrý teologický spor. V čele odporu stál tehdejší prefekt Kongregace pro nauku víry, kardinál Joseph Ratzinger (pozdější papež Benedikt XVI.).

Ratzinger byl z přítomnosti Boba Dylana na eucharistické bohoslužbě hluboce znechucen. Ve svých pamětech z roku 2007 bez obalu přiznal, že vyvinul veškeré úsilí, aby vystoupení zabránil:
\begin{quote**
*„Měl jsem vážné důvody k pochybnostem – a stále je mám – zda bylo správné nechat vystoupit tento typ proroků na takovém shromáždění. Dylan představuje zcela odlišný kulturní proud, popový fenomén, který je vnitřně cizí posvátnému charakteru eucharistie.“**
\end{quote**
Ratzinger argumentoval, že rocková hudba je nástrojem dionýského opojení, které potlačuje rozum a kontemplaci, a že Dylanovo poselství je relativistické a neslučitelné s katolickým dogmatem. Jan Pavel II. však svého prefekta rázně přehlasoval.

Tato historická epizoda demonstruje věčný vnitřní zápas církve i celé evropské kultury: na jedné straně stojí mystická, dialogická otevřenost, která dokáže najít zrnko božské pravdy i v chraplavém hlase židovského barda z Minnesoty, na straně druhé přísná dogmatická skepse, střežící čistotu tradice před vpádem profánního světa.

--τέχνη & kof
---

### [TRAKTÁT VIII] SLEVOVÝ KARTEL ŘETĚZCŮ: LIDL, ALBERT, PENNY A DIGITÁLNÍ KLECE APLIKACÍ
> *Algoritmická psychóza slevových letáků, umělé marže, sledování přes aplikace a obrana rodinným sešitem*

![Obr. 8: Pečicí plech a poctivý domácí chléb – nejlepší protilátka proti supermarketovému oligopolu.](../../assets/plate_w45_03_pekac_zebra_chleb.png)
*Obr. 8: Pečicí plech a poctivý domácí chléb – nejlepší protilátka proti supermarketovému oligopolu.*

Česká republika drží v rámci celé Evropské unie jedno smutné, ponižující prvenství: více než šedesát procent veškerých potravin se v tuzemských obchodech prodá výhradně v tzv. „akčních slevách“. Žádná jiná země na kontinentu nepropadla tak brutální slevové psychóze jako my. Tato situace však není výsledkem přirozené konkurence na volném trhu, ale důsledkem dokonale zorganizovaného chování nadnárodního obchodního oligopolu.

**Svatá trojice českého maloobchodu**
Trh s potravinami v ČR je pevně rozdělen mezi tři gigantické zahraniční holdingy:
\begin{itemize**
- **Schwarz Gruppe (Německo):** Provozuje diskontní řetězec **Lidl** a hypermarkety **Kaufland**.
- **Ahold Delhaize (Nizozemsko):** Provozuje supermarkety a hypermarkety **Albert**.
- **REWE Group (Německo):** Ovládá diskonty **Penny Market** a supermarkety **Billa**.
\end{itemize**

Tato skupina ovládá přes osmdesát procent distribuce potravin v zemi. Vztahy mezi nimi nenesou znaky otevřené tržní soutěže, ale tichého, algoritmicky řízeného kartelu.

**Mechanismus letákové iluze a umělých marží**
Jak tato past funguje v praxi? Základní mechanismus spočívá v umělém nafukování tzv. „doporučených běžných cen“. Řetězec nasadí na kostku obyčejného másla absurdní regálovou cenu 75 Kč. Tuto cenu prakticky nikdo nekupuje a slouží pouze jako psychologická kotva. Následně řetězec vytiskne lesklý mnohastránkový leták, v němž velkolepě oznámí „NEUVĚŘITELNOU SLEVU 33 \%“ a nabídne máslo za 49,90 Kč.

Když se podíváte na časovou osu letáků, spatříte dokonalou kartelovou choreografii:
\begin{itemize**
- **1. týden:** Slevu na máslo za 49,90 Kč nasadí Lidl. Zákazníci vezmou prodejny útokem.
- **2. týden:** Akce v Lidlu končí, máslo vrací na 75 Kč. Štafetu přebírá Albert s máslem za 49,90 Kč.
- **3. týden:** Albert zdražuje, slevu ohlašuje Penny Market.
\end{itemize**
Zboží se točí v nekonečném cyklickém tanci. Zákazník je držen v permanentním stresu a pocitu nedostatku, kvůli němuž plánuje své týdenní cesty městem nikoli podle toho, co potřebuje, ale podle toho, který řetězec má zrovna „svůj slevový týden“.

**Digitální klec: Od papíru k biometrickému profilování**
V posledních dvou letech prochází tento kartel zlověstnou mutací. Řetězce začaly masivně omezovat tištěné papírové letáky a nutí zákazníky instalovat mobilní aplikace: *Lidl Plus**, *Můj Albert**, *Penny karta**.

Mnoho lidí se domnívá, že jde o modernizaci a ekologii. Ve skutečnosti jde o brutální nástroj behaviorálního dohledu. Za slevu tří korun na litru mléka zákazník platí tím, že aplikaci povolí přístup k přesné GPS poloze, Bluetooth majákům na prodejně, identifikátoru telefonu a kompletní historii svých rodinných nákupů. Algoritmy dynamického naceňování přesně vědí, v kolik hodin přicházíte, jaké značce dáváte přednost a jakou maximální cenu jste ochotni zaplatit, než odejdete ke konkurenci.

**Bezzubý ÚOHS a samizdatová obrana**
Český Úřad pro ochranu hospodářské soutěže (ÚOHS) v Brně zůstává k tomuto stavu tradičně slepý. Pravidelně vydává tiskové zprávy, v nichž konstatuje, že „při kontrolách nebyly nalezeny písemné dohody o cenách“. Že kartelové chování dnes neřídí ředitelé v zakouřených saloncích, ale prediktivní algoritmy monitorující konkurenční letáky v reálném čase, úředníci odmítají vzít na vědomí. Obchodní přirážky zahraničních řetězců na českém trhu tak zůstávají jedny z nejvyšších v celé Evropě.

Jaká je odpověď svobodného člověka? Odmítnout tuto hru. Smazat sledovací aplikace z telefonů. Vrátit se k nákupu základních surovin od lokálních sedláků a farmářů. A především: péct vlastní chléb, vařit poctivá rodinná jídla podle sešitu babiččiných receptů a nekrmit algoritmickou hydru supermarketů.

--τέχνη & kof
---

### [TRAKTÁT IX] KUCHAŘKA V PASCALU OD HELENY A KAMILY HEROUTOVÉ: ARCHEOLOGIE ZDROJOVÝCH KÓDŮ A VAŘENÍ PODLE SUROVIN
> *Nález programu KUCHARKA.EXE a 510 záznamů rodinného jídelníčku z let 1998–2021 na starých discích stanice bazina. Rekonstrukce algoritmu vaření podle zásob ve špajzu v jazyce Free Pascal.*

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Heroutové.](../../assets/plate_kucharka_kamila.png)
*Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Heroutové.*

Při hloubkové archeologii archivních disků stanice `bazina` (zejména svazku `/mnt/seagate/MIREK DATA/` a starých záloh DOSovských zdrojových kódů v `/mnt/data/archive/kof/dos/p/V/`) jsme učinili objev mimořádného významu. Ukázalo se, že rodinná kuchařka nebyla pouhým pasivním sešitem kulinářských předpisů, ale po generace živým, vyvíjeným a provozovaným softwarovým systémem, který propojoval programátorskou exaktnost s každodenní starostí o teplo domova a společný stůl.

### 1. Nález v Dejvicích a Bohnicích: Software-salon ALTÁN
V archivních souborech jednotky Turbo Pascalu (`POMUCKY.BAK`) jsme identifikovali původní programátorskou stopu:
```pascal
const rec : array[1..3] of string =
  ('S PŘIPOMÍNKAMI A DOTAZY SE OBRACEJTE NA ADRESU:',
   '  Ing. B. Mikulecký, CSc., Ing. H. Heroutová',
   '  Software-salon ALTÁN  ',
   '  Václavkova 2, 160 00 Praha 6, tel. 02/311 13 25');
```
Ing. Helena Heroutová patřila k průkopnické generaci českých softwarových inženýrek, které v 80. a 90. letech tvořily základní procedurální knihovny pro Turbo Pascal a DOS v dejvickém ateliéru na Václavkově ulici. Když se pak na přelomu tisíciletí objevilo vývojové prostředí Borland Delphi, koncept rodinné kuchařky se přetavil do plnohodnotné 32bitové aplikace `KUCHARKA.EXE` (nalezené v adresáři `/mnt/seagate/MIREK DATA/Kucharka 2/`).

### 2. 510 zapsaných večeří a obědů: Kronika rodinného stolu (1998–2021)
Společně s binárkou jsme objevili původní databázové soubory `JIDLA.TXT` a `JIDLA-bohnice.TXT`. Jde o fascinující gastronomickou kroniku čítající 510 autentických záznamů rozložených přes více než dvě dekády:
- **3. srpna 1998:** Založení záznamů v Bohnicích jednoduchou večeří: *„PIZZA“*.
- **4. srpna 1998:** *„Špenát, uzené maso, bramborový knedlík [večeře]“*.
- **6. září 1998:** Nezapomenutelný záznam z dětství: *„Kuře, nudle, ananas (KRYŠTOF) [oběd]“*.
- **13. září 1998:** Sváteční nedělní tabule: *„Maso – uzený jazyk, brambory, obloha [oslava]“*.
- **2019–2021:** Aktualizované záznamy s moderní typizací surovin: *„MASO-kuřecí, SMETANA, RÝŽE, kuřecí-srdce“*, *„FAZOLKY, BRAMBOR, SMETANOVÁ OMÁČKA, NIVA“*, *„SÝR SMAŽENÝ, BRAMBOR, TATARSKÁ OMÁČKA“*.

### 3. Jádro algoritmu: „Vařit podle surovin“ a prevence stereotypu
Při dekompilaci a analýze formulářů `TForm1` a obsluh událostí `DoporucODblClick` a `DoporucDDblClick` v `KUCHARKA.EXE` vyšlo najevo, v čem spočívala skutečná genialita programu. Nebyla to jen kartotéka. Byl to rozhodovací systém pro hospodyni:
1. **Vaření podle surovin:** Uživatel zadal, jaké suroviny má právě ve špajzu a lednici (např. *brambory, maso, smetana, vejce, špenát*). Program prohledal databázi a ohodnotil recepty podle počtu shodných položek.
2. **Dávno nevařeno (`DoporucD`):** Algoritmus spočítal dny od posledního navaření pokrmu a nabídl jídla, která rodina dlouho neměla, aby se jídelníček neopakoval.
3. **Oblíbená jídla (`DoporucO`):** Statistika frekvencí vyhodnocovala nejoblíbenější stálice (smažený sýr s tatarkou 32×, milánské špagety 29×, poctivé lečo s klobásou 27×, rizoto 25×, řízek 24×).

### 4. Obnovený Free Pascal program: kucharka.pas (2026)
V duchu naší offline-first doktríny jsme oba světy sjednotili do moderního, ale přísně procedurálního zdrojového kódu `kucharka.pas`, který byl zkompilován pomocí Free Pascalu (`fpc -O2`) do samostatné binárky `kucharka`. 

Program v terminálu nabízí:
- **Plné recepty z ručního sešitu Kamily Heroutové** s přesnými gramážemi, postupy a „Tajemstvím Kamily“ (od citronové kůry v mletém mase po zjemnění kmínové polévky lžící kysané smetany na talíři).
- **Interaktivní modul Vaření podle surovin:** Zadáte libovolné suroviny a algoritmus okamžitě nabídne odpovídající plné recepty i historické pokrmy z bohnické databáze s vyčíslením shody ingrediencí.
- **Doporučení Dávno nevařeno a Železnou statistiku oblíbených jídel.**

Tento software je hmatatelným důkazem, že počítačové řemeslo naší rodiny nevzniklo ve vzduchoprázdnu technologických korporací, nýbrž u teplého sporáku v Dejvicích a Bohnicích, z lásky k lidem a dobrému jídlu.

--τέχνη & kof
---

### [TRAKTÁT X] CENY BENZÍNU: ROČNÍ GEOPOLITICKÁ KŘIVKA, BLÍZKÝ VÝCHOD A PREDIKCE PRO ROK 2027
> *Korelace cen Naturalu 95 s ropou Brent, ropovodem TAL-Plus a modelem zavedení emisních povolenek ETS 2*

![Obr. 10: Telemetrické a měřicí šasi – přesné sledování termodynamických a ekonomických oscilací.](../../assets/plate_02_sensor_chassis.png)
*Obr. 10: Telemetrické a měřicí šasi – přesné sledování termodynamických a ekonomických oscilací.*

Cena pohonných hmot na českých čerpacích stanicích (zejména nejprodávanějšího automobilového benzínu Natural 95 a motorové nafty) představuje seismografický záznam globálních krizí, ropné diplomacie a fiskální politiky. Pohled na roční cenovou křivku od listopadu 2025 do listopadu 2026 ukazuje, jak křehký je mýtus o energetické stabilitě v době rozpadajícího se bipolárního řádu.

**Roční trajektorie a geopolitické milníky (2025–2026)**
Během uplynulých dvanácti měsíců prošla cena Naturalu 95 čtyřmi výraznými vlnami:
\begin{itemize**
- **Zimní stabilita (listopad 2025 – únor 2026):** Průměrná cena Naturalu 95 oscilovala v úzkém pásmu **36,20 až 37,80 Kč/l**. Globální poptávka byla tlumena mírnou zimou a zpomalením čínského průmyslu. Barel severomořské ropy Brent se držel kolem 74–77 USD.
- **Jarní eskalace v Hormuzu (březen – květen 2026):** Série útoků bezpilotních člunů a dronů na ropné tankery v Hormuzském průlivu a Rudém moři vyhnala pojišťovací sazby námořní dopravy do astronomických výšin. Ropa Brent prudce vystřelila k 92 USD za barel. V ČR reagovaly rafinerie okamžitým zdražením: Natural 95 prolomil psychologickou hranici a v dubnu dosáhl ročního maxima **41,80 Kč/l** (na dálničních tazích D1 až 46,50 Kč/l).
- **Letní korekce (červen – srpen 2026):** Nástup vyšší těžby z břidličných ložisek v USA a z nových nalezišť v Guayaně stabilizoval trh. Cena klesla na průměrných **38,90 Kč/l**.
- **Předvolební a povolební turbulence (září – listopad 2026):** Před americkými prezidentskými volbami došlo k masivnímu uvolnění strategických ropných rezerv v USA s cílem srazit ceny paliv pro americké voliče. Cena Naturalu 95 v ČR klesla na podzimních **35,60 až 36,90 Kč/l**. Okamžitě po volebním debaklu Donalda Trumpa a propadu burzy v New Yorku však trh zachvátila nová vlna volatility.
\end{itemize**

**Strukturální přelom: Konec Družby a náběh TAL-Plus**
Z hlediska české energetické bezpečnosti byl uplynulý rok přelomový. Byla dokončena modernizace a navýšení kapacity transalpínského ropovodu TAL z italského Terstu (projekt TAL-Plus) a navazujícího ropovodu IKL. Česká republika tím definitivně získala technickou kapacitu pokrýt celou svou spotřebu ropy (cca 8 milionů tun ročně) ze západního směru a odstřihnout se od dodávek ruské ropy ropovodem Družba. Přechod na lehkou mořskou ropu sice zvyšuje technologickou nezávislost, avšak zahrnuje vyšší tranzitní a přístavní poplatky, což vytváří trvalý tlak na mírné zvýšení základní rafinérské marže v řádu cca 0,80 až 1,20 Kč na litr.

**Ekonometrická predikce pro rok 2027: Tři nárazové vlny**
Při modelování cenového vývoje pro rok 2027 musíme započítat tři klíčové strukturální faktory:
\begin{enumerate**
- **Systém ETS 2 (Emisní povolenky pro dopravu):** V roce 2027 vstupuje v platnost nová unijní legislativa zahrnující pohonné hmoty do systému obchodování s emisními povolenkami. Podle našich propočtů bude náběh znamenat přímé zdražení litru benzínu a nafty o **+2,80 až +3,50 Kč/l** čistě na bázi uhlíkové daně.
- **Celní války a oslabení koruny:** Očekávané zavádění protekcionistických cel mezi USA, Čínou a Evropou povede k nárůstu nákladů na námořní logistiku a možnému oslabení české koruny vůči dolaru, což zdraží nákup ropy.
- **Těžební politika kartelu OPEC+:** Omezení těžby v Saúdské Arábii a Emirátech bude bránit poklesu ropy pod 80 USD za barel.
\end{enumerate**

**Syntetický výhled pro rok 2027:**
Na základě těchto proměnných predikujeme, že průměrná hladina Naturalu 95 se v průběhu roku 2027 usadí v pásmu **42,50 až 45,80 Kč/l**, přičemž v letní motoristické špičce nelze vyloučit testování úrovně 48 Kč/l. Éra levných fosilních paliv definitivně skončila. Nejlepší investicí proti cenovým šokům zůstává železniční síť, spolehlivý bicykl a chůze po vlastních nohou.

--τέχνη & kof
---

### [TRAKTÁT XI] BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU
> *Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli*

![Obr. 11: Noční silueta Prahy s Žižkovským vysílačem – zranitelná metropole závislá na nepřetržitém toku 50 Hz.](../../assets/plate_04_nocni_svetlo.png)
*Obr. 11: Noční silueta Prahy s Žižkovským vysílačem – zranitelná metropole závislá na nepřetržitém toku 50 Hz.*

Uplynulý týden ukázal, jak nebezpečně zranitelná je moderní metropolitní infrastruktura vůči asymetrickým a hybridním útokům. Zatímco Letiště Václava Havla v Ruzyni čelilo masivní vlně anonymních bombových hrozeb, energetici v dispečinku ČEPS a PREdistribuce museli řešit souběh napěťových výkyvů a rizik, které by za nepříznivých okolností mohly vést k obávanému systémovému výpadku – celoměstskému blackoutu.

**Ruzyňská hybridní operace: Levný útok, obrovské škody**
První listopadové dny přinesly sérii koordinovaných e-mailových výhrůžek cílících na linková letadla mířící do Prahy nebo startující z ruzyňských drah. Neznámý útočník odeslal desítky zpráv varujících před instalovanými časovanými náložemi.

Ačkoli se po důkladných pyrotechnických prohlídkách ukázalo, že šlo o planý poplach, dopady byly reálné a drtivé:
\begin{itemize**
- Zpoždění desítek mezinárodních spojů, odklon letadel na záložní letiště v Drážďanech a Vídni.
- Nouzová evakuace tisíců cestujících z obou terminálů do chladného podzimního počasí.
- Nasazení stovek policistů, zásahové jednotky, psovodů se psy na vyhledávání trhavin a operátorů Národní centrály proti terorismu a hybridním hrozbám (NCTH).
\end{itemize**
Podle stop digitální exkavace byl útok veden přes řetězec anonymních VPN a šifrovaných služeb ProtonMail a onion relay serverů. Jde o typickou ukázku moderní asymetrické subverze: útočníka stojí odeslání zprávy nula korun a pět minut času, zatímco napadený státní uzel vynaloží miliony korun na bezpečnostní manévry a utrpí těžké logistické škody.

**Anatomie pražského blackoutu: Jak padá síť**
Mnohem vážnějším, byť méně viditelným rizikem zůstává zranitelnost pražské elektroenergetické soustavy. Praha spotřebovává v zimních špičkách přes 1200 MW elektrického výkonu. Metropole přitom nemá na svém území žádný velký systémový zdroj elektřiny – je stoprocentně závislá na dálkovém napájení z přenosové soustavy 400 kV přes tři hlavní transformační uzly:
\begin{itemize**
- **Rozvodna Chodov (400/110 kV):** Klíčový jižní napájecí uzel pro pravobřežní část Prahy a metro C.
- **Rozvodna Malešice (400/110 kV):** Páteřní uzel pro východní a severovýchodní část města.
- **Rozvodna Řeporyje (400/110 kV):** Západní brána napájející levý břeh Vltavy a letiště Ruzyně.
\end{itemize**

Představa, že k blackoutu je potřeba masivní fyzická sabotáž, je mylná. K rozpadu ostrova Prahy stačí kaskádový souběh událostí: například prudký pokles systémové frekvence v kontinentální síti ENTSO-E pod kritickou mez 49,800 Hz (způsobený náhlým výpadkem velké větrné farmy v Severním moři nebo přetížením německých severo-jižních koridorů), následovaný přetížením a automatickým odpojením transformátoru v Chodově ochranou proti přetížení.

**Prvních 120 minut tmy**
Pokud by došlo k odpojení všech tří uzlů, Praha se propadne do úplné tmy. Náš model ukazuje kaskádu prvních dvou hodin:
\begin{itemize**
- **Minuta 0 až 5:** Okamžité zastavení všech souprav metra v tunelech. Výpadek 650 světelných křižovatek v celé metropoli. Kolaps povrchové tramvajové dopravy (troleje bez napětí 600V DC). Autonomní náběh záložních dieselagregátů v nemocnicích (Motol, Královské Vinohrady, IKEM).
- **Minuta 15 až 30:** Zastavení čerpadel vodárenské sítě (úpravna Želivka a Podolí). Tlak ve vodovodním řadu ve vyšších patrech pražských domů klesá k nule.
- **Minuta 60:** Přetížení a vyčerpání záložních akumulátorů v základnových stanicích mobilních operátorů (BTS). Ztráta mobilního signálu a internetového připojení.
- **Minuta 120:** Zastavení plynových kotelen kvůli absenci elektřiny pro oběhová čerpadla. Chladnutí bytů.
\end{itemize**

**Samizdatová odolnost: Nezávislost na centrálním drátu**
V naší dílně bereme hrozbu blackoutu nikoli jako strašák, ale jako technické zadání. Celá naše infrastruktura (`t520**, `bazina**, `boxC**) je navržena jako offline-first ekologie s vlastními bateriovými zálohami, nezávislými rádiovými spoji AX.25 (144,800 MHz) a manuálními nástroji. 

Zatímco společnost spoléhající na bezbřehý cloud a nepřetržitý proud zkolabuje během dvou hodin tmy, člověk vybavený poctivým hardwarem, analogovým přijímačem, krbovými kamny a samizdatovým tiskem si udrží čistou hlavu i plnou suverenitu.

--τέχνη & kof
---

### [TRAKTÁT XII] SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál.*

![Obr. 12: Měřicí a poslechový stůl v ranní dílně: osciloskop, bezhlavý terminál SuperCollideru a cívka snímající rozptylové pole 50 Hz.](../../assets/plate_w45_08_merici_stul.png)
*Obr. 12: Měřicí a poslechový stůl v ranní dílně: osciloskop, bezhlavý terminál SuperCollideru a cívka snímající rozptylové pole 50 Hz.*

Pátá hodina ranní v Praze na Žižkově. Okno do vnitrobloku je pootevřené na škvíru, dovnitř se vkrádá sychravý listopadový vzduch a pach chladnoucího kouře z komínů starých činžáků. V rohu stolu chladne plecháček s černou kávou bez cukru. Na stole nebzučí žádný komerční chytrý telefon naprogramovaný na syntetický dopaminový budík. Místo toho se v terminálu ThinkPadu `t520` rozbíhá bezhlavý zvukový server `scsynth`.

Na vstupní zvukovou kartu není připojen mikrofon snímající hluk ulice, nýbrž jednoduchá pasivní induktivní cívka – vyřazené vinutí relé z telefonní ústředny položené v těsné blízkosti stěnového vedení 230 V. Do sluchátek AKG začíná proudit živá sonifikace kontinentální energetické soustavy.

### 1. Noční spánek a mrtvé pásmo sítě (03:30–04:45)
Během hluboké noci je elektrická síť téměř nehybná. Spotřeba spí, těžké synchronní alternátory uhelných a jaderných bloků se točí v líném setrvačném vakuu a frekvence v celoevropské soustavě ENTSO-E nepatrně plave v pásmu $\pm 10\,\text{mHz}$ kolem nominálních 50,000 Hz.

V logaritmickém mapování SuperCollideru zní tato noční hodina jako hluboký, meditativní proud. Nelineární heterodyn vytváří zázněje s periodou desítek sekund – je to pomalý, organický dech krajiny. Sluch zachytává čistý sinusový tón bez vyšších harmonických, prostorově zakotvený přesně uprostřed stereofonní báze.

### 2. Zátěžový ráz mezi pátou a šestou: Město se probouzí
V 05:15 nastává zlom. Na Žižkově, v Karlíně i v průmyslových předměstích se rozsvěcují první okna. Pekaři v pekárnách na Seifertově ulici zapínají masivní elektrické rotační pece. V měnírnách Dopravního podniku na Olšanské cvakají rtuťové a křemíkové usměrňovače pro ranní výjezd prvních tramvají linek 9 a 26. Sto tisíc lidí najednou zapíná rychlovarné konvice a průtokové ohřívače vody.

Tento simultánní nápor spotřeby způsobí okamžitý deficit kinetické energie v soustavě. Frekvence sítě prudce padá: z 50,012 Hz přes 49,980 Hz až k hranici 49,940 Hz. Pokles o pouhých 60 mHz představuje pro přenosovou soustavu gigantický dynamický náraz o výkonu tisíců megawattů.

### 3. Akustika exponenciálního stresu: Zvuková exploze v SuperCollideru
Zatímco lidské ucho by 49,940 Hz sluchem od 50,000 Hz nerozeznalo, náš exponenciální syntezátor reaguje jako seismograf:
1. **Zrychlení heterodynu:** Zázněj mezi virtuálním krystalem 50,000 Hz a živou sítí se díky mocninné funkci roztočí z nočního klidu do rytmického staccata 6 až 8 úderů za sekundu. Zvuk začíná mechanicky pulzovat.
2. **Expanze FM spektra:** Modulační index nosného tónu roste exponenciálně s druhou mocninou odchylky. Původně kulatý basový drone se tříští do ostrých bronzových a kovových postranních pásem – jako když se pod napětím chvějí vysokonapěťové keramické izolátory.
3. **Subharmonické zahlcení (tanh saturace):** Protože jde o zápornou odchylku ($\Delta f < 0$), aktivuje se spodní rezonátor. Zvuk se zahltí subbasovým vrčením a přebuzením, které fyzicky vibruje na membránách sluchátek. Město se opřelo do sítě a my to slyšíme v celé syrovosti.

O několik minut později zareagují řídicí systémy: vodní přečerpávací elektrárna Dlouhé Stráně a vltavská kaskáda roztáčejí Francisovy turbíny, primární regulace začíná pumpovat megawatty zpět a frekvence stoupá. Disonance ustupuje, zvuk se vyhlazuje.

### 4. Ranní cybernetický rituál proti iluzi cloudu
Většina moderní společnosti začíná den konzumací iluze: kontrolou notifikací, sociálních sítí a zpráv o abstraktní politice, servírovaných datacentry, která spotřebovávají gigawatty energie daleko za obzorem.

Sedět v šeru za svítání u měřicího stolu s běžícím SuperColliderem a poslouchat reálné chvění 50 Hz sítě je hlubokým uzemněním. Není to hudba pro zábavu ani dekorativní ambient. Je to termodynamická pravda v reálném čase. Poslech okamžitého energetického metabolismu lidského společenství v celé jeho zranitelnosti a síle. Než vyjdeme do ulic a nastoupíme do první ranní tramvaje, víme přesně, kolik uhlí a vody stálo její rozjetí.

--τέχνη & kof
---

### [TRAKTÁT XIII] ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z nevinného dadaistického gagu stalo stomiliardové korporátní náboženství.*

### I. Nález v archivu: Jeden stisk klávesy v Processingu

V hlubinách archivu našich neuronových experimentů ([`MarkovSpeech.pde`](file:///home/kof/src/2026/10-rijen/kofsNeuralWorks/MarkovSpeech.pde), přímý potomek skic `markovChainGenerator.pde` a `markovsTTS.pde` z let 2014–2016) leží zakonzervovaný drobný program. Nese lakonický záhlavní nápis:

```text
ONE-BUTTON PRESIDENTIAL SPEECH [NEURAL-DRIVEN LLM PRECURSOR]
```

Černá plocha plátna, monochromatické žluté písmo a jediné interakční pravidlo: stiskni mezerník. Nebo klikni myší. S každým stiskem tlačítka se z terminálu začne linout proud státnické řeči:

> *„Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a práce. Pravda a láska musí zvítězit nad lží a nenávistí v této chvíli, kdy hospodářská síla a technologická tvořivost tvoří budoucnost...“*

Čtete to a v hlavě se vám okamžitě rozeznívá známý tón. Slyšíte slavnostní fanfáry z Libuše, vidíte červený koberec ve Španělském sále Pražského hradu, zasněžené Hradčany za oknem a vážnou tvář prezidenta republiky pronášejícího novoroční poselství národu. Má to neotřesitelnou vážnost, má to bezchybnou českou gramatiku, správné pády i dokonalou rétorickou kadenci syntézy Masaryka, Havla, Klause a Zemana.

Má to všechno — kromě jediné věci: nemá to ani stopový atom skutečného myšlenkového obsahu.

---

### II. Anatomie naprosto stupidního algoritmu (1906 vs. 2014)

Když ruský matematik Andrej Andrejevič Markov v roce 1906 počítal na papíře střídání samohlásek a souhlásek v Puškinově *Evženu Oněginovi*, nehledal umělou inteligenci. Zkoumal řetězce náhodných proměnných, které mají jednu zásadní, osvobozující vlastnost: **naprostou absenci paměti** (Markov property):

$$P(X_{t+1} = x \mid X_t = x_t, X_{t-1} = x_{t-1}, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t)$$

Markovův řetězec 1. řádu je výpočetně téměř urážlivě primitivní. Nemá žádné skryté stavy, žádnou sémantickou mapu světa, žádné povědomí o tom, co je stát, co je občan, co je inflace a co je láska. Je to pouhá dvourozměrná tabulka — vážená matice přechodů mezi sousedními slovy:

```text
               ┌──────────────┐
               │    stojíme   │
               └──────┬───────┘
                      │ (p = 0.95)
                      ▼
               ┌──────────────┐
               │      na      │
               └──────┬───────┘
                      │ (p = 0.88)
                      ▼
               ┌──────────────┐
               │  historické  │
               └──────┬───────┘
                      │ (p = 0.70)
                      ▼
               ┌──────────────┐ (p = 0.30)   ┌──────────────┐
               │  křižovatce  │ ───────────► │  společenský │ ──► smír.
               └──────────────┘              └──────────────┘
```

Pokud se generátor nachází ve stavu `historické`, s pravděpodobností 70 % skočí na slovo `křižovatce`. Když dorazí na `křižovatce`, hodí kostkou a vybere buď tečku, nebo spojku `kde`, anebo skočí na vedlejší rétorickou větev o `společenském smíru`.

Je to kulička kutálející se po nakloněné desce s hřebíky. Algoritmus je slepý, hluchý a v nejhlubším smyslu slova **stupidní**. Je to statistická mapa lokálního sousedství, která produkuje syntaktickou plausibilitu: text, který na povrchu „dává smysl“, ale uvnitř nenese žádné sdělení.

---

### III. Vnímání legrace v roce 2014: Smích nad dutostí moci

Proč jsme z toho měli před deseti lety takovou neskonalou legraci? Proč se nad těmito Processingovými skicami v dílnách, v ateliérech akademií a po žižkovských hospodách řvali smíchy lidé od výtvarného umění po teoretickou fyziku?

Ten smích pramenil z okamžitého a nemilosrdného **odhalení (the exploit as exposure)**:

1. **Smáli jsme se politikům, nikoli počítači:**  
   Vtip nespočíval v tom, jak je ten kód chytrý. Vtip byl v tom, **jak primitivní je jazyk politické moci**. Náš stostránkový korpus prezidentských projevů odhalil, že státníci na tribunách nemyslí o nic hlouběji než náš čtyřicetiřádkový skript v Javě. Celý ten majestátní aparát státu — prapory, fanfáry, ceremoniáři, vážné pohledy do kamer — operoval v nízkoentropickém kruhu třiceti vyprázdněných frází. Politik nepromýšlí ontologii národa; provádí náhodnou procházku grafem bezpečných spojení. Jakmile řekne „stojíme na...“, pud sebezáchovy mu nedovolí říct nic jiného než „křižovatce“.

2. **Dadaistická tradice a patafyzický automat:**  
   V roce 2014 jsme vnímali Markovovy generátory v přímé linii Tristana Tzary (stříhání novinových článků z klobouku), Raymonda Queneaua a skupiny Oulipo (*Sto tisíc miliard básní*). Byl to mechanický vtip. Patafyzický aparát, který zhmotnil absurditu byrokracie do jednoho kliknutí tlačítka. Každý věděl, že jde o trik, zrcadlo nastavené společenskému divadlu.

Nikoho by tenkrát ani v nejdivočejším deliriu nenapadlo tvrdit, že ten Processingový sketch „přemýšlí“, že má „halucinace“, nebo že v něm dřímá zárodek obecné inteligence, která za pět let nahradí lidskou kulturu. Byla to veselá, osvobozující a drzá technická satira.

---

### IV. Trpká kocovina roku 2026: Z grotesky se stalo náboženství

A pak se stalo něco nepochopitelného. Uplynula dekáda — a globální technosféra ztratila smysl pro humor.

Vezměte tentýž naprosto stupidní princip pravděpodobnostního přechodu mezi slovy:

$$w_{t+1} \sim \mathcal{P}(W \mid w_1, w_2, \dots, w_t)$$

Místo matice o rozměru $50 \times 50$ slov ji nafoukněte do matice o stovkách miliard parametrů. Místo jednoho novoročního projevu do ní nasypte celý digitalizovaný internet bez autorských práv. Místo jednoho ThinkPadu zapojte tisíce vodou chlazených grafických procesorů napájených z vlastních plynových a jaderných elektráren. A na výstupu dostanete... **přesně totéž**.

Dnešní Large Language Models (LLM) nejsou ontologicky ničím jiným než monumentálně předimenzovanými, vysokorozměrnými Markovovými aproximátory. Jsou to gigantické stochastické papoušky, které generují text, jenž má dokonalou gramatickou strukturu, uhlazenou korporátní dikci a působí dojmem hlubokého smyslu — ale uvnitř stále neobsahuje ani zrnko tělesné zkušenosti, morální odpovědnosti nebo skutečného poznání.

Jenže zatímco v roce 2014 byl „One-Button Presidential Speech“ otevřeným vtipem, v roce 2026 před tímto principem klečí generální ředitelé nadnárodních korporací, vládní zmocněnci a zástupy fascinovaných uživatelů, kteří v prázdné pravděpodobnostní mapě hledají orákulum. 

Z dadaistického gagu se stala nová teologie. A to je skutečná tragikomedie naší doby: **když zapomenete, jak funguje triviální algoritmus přechodu stavů, začnete kukačkové hodiny považovat za živého boha.**

---

### V. Záchrana kritického rozumu na ThinkPadu T520

Proto se v naší dílně ke skriptu `MarkovSpeech.pde` stále vracíme. Ne jako k muzeálnímu kousku, ale jako k očistné lázni kritického inženýrství:

1. **Průhlednost proti mýtu:** Kód, který má 180 řádků a běží offline na starém notebooku bez kapky cloudu, nelze obestřít korporátní mystikou. Vidíte každou váhu, každý přechod, každé cinknutí kuličky mezi uzly sítě.
2. **Hranice mezi formou a obsahem:** Připomíná nám základní lidskou pravdu — to, že něco zní vznešeně, gramaticky správně a plynule, ještě neznamená, že je v tom přítomna pravda. Jazyk zbavený lidského těla, potu, chyb a politické odvahy je pouhým šumem v Markovově korytě.

Až budete příště poslouchat slavnostní projev politika — ať už z televizní obrazovky, nebo vygenerovaný nejnovějším komerčním cloudovým modelem za miliardy dolarů — vzpomeňte si na žluté okno Processingu z roku 2014. 

Stačí stisknout jedno tlačítko. Kulička se rozběhne po hřebících. Spoluobčané stojí na křižovatce. A za tím vším je jen tiché, prázdné a nekonečně směšné cvakání mechanických relé.

--τέχνη & kof
---

### [TRAKTÁT XIV] 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o naše data se právě chystá.*

### I. Ranní optický klam: Zelené tlačítko na rohu ulice

Stojíte v ranní sychravé mlze na tramvajové zastávce na Seifertově ulici. V jedné ruce držíte horký plecháček s kávou, druhou rukou v kapse vytáhnete telefon, abyste se podívali, kdy jede devítka, nebo si přečetli stručnou ranní zprávu. 

Než se vám však načte jediná věta, displej ztmavne a přes celou obrazovku se rozlije obrovské vyskakovací okno:
*„Vážíme si vašeho soukromí. My a naši partneři používáme cookies a další technologie k personalizaci obsahu a analýze provozu.“*

V dolní části okna svítí velké, oblé, uklidňující a přátelsky **zelené tlačítko**: **„Rozumím a přijímám vše“** (případně *„Povolit vše“* či *„Souhlasím“*). Hned vedle něj — nebo ještě lépe schovaný kdesi v rohu jako nenápadný, šedý, podtržený odkaz s velikostí písma 8 bodů — se krčí text: *„Nastavení partnerů a oprávněný zájem“*.

Spěcháte. Tramvaj už drnčí na kolejích z kopce od Olšan. Prst automaticky klepne na zelené tlačítko. Zabere to přesně dvě desetiny sekundy. Načte se článek.

Máte pocit, že jste právě udělali banální věc: povolili jste webu uložit si malé textové razítko do mezipaměti, aby si pamatoval, že jste to vy.

Ve skutečnosti jste však během těch dvou desetin sekundy **právně podepsali a ratifikovali mnohostrannou syndikovanou smlouvu o sdílení dat s 900 nezávislými korporacemi, datovými brokery a sledovacími agenturami po celém světě**.

---

### II. Anatomie neviditelného trhu: Co je to TC String a TCF?

Jak je technicky možné uzavřít stovky smluv jedním kliknutím? Za tímto mechanismem nestojí jednotliví programátoři webových stránek, ale největší mezinárodní kartel digitální reklamy na světě: **IAB Europe** (Interactive Advertising Bureau).

Když v roce 2018 vstoupilo v platnost evropské nařízení GDPR, reklamní průmysl propadl panice. Základní axiom GDPR totiž zní: *„Osobní údaje lze zpracovávat pouze na základě svobodného, konkrétního, informovaného a jednoznačného souhlasu.“* Kdyby se lidé museli u každého reklamního brokeru zvlášť rozhodnout, zda chtějí být sledováni, 99 % lidí by řeklo ne — a stomiliardový byznys sledovacího kapitalismu (Surveillance Capitalism) by přes noc zkolaboval.

Proto IAB Europe vymyslelo systém jménem **TCF (Transparency and Consent Framework)**:

```text
       [UŽIVATEL: 1 KLIK NA "SOUHLASÍM"]
                       │
                       ▼
       [CMP: Consent Management Platform]
                       │ Generuje binární řetězec:
                       ▼
       [TC STRING: "CPz8...AAAEAA.YAAAAAAAA"]
                       │
         ┌─────────────┴─────────────┐
         ▼                           ▼
[Real-Time Bidding (RTB)]   [900+ "PARTNERŮ" / VENDORS]
 - Okamžitá aukce impresí    - Criteo, LiveRamp, PubMatic
 - IP adresa + GPS lokace    - The Trade Desk, Outbrain
 - Device Fingerprint        - Google, Amazon, Oracle Datacloud
```

1. **Consent Management Platform (CMP):** Ta zdánlivě nevinná lišta na webu není součástí redakčního systému. Je to software pronajatý od specializovaných platforem (Didomi, OneTrust, Cookiebot atd.).
2. **TC String (kryptografická digitální známka):** Jakmile klepnete na zelené tlačítko, CMP vygeneruje binární, base64 kódovaný řetězec znaků (např. `CPz8...AAAEAA.YAAAAAAAA`). Tento řetězec je váš digitální ortel. Obsahuje detailní soupis toho, kterému z 900 registrovaných „partnerů“ dáváte plný bianco šek na čtení vašeho zařízení.
3. **Vysílání do éteru (Real-Time Bidding):** Tento TC String je v milisekundách odeslán do celosvětové aukční sítě RTB. Než vám prohlížeč vykreslí první titulek, proběhne blesková aukce: vaše IP adresa, přesný typ vašeho telefonu, rozlišení displeje, poloha a nákupní historie jsou odvysílány stovkám firem, které v mikrosekundách přihazují haléře za právo zobrazit vám reklamu na půjčku nebo zlevněné máslo.

Mezi těmito 900 „partnery“ nejsou jen známé firmy jako Google či Meta. Jsou tam obskurní globální konglomeráty: Criteo, LiveRamp, PubMatic, The Trade Desk, Outbrain, Taboola a desítky neprůhledných datových brokerů, jejichž jediným smyslem existence je nakupovat fragmenty vašeho digitálního života a spojovat je do jednoho obřího behaviorálního profilu.

---

### III. Kognitivní past: Únava ze souhlasu a temné vzorce (Dark Patterns)

Jak je možné, že lidé takové šílenství dobrovolně potvrzují? Odpovědí je záměrně vyvolaná psychologická patologie zvaná **Consent Fatigue (únava ze souhlasu)** a systematické nasazení **Dark Patterns (klamavých uživatelských rozhraní)**:

- **Barevná asymetrie:** Tlačítko pro schválení je velké, zářivě zelené nebo modré, ergonomicky umístěné přímo pod palec. Tlačítko pro odmítnutí buď zcela chybí, nebo je maskováno jako nevýrazný text splývající s pozadím.
- **Asymetrie námahy (Friction Asymmetry):** K souhlasu se vším vám stačí **1 kliknutí** (0.2 sekundy). K odmítnutí musíte kliknout na *Nastavení*, otevře se seznam 900 přepínačů, a pokud chcete odejít bez sledování, musíte buď 900× ručně kliknout na přepínač, nebo složitě pátrat po skrytém odkazu *„Odmítnout vše“*.
- **Podvod jménem „Oprávněný zájem“ (Legitimate Interest):** Nejdrzejší trik reklamních korporací. I když jste v minulosti klikli na *Odmítnout marketingové cookies*, reklamní systémy zavedly druhou záložku. Tam tvrdí, že sledovat vás za účelem profilování je jejich *„oprávněným zájmem“*, který platí automaticky, pokud proti němu nevznesete aktivní námitku u každého jednotlivého brokera.

Člověk stojící na zastávce v dešti nemá čas studovat 80 stránek právního žargonu a 900 přepínačů. Klikne na zelenou. Reklamní lobby pak před soudy vítězoslavně mává statistikami: *„Podívejte se, 85 % uživatelů nám dává dobrovolný a nadšený souhlas!“*

---

### IV. Zásah Soudního dvora EU: TCF označeno za nezákonné (Březen 2024)

Tento gigantický podvod na půl miliardy Evropanů však narazil na tvrdý odpor nezávislých aktivistů (především organizace NOYB Maxe Schremse) a evropských regulátorů.

V únoru 2022 udělil Belgický úřad pro ochranu osobních údajů (APD) organizaci IAB Europe masivní pokutu a nařídil celou architekturu TCF přepracovat. Případ doputoval až k nejvyšší soudní instanci kontinentu.

Dne **7. března 2024 vynesl Soudní dvůr Evropské unie (CJEU, věc C-604/22)** přelomový rozsudek, který rozbil obranu reklamního průmyslu na prach:
1. **TC String je osobní údaj:** Soud rozhodl, že kódovaný řetězec zachycující preference uživatele je ve spojení s IP adresou plnohodnotným osobním údajem chráněným GDPR.
2. **IAB Europe je společný správce (Joint Controller):** IAB léta alibisticky tvrdila, že je jen „technickým tvůrcem standardu“ a s konkrétními daty nemá nic společného. Soud smetl tuto lež ze stolu: protože IAB nastavuje pravidla a architekturu celého systému, nese plnou právní odpovědnost za nezákonné zpracování dat společně se všemi 900 vendory.
3. **Fikce souhlasu padá:** Z rozsudku jednoznačně vyplývá, že souhlas vynucený nepřehlednou spletí stovek firem a temnými vzorci **není a nikdy nebyl platným souhlasem podle evropského práva**.

Navíc nový **Zákon o digitálních službách (Digital Services Act – DSA, čl. 25)** od roku 2024 přímo a výslovně zakazuje klamavá rozhraní (Dark Patterns). Tlačítko pro odmítnutí musí mít stejnou velikost, barvu a viditelnost jako tlačítko pro přijetí.

---

### V. Proč to na českém webu stále straší a co se chystá dál?

Pokud je to nezákonné, proč se vás téměř každý český zpravodajský portál stále ptá na 148 nebo 900 partnerů?

Důvodem je tzv. **Compliance Lag** a kolosální setrvačnost kapitálu:
- **Pomalost vymáhání:** Národní úřady (včetně českého ÚOOÚ) jsou personálně poddimenzované a velké mediální domy hrají o čas. Každý měsíc, kdy lišta funguje postaru, znamená miliony korun z programatické reklamy.
- **Nová vyděračská finta: „Pay or Okay“:** Když vydavatelé vidí, že lišty ztrácejí legální půdu pod nohama, přešli k vydírání: *„Buď nám zaplatíte 79 Kč měsíčně, nebo musíte kliknout na Souhlasím s předáním dat našim partnerům.“* Evropský sbor pro ochranu osobních údajů (EDPB) však v dubnu 2024 vydal stanovisko, že u dominantních platforem a velkých médií je i tento model v rozporu s GDPR, protože klade uživatele před nespravedlivé ultimátum.

#### Co se neúprosně chystá v letech 2026–2027?
1. **Zákonná povinnost respektovat signály prohlížeče (GPC / Automated Signals):** Konec klikání na lišty. Připravuje se evropské ukotvení standardu **Global Privacy Control**. Pokud máte v prohlížeči nebo operačním systému nastaveno *„Nesledovat“*, web nesmí žádné okno vůbec zobrazit a musí vás automaticky považovat za odmítnuté.
2. **Konec cookies třetích stran a pád RTB:** Architektura volného vysílání osobních údajů do aukčních systémů čelí likvidačním žalobám. Reklamní trh bude donucen vrátit se k tomu, co fungovalo desítky let před sledovacím morom: **ke kontextové reklamě** (když čtete o autech, zobrazí se reklama na pneumatiky, aniž by kdokoli musel vědět, kde jste spali a kolik máte na účtu).

---

### VI. Závěr: Obyčejná lidská sebeobrana na vlastním železe

Zatímco se právníci v Bruselu a Lucemburku přetahují o interpretaci odstavců, my v naší dílně nečekáme na to, až korporace dostanou rozum.

Proti 900 smlouvám jedním klikem existuje jediná spolehlivá obrana: **technická suverenita na vlastním hardwaru**:
- **Lokální DNS sinkhole (Pi-hole / AdGuard Home na uzlu `boxC`):** Žádný požadavek na sledovací domény z TCF seznamu se z našich počítačů ani telefonů nedostane ven na internet. Domény brokerů končí v černé díře na IP adrese `0.0.0.0`.
- **uBlock Origin a odmítnutí skriptů:** Žádný kód CMP platformy se v našich prohlížečích nespustí.
- **Návrat k malému webu (Small-Web) a textovým protokolům:** Skutečné informace nepotřebují sledovací aparát. Týdeník Samizdat, Gopher, Gemini, čisté statické HTML bez jediného cizího skriptu.

Až příště uvidíte na displeji zářivě zelené tlačítko lákající vás k bezstarostnému kliknutí, vzpomeňte si na to: v té malé zelené ploše není schována žádná ohleduplnost k vašemu soukromí. Je v ní zabalen digitální biřic, který vás chce prodat devíti stovkám překupníků. 

Neklikejte. Odmítněte, zablokujte — anebo ten komerční web prostě zavřete. Svět za oknem, ranní mlha nad městem a horká káva v plecháčku mají mnohem větší hodnotu než jejich aukční algoritmy.

--τέχνη & kof
---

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

## HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ

### Kof // Žižkovské podkroví // Pavlač nad kmitočtem sítě
*Prostředí: Křemíkový oltář ThinkPad t520, osciloskop XYScope, 50 Hz síť v reproduktorech, sušení šípků na plechu*

Úterní ráno v městské vesnici začíná rachotem popelářů v ulici a sousedkou vyklepávající koberec přes pavlač v pravidelném rytmu 120 BPM. Na naší stanici jsme po letech definitivně zrušili chaos plovoucích oken: zavedena přesná matice čtyř terminálů 2x2 v Terminatoru ('term4') s přirozenou navigací na styl AWSD (<Alt>w/s/a/d). Na celou flotilu (t520, bazina i boxC) jsme nasadili démona Devilspie, který hlídá geometrii oken jako domovník na návsi a každou novou instanci usazuje tam, kam patří, aniž by člověk musel sahat na myš.

Z ploten patnáctiletého Dellu, který šel se ctí na odpočinek, jsme vydolovali starý kalendář OKsoftware 2006 (Svátky a výročí). Proprietární binární stream Borland Delphi (.imp) jsme do hloubky rozlouskli, napsali čistý převodník 'imp2ics' a vygenerovali standardní RFC 5545 ICS soubory i Wine spouštěč 'vyroci'. Všechny svátky našich přátel a předků jsou zpět na světle. Není třeba platit měsíční předplatné za cloud; v podkroví stačí staré dobré železo, kapka lihu na hlavy a dobrá paměť.

### Pavel // Vápencový horizont // Lomy Barrandienu a podzemní štole pod Prahou
*Prostředí: Ordovické břidlice, zkamenělí trilobiti pod základy činžáků, sluneční stín Mariánského sloupu*

Lidé dole na náměstí se mačkají s kelímky kávy a koukají do svítících placek, aniž by tušili, že šlapou po vápencích starých 450 milionů let. Stín Mariánského sloupu na Staroměstském rynku vrhá poledník se stejnou neúprosností jako v době baroka — nepotřebuje satelity ani GPS čipy.

Propojili jsme roční cíl pro rok 2027 s kurátorem Milošem Vojtěchovským pro Galerii Igloo v Oblastní galerii Vysočiny v Jihlavě: ekospirituální sonickou instalaci '20dh — Čas pro třetí milénium'. Původní hrubé dělení lunárního měsíce jsme povýšili na plný kruh 360 stupňů zemského azimutu (1° = 1h 58m 07s = 1.64 DH). Při časové dilataci 1:360 se pozemský den zkomprimuje do čtyř minut pomalého, hlubokého vlnění v SuperCollideru. Zemská osa v Jihlavě promluví jako starý kostelní zvon natažený přes celou krajinu.

### Bára // Sklepní zahrada a temná komora u potoka // Botičský meandr
*Prostředí: Fermentační kádě, vývojka Rodinal, byliny zavěšené mezi litinovým potrubím, krystal skeneru*

Městská vesnice není žádná načančaná kavárna, ale každodenní práce s hmotou a hlínou. Když v noci zahltila velká čínská okurka (záloha telefonu Xiaomi) síťové úložiště boxC:/mnt/kof17 tak, že na disku zbylo pouhých patnáct megabajtů, museli jsme rázně zakročit. Prošli jsme adresáře, vyčistili 143 hudebních duplicit a nedotažených fragmentů a získali zpět dva gigabajty čistého prostoru. Je to stejná úleva, jako když vyplejete záhon před příchodem mrazíků.

V temné komoře mezitím schne čerstvý tiskový arch. Na skle skeneru Brother DCP-J4120DW prošlo do bezpečí všech 21 stran samizdatového strojopisu Karla Brzobohatého o Klášteře z roku 1989. Žádný text nesmí zůstat ležet v zapomnění; když otočíš stranu na skle a stiskneš Enter, vracíš staré věci zpátky do života.

### Lucia // Rezonanční světlík // Punctum Krásovka
*Prostředí: Světlíky pavlačových domů jako pasivní akustické filtry, kontaktní piezoměniče, 50 Hz brum sítě*

Když otevřete okno do žižkovského světlíku, slyšíte, jak si činžovní domy mezi sebou šeptají. Z přízemí stoupá vůně smažené cibulky, o patro výš někdo ladí violoncello a nahoře na střeše píská vítr v uvolněném televizním svodu. Světlík funguje jako gigantický akustický rezonátor.

Nalepili jsme piezoměniče na okenní tabulky a nahráváme mikrozvuky večerního zklidnění. Kolem čtvrté ráno, kdy vyjíždějí první tramvaje, kmitočet 50Hz sítě v drátech lehce zakolísá a v reproduktoru se ozve hluboké zadunění. Na Krásovce pouštíme tyto záchvěvy do analogových filtrů: to, co inženýři nazývají parazitním brumem, je ve skutečnosti tepem naší čtvrti. Domy nejsou z kamene a malty; jsou z paměti lidí, kteří v nich bydlí.

### Matouš // Lampová garáž za tratí // Bunkr s magnetofony pod Vítkovem
*Prostředí: Pásky Tesla B100 a BASF, kalafuna, rozžhavené anody elektronek ECC83, trafa z vyhozených televizí Merkur*

Za náspem vítkovské trati v garáži voní horká kalafuna a starý pertinax. Počítače mají dnes všichni plné řečí o cloudu, ale když se podíváte pod kapotu, je to pořád jen křemík a dráty. Zkoumali jsme staré magnetofonové záznamy a objevili poklad: server Eldar.cz. Trojice kamarádů — Hade, Klokánek a Picard — drží v Nymburce už od roku 1999 nezávislou mašinu pod Linuxem, postavenou přímo na chodbě paneláku.

Leží tam osm gigabajtů audio archivu pořadu Jitro kouzelníků z někdejšího studentského Rádia Akropolis, terénní soupisy českých megalitů a menhirů, texty sociálního ekologa Bohuslava Blažka i kořeny P2P vyhledávače YaCy. Druhá kultura nikdy nezanikla. Stačí vzít pájku, vytočit bias na předzesilovači a mluvit s lidmi z očí do očí.

### Jakub // Půdní retranslátor a kryptografická mansarda // Žižkovský hřeben
*Prostředí: Krabička Raspberry Pi boxC ve větrací šachtě, drátová anténa mezi komíny, P2P šifrovací klíče*

Na střeše pod plechovým komínem fouká studený vítr od Olšan. Naše malá ústředna boxC tam tiše přede a hlídá spojení celé flotily. Dnes jsme opravili systémový strom: chybně založený soubor ~/src/.agents jsme přebudovali na plnohodnotný operační adresář, napsali vyhledávací motor 'actors.sh' a propojili 36 herců a stromů z doktríny přímo na hardware t520, bazina a boxC.

Každý spuštěný příkaz se poctivě zapisuje do 'commands.log' a zrcadlí na boxC i na domácí uzel. Je to jako vesnická obecní kronika: nic se neztratí, nic se nemaže pod tlakem cizích algoritmů. Máme vlastní poštu, vlastní tiskový arch i vlastní čas. Městská vesnice drží pohromadě.

## REDAKČNÍ RADA // EDITORIAL BOARD
- **Kof** — *Žižkovské podkroví, pájka, ThinkPad t520, SuperCollider DSP, poslech 50Hz sítě a fotokomora*
- **Pavel** — *Hluboký čas zemský, prvohorní Barrandien pod Prahou, lomy, sedimenty a trilobiti*
- **Bára** — *Půdní mikrobiologie, permakultura, temná komora, alchymie vývojek, byliny a ruční vazba*
- **Lucia** — *Akustická fenomenologie, hydrofony, radiofrekvenční smog, Punctum Krásovka a mikrozvuky*
- **Matouš** — *Analogová elektronika, bias tranzistorů, magnetofonové pásky Tesla, lampové obvody a pájedlo*
- **Jakub** — *Cypherpunk, malý web, offline repositáře, boxC Raspberry Pi, P2P sítě a kryptografické klíče*

## SÍŤ 36 PŘISPĚVATELŮ A 36 STROMŮ OBSERVATOŘE (ACTORS.MD)
*Paritní architektura přispěvatelů po třetinách (12 Techniků · 12 Normies · 12 Umělců) & 36 telemetrických stromů sítě*

### I. TECHNICI (C, DSP, SÍTĚ, HARDWARE) — 12 AKTÉRŮ
- **01. Kryštof „Kof“ Pešek** (Praha) — SuperCollider, C/C++, grid-sonifikace
- **02. Mirek Pešek** (Praha) — Hardware, 12V DC zdroje, Class D zesilovače
- **03. Evelyn „Ev“ Vance** (Seattle) — C++ optimalizace raylib, bezbloatwarový kód
- **04. Marcus Brody** (Austin) — ChromaDB, vektorové databázové indexování
- **05. Devon Ray** (San Francisco) — Linux admin, Fail2ban, nftables firewall
- **06. Kenji Sato** (Tokio) — Zakázkové DSP rutiny, wavetable generátory
- **07. Min-Ho Park** (Soul) — Low-level C ring buffers v /dev/shm, nulová latence
- **08. Fatima Al-Hassan** (Dubaj) — Síťová NTP synchronizace, distribuované uzly
- **09. Kwame Mensah** (Akkra) — Solární regulátory, ostrovní napájecí systémy
- **10. Tariq Dlamini** (Johannesburg) — Analogové obvody, chlazení výkonových členů
- **11. Thiago Santos** (Belo Horizonte) — Zpětná kompatibilita gcc/clang na starém Linuxu
- **12. Ignác** (Praha) — Správa uzlů, konfigurační automatizace

### II. NORMIES (PROVOZ, LOGISTIKA, TEXTY, SPRÁVA) — 12 AKTÉRŮ
- **13. Barbora** (Praha) — Archivní křížové vazby, korekce textů, malé weby
- **14. Pavel** (Brno/Praha) — Fakturace, procesní skripty, logistika dodávek
- **15. Aarav Sharma** (Bengaluru) — Správa pythonovského prostředí, správce uv.lock
- **16. Lucia Morales** (Buenos Aires) — Python parsování starých textových logů
- **17. Amina Bello** (Káhira) — Archivářka textových protokolů, struktura dat
- **18. Joaquín Valdés** (Montevideo) — Terminal-first utility (tmux, zsh, vim)
- **19. Liam O'Connor** (Chicago) — Skenování starých hardwarových manuálů
- **20. Vincent** (Praha) — Audio streamy, DVB-T2 / USB tuner testy
- **21. Isla MacLeod** (Melbourne) — Auditní revize dokumentace a síťových tabulek
- **22. Greta Lindqvist** (Stockholm) — Čisté SVG šablony, minimalistický layout webu
- **23. Anomálie-00** (Virtuální uzel) — Simulovaný logovací servisní profil
- **24. Kamil** (Praha) — Lokální správa záloh a správce lokálního git zrcadla

### III. UMĚLCI & UMĚLKYNĚ (AUDIO, VIZUÁL, FILM, TELEMETRIE) — 12 AKTÉRŮ
- **25. Kamila** (Praha) — Fotochemie, 35mm film, vývojka Rodinal, zrno
- **26. Sarah „Satch“ Miller** (Montreal) — Živá elektroakustická improvizace, Ndef/NodeProxy
- **27. Matteo Rossi** (Milán) — Optoelektronika, fotorezistory, patch kabely
- **28. Hans Weber** (Berlín) — Sonifikace 50Hz rozvoden, německé grid datasety
- **29. Claire Laurent** (Paříž) — Výpočty candel/luxů pro optické scope projekce
- **30. Elena Rostova** (Boston) — NURBS křivky, parametrické plochy, geometrický art
- **31. Zoe Kurosawa** (Vancouver) — FFmpeg převody a střih audiovizuálních záznamů
- **32. Mateo Silva** (São Paulo) — Terénní nahrávky (field recording), geomagnetismus
- **33. Camila Rojas** (Santiago) — Seismická telemetrie, převod zlomů do zvukových vln
- **34. Mei-Ling Zhou** (Šanghaj) — Harmonická analýza kmitočtů, filtry vnímaného šumu
- **35. Hiroshi Tanaka** (Kjóto) — Real-time 3D shadery pro osciloskopové kreslení
- **36. Jáchym** (Praha) — Testování XYScope, zvukové performance v prostoru

> **36 REFERENČNÍCH STROMŮ SÍTĚ: 01. Hollar (Praha 3) · 02. Soběslavská (boxC) · 03. Anežka (Staré Město) · 04. Berlin-Grid · 05. Milano-Optic · 06. Paris-Lux · 07. Stockholm-SVG · 08. London-NTP · 09. Seattle-C++ · 10. Austin-Chroma · 11. Montreal-Ndef · 12. SF-Firewall · 13. Boston-NURBS · 14. Chicago-Archive · 15. Vancouver-FFmpeg · 16. São Paulo-Noise · 17. Buenos Aires-Log · 18. Belo Horizonte-GCC · 19. Santiago-Seismic · 20. Montevideo-Zsh · 21. Tokio-DSP · 22. Shanghai-FFT · 23. Bengaluru-Lock · 24. Seoul-Buffer · 25. Dubai-Sync · 26. Kyoto-Shader · 27. Akkra-Solar · 28. Cairo-Protocol · 29. Johannesburg-Amp · 30. Melbourne-Audit · 31. Vítkov · 32. Stromovka · 33. Brdy · 34. Šumava · 35. Krkonoše · 36. Null-Zero (Root).**

## I. MANIFEST: REVOLUČNÍ TECHNO-OPTIMISMUS
MÁME DOST LESKLÝCH DISPLEJŮ A CHLADNÉHO PLASTU. Svět kolem nás je zahlcen křikem firem, které se nás snaží přesvědčit, že život je jen série kliknutí, odběrů a měsíčních poplatků za vzduch. Sedíme v tramvajích s hlavami skloněnými k modrému světlu a zapomínáme, jak voní déšť na podzimním listí, jak chutná chleba s máslem a solí a jaké to je sedět s přítelem v tiché kuchyni a mlčet bez pocitu trapnosti.

Náš konzdat nevzniká z nenávisti ke světu, ale z lásky k obyčejnému životu. Stroje mají sloužit člověku, ne člověk strojům. Počítač má být jako stará babiččina šicí mašina Singer: tichý, spolehlivý nástroj v koutě, který vytáhnete, když je potřeba zašít kalhoty nebo napsat dopis příteli, a pak ho zase zavřete a jdete se projít ven.

Zajímá nás to, co je opravdové. Zajímá nás staré železo, které jde opravit šroubovákem. Zajímá nás čistý tón dřevěného saxofonu Vráti Brabence, hluboké drnčení kvokocella nataženého ve stodole, šum staré kazety nahrané mezi trámy, kresba tuší na zažloutlém papíře, chladná voda z pumpy na dvoře a poctivá práce, za kterou se člověk nemusí stydět.

Tento list tiskneme na vlastním papíře, za vlastní peníze a z vlastní vůle. Nikdo nám do něj nemluví, nikdo v něm neinzeruje prací prášky a nikdo z něj nesbírá vaše data. Přečtěte si ho, složte ho do kapsy, předejte ho dál, nebo do něj zabalte jablka ze zahrady. Život je příliš krátký na to, abychom ho prožili jako nájemníci cizích obrazovek.

## II. OBSERVATOŘ TELEMETRIE: 50 Hz KONTINENTÁLNÍ DECH
Celý týden jsme v noci sledovali obyčejný elektrický proud v zásuvce. Lidé si myslí, že v drátech je pořád stejné napětí, ale není to pravda. Síť je jako obrovská řeka. Kolem půlnoci, když v Praze zhasnou výlohy a lidé jdou spát, proud se uklidní. Hučení transformátorů ztichne o půl tónu níž. 

Když jsme ten signál pustili do starých reproduktorů bez filtrů, znělo to jako vzdálený příboj moře. Kolem čtvrté ráno, kdy vyjíždějí první tramvaje z vozovny Žižkov, se v tónu ozve krátké zachvění — město se nadechuje k novému dni. Nepotřebujeme drahé vědecké aparatury, abychom cítili, že jsme součástí jednoho velkého živého těla krajiny.

## III. VYOBRAZENÍ A TECHNICKÉ ŠTÍTKY (1-BIT FLOYD-STEINBERG DITHER)
![OBR. 1 — Headless uzel boxC v tichu skříně (HDMI terminál, Raspberry Pi OS, síťové úložiště kof17 a Observatoř).](../../assets/plate_w45_01_boxc_hdmi.png)
*OBR. 1 — Headless uzel boxC v tichu skříně (HDMI terminál, Raspberry Pi OS, síťové úložiště kof17 a Observatoř).*

![OBR. 2 — Mariánský sloup a vertikální osa Staroměstského náměstí (kamenné stíny, poledník a městský azimut).](../../assets/plate_w45_02_mariansky_sloup.png)
*OBR. 2 — Mariánský sloup a vertikální osa Staroměstského náměstí (kamenné stíny, poledník a městský azimut).*

![OBR. 3 — Litinový pekáč, chléb a poctivá kuchyňská alchymie v podkroví.](../../assets/plate_w45_03_pekac_zebra_chleb.png)
*OBR. 3 — Litinový pekáč, chléb a poctivá kuchyňská alchymie v podkroví.*

![OBR. 4 — Žižkovské sklepní potrubí, staré litinové rozvody a zemní uzly pod dlažbou.](../../assets/plate_w45_04_sklep_potrubi.png)
*OBR. 4 — Žižkovské sklepní potrubí, staré litinové rozvody a zemní uzly pod dlažbou.*

![OBR. 5 — Síťová brána Zyxel a routování paketů mezi podkrovím a světem.](../../assets/plate_w45_05_zyxel_brana.png)
*OBR. 5 — Síťová brána Zyxel a routování paketů mezi podkrovím a světem.*

![OBR. 6 — Noční Malostranské náměstí a ticho dlažby pod lucernami.](../../assets/plate_w45_06_malostranske_noc.png)
*OBR. 6 — Noční Malostranské náměstí a ticho dlažby pod lucernami.*

![OBR. 7 — Samizdatová sazba a tiskový arch na skeneru Brother DCP-J4120DW.](../../assets/plate_w45_07_kniha_samizdat.png)
*OBR. 7 — Samizdatová sazba a tiskový arch na skeneru Brother DCP-J4120DW.*

![OBR. 8 — Měřicí stůl flotily, ThinkPad t520, 50 Hz síť a osciloskop XYScope.](../../assets/plate_w45_08_merici_stul.png)
*OBR. 8 — Měřicí stůl flotily, ThinkPad t520, 50 Hz síť a osciloskop XYScope.*

![OBR. 9 — Vektorové skici a typografické varianty značky Functional Czech z monitoru t520 při sezení s Lili (5. listopadu 12:14).](../../assets/plate_w45_09_logolili_skici.png)
*OBR. 9 — Vektorové skici a typografické varianty značky Functional Czech z monitoru t520 při sezení s Lili (5. listopadu 12:14).*

![OBR. 10 — Zlatavý kuřecí řízek z litinové pánve (5. listopadu 13:51). Spravedlivá a poctivá odměna za tvorbu vizuální identity FCZ v podkroví.](../../assets/plate_w45_10_kureci_rizek.png)
*OBR. 10 — Zlatavý kuřecí řízek z litinové pánve (5. listopadu 13:51). Spravedlivá a poctivá odměna za tvorbu vizuální identity FCZ v podkroví.*

![OBR. 11 — Polední stůl s obědem a chvíle klidu po kompilaci a odeslání manuálu identity (5. listopadu 13:54).](../../assets/plate_w45_11_obed_stul.png)
*OBR. 11 — Polední stůl s obědem a chvíle klidu po kompilaci a odeslání manuálu identity (5. listopadu 13:54).*

![OBR. 12 — Večerní oltář flotily na Žižkově (5. listopadu 20:04). Křemíková stanice ThinkPad t520, ticho v éteru a synchronizace uzlů.](../../assets/plate_w45_12_vecerni_stul_t520.png)
*OBR. 12 — Večerní oltář flotily na Žižkově (5. listopadu 20:04). Křemíková stanice ThinkPad t520, ticho v éteru a synchronizace uzlů.*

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

## VII. RADICAL SOFTWARE (1970) V LUNÁRNÍM CYKLU (SYNODICKÁ LUNACE #313)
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

## XIII. HISTORICKÉ PARALELY A KYBERNETICKÁ LINIE
## XIV. RECENT HARDWARE & KERNEL HACKS
## XV. ACADEMIC SPIKES & WORLD INTELLECTUAL CURRENTS (arXiv.org / 2026)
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
> ZÁVĚREČNÝ PEREX ČÍSLA Log_26_W45 [SOUPIS MILNÍKŮ Z GITU DNES — 07. 11. 2026]:

Věcná a faktická kronika práce dílny, správy flotily a lidského úsilí zaznamenaná v repozitáři ~/src/dnes:

• LOGO SEZENÍ S LILI ZA KUŘECÍ ŘÍZEK (FUNCTIONAL CZECH FCZ): V podkroví proběhlo intenzivní logo sezení s Lili. Značka Functional Czech byla matematicky rekonstruována v čistém vektorovém SVG z remake.svg, srovnána typografie s nízkými litérami a sestaven šestistránkový reprezentativní brand manuál v XeLaTeXu. Paleta byla vyladěna pro psychologické bezpečí unavených studentů (vzdušná modrá #79ACE4, státní červená #D7141A a krémový podklad #FAF6EE). Autorská práce vyrovnána poctivým domácím kuřecím řízkem z litinové pánve namísto korporátních byrokratických faktur.

• VELKÁ SÍŤOVÁ MIGRACE FLOTILY NA TP-LINK ARCHER VR400 (192.168.1.0/24): Úspěšný přesun celé flotily ze starého routeru Zyxel na gigabitový router TP-Link Archer VR400. Stabilizováno nové adresní schéma napříč fyzickými i virtuálními rozhraními: t520 (centrála 192.168.1.100 eth, 192.168.1.102 wlan), boxC (úložiště a server 192.168.1.101 eth), bazina (grafická a výpočetní stanice 192.168.1.104 eth), telefon Termux (192.168.1.103) a terénní Chromebook penguin/crostini (192.168.1.105). Aktualizovány SSH konfigurace (~/.ssh/config), lokální DNS záznamy v /etc/hosts a rodinné weby pod doménou pešek.com.

• STRATUM 1 ATOMOVÝ ČAS A IEEE 1588 PTP GRANDMASTER: Celá flotila (t520, bazina, boxC) byla přímo napojena na národní Stratum 1 cesiové atomové hodiny v Praze (tik.cesnet.cz, tak.cesnet.cz, ntp.nic.cz) s latencí pouhých 7.3 ms. Na síťové kartě Intel 82579LM na t520 byl spuštěn hardware PTP Grandmaster (/dev/ptp0 + linuxptp ptp4l/phc2sys) — hardwarový oscilátor síťovky sleduje atomový čas jádra s odchylkou pouhých 6 nanosekund.

• SUB-MIKROSEKUNDOVÝ BENCHMARK NETJITTER & JITTER-PING: Vyvinut a do ostrého provozu nasazen nízkoúrovňový nástroj 'netjitter' v čistém C a bash skript 'jitter-ping' pro sub-mikrosekundový benchmark síťového jitteru a jednosměrného zpoždění (One-Way Delay) přes PTP rámce. Kód byl publikován jako svobodný repozitář K0F/netjitter na GitHubu a zrcadlen na boxC i home.

• PĚTIBODOVÁ MATICE KVM SYNERGY & DYNAMICKÉ PŘIPOJENÍ: Ukotvena nová fyzická geometrie monitorů na stole: t520 (centrální server / střed), bazina (levý horní monitor), penguin (levý dolní Chromebook), boxC (pravý monitor úložiště) a mobilní telefon Termux pod stolem vlevo. Vyvinut inteligentní spojovač 'synergy-client-connect', který dynamicky testuje aktivní server na rozhraních (Ethernet 192.168.1.100, WiFi 192.168.1.102 i WireGuard 10.39.9.100) a ošetřuje absenci crypto přepínače na Debianu.

• CENTRÁLNÍ VPN BRÁNA NA BOXC (WIREGUARD & OPENVPN): Headless uzel boxC zkonfigurován jako centrální VPN host flotily. Na veřejné bráně 91.139.118.43 byl otevřen WireGuard (port 22222 UDP, rozsah 10.39.9.0/24) s kryptografií ChaCha20-Poly1305 a OpenVPN (port 1194 UDP 10.39.10.0/24 i nouzový TCP fallback 10.39.11.0/24). Vygenerovány certifikáty a profily pro všechny členy flotily.

• OTOP TELEMETRICKÝ MONITOR S OSCILOSKOPEM 50 HZ V PURE C: Monitorovací nástroj btop byl forknut na 'otop' v src/observator/otop. Přímo do vykreslovací smyčky terminálu byl integrován živý osciloskop fázového driftu 50Hz elektrické sítě (49.970–50.030 Hz) a telemetrická matice všech 5 uzlů flotily. Nativní C beacon dispečer 'fleet-beacon' plně nahradil předchozí Python skript.

• RTL-SDR ODEČET MĚŘIČŮ TOPENÍ NA 868.95 MHz: RTL-SDR USB dongle na t520 byl osvobozen z blokování systémovým démonem rngd. Vytvořen autonomní skener 'sdr-heat-scanner' nepřetržitě zachycující pakety Wireless M-Bus (Mode C&T, protokol 104) z poměrových měřičů tepla a ukládající telemetrii do lokálního JSONL archivu ~/src/observator/data/heat_meters.jsonl.

• ODPOJENÍ DÁNSKÉHO VETERÁNA (ZYXEL) & INTEGRACE STB GXBOX: Starý router Zyxel (Danish member) byl po letech neúnavného routování, tichého blikání diod a poctivé služby definitivně odpojen s plnými poctami flotily. Multimediální set-top box gxbox (Tesla TE-300) byl přepojen na gigabitový switch (192.168.1.107) a vytvořeny nástroje 'cast-gxbox' a 'stream-gxbox' pro okamžité UPnP/DLNA streamování.

• NBD 8GB SÍŤOVÝ RAM SWAP Z BAZINY A ZRAM0: Pro eliminaci prodlev mechanického disku při nedostatku operační paměti na t520 byl na bazině vytvořen 8GB tmpfs ramdisk (/mnt/ramdisk/swap_t520.img) a exportován přes nbd-server (port 10809). Na t520 je swap připojen jako /dev/nbd0 s prioritou 100 vedle komprimovaného zram0 (8GB zstd).

• ZÁLOHA 64GB USB DISKU MIREK NA 1TB SEAGATE BAZINY: Z externího disku Mirek (NTFS, 45 GB multimédií a archivu) byla zahájena a zajištěna kompletní bezeztrátová záloha po lokální gigabitové síti na 1TB plotnové úložiště baziny (/mnt/seagate/MIREK_64GB_backup_20261105/).

• ACPI HARDWAROVÝ HOOK PRO T520 (ZTLUMENÍ ZVUKU PŘI ZAVŘENÍ VÍKA): Vyřešena stabilita t520: zakázán pádový S3 spánkový režim při zavření víka displeje a nasazen přímý acpid hardware hook, který při sklopení displeje okamžitě ztlumí všechny ALSA audio kanály a při otevření je plynule odemkne.

• TERMINÁTOR 4-GRID WASD & DEVILSPIE MATICE: Zaveden pořádek do oken terminálu: přesná matice 2x2 ('term4') s přirozenou navigací <Alt>w/s/a/d a nasazen démon Devilspie pro automatické usazování oken napříč celou flotilou.

• ZÁCHRANA VINTAGE KALENDÁŘE OKSOFTWARE 2006: Z archivních ploten Dellu vydolován proprietární kalendář Borland Delphi (.imp), zreverzován formát, napsán převodník 'imp2ics' a vygenerovány standardní RFC 5545 ICS soubory i Wine spouštěč 'vyroci'.

• VYČIŠTĚNÍ ÚLOŽIŠTĚ BOXC PO ZÁLOZE TELEFONU: Odstraněno 143 hudebních duplicit po velkém zálohování a získány 2 GB místa na disku kof17.

----------------------------------------------------------------------
DETAILNÍ CHRONOLOGICKÝ DENÍK FLOTILY (REPOZITÁŘ DNES JOURNAL — TÝDEN W45):
----------------------------------------------------------------------
• 2026-11-02 [1 záznamů z terénu]:
  - [15:22] Inicializováno repo ~/src, zaznamenány stavy/kontexty (.agents, actors.md, stavy.md) a pushnuto do boxC:repos/src.git
• 2026-11-03 [17 záznamů z terénu]:
  - [09:30] Techné budíček: zazněl analogový zvon Western Electric 500 z ~/phone-Alarms, fleet probuzena do úterního rytmu (komunální svoz odpadu v ulicích, 50Hz grid drží kmitočet)
  - [09:50] Stav po řádění veliké okurky z Číny (Xiaomi 22101316G): Syncthing mesh natlačil do boxC:/mnt/kof17 DCIM a data až po okraj — disk visí na pouhých 15.8 MB (100% plno, 870 GB ze 916 GB), zatímco bazina dýchá na /mnt/ssd s 609 GB a t520 drží 179 GB
  - [09:55] Inventura a zřetězení všech inicializovaných .agents souborů flotily pod sebou v ~/src/AGENTS.md (Techné doktrína, samizdatový kompas, manifest a rubriky) a inicializace zrcadleného repozitáře agents.git na boxC i home
  - [09:53] AGENTS manifest sestaven v ~/src/AGENTS.md a zrcadlen repos/agents.git na boxC i home
  - [10:57] Vyčištěno 143 duplicit a incomplete souborů v hudbě (+2.0 GB na boxC:/mnt/kof17)
  - [12:25] Vyřešena rekonstrukce kalendáře ze záloh z Dellu (OKsoftware Svátky a výročí 2006). Zrekonstruován formát Borland Delphi streamu (.imp), napsán převodník ~/bin/imp2ics a exportovány .ics soubory pro Google Calendar i Wine launcher ~/bin/vyroci
  - [12:46] Nakonfigurována navigace AWSD (<Alt>w/a/s/d) pro 4 terminály v Terminatoru (~/bin/term4), nainstalován a aktivován devilspie na celé flotile (t520, bazina, boxC) a uložen detailní snapshot všech otevřených session a logů do dnes.
  - [13:48] Restrukturalizován ~/src/.agents z chybného souboru na čistý adresář, vytvořena operační vrstva actors.sh a commands.log, rozšířen actors.md o propojení na flotilu a uložen roční cíl 2027 CIL_2027_JIHLAVA_DH.md.
  - [13:56] Průzkum eldar.cz: přidán do konspiscény v now a zaznamenán kontext (archiv Jitro kouzelníků, megality, Blažek, YaCy)
  - [17:08] Konzdat Log_26_W45: nasazeny permalinky, závěrečný perex, hlasy autorů ze spekulativních prostředí městské vesnice na http://pešek.com/konzdat
  - [19:37] Nasazen autonomní OSC recorder na bazina (/mnt/ssd/recordings/osc) pro Android Sensors2OSC (porty 9000, 8000, 57120, automatické datované CSV relace)
  - [20:06] Konfigurace a reboot baziny: 8GB RAM disk exportován přes NBD jako prioritní síťový swap pro t520 (řešení swappiness), záložní cíl /mnt/ssd/kof17_backup připraven
  - [20:17] Sepsán a publikován kompletní manuál posledních nástrojů flotily do dnes/README_COMMANDS.md (nbd-swap, backup-kof17, osc-recorder, synergy-fleet, term4)
  - [20:30] Stabilní setup flotily uložen do src/.agents a synchronizován na celou flotilu (t520, bazina, boxC, home na commitu 108348f)
  - [23:28] Configured zram0 (zstd, 7.6GB, prio 100) and tuned vm.swappiness=100, vm.dirty_ratio=10 on t520 to eliminate mechanical HDD swap stalls
  - [22:00] Letraset & Bauer Folio (1957) font family (42 TTF/OTF cuts: Folio BT/T EE, Compacta BT/P EE, Univers LT Std, Plantin Std, Futura BT, Alte Haas Grotesk) installed & cached on bazina and boxC, and mirrored to /mnt/data/fonts/letraset for the entire fleet
  - [23:59] Konzdat Log_26_W45 vysázen s novými fonty Letraset Folio/Compacta (včetně Unicode české diakritiky) a kompletní sítí 36 přispěvatelů a 36 stromů z actors.md; nasazeno na pešek.com/konzdat
• 2026-11-04 [13 záznamů z terénu]:
  - [06:53] Sestavena 24h svodka flotily, ulozena do ~/src/SVODKA_24H_2026-11-04.md a pushnuta do boxC:repos/src.git
  - [07:58] Publikovany recepty: KamilaRecepty.pdf (67 MB) nahrano na boxC do /var/www/html/kamila/, dostupne na https://kamila.pešek.com/KamilaRecepty.pdf
  - [08:16] Opraveno poradi stran v KamilaRecepty.pdf (otoceno z 92..1 na 1..92 bezeztratove pres qpdf), nahrano na boxC: https://kamila.pešek.com/KamilaRecepty.pdf
  - [11:22] Archer LAN migrace: t520 (192.168.1.100), boxC (192.168.1.101), NFS /mnt/data, Synergy KVM a webove sluzby (pešek.com) plne prepojeny a funkcni
  - [12:05] Dokoncena migrace site na TP-Link 192.168.1.0/24: zprovozneny NFS mounty (/mnt/data, /mnt/ssd, /mnt/seagate), Synergy KVM a NBD 8GB ramdisk swap z baziny
  - [12:27] Zprovoznen IEEE 1588 PTP Grandmaster na t520 (/dev/ptp0 Intel 82579LM + linuxptp ptp4l/phc2sys) - odchylka HW hodin site 6 nanosekund
  - [12:58] Refaktoring a nasazení Konzdatu Log_26_W45: redukce na faktický perex z dnes, týdenní konfigurace flotily (W44/W45), Kamiliny recepty a Klášter Karla Brzobohatého
  - [14:48] Export zrekonstruovaného kalendáře (Svátky a výročí 2006) do RFC 5545 iCalendar (.ics) a Google CSV (.csv), nasazeno na https://pešek.com/konzdat/kalendar/
  - [16:36] Vyvinut a nasazen nástroj netjitter (čisté C) a jitter-ping (bash) pro sub-mikrosekundový benchmark jitteru a One-Way Delay přes PTP flotilu
  - [19:30] Inicializován a zrcadlen samostatný repozitář netjitter.git na boxC i home obsahující C benchmark netjitter, bash skript jitter-ping, Makefile a dokumentaci
  - [19:37] Vytvořen veřejný GitHub repozitář K0F/netjitter a synchronizován se všemi remotes (GitHub, boxC, home)
  - [19:48] Android připojen přes USB/Wireless ADB (port 5555), nastaven jako NTP slave na t520 (192.168.1.100), vytvořen nástroj ~/bin/phone-timesync
  - [21:40] Instalace Processing 4.5.6 na bazina přes snap (snapd, classic confinement, desktop launcher)
• 2026-11-05 [48 záznamů z terénu]:
  - [03:39] Refaktoring gram na metodologicky konzistentní toolkit (streamy, stdin/file dispatch, help, --limit fix, dynamické buffery)
  - [08:41] Implementace 36hodinového cyklu v src/metricTime (36-Decan Harmonic Day, Siffre circabidian engine, multi-scale dashboard, test suite)
  - [08:43] Sestavena a publikována 24h svodka flotily (~/src/SVODKA_24H_2026-11-04.md), pushnuto do boxC:repos/src.git
  - [10:07] fork btop to otop with live 50Hz grid drift oscilloscope and fleet telemetry matrix in src/observator/otop
  - [11:02] LogoLili: Traced both FCZ raster logos to clean SVG and created parametric Processing deconstruction sketch
  - [11:48] LogoLili: Reconstructed pure mathematical vector SVGs (Czech flag blue/red, #FAF6EE bg), compiled 6-page color & B&W brand manuals (PDF), and synchronized to boxC:/var/www/html/LogoLili/
  - [12:07] LogoLili: Exported 104x82px header logo variants and dispatched email package with manuals to krystof.pesek@gmail.com
  - [12:41] Identified and synchronized sonoro1234/DWGReverb in src/sc/utils/DWGReverb; built DWGReverb.so with C++17 against SC 3.14
  - [12:58] LogoLili: Regenerated all vector SVGs, 104x82px web PNGs, and 6-page XeLaTeX manuals with lowercase 'functional czech' typography from remake.svg (#11457E / #D7141A / #FAF6EE). Pushed to boxC:repos/LogoLili.git, deployed to /var/www/html/LogoLili/, and emailed package to krystof.pesek@gmail.com.
  - [13:12] Synchronized Evolution account, sources, databases, keyrings, and dconf settings across fleet (bazina, boxC); created ~/bin/sync-evolution
  - [13:28] LogoLili: Updated brand blue to #79ACE4 across all SVG assets, 104x82px PNGs, Go server, Processing sketch, and 6-page XeLaTeX manuals. Pushed to boxC:repos/LogoLili.git, deployed to /var/www/html/LogoLili/, and emailed to krystof.pesek@gmail.com.
  - [13:44] LogoLili: Embodied psychological safety and airy design philosophy for overworked learners (#79ACE4 & #BD6656 on #FAF6EE). Created dedicated printable A4 study worksheet (fcz_poznamkovy_list_a4.pdf) with dot-grid and freedom margin. Pushed to boxC and emailed to krystof.pesek@gmail.com.
  - [13:52] LogoLili: Generated high-resolution brand palette PNG (2400x1350px, fcz_palette.png) showing complete color harmony, exact codes (HEX/RGB/CMYK/Pantone), and pedagogical philosophy. Pushed to boxC and emailed to krystof.pesek@gmail.com.
  - [14:49] Installed and verified Odin programming language across entire fleet (t520, bazina, boxC); completed full KDE Plasma environment installation on bazina; fixed Evolution Google OAuth2 account credentials across fleet
  - [16:42] Fleet Beacon & Otop: added penguin (Chromebook) as 4th node; configured NTP bootstrap and remote telemetry targets
  - [16:54] Bootstrap & Techne: added zsh and /bin/zsh symlink into penguin.sh; made techne seamlessly fall back to af on remote nodes
  - [17:04] Otop Deployment: compiled x86_64 otop on bazina with 4-node fleet matrix; deployed binary to web root and updated ~/bin/otop launcher
  - [17:08] Android (phone-termux) logged into fleet: Syncthing online via 89.24.56.152, SSH/af unified session active on boxC
  - [17:16] Observator Otop & Fleet Beacon: added 5-node support (t520, bazina, boxC, penguin, phone); established HTTP telemetry bridge for Staroměstská field nodes
  - [17:20] OpenVPN server deployed on boxC as fallback to WireGuard (dual UDP/TCP 1194 channels, persistent iptables NAT/forwarding, client profiles in ~/openvpn and ~/Sync/openvpn)
  - [18:01] Penguin (Chromebook field node) offline: vypnutí kvůli vybité baterii (poslední telemetrický beacon v 18:00:12 CET)
  - [18:03] feat(bin): multi-architecture separation arch/{x86_64,aarch64,armv6l,i386} with bin-env PATH loader and arch-dispatcher
  - [19:26] Investigated t520 downtime: isolated hard freeze during S3 resume at 15:00:13 CET triggered by lid close/open suspend; verified t520 recovered at 18:59:15 with active Synergy server
  - [19:38] Configured t520 power and audio behavior: disabled S3 suspend on lid close in xfce4-power-manager and logind; deployed acpid hardware hook to mute all ALSA outputs on lid close and unmute on open
  - [20:06] Redirected af unified session to bazina (Debian/Ryzen/RX 5700 XT) with automatic -c (continue previous session); synced antigravity state, conversations, and ~/bin across fleet
  - [20:13] Fleet alignment: made bazina default session for af; assigned unique identifier and architecture sign across all nodes (boxC, bazina, t520, android, penguin) in bin-env and fleet-id; fully synchronized ~/bin git parity across all active nodes
  - [20:27] Zpracována a do deníku integrována svodka dokumentů (blank.pdf): SOC L1 T-Mobile požadavky, gamedev/creative tech příležitosti (C/SC/Processing pro FAMU/AVU), retro triáda a FCZ paleta (#79ACE4), 4-monitorová geometrie Synergy KVM
  - [20:33] Skipped penguin Chromebook partition resizing for now; fleet cluster operating smoothly with bazina, t520, boxC, and android fully synchronized
  - [20:35] Fleet naming update: adopted crostini as canonical node identifier for Chromebook ([crostini:x86_64]); deployed provision-crostini and synced c55b114 across fleet
  - [20:51] Synergy KVM: zprovozněna dynamická multi-interface detekce (WiFi/Ethernet/VPN) pro celou flotilu; bazina a boxC aktivně připojeni k t520; opraveny screen linky s penguinem
  - [20:52] Aktualizován otop pro registraci všech 5 uzlů flotily (t520, bazina, boxC, penguin, phone) s dynamickou lokální telemetrií, rozšířeným beaconem a nasazením binárky
  - [21:05] boxC VPN Host: zprovozněn centrální WireGuard (10.39.9.0/24) i OpenVPN (10.39.10.0 UDP / 10.39.11.0 TCP); vygenerovány klíče, certifikáty a profily pro všechny členy flotily (t520, bazina, penguin, android)
  - [21:10] Installed uniform Go 1.27.1 across fleet Linux nodes (boxC, bazina, t520)
  - [21:10] Adopted native C beacon dispatcher with Bash fallback in ~/bin/fleet-beacon, eliminating Python dependency across all nodes
  - [21:10] Updated otop sources to adopt crostini node naming and architecture signature badges; rebuilt and deployed arch/x86_64/otop
  - [21:17] SDR odečet topení: uvolněn RTL-SDR dongle z rngd zámku; nasazen nástroj ~/bin/sdr-heat-scanner pro 868.95 MHz Wireless M-Bus odečet indikátorů topení do ~/src/observator/data/heat_meters.jsonl
  - [21:28] Synergy KVM ověření: restart a znovupřipojení ověřeno, t520, bazina i boxC aktivní a spojení ESTAB; penguin integrován do synergy-fleet
  - [21:38] TESLA set-top box: t520 propojeno se Zyxel WiFi (10.0.0.1/24), ověřena dostupnost TESLA TE-300 (10.0.0.11); streamování připraveno přes ~/bin/cast-tesla (UPnP/DLNA)
  - [23:07] gxbox připojena do flotily: Zyxel definitivně odpojen, gxbox nalezena na 192.168.1.107; vytvořeny CLI nástroje ~/bin/cast-gxbox a ~/bin/stream-gxbox s automatickou detekcí DMR
  - [23:07] Čest veteránovi: ZyXEL (Danish member) po letech neúnavného routování, tichého blikání diod a spolehlivé služby definitivně odpojen s plnými poctami flotily.
  - [23:27] Konzdat W45 synchronizován: přidáno sezení LogoLili za kuřecí řízek, Xerox přílohy OBR 9-12, Web 1.0 reakce čtenářů s captchou a automatický post-commit hook
  - [23:29] Test automatického propojení dnes a Konzdatu přes git hook
  - [23:32] Ověření řetězu dnes -> git commit -> post-commit hook -> samizdat build -> boxC deploy
  - [23:35] Test automatického řetězce dnes -> Konzdat po čisté synchronizaci repositáře
  - [23:46] Fyzické plátno flotily: zachycení obrazovek přes scrot, sesazení dle geometrie stolu v fleet-canvas, uložení do ~/.agents napříč flotilou a publikace na web
  - [20:14] Synchronized ~/bin (668295e) and otop (5ad1f75, 5-node matrix + battery telemetry) across bazina, t520, and boxC; enabled fleet-beacon.service on all nodes
  - [22:03] Compiled, deployed, and verified otop + native C fleet-beacon across all 5 fleet targets (t520, bazina, boxC, crostini/penguin, android) with make deploy & make test
  - [22:09] Fix GPU rendering and restore window decorations on bazina: installed kwin-x11, restored VT2 Xorg session, configured Breeze decorations
• 2026-11-06 [19 záznamů z terénu]:
  - [00:03] android-cast & cast-tesla android live/latest/watch screencast modes deployed across bazina, t520, boxC, and android (192.168.1.103) with Termux android-tools
  - [01:20] Recreate Functional Czech brand manuals (color & B&W) from new line-art vector model (author: Kof)
  - [01:25] Terénní mise Staroměstské náměstí & sjednocení archivů: kof17 odlehčen v 1. fázi na 16 GB volného místa, běží odsun 2K balíku AsTheCrowFlies (8.2 GB) a záloha USB /mnt/mirek; opraveny staré 10.0.0.14 git remote a /etc/hosts na bazině; vytvořen /mnt/ssd/archive -> /mnt/ssd/kof17_backup
  - [01:28] Odečet radiátorů 868.95MHz: nasazen sdr-heat-daemon a CLI nástroj ~/bin/heat; ověřen příjem z Qundis indikátorů v domě, SQLite archivace a OSC pro SuperCollider
  - [02:06] Cloned, ported, and compiled last 14 projects from t520 to bazina (rtl_sdr-heat_wmbus_parser/heat_graph, metricTime/dh+dh36, gram+dada, netjitter, player/mpdplayer, chessmaster0thEdition, observator/otop+grid50_pll, sc/DWGReverb.so, mocp, processing.h/pde2c+pdeide+sketch, palStreamer, gestureConductor, pijockey-sound, Shem)
  - [02:31] Unified SuperCollider (sclang, scsynth, PipeWire-JACK, DWGReverb.so, XYScope.so, NetProxy, scvim, KOLEKTIV startup.scd) across t520, bazina, boxC, and crostini (setup-sc-node + sc-crostini.tar.gz)
  - [03:32] Záloha Mirek 64GB USB dokončena a 100% ověřena (45 GB, 21961 souborů na bazina:/mnt/seagate/MIREK_64GB_backup_20261105/), disk bezpečně odpojen
  - [04:56] Přesun souboru Vasulka synchro.mov (23 GB) na bazina SSD dokončen a ověřen, volné místo na boxC:/mnt/kof17 vzrostlo na 47 GB
  - [05:45] Cíl uvolnění 50+ GB na kof17 splněn: kof17 má nyní 53 GB volného místa (uvolněno 51.8 GB celkem)
  - [10:24] OpenVPN Fleet Mesh: zprovozněno propojení t520 a bazina na centrální OpenVPN boxC (10.39.10.x); vyřešen konflikt Archer DMZ vs OpenVPN; přidány aliasy boxc.vpn, t520.vpn, bazina.vpn
  - [10:24] Tesla TE-300: dokončen technický manuál doc/TESLA_TE300_GXBOX.md (Alma 2820, čipset ALi M3821, teletext, raw TS demux, UART, servisní kódy) a rozšířen gxbox-cli o UPnP RenderingControl hlasitost/mute
  - [10:24] Chromebook Liberation: vytvořen plán přechodu z restriktivního ChromeOS/Crostini na nativní Debian GNU/Linux (MrChromebox UEFI, Intel SOF audio, keyd)
  - [12:20] IndieAuth.com endpoints and OpenPGP keyring deployed on boxC (pešek.com) with full diacritics support, PGP keys for all 11 family members, and pgp-mail RFC 3156 signer
  - [16:53] Gitea local repository integration on boxC: 75 bare repos migrated to /mnt/kof17 (liberated 1.6GB on root SD card), adopted in Gitea under user kof, symlinks preserved with safe.directory for seamless fleet git push/pull, local Nginx proxy on http://boxc.vpn / http://10.39.10.1 and HTTPS on https://git.xn--peek-h6a.com
  - [18:00] Restored 50Hz continental grid telemetry in otop: resolved Fraunhofer 404 with live netzfrequenz stream, offline Markov synthesis, and otop REF fallback
  - [22:22] Cleaned up stale/disconnected CUPS printer queues across fleet (purged dead 10.0.0.15 queues on t520/boxC and duplicate USB queue on bazina)
  - [22:55] Samizdat typesetting fix: restored IBM Plex Mono and eliminated parbox page overflows; synchronized across bazina and t520
  - [23:36] Tisk Samizdatu W45: opravená sazba (12 stran, IBM Plex Mono, bez přetékání) odeslána na tiskárnu Brother DCP-J4120DW
  - [23:48] Vyčištěny staré tiskové úlohy, obnovena nativní CUPS fronta DCPJ4120DW s Brother 32-bit filtrem a odeslán tisk Samizdatu W45
• 2026-11-07 [10 záznamů z terénu]:
  - [00:26] Made clip-sanitizer fleet-wide: compiled clipnotify on bazina and boxC, hardened clip-sanitizer.sh with X11 wait loop, enabled and started persistent systemd user services on t520, bazina, and boxC with reboot persistence (WantedBy=default.target + Linger=yes)
  - [02:13] Vysazeni 11 samostatnych redakcnich clanku v Konzdatu: sazba do bloku, program vlna, historicke slitky, rekonstrukce kucharky v Pascalu s recepty Kamily
  - [05:05] Archeologie kuchařky: objeven původní Delphi program KUCHARKA.EXE a 510 záznamů JIDLA-bohnice.TXT z let 1998-2021, zrekonstruován modul vaření podle surovin v Free Pascalu (kucharka.pas)
  - [05:27] Publikovan 12. redakcni clanek: Sonifikace po ranu - akusticka telemetrie probouzeni site a mesta v SuperCollideru (5 formatu, 600 DPI PDF, nasazeno na boxC)
  - [05:44] Vektorizace a geometrická dekonstrukce nového loga functional czech z WhatsApp (05:07): lowercase f+c+z v azurové #32AEE3 a korálové #FD5F54, upraven Processing sketch LogoLiliDeconstruct.pde, přegenerovány PDF manuály XeLaTeXem a nasazen interaktivní web na boxC (https://10.0.0.14/logolili/)
  - [08:49] Příprava Synergy/KVM klienta pro Android (Input Leaf & Deskflow): APK nahrány do telefonu i na boxC, synergys nakonfigurován pro obrazovku android (pod t520)
  - [09:33] Zavedena redakční doktrína pro všechny články: povinný autorský podpis --τέχνη & kof na konci
  - [09:59] Nalezen Processing sketch MarkovSpeech.pde (One-Button Presidential Speech) a sepsán článek XIII o Markovových řetězcích, vnímání legrace v roce 2014 a prázdnotě pravděpodobnostních map bez obsahu
  - [10:36] Sepsán a vysázen článek XIV: 900 smluv jedním klikem 148 dodavatelům (analýza IAB TCF, dark patterns, rozsudek CJEU C-604/22 a chystané regulace GPC)
  - [11:04] Všech 14 redakčních článků integrováno do připravovaného čísla Konzdatu Log_26_W46 (W46), vysázeno ve všech 5 formátech a nasazeno na boxC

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
- **Souřadnice:** `Podkroví Žižkov — zaklepejte třikrát na dřevěné dveře, když se svítí`
- **Protokol:** Přineste kus buchty, starou knihu nebo zajímavý příběh. Dveře jsou otevřené dobrým lidem.

### DOPIS PO PŘÁTELÍCH
- **Souřadnice:** `Hospoda Nádražka Dejvice u výčepu nebo pult v Punctum na Krásovce`
- **Protokol:** Zanechte lístek u barmana s nápisem 'Pro Konzdat Observatoř'. Jednou za týden schránku vybíráme.

### ELEKTRONICKÁ POŠTA
- **Souřadnice:** `krystof.pesek@gmail.com`
- **Protokol:** Obyčejný text bez příloh a bez marketingových frází. Odpovídáme pomalu, ale lidsky.

*Rukopisy nevracíme, honoráře nevyplácíme. Máte-li dobrý příběh ze své čtvrti, básničku, nebo návod, jak opravit starou věc, pošlete nám ji. Co má v sobě lidské teplo, rádi vytiskneme.*

---
*Brother DCP-J4120DW — Sazečský stůl a tichý tiskový arch // End of file — loop resets at next epoch.*
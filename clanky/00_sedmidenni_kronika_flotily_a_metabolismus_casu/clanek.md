# PEREX. KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM
> *Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny*  
> **The Observatoř Konzdat** | Perex z repozitáře dnes | 2026-12-27 (Log_26_W51)

![Obr. 0: Topologie a metabolická matice flotily.](../../assets/plate_07_fleet_blueprint.png)

---

Období: **2026-12-21–2026-12-27** | číslo **Log_26_W51**.

Zdrojem perexu je `~/src/dnes/journal.md`; stará generated perex verze se nepřepisuje shora zpaměti.

### 2026-12-21

- **[03:20]** Vodomerka (Wasserlaufer_bei_der_Paarung_crop.jpg) prevedena palettegen -X na 1-bit Xerox, 3 varianty v ~/Downloads/vodomerka_xerox*.png
- **[03:23]** Vysazeno: Konzdat XL (PDF 2 str.) + prednaska facety (slides.pdf/html, speaker_notes.pdf)
- **[03:33]** facety: GitHub K0F/facety + dual pushurl, web kryštof.pešek.com/facety/ (serie: Friendly Fire + Fraktalni facety), karta v rozcestniku, deploy hook na boxC
- **[07:46]** Ranní poznámky [GENERAL] (now, 02:31–07:46, 18 hesel): zita transcendece, povrchove napeti kapalin, pohodli vesmiru, nahlizeni hmoty, \_ (, pre-Planckuv fous, patou dimenzi je nahlizeni na Faceta, Today neni dnes a kocka neni pes., Mandelbroituv syndrom, Fraktalni facety, ohyb svetla, sterbina a intererence, Bohrův usměv, Kofův biject, turbulence::: push a pop, bod zobecnění, Escape velocity, The Overexposeds

### 2026-12-22

- **[00:32]** mid-rekonstruktor rozchozen v /mnt/ssd/src/mid-rekonstruktor a ~/bin/mid-rekonstruktor (t520+bazina), SHA256 parita overena, prevedeny 4 vety Pieces de clavecin (506/1642/2006/1057 not) + SC prehravac play_harpsichord.scd
- **[01:43]** Vytvořen a nasazen flotilový skill firefox-tabs (~/.agents/skills/firefox-tabs + ~/bin/ff-tabs): zero-dep Python mozLz40 dekodér (byte-exact ověřen proti lz4.block), PID ověření lock symlinků, podpora ~/.mozilla i XDG ~/.config/mozilla/firefox, RED/GREEN test (15->1 příkaz), sync-techne na boxC a t520
- **[02:14]** mid-rekonstruktor commit+push (7782a73 na boxC:repos/mid-rekonstruktor.git), napsan C99 MIDI prehravac midplay (harpsi/piano/organ, pw-play --raw, WAV) na t520+bazina + offline piano-roll demo/index.html a Opus ukazky
- **[02:34]** mid-rekonstruktor oholen na minimum (376 KB, 4a63de2), nasazen post-receive hookem na kryštof.pešek.com/mid/ (10/10 HTTP 200) + karta a pill MID v rozcestniku
- **[03:41]** mid-rekonstruktor publikovan na verejne Gitea (git.pešek.com/kof/mid-rekonstruktor, symlink+post-receive.d) i GitHub (K0F/mid-rekonstruktor, dual pushurl, 03b1e2e); spodni odkazy na kryštof.pešek.com/ i /mid/ prepojeny na Gitea (9/9 HTTP 200)
- **[03:49]** mluv prepnut na trismenny provoz 3x8h (06-14 Kasandra, 14-22 eSpeak NG, 22-06 Jirka), commit+push v ~/bin, synchronizovano na bazina + GEMINI.md sync-techne
- **[03:58]** Rozdano flotile (t520, bazina, boxC, android): sjednoceny trismenny mluv a43e71c (SHA256 f929759d, Kasandra+Jirka+espeak-ng) a nativne prelozeny midplay + mid-rekonstruktor (x86_64/aarch64); stika/kapr offline
- **[09:08]** Obousmerny sync GitHub (K0F) <-> verejna Gitea (git.pešek.com/kof): 141 verejnych repozitaru na Gitea (41 zverejneno, 7 migrovano z boxC:~/repos vcetne facety hooku, 89 importovano z GH, 7 FF GH->Gitea), 2 FF Gitea->GH (lagrange, processing.h) + kucharka/markovspeed na GH; 34 soukromych + 13 holych zapsano do /mnt/ssd/src/boxc_only_repos.md
- **[11:39]** k0f.github.io nahostovano na boxC s Ruby 3.1.2 + Jekyll 4.3.1 na https://kryštof.pešek.com/blog/ (1446 HTML stranek, 39.5s, hardlink assets na /mnt/kof17, Ruby plugin prepisujici k0f.github.io/assets -> /blog/assets, nginx try_files, Gitea post-receive.d hook + pill BLOG)
- **[18:59]** videoScripts presunuto z /mnt/ssd/Videos/scripts do /mnt/ssd/src/videoScripts, commit ae40b3f (puvodni soubory + README se znamymi WIP bugy), dual-push na verejnou Gitea (git.pešek.com/kof/videoscripts, 142 verejnych) i GitHub (K0F/videoScripts), HTTP 200 overeno
- **[22:23]** postgen (da3a516) odhardcodován ({{ site.baseurl }}/assets, multi-remote dual push) a nasazen na t520/bazina/android; k0f.github.io sjednoceno na 0e98a8a + boxC k0f-blog-sync.timer
- **[22:32]** Uleva boxC (Gitea RUN_MODE=prod, blokace AI botu 403, telemetry access_log off, katalog-sync presunut na bazina, cisty fstab) + naplanovan nocni offload 94.3 GiB z /mnt/kof17 na /mnt/ssd (2026-12-23 00:15 CET)
- **[23:10]** Konzdat release: Číslo W51 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována
- **[23:16]** Konzdat W51 zveřejněn (Gitea+GitHub 64b8a3c, PII vyčištěno, hook 20-rebuild-konzdat); Gitea krystof (22 veřejných rep); 7 rodinných účtů (Gitea + SFTP chroot :2222, Varianta B obousměrný sync, odebráno sudo, ověřeno živě)

### 2026-12-23

- **[08:09]** Opravena česká diakritika v SempliceRegular (ť, Ť, ď, š, Š, Í, ů, Ů na 125-UPM mřížce), přerendrován WOFF2/TTF a nasazen na kryštof.pešek.com (HTTP 200, 14676 B)
- **[08:21]** Vytvořen pixelový překlad Drkotova fontu GoMotor z gen.go (/mnt/ssd/src/gomotor-pixel): GoMotorPixel (unicase 5x7, WOFF2 2188 B) a GoMotorPixelSC (5x7+5x5, WOFF2 2644 B), 0 off-grid, 0 gray8/16, fpgm+prep+gasp proti FreeType autofit
- **[08:25]** Vytvořen 1px tenký čárový pixelový font GoMotor Thin pro 14px (/mnt/ssd/src/gomotor-pixel/dist/GoMotorThin.{ttf,woff2}, 11x13 px, UPM=1400, WOFF2 2640 B, offgrid=0, gray14=0, gray28=0)
- **[08:37]** Vytvořen 1stránkový tiskový A4 PDF leták (XeLaTeX/TikZ, 26640 B) a interaktivní webové demo fontů GoMotor Thin / Pixel / Semplice CZ na https://kryštof.pešek.com/fonts/ (9/9 HTTP 200), nainstalováno do ~/.fonts
- **[08:41]** Nainstalovány fonty GoMotor Thin, GoMotor Pixel, GoMotor Pixel SC a opravený Semplice Regular na t520, bazina i boxC (odstíněn starý SEMPRG.TTF, 12/12 fc-match OK) a publikovány repozitáře kof/gomotor-pixel a kof/semplice-cz na boxC Gitea (HTTP 200)
- **[08:48]** Přestavěna česká diakritika v GoMotor (gen.go, gen_font.py, plot_clanek.py -> GoMotor.ttf v0.2, izotropní Zlatý řez 8:13: háček 63.2°, čárka 58.4° /, čtvercový kroužek 10×10) i v GoMotorThin 14px (3:2 ~ 67.4°), aktualizován leták, web a ~/.fonts napříč flotilou
- **[09:00]** Vygenerován a odeslán do tisku (Brother DCP-J4120DW, BRResolution=Best, Mono) kombinovaný 1-bit 600 DPI A4 testovací arch gomotor-dlazdice-a4-600dpi.pdf (nahoře 2×2 zmenšený leták 300 vs 600 DPI, dole 1:1 mikrotisk + schodiště + optické mřížky 1–4 body), publikován na kryštof.pešek.com/fonts/
- **[09:07]** Přestavěn zkušební A4 arch na striktní 1:1 dot=px (4808×6868 @ 600 DPI = přesný HW buffer Brother DCP-J4120DW, 0 byte diffs / 33M bodů přes psconvertij2), nahoře 2×2 @ 300 DPI vs 4×4 @ 600 DPI nativní mini-letáky bez přepočtu, odesláno jako bit-exact PS s BRBiDir=OFF BRResolution=Best
- **[10:30]** Konzdat release: Číslo W51 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována
- **[10:39]** fin-tisk 600 DPI Best/Mono/BiDir=OFF/dot=px default, spoluautorství Kof & Techné v GoMotor/GoMotorThin v1.1 (100/143 glyfů), 43/43 Konzdat PDF s GoMotorThin, weby #e6e6e6 (HTTP 200), sync-techne

### 2026-12-24

- **[00:55]** boxC anti-bot kill & Nginx upstream ochrana: nftables drop 4 /24 (108.171.195.0/24, 205.164.33.0/24, 74.7.227.0/24, 16.216.94.0/24) + ss -tK kill živých socketů, /etc/nginx/conf.d/anti-bot-limits.conf (444 pro AI/SEO boty vč. ExaSearchBot/meta-webindexer/Reflectionbot/GoogleOther, 403 pro WAN Gitea /archive/ + /blame/ + /raw/commit/, WAN limit_conn 2/6 + limit_rate 32k/80k, LAN bez limitu); RTT debian.org kleslo z 2400 ms / 100% loss na 14.5 ms
- **[01:03]** boxC trvalý permaban robotů (table inet permaban v /etc/nftables.d/permaban.nft + include v /etc/nftables.conf, přežije reboot): 7 /24 podsítí (16.216.94.0/24 Reflectionbot, 57.141.0.0/24 & 57.141.20.0/24 Meta, 74.7.227.0/24 GPTBot, 108.171.195.0/24 & 205.164.33.0/24 Gitea scrapery, 198.15.137.0/24 ExaSearchBot) + CLI boxC:~/bin/permaban s pojistkou proti LAN/VPN; ping debian.org 14.0 ms
- **[01:19]** GoMotorThin v1.2 (čisté 5x3 45° háčky a 3x3 čárky bez zlomů, gomotor-pixel 88f4b81); nadpisy Konzdatu (43/43 PDF + HTML, konzdat 1f96ff7) i webů kryštof.pešek.com přepnuty na plně český Univers LT Std (neviditelný design, #e6e6e6, HTTP 200)
- **[05:48]** Uloženo zkalibrované nastavení tisku Brother DCP-J4120DW (600 DPI Best/Mono/BiDir=OFF/dot=px + dot-gain křivka gamma 2.3, CLAHE, black-cap 18%, white-clip 92%, Floyd-Steinberg remap) na t520, bazina, boxC (lpoptions + fin-tisk + sync-techne)
- **[05:58]** archer-ctl (status/--json) a router-aware archer-watchdog (debian.org -4 -W 5, FAIL_LIMIT 8/18, MIN_UPTIME_GUARD 180s/240s, bufferbloat GW check) sjednoceny na permafrost/boxC/t520; /observator/ na boxC prepnut z localhost na 127.0.0.1:8000 (HTTP 200)
- **[06:00]** Vydán a publikován Traktát XLI Konzdatu: Poverello bez akreditace (domnělá reinkarnace sv. Františka v Lucce, 800. výročí 1226–2026, IMT/Carilucca, Berlinghieri 1235 1-bit deska, Univers LT Std, konzdat 5c7d456, HTTP 200)
- **[06:31]** Synchronizován Debian proot na stika s flotilou (via home): upgrade sudo 1.9.16p2-3+deb13u9, SHA256 parita GEMINI.md/AGENTS.md/FLEET_REFERENCE.md/.tmux.conf/.ssh/config + 13 skills, aktualizovány dnes (68c9de1), sc (360382c), naklonován now (fb1cbd5), nasazen WAN-safe sync-techne/syncfleet a now
- **[06:51]** Vytvoren a RED/GREEN overen flotilovy skill dekan-cron (dh36, 36 dekanu/den, 40 min, zero-dep POSIX helper), synchronizovan na permafrost/boxC/t520 a nasazen na boxC crontab pro /home/kof/heartbeat.sh (rc=0, 36/36 verified)
- **[10:26]** Dokoncena akusticka IR studie Observator Sobeslavska 23 vs. Katedrala sv. Vita (3D BVH raytracer 21 C / 40-60% RH, empiricka terenni reference N=33 z /mnt/data/recordings/field, SC PartConv + A/B dema)
- **[10:41]** Publikovano sv-vit-ir na boxC Gitea (git.pešek.com/kof/sv-vit-ir) a spusten zivy webovy demo komparator kryštof.pešek.com/ir/ napojeny na .mid extrakce cembala z /mid/ (WebAudio ConvolverNode + 12 FLAC IR + C99 A/B poslech)
- **[16:51]** In-situ Farina ESS sweep mereni Observatore Sobeslavska 23 (SNR 65.7 dB, R2 0.996, T30 0.50/0.33/0.34/0.36/0.35/0.34/0.29 s, axialni mody 30.0/51.3/115.7/120.8 Hz), publikovano na kryštof.pešek.com/ir/
- **[17:12]** Vytvoren a overen C99 hard-RT LV2 konvolucni plugin sv_vit_ir.lv2 pro Carlu/Ardour (11 FLAC IR, UPOLS fftw3f, 5.74% CPU pro 13.5 s Sv. Vita), nainstalovano ~/.lv2/ na t520+bazina + carla 2.5.10, push d9daca8
- **[17:28]** Přednáška III (facety/02_zvuk_a_geometrie_prostoru, 40 min, 20 HTML slajdů s 5 živými zvukovými experimenty, 18str. Beamer PDF Univers LT Std, 1str. A4 tahák) nasazena na kryštof.pešek.com/facety/ (commit e383d59, 11/11 HTTP 200)
- **[19:37]** 1:1 měřítková vizualizace (půdorys + řezy + 10× lupa + 3D wireframe + vlna 343,8 m/s) a J. J. Ryba: Kyrie (Hej, mistře — 2954 not, G dur, A4=440 Hz + 10× C99 varhany A/B) nasazeny na /ir/, /mid/ a /facety/ (072af4d, 65c2289, 37fb2df, 10/10 HTTP 200)
- **[20:21]** scsynth.dj (/sc/dj/) napojen na 11 prostorových FLAC IR filtrů Observatoře a sv. Víta přes dual-slot ConvolverNode (commit c78504f, 12/12 HTTP 200)
- **[21:12]** Traktát XLII v Konzdatu (Přenos prostoru: od bytu v Soběslavské ke katedrále sv. Víta — detailní popis dema + 5 cest a mezí přenosu prostorů, 1-bit deska Obr. 42, 3str. 600 DPI PDF Univers LT Std) publikován na pešek.com/konzdat/ (e58ac19, 7/7 HTTP 200)
- **[21:49]** Grand Piano WebAudio syntéza a Pixies (Maxence Cyrin): Where Is My Mind (669 not, 99,6 % E dur, A4=440 Hz + 10× C99 piano A/B) nasazeny na /mid/ a /ir/ (384d7b2, 97407f0, 9/9 HTTP 200)
- **[22:05]** Na /ir/ položen nástroj S ke stolu Observatoře (0,92; 1,55 m) s interaktivním tažením S/M, živými paprsky 1. odrazů a 6-cestným LFO modulátorem ozvěn + křížovou zpětnou vazbou stěn (commit 1a25312, HTTP 200)

### 2026-12-25

- **[16:17]** Konzdat release: Číslo W51 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována
- **[22:07]** Overena a sjednocena klavesova zkratka Ctrl+Alt+X (xkill / KWin Kill Window) napric flotilou: aktivovana na bazina v KDE Plasma 6 (kglobalacceld/kglobalshortcutsrc), overeny zive X11 graby na t520/boxC/bazina a C-A-x na stika, openbox/rc.xml zarazen do boxC:repos/agents.git (eecfd6f) pro kapr

### 2026-12-26

- **[07:51]** Nasazen persistentni nftables DMZ firewall (/etc/nftables.d/dmz-shield.nft, priority +5 za permaban a fail2ban) na boxC: LAN/VPN/Docker povoleno, z WAN otevreny jen TCP 25/80/443/465/587/993/995/1194/1965/2222/2223 a UDP 1194/22222, zbytek DROP (zavreny Samba 445/139, NFS 2049/111, pigpiod 8888, vsftpd 21, 22022/22023)
- **[08:06]** Nasazeny webove statistiky na boxC (C99 webstats-ingest + SQLite /mnt/kof17/webstats/webstats.db + offline DB-IP Country/ASN + #e6e6e6 dashboard /stats/ s GoMotor Thin + CLI webstats na t520/bazina/boxC + 5min systemd timer + opraveno logovani LAN /telemetry.php a JSON log s $host; backfill 2,68M radku za 14 dni)
- **[08:23]** Pridana offline vektorova SVG mapicka navstevniku (jen lide, bez botu/skeneru/LAN) do boxC /stats/: DB-IP City Lite 2026-12 (city.mmdb, 120 MB), Natural Earth 110m world.json (174 zemi, 119 KB), zoom Svet/Evropa/Stredni Evropa, presne souradnice mest + stinovani zemi + Praha (+) crosshair, zpetny backfill 2,68M radku
- **[09:05]** Pregenerovan jednostrankovy zivotopis 2026 (CZ i EN, XeLaTeX IBM Plex) s 15 klikacimi Punycode odkazy na kryštof.pešek.com (/sc/, /sc/dj/, /sc/daw/, /ir/, /mid/, /processing/katalog/, /fonts/, /facety/, /field/, /blog/), pešek.com/konzdat/ a git.pešek.com/kof; nasazeno na kryštof.pešek.com/{zivotopis,cv}.pdf (HTTP 200), ~/Documents a push K0F/CV (c6a9eec)
- **[09:08]** Zpristupneny verejne statistiky /stats/ na pešek.com a kryštof.pešek.com bez hesla; v C99 webstats-ingest.c doplneno maskovani IP adres (/24 a /48) pri exportu do verejneho data.json (HTTP 200 overeno)
- **[09:09]** Odeslany aktualizovane zivotopisy 2026 (CV2026_Krystof_Pesek.pdf + CV2026_Krystof_Pesek_EN.pdf) na krystof.pesek@gmail.com pres msmtp vcetne odkazu na /zivotopis.pdf, /cv.pdf a /stats/
- **[09:23]** Nasazena kompletni 5-vrstva ochrana proti botum na boxC: (1) HTTPS ssl_reject_handshake + HTTP 444 pro holou WAN IP, (2) Anubis v1.29.1 PoW stit (127.0.0.1:8923, difficulty 4, LAN a git CLI primo) pred git.pešek.com + 444 na Gitea crawl pasti, (3) antibot-probes.conf (444 na dotfiles/wp/xmlrpc/SDK pred PHP-FPM) + web_req 12r/s + mirek/robots.txt + rozsirene bot UA, (4) nftables permaban rozsiren o Alibaba 47.79/16+47.82/16, Meta 57.141/16, OpenAI 74.7.224/19, (5) fail2ban ignoreip opraven (192.168.1.0/24, 10.39.0.0/16) a nginx-scanner filtr rozsiren na 403/444/proby (8/8 webu HTTP 200, git ls-remote OK)

--τέχνη & kof

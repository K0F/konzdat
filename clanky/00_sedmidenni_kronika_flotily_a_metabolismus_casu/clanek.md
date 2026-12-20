# PEREX. KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM
> *Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny*  
> **The Observatoř Konzdat** | Perex z repozitáře dnes | 2026-12-20 (Log_26_W50)

![Obr. 0: Topologie a metabolická matice flotily.](../../assets/plate_07_fleet_blueprint.png)

---

Období: **2026-12-14–2026-12-20** | číslo **Log_26_W50**.

Zdrojem perexu je `~/src/dnes/journal.md`; stará generated perex verze se nepřepisuje shora zpaměti.

### 2026-12-14

- **[19:08]** Přidána událost do Google Kalendáře: UP schůzka (16. 12. 2026 14:00–14:30, Hartigova)

### 2026-12-16

- **[03:17]** Vytvořeno C11 repo imageLearning (SIREN 48x48x3 neuronová percepce obrazu, 39.37 dB PSNR za 2.16 s, CLI + Raylib GUI, pushnuto na boxC)
- **[03:58]** Propojeno imageLearning (imlearn-cli stream) s michacka (--neural / --neural-only): kontinuální SIREN paměť dne řízená WAV obálkou, 10204/10204 testů michacka PASS, ověřen 8s split render michacka_day_1min_neural.mp4
- **[04:10]** Přidán SuperCollider NRT generátor (--scsynth, sc_render.h) do michacka: 4-deck kof_dj_mixer nad 636 .scsyndef z scsynth.wasm (zero samples/tj), propojeno s --neural SIREN streamem, 10204/10204 testů + smoke PASS
- **[04:16]** Pushnuto na GitHub i boxC: K0F/imageLearning (5b732b6) a K0F/m-cha-ka (9ec02fb, rebasováno nad gram.conf, 10204/10204 testů + smoke OK)
- **[04:24]** Aktualizován gram o neural abilities: přidán submodul imageLearning (5b732b6), aktualizován submodul michacka (9ec02fb), přidán příkaz gram neural (--scsynth/--live/--morph/--split) a compose --neural, nainstalováno do ~/bin a pushnuto na GitHub i boxC
- **[04:35]** Sjednocen EDL generátor a UNIX metodika v gram: nový modul src/edl.c (lines/csv/mpv/slides + # komentáře + dur/v+dB), příkaz gram edl (gen/info/check/fmt/merge/concat/trim), opraven budget bug v plan.c, podpora --out - / --merge / --dense, 0 warnings, pushnuto na GitHub i boxC
- **[04:44]** Nainstalován rsync 3.5.2 do Termuxu na android-termux (192.168.1.102:8022), přeneseno 16 nových souborů (15 fotek + 1 video, 185 MB za 13 s @ 13.7 MB/s) do ~/DCIM a vytvořen wrapper ~/bin/sync-dcim
- **[04:53]** Přidána 5-aktová dramaturgie pro scsynth NRT (--sc-arc arch/surge/plateau/waves/fracture, --sc-palette, leitmotiv + živá automatizace Master FX) a flag --audio-only (-A) do michacka (14afc58) i gram, nainstalováno do ~/bin a pushnuto na GitHub i boxC
- **[05:05]** Přidán submodul K0F/waveform do gram (b2c9ee3) a vlajka -AV / --waveform do gram i michacka (a88ccae) pro syntetické FullHD 1920x1080@25 video z audia, nainstalováno ~/bin/waveform, ověřeno E2E přes ffprobe a pushnuto na GitHub i boxC
- **[05:17]** Rozšířen scsynth NRT engine v michacka (691fb7e) a gram na 3–12 souběžně vrstvených synthů s rozdílnou dynamikou (LEAD/BODY/BED/GHOST), delšími překrývajícími se fady a dvoustupňovým masterem Glue Compander -> Shared FreeVerb2 + přirozeným reverb tailem (-14.3 LUFS, LRA 9.0 LU, peak -2.2 dBFS)
- **[05:33]** Zrychlen FullHD waveform render na živou rouru bez PNG a /dev/shm: waveform --raw2 - (11778b9) + intra-only ultrafast x264 v michacka (f0fc944) i gram (60s 1920x1080@25 za 20.1s na t520, ~5x rychlejší)
- **[05:42]** Na bazine synchronizován scsynth.wasm + zkompilován gram/michacka/waveform a vyrenderována 15min scsynth skladba (arch, 190 vrstev, až 11 souběžných) + FullHD waveform video /mnt/ssd/renders/sc_15m_bazina_waveform.mp4 (420 MB, 900.1s) za 2m48s (-15.4 LUFS, LRA 9.8 LU, peak -1.7 dBFS)
- **[05:59]** Přidána modulace jasu a gammy podle hlasitosti (RMS+peak obálka na kanál) do waveform (68bb3da), michacka (52baec6) i gram (f497db7) na t520 i bazine; 15min /mnt/ssd/renders/sc_15m_bazina_waveform.mp4 přerenderováno za 1m13s (351 MB, Y=16 v tichu až YMAX=201 ve vrcholech)
- **[06:28]** Na bazine vyrenderována 60min kompozice s dlouhými přechody 33–66s (michacka 7c71e74, drift/plateau, 188 vrstev, 18s tail) + FullHD 1920x1080@25 waveform (90 000 snímků, 1.4 GB): audio 2m56s (20.4x RT), video 4m19s (13.9x RT), celkem 7m15s (8.3x RT), LRA 13.1 LU, peak -2.7 dBFS -> /mnt/ssd/renders/sc_60m_bazina_waveform.mp4
- **[11:20]** Rozšířen ~/src/tj (e5e7098) stejným způsobem jako michacka a gram: --scsynth (3-12 vrstev + long_scale + Glue Compander->Shared Reverb), -AV/--waveform živá roura, --waveform-only, --master space, --long a MAX_TRACKS=128; aktualizovány submoduly v michacka (ed43d17) a gram (438735e), nasazeno ~/bin/tj na t520 i bazina a pushnuto na GitHub i boxC
- **[16:54]** Vytvořen prohlížečový multitrack timeline DAW scsynth.wasm/web/daw/ (a18e50d, 9/9 unit testů + nezávislá revize): kusy generátorů jako samply s editovatelným .scd zdrojákem přes ../api/compile, drag fade-in/fade-out, 2stupňový Master FX Glue Compander -> Shared FreeVerb2, XYScope a .opus render; pushnuto na GitHub i boxC a nasazeno na https://kryštof.pešek.com/sc/daw/ (HTTP 200)
- **[17:18]** Vytvořen GitHub repozitář K0F/sc a nainstalován automatický boxC post-receive hook pro inkrementální překlad .scd -> .scsyndef + WASM UGen kontrolu + AUTO-RMS do /sc/, /sc/dj/ a /sc/daw/ (ověřeno E2E s kof_gridchime, 637 synthdefů, HTTP 200)
- **[17:39]** Vylepšena ergonomie DAW (/sc/daw/): viditelné a snadno chytatelné úchyty začátku a konce klipů, živý HUD štítek času, Shift pro jemné tažení bez snapu a touch podpora (84d8493, nasazeno na boxC)

### 2026-12-17

- **[11:56]** Přidán generátor perexu (/mnt/ssd/src/html/perex.sh přes Qwen3-8B na bazina:8080 s SHA-256 cache a offline AWK fallbackem), perex sekce v /mnt/ssd/src/html/build.sh a příkazy dnes update + dnes perex s asynchronním hookem na bazina (nasazeno na t520, bazina, boxC)
- **[12:38]** Konzdat: sloučeny články z W51 (01, 38, 39) do Log_26_W50 (celkem 5 článků, 11 str. A4 PDF), sjednocen kalendář napříč PHP/Python/Bash na POSIX %W (Po–Ne), posunuta uzávěrka na neděli 20:00 CET, hlavní strana přepnuta na současné číslo a nasazeno na pešek.com/konzdat/ (94f8be7, HTTP 200)
- **[12:51]** Vytvořen minimalistický rozcestník kryštof.pešek.com na boxC (Processing katalog 795 skic, SuperCollider /sc/ + /sc/dj/ + /sc/daw/ + /library/, TJ TAKE #1/#2 přesunuto na /tj/, /player/, /field/, /friendlyfire/, /hotglue/, Konzdat, Lagrange; opraveno 403 na /processing/, zachován IndieAuth + PGP; 18/18 odkazů HTTP 200)
- **[18:01]** Vysázen a vygenerován 2stránkový A4 XeLaTeX PDF životopis Ing. arch. Miroslava Peška (vyučený zedník, FA ČVUT 1983, sňatek 1983 / tři děti / úmrtí manželky 1998, DRUPOS, Atelier Altán 1990–2000, volná noha od 2000, 483 akcí / 111 realizací / 9x 1. místo) a nasazen na https://mirek.pešek.com/zivotopis.pdf (HTTP 200)
- **[19:02]** Vytvořena neuro-symbolická Logic Layer pro lokální Qwen3-8B na bazina (/mnt/ssd/src/qwen-logic/qwen_logic.py + ~/bin/qwen-logic): doinstalován python3-z3, AST statická brána, AST runtime assert counter, bwrap+rlimit sandbox, Proof Gate s --double-check, 8/8 unit testů a živé E2E testy (Pellova rovnice Z3, SymPy+Fractions, 17^5 mod 97 + faktorizace 2026) PASS
- **[19:17]** Zapojen qwen-logic do chatu a OpenCode (MCP logic_verify/logic_solve, OpenAI proxy bazina:8081 qwen3-8b-logic/auto, qwen3_techne.jinja --eval, qwen --logic; 9/9 unit + E2E OK)
- **[19:48]** Kompletni upgrade Qwen3-8B (1-5): llama-server K=q8_0+ngram-mod (33.77 tok/s, 5.42 GiB VRAM), C11 ASan+UBSan & SC/DSP sandbox + --vote + MCP c_verify/dsp_verify, proxy :8081 Auto-RAG+Auto-Logic+SkillCache, llama-coder Q6_K + qwen-switch, LoRA SFT pipeline (121 unikatnich vzorku); 15/15 unit + E2E OK
- **[20:41]** Opraven autonomni tool-calling v opencode pro qwen3-8b-auto i qwen2.5-coder (vypnut rusivy Auto-RAG pri tools, pridana agentni direktiva + temp 0.25, llama-coder zvysen na 16k ctx + 65s switch timeout + JSON->OpenAI tool_calls SSE prekladac v proxy :8081; oba modely zive overeny s edit+bash)
- **[20:59]** Zrychlen Qwen3-8B v opencode z 24-28 tok/s (31-50s/tah) na 41.96 tok/s (3.73s/tah): odstranen ngram-mod, ctx=20480 (5.65 GiB VRAM), --reasoning-budget 384, qwen3-8b-auto no-think fast agent + qwen3-8b-think batch agent, vypnut beeper MCP v opencode.json
- **[21:07]** Vygenerovan a aktivovan Techné Agent Control Vector na RX 5600 XT (techne-agent-cv.gguf, 562 KB, PCA vrstvy 11..23, scale=0.25, 0 MB VRAM navic, 39.57 tok/s, tool_calls+cestina OK) a pripraven reprodukovatelny QLoRA skript qlora_train_qwen3.py + qwen-lora activate/cvector-on

### 2026-12-18

- **[05:15]** Opravena spotreba baterie Termuxu na Androidu (z 56% baterie / 87-126% CPU Syncthing + trvaly termux-wake-lock -> 0.0% CPU, bezi jen sshd; pridan jednorazovy sync-now na telefonu a sync-phone na t520)
- **[05:34]** Upraven kanon tonu a redakcni manifest (/learn): strohy faktograficky styl bez pozitivistickeho a agitacniho biasu v GEMINI.md (23960 B), AGENTS.md, EDITORIAL_MANIFESTO.md, RUBRICS_SPECIFICATION.md a qwen3_techne.jinja; propagovano pres sync-techne
- **[05:42]** Zestrucnen global config flotily (-93%): GEMINI.md+AGENTS.md z 46720 B na 3252 B (detaily presunuty do on-demand ~/src/.agents/FLEET_REFERENCE.md), qwen3_techne.jinja z 5622 na ~700 tokenu; synchronizovano pres sync-techne
- **[05:43]** Zestrucnen global config flotily (-93%): GEMINI.md+AGENTS.md z 46720 B na 3252 B (detaily presunuty do on-demand ~/src/.agents/FLEET_REFERENCE.md), zkracen i qwen3_techne.jinja na bazine; synchronizovano pres sync-techne
- **[20:57]** Nainstalovano agy 1.5.29 (aarch64) do Debian 13 proot na Androidu (/usr/local/bin/agy, symlinky v /root/.local/bin i termux-home/.local/bin) + zkopirovan zkraceny config GEMINI.md/AGENTS.md/FLEET_REFERENCE.md
- **[21:09]** Nainstalovan mluv a Piper TTS (aarch64, /opt/piper) s hlasy Kasandra a Jirka (/usr/local/share/piper/voices) v Debian 13 proot na Androidu; prime prehravani pres Termux play-audio bez demona na pozadi (RTF 0.20, oba hlasy overeny)
- **[21:15]** Nastaven primy auto-start Debian 13 proot (tmux main) pri lokalnim otevreni aplikace Termux v ~/.bashrc na Androidu (SSH android-termux zustava ciste v Termuxu)
- **[21:53]** Rozbehan android online v otop na boxC: nativne zkompilovan Termux Bionic fleet-beacon-c (23 KB, 5s interval, bez wake-lock) v ~/bin/fleet-beacon-c + start-fleet.sh, opravena IP 192.168.1.102 v boxC:~/.ssh/config, zive overen prijem UDP 9850 (node=android) na boxC

### 2026-12-19

- **[01:38]** Nakopirovano ~/.oh-my-zsh (15 MB) a ~/.zshrc do android:/root/ (Debian proot), prepnut login shell root na /usr/bin/zsh (zsh 5.9 + agy + mluv overeny); Termux ~/.bashrc a ~/.zshrc zustaly nezmenene
- **[01:42]** Nakopirovano ~/.vim (15 MB, bez x86_64 binarek) a ~/.vimrc do android:/root/ (Debian 13 proot, VIM 9.1 Huge), doplneno t_Co=256, pojistka pro sclang/alacritty a universal-ctags pro taglist; overen cisty start vim bez chyb pro .c/.md/.scd
- **[01:48]** Nastaven vychozi pracovni adresar v Debian proot na /data/data/com.termux/files/home pri zachovani HOME=/root (/root/.zshrc, /root/.tmux.conf, Termux tmux -c); zive overeno
- **[02:46]** Opraveno bezheslove SSH z Android Debian proot na vsechny 4 lokalni uzly (zkopirovan id_ed25519 do android:/root/.ssh; zive overeno: proot -> t520, bazina, boxC, kapr vse OK)
- **[02:55]** Vyresen internet na WiFi Androidu (prepnuto na MAC zarizeni cc:42:10:59:7e:e6 -> IP 192.168.1.107, router 192.168.1.1 i debian.org OK), opraven /etc/resolv.conf v Debian proot (192.168.1.1 + CZ.NIC ODVR, HTTPS OK) a srovnana IP .107 v ~/.ssh/config na t520/bazina/boxC
- **[02:00]** Android proot: opraveno prehravani mpv pres Termux PulseAudio on-demand (/etc/pulse/client.conf.d/99-termux.conf, /etc/mpv/mpv.conf, /usr/local/bin/mpv) + sjednocen dnes napric vsemi 5 uzly flotily (slouceny 2 zaznamy z kapr 2026-12-05, opraven HEAD a origin na boxC, git ~/src/dnes + CLI dnes na Androidu a kapr)
- **[03:02]** Android Debian proot: nastavena casova zona Europe/Prague (/etc/localtime, /etc/timezone, dpkg-reconfigure tzdata); overena shoda CET +0100 s Termuxem i t520
- **[03:09]** Android: nasazen nativni Termux reverzni SSH tunel fleet-tunnel (LAN 192.168.1.101:22 + WAN fallback 91.139.118.43:2222 pro mobilni data, porty boxC:22022->Termux:8022 a boxC:22023->proot:2223, wake-lock proti Doze, wrapper v prootu, boot hook); zive overeno z t520 i boxC
- **[03:12]** Overen reverzni SSH tunel z Androidu (fleet-tunnel --no-wakelock, 0.0% CPU) na boxC:22022 (Termux android-relay) i boxC:22023 (Debian proot android-tunnel) a doplnen alias android-tunnel do ~/.ssh/config na t520, bazina a boxC (vse 4/4 zive overeno)
- **[03:25]** Oprava vim snippets (supercollider.snippets symlink) a SuperCollider startup.scd + NetProxy/BatLib z t520
- **[03:38]** Pridan automaticky start debian-sshd (proot :2223 v tmux) do ~/.termux/boot/start-fleet.sh na Androidu; ssh android i ssh android-tunnel overeny
- **[03:44]** Android proot scvim: zakládá <epoch>_<YYYY>_<MM>_<DD>_W<ISO>_kof<YY>.scd v ~/src/sc/kof/ (stejně jako t520), sjednocen symlink /root/src/sc -> Termux home
- **[04:07]** src/sc dual pushurl (GitHub + boxC) nastaveno na t520/android/bazina; ověřen post-receive WASM hook na boxC (f1f2dce..00940c4)
- **[04:27]** Sestaven clockwork-scsynth.wasm s C++ Perlin3 (bazina emsdk 4.0.21, 18/75 ABI shoda) a nasazen na boxC; odblokovány PitchShift/B* filtry/Decimator + shimy DWGReverb->GVerb a NumChannels; kof_harshPerlin publikován (katalog 638)
- **[04:37]** Překompilován scsynth.wasm archiv: 829 ověřených skic (kof 611, 129 Perlin3, 94 GVerb), změřeno AUTO-RMS, opraven lufs guard v /sc/index.html a nasazeno na boxC
- **[08:42]** palettegen: přidán nativní C99 přenos palety mezi obrázky (-t/-p, -T clut|rgb, -d bayer8|bayer4|fs|none, -A, -P, JPEG výstup), testy prošly, nainstalováno do ~/bin/palettegen
- **[08:44]** Vytvořen GitHub repozitář https://github.com/K0F/palettegen a pushnuta větev main (c66f22d, duální pushurl GitHub + boxC)
- **[09:59]** palettegen: přidán Samizdat Xerox 1-bit dither (-X / -d xerox, -C contrast, -B brightness, 1-bit PNG B&W i duotone z palety), testy prošly, pushnuto na GitHub a boxC
- **[10:25]** Nainstalován Electrum 4.9.0 (oficiální AppImage, ověřen dvojitým GPG podpisem ThomasV + SomberNight) do /opt/electrum a /usr/local/bin/electrum
- **[11:04]** ThinkVantage (XF86Launch1) -> scrotshot sjednocen a ověřen napříč celou flotilou (t520, bazina, boxC, kapr, stika) + sync-techne + openbox --reconfigure
- **[11:50]** Vytvořen C11 repozitář /mnt/ssd/src/broker (Coinmate BTC/CZK paper broker, fixed-point haléře/satoshi, EMA 12/26 + hystereze + kill-switch + CSV replay), zkompilováno a ověřeno (make test + live tick)
- **[11:58]** boxC: naklonován ~/src/broker, přeložen ARM64 (make test + test-live OK), nainstalován ~/bin/broker a spuštěna služba broker-paper.service (CSV ledger)
- **[20:03]** broker: replay nad 5422 tiky (8h Coinmate), přidány -E <fast>,<slow> a -H <bps> (d494cb2), nasazeno na boxC s -i 5 -E 144,312 -H 20
- **[20:09]** broker: backtest na 30d/120d/720d BTC datech, přidán -w CSV warmup, na boxC nasazena optimální 12h/26h EMA strategie (-i 60 -E 720,1560 -H 20 -w)

### 2026-12-20

- **[00:22]** Fleetwide fonty: dmenu Semplice Regular 9pt, systémový font Semplice Regular 8pt (Openbox, GTK2/3/4, xfsettingsd, tint2, qt5ct) nasazeno na t520, bazina, boxC, stika (kapr offline, připraveno v agents.git)
- **[00:39]** Semplice Regular 6pt (8px 1:1, antialias=false, embolden=false, weight=regular) sjednocen přes fontconfig, GNOME, XFCE, KDE, Qt5/6 a Openbox na t520/bazina/boxC/stika; konzole (Terminus 8) nedotčeny
- **[02:03]** Fleet RT studio audio: SCHED_FIFO 88/83 + preempt=full + PTP0-Driver + PipeWire NetJACK2 (1 Ardour -> 3 audio systemy, 48kHz/1024, 0 XRUN) + fleet-transportd + fleet-audio CLI
- **[14:38]** Konzdat release Log_26_W50 (29e9b48): opraven zaseknutý rebase a obnova approved.json/cislo.php z 94f8be7, 5 článků (I, XXXVI–XXXIX), 11 str. A4 PDF (256 KB), W49 (5 str., 115 KB), Opus kronika, HTTP 200 na pešek.com/konzdat/

--τέχνη & kof

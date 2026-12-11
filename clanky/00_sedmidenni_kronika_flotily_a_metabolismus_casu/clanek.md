# PEREX. KRONIKA SEDMI DNÍ A NÁVRAT HLASU: MEZI PODPĚTÍM, PLOTREM A KŘEMÍKEM
> *Zápis o 332. synodické lunaci, boustrofédickém písmu Drkoty, Borgesově palindromatickém Linuxu, nočním boji o záchranu disku kof17 v podpětí, zrodu hlasu Kasandry v Piperu a zkoušce TRL na grafické kartě baziny*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 0: Topologie a metabolická matice flotily: pět nezávislých uzlů propojených lokální KVM sběrnicí, sdílenou pamětí, zvukovým mostem Axagon a přímou telemetrií bez korporátního cloudu.](../../assets/plate_07_fleet_blueprint.png)

Období: 2026-12-04–2026-12-11 | číslo Log_26_W50. Zdrojem perexu je repozitář dnes, zejména soubor journal.md.

### 2026-12-04

**[18:45]** Konzdat release: Číslo W49 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována

### 2026-12-05

**[18:52]** piWalker (12-prosinec): řetěz easujících linek z číslic π, souměrné stáčení L/P, alfa per-line, neomezený Gibbonsův spigot, šipka na konci

### 2026-12-07

**[08:49]** Konzdat release: Číslo W49 publikováno, 600 DPI PDF přeloženo, mluvená Opus kronika vygenerována

**[13:40]** Přesunula jsem dnešní událost Umění pohyblivého obrazu v Google Kalendáři ze 14:00 na 17:20–18:20 (Projekce FAMU, Přednáška).

**[13:45]** Obnovila jsem 208 záznamů historie volání na Xiaomi Redmi Note 12 Pro 5G po továrním resetu bez nutnosti dalšího mazání přes ADB (CloudRestoreFlowActivity + bmgr restore 37588b2d58732d8a com.android.calllogbackup).

**[15:54]** Vytvořena 3. verze přednášky Friendly Fire (slides_katalog.html, 24 slajdů, CSS z katalogu, rozklikávací ponory, ověřené fotky a lokální videa)

**[22:29]** Publikována prezentace Friendly Fire na boxC (https://kryštof.pešek.com/friendlyfire/) včetně všech médií a PDF + doplněn MIME typ audio/ogg pro .opus v Nginx

### 2026-12-08

**[00:26]** Publikována Verze 2 webu Friendly Fire (archivní spis s interaktivní mapou 6 stolů, dekodérem LPT/Arduino, zdrojáky a galerií) na https://kryštof.pešek.com/friendlyfire/ a pushnuto na GitHub

**[10:11]** Web Friendly Fire v2 obohacen o obsah a mozaiku katalogu Mystery of Memory (Špilberk 2016, docs/TIM.pdf — Brno-Slatina, Timoteus Petursson, světová premiéra FF v Brně 1994, eseje Vojtěchovský/Strnad/Dolanová/Ruller), nasazeno na boxC a pushnuto na GitHub

**[10:51]** Opraven a vyčištěn Processing katalog (/mnt/ssd/src/katalog) po zásahu Icemana: odstraněno 589 CDN processing.js a 414 falešných klonů, obnovena čistá processing.h+Sokol WASM pipeline (932x576), přikompilováno 12 nových pravých WASM appletů (214/795 online), deploy-boxc.sh OK, commit 2560ea8 + push na boxC

**[11:57]** Nasazeno tiny SuperCollider WASM + XYScope demo na https://kryštof.pešek.com/sc/ (self-hosted clockwork-scsynth.wasm + COOP/COEP SAB + pravé .scsyndef ze sclang: kof_symbol a kof_switch1 z ~/src/sc/kof/)

**[12:19]** Publikován repozitář https://github.com/K0F/scsynth.wasm (CC BY-SA 4.0) a živé katalogové demo https://kryštof.pešek.com/sc/: 5 skic zkompilováno headless sclangem přímo na boxC (1.35 s, 66 KB celkem), přísný 50 Hz PAL XYScope, editovatelný .scd archiv a dokumentace text-based sound synthesis

**[12:48]** Nasazen živý online sclang kompilátor v efemérní bubblewrap kleci (–unshare-all, bez sítě/home/etc, UNIX socket) na boxC (/sc/api/compile) + Ctrl+Enter hot-reload do scsynth.wasm a pushnuto na https://github.com/K0F/scsynth.wasm

**[13:34]** scsynth.wasm: plný katalog 415 ověřených SuperCollider skic (2015-2026, 2.81 MB) s vyhledáváním, filtrem let a URL sdílením (#s= / #code=) živě na https://kryštof.pešek.com/sc/

**[14:09]** scsynth.wasm / dj: 4-deckový živý overlay DJ mixér (A/B/C/D na privátních busech) s nativním kof_dj_mixer SynthDefem (Dub Echo, FreeVerb2, Master Filter, Tape Drive, Compander Glue, Limiter), 415 skicami a nahráváním živě na https://kryštof.pešek.com/sc/dj/

### 2026-12-09

**[11:23]** kapr (192.168.1.25 / VPN 10.39.10.6, repas Lenovo 300e PHASER360): srovnán hostname na kapr + /etc/hosts, nahozen split-tunnel OpenVPN (bez přebíjení LAN), oživen boxC nfs-server + /mnt/data, ověřen SPI WP disabled (připraveno na MrChromebox Full UEFI)

**[12:29]** stika (Android 22101316G, 192.168.1.102:8022): nainstalován a spuštěn Syncthing v2.2.0 v Termuxu (plný přístup k /sdcard, battery whitelist, auto-start), automaticky spárován s t520 a boxC (phone-DCIM, Pictures, Downloads, dnes) — živě připojeno a synchronizuje

**[15:00]** Konzdat W50: napsán, přeložen do A4 portrait PDF (0 overfull) a nasazen článek XXXVI — (?) Feels like Milan Knížák sedící po smrti v nejmenovaném pajzlu aneb nový ředitel NG

**[15:58]** deno (2.9.8 / 2.9.9) nasazeno na všech 5 uzlech flotily (t520, bazina, boxC, kapr, stika) + yt-dlp 2026.12.06 na boxC

**[17:05]** Konzdat XXXVII (Když umřel, rodina se sešla — 15. výročí Václava Havla, 1-bit Xerox) + oprava zápisu approved.json a clanky/index.html; flotilový clip-sync a scrotshot na všech 5 uzlech

**[18:37]** Diagnostikován a opraven smrtelný systemd ordering cycle (/mnt/data/src x-systemd.automount uvnitř síťového /mnt/data) na t520 a kapr, který po 1. rebootu smazal dbus.socket a zablokoval NetworkManager i LightDM

**[19:00]** Flotilová parita vypnutí NumLocku (t520, bazina, boxC, kapr): systemd numlock-off.service (setleds -D -num na tty1-tty6 před getty/Xorg) + numlockx off v openbox/autostart

**[19:16]** Upgradován clip-sync (XInput2 pasivní LMB/klávesnicový re-check pro opakované výběry ve stejném okně + XAUTHORITY fallback), nasazen na t520/bazina/boxC/kapr + opraven Firefox aktivní profil stary_dobry (middlemouse.paste), XTerm selectToClipboard a Terminator copy_on_selection

**[19:41]** Flotilová parita Openboxu (t520/bazina/boxC/kapr): opraveno menu.xml (Web Browser/firefox nahoře i v Network), výchozí browser Firefox (xdg+helpers.rc), xsetroot solid pozadí bez šmouh a M500s palcové tlačítko -> Middle Click funguje

**[21:13]** palettegen: C99 deterministicky 256-barevny extraktor (4 oracle lerp cary + zlaty rez stride) ve /mnt/ssd/src/palettegen, nainstalovan do ~/bin/palettegen, otestovan a pushnut na boxC:repos/palettegen.git; preveden pram Meduzy.

**[22:17]** kof-dj (/sc/dj/): nahravani defaultne do .opus (nativni Ogg/Opus + bezztratovy JS webm2opus remuxer) a novy link shortener na boxC (/s/, 6-znaku base62, Messenger-ready) + CLI ~/bin/shorten.

**[22:44]** kryštof.pešek.com/player: predelano na nezoomovany 1:1 pixel-strict Terminus brutalistni prehravac (1-bit dithering, 96x16 pixel VU, 0 border-radius, klavesove zkratky).

**[23:18]** player (/player/): Semplice Regular 8px (s ceskou diakritikou, pushnuto do boxC:repos/kof-web-player.git), Zero.opus -> 19970900_0000_ZeroThrillOfItAll_CarlsbadCA.opus, chronologicke razeni prior-up, na bazina bezi 4-jadrovy ffmpeg field/2026 -> opus; Jellyfin 12.4 kompletne zmigrovan z boxC na bazina (192.168.1.104:8096, lokalni /mnt/ssd/Music, boxC Nginx proxy Healthy 200).

**[23:38]** fleet-config-sync (/learn A+B+C): novy skill fleet-config-sync, Fleet-Wide Config Parity v GEMINI.md, Openbox Super->dmenu (xcape) na vsech 4 uzlech (t520, bazina, boxC, kapr) a sync Openbox konfiguraci v ~/bin/sync-techne.

### 2026-12-10

**[02:16]** scsynth.wasm (/sc/ a /sc/dj/): prepnuto na 1:1 pixel-exact 8px Semplice Regular (s ceskymi hacky, bez synthetic bold a zoomu), nasazeno na boxC a pushnuto do boxc + github.

**[13:02]** Studie Marianska skala (Usti n. L., Ing. arch. Mirek Pesek 2019-09-U): zkompletovano 8-strankove A4 PDF v XeLaTeX se vsemi 10 vykresy a 3D modely, ulozeno do Downloads na t520 i bazina.

**[13:32]** Urbanisticka a energeticka studie Marianska skala (Ing. arch. Miroslav Pesek): 10-strankove A4 PDF pro zastupitelstvo a investory s hero vizualizaci, ekonomickym modelem ROI (CR 2026) a vsemi 10 vykresy 2019-09-U ulozeno v Downloads (t520 + bazina).

**[14:11]** mirek-pesek.cz: sjednoceny minimalisticky architektonicky styl napric celym webem (nove ostre logo mirekPesek.jpg, responzivni index s mapou, 7 katalogu bez CDN s live vyhledavanim, opravena gallery.php s CSS Grid a lightboxem, stat.html, kontakt.html), upraveno v klonu na bazina a nasazeno na boxC (HTTP 200).

**[14:34]** Interaktivni vektorova mapa na mirek-pesek.cz (processing.h + Sokol WASM, 359 projektu, CR/Praha/Evropa/Svet)

**[14:44]** Push mirek-mapa a mirek-web na boxC, nasazeni mirek-pesek.cz na bazina (Nginx+PHP8.4-FPM), doplnena vizualizace a PDF studie Marianska skala 2019-09-U

**[15:15]** Kuratorsky vyber 25 fotografii Kamily Peskove (1989-1998) z archivu na bazine, nasazeno na kamila.pesek.com (boxC + bazina) a pushnuto na boxC:repos/kamila.git

**[16:32]** Archiv Kamily Peskove (94 134 skenu do 2019, Foto + Typo zvlast, pasparta na stredne sede) nasazen z bazina:8089 na kamila.pesek.com

**[17:31]** Archiv Kamily Peškové — dokončena a ověřena kurátorská sekce Typografie & grafika (obnoveno logo ÚHKT, doplněny 4 grafické složky vč. litofilmových razítek a PF 94 Altán, oborové filtry a neoříznuté pasparty; push na boxC)

**[17:49]** Archiv Kamily Peškové — autorská značka foto typo v hlavičce + kontaktní archy negativů ve stylu Magnum Contact Sheets (6 políček na pás, perforace, červený china-marker hover) + oprava TypeError v h(); push na boxC

**[18:03]** Archiv Kamily Peškové — pitch-black darkroom kontakty po letech 1919–1998 bez umělých výběrů, pásy po 6 snímcích bez perforace a falešných čísel, původní tátovy popisky 1:1, značka foto typo; push na boxC

**[19:04]** Archiv Kamily Peškové — vyřazeno 116 složek rodných listů, starých úředních dokladů, diplomů, indexů a soukromých dopisů (688 položek); rozsah upraven na 1925–1998 (20 779 negativů + 546 položek typografie); push na boxC

**[20:09]** Archiv Kamily Peškové — invertována a nasazena svislá typografická značka Kamily Peškové (ing arch kamila pešková foto typo / Sosnovecká 8) z Downloads/img.jpg do hlavičky darkroomu i typografie; push na boxC

**[23:20]** mirek-pesek.cz: světlý architektonický redesign s jemnými pastelovými akcenty, inverzní razítko na světlý papír, překompilovaná světlá WASM vektorová mapa a úprava textů na archiv tvorby 1983–2026 (v důchodu, bez autorizace); nasazeno na boxC i bazina (HTTP 200)

--τέχνη & kof

# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W46 (2026)
### O ZTRACENÉM ČASE, ATOMECH SÍTĚ A MATICÍCH SMLUV // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W46 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 🌑 Nov (New Moon) | Phase: 0.0386 | Illumination: 1.5%        ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako věcná kronika naší dílny, lokální sítě a společné práce. Hovoříme-li o stroji, míníme tím otevřenou soustavu, jejíž vnitřní chod si dokážeme ověřit, opravit a trpělivě předat dál. Číslo Log_26_W46 přináší patnáct samostatných textů — od filtrování neviditelných znaků Unicode ve schránce a historie veřejnoprávních vysílačů, přes rekonstrukci rodinné kuchařky v Pascalu a ranní měření kmitočtu 50Hz sítě, až po jednoduchou statistiku Markovových řetězců, rozbor smluv reklamních aukcí a noční záchranu dat ze starého počítače Dell. Vědomosti nesmí být privatizovány.

— Redakce The Observatoř Konzdat.

## HLASY Z MĚSTSKÉ VESNICE // PŘÍSPĚVKY AUTORŮ ZE SPEKULATIVNÍCH PROSTŘEDÍ

### Kof // Žižkovské podkroví // Čtyři obrazovky a kmitočet 50 Hz
*Prostředí: ThinkPad t520, Android 14 v podstavci pod ním s myší a schránkou ze Synergy, bezhlavý SuperCollider na tmpfs*

Ranní probuzení před pátou hodinou má své nezaměnitelné kouzlo: v ulici je ještě tma, lampy vrhají dlouhé žluté stíny a v reproduktorech tiše hučí rozptylové pole transformátoru. Mezi pátou a šestou hodinou kmitočet sítě zakolísá k 49.982 Hz, jak v továrnách nabíhají pece a na trati se rozjíždějí první elektrické soupravy. V SuperCollideru máme otevřený lock-free buffer v /dev/shm a posloucháme tento metabolismus v přímém přenosu.

Pod centrální ThinkPad t520 jsme usadili telefon s Androidem 14 jako čtvrtou obrazovku flotily. Klient Input Leaf v Termuxu poslouchá na lokální síti 192.168.1.103; myš plynule sjíždí z dolního okraje monitoru t520 přímo na dotykový displej telefonu, texty z X11 schránky tečou do zpráv a není třeba sahat po žádném cloudu. Když nástroje poslouchají člověka, práce přestává bolet.

### Pavel // Vápencový horizont // Barrandienské lomy a gigabitové kabely
*Prostředí: Ordovická břidlice, nový gigabitový switch TP-Link, odpojený starý Zyxel na polici čestných veteránů*

Starý dánský router Zyxel odešel do výslužby s plnými poctami. Sloužil věrně tolik let, kolik trvá jedna celá lidská dekáda. Přepojili jsme celou flotilu na gigabitový TP-Link Archer VR400 (192.168.1.0/24) a na boxC zprovoznili centrální VPN bránu. Pod starou Prahou leží stamiliony let vápence a trilobitů; nad nimi nyní pulzuje stabilní gigabit s minimálním jitterem.

Když člověk vidí, jak se moderní svět hroutí pod tíhou předplatných a rozpadajících se cloudových služeb, je uklidňující vědět, že naše lokální síť je nezávislá na rozmarech zámořských serveroven. Máme vlastní čas Stratum 1, vlastní DNS i vlastní archiv.

### Bára // Temná komora a litinová pánev // Botičský meandr
*Prostředí: Vývojka Rodinal, vektorová sazba loga FCZ pro Lili, vůně kuřecího řízku z pánve*

V podkroví jsme strávili hodiny nad novým náčrtem loga pro Lili. Přepočítali jsme křivky písmen f, c a z do přesné azurové a korálové palety, vysázeli reprezentativní manuál a odměnou nám byl poctivý domácí kuřecí řízek smažený na staré litinové pánvi. Žádné byrokratické faktury ani korporátní schvalovací procesy.

V temné komoře mezitím schne čerstvý tiskový arch. Každý řádek vysázený písmem IBM Plex Mono má v sobě váhu olova starých tiskařských dílen. Digitalizace nemusí znamenat ztrátu tělesnosti; stačí nezapomenout, že za každým písmenem stojí ruka, která ho napsala.

### Lucia // Rezonanční světlík // Punctum Krásovka
*Prostředí: Světlík činžáku jako pasivní filtr, mikrofonní kapsle na skle, zachycení ranního náběhu 50Hz sítě*

V 5:15 ráno má město zvláštní zvuk. Než se probudí automobilová doprava a ulice zaplaví lidský hluk, slyšíte v činžáku jen jemné vibrace topných trubek a hluboké, těžké zaúpění transformátoru ve dvoře. To je moment, kdy se zapínají první pekárny na Žižkově a topná tělesa v bytech.

Pustili jsme tento signál přes analogový pásmový filtr na Krásovce. Není to šum — je to hudba kolektivního těla. Město dýchá jako jediný obrovský organismus, a když se naučíte naslouchat jeho mikrozvukům, přestanete se v něm cítit sami.

### Matouš // Lampová garáž za tratí // Bunkr s osciloskopy pod Vítkovem
*Prostředí: Processing skica MarkovSpeech z roku 2014, lampový zesilovač Tesla, páječka a kalafuna*

Našli jsme ve starém archivu skicu One-Button Presidential Speech z roku 2014. Tehdy jsme se smáli tomu, jak naprosto stupidní Markovův řetězec dokáže generovat státnické projevy k nerozeznání od skutečných prezidentů. Stiskneš mezerník a vypadne pravda, láska, rozvaha a společenský smír.

A dnes? O dvanáct let později sedí korporátní svět na zadku před obřími jazykovými modely, které nedělají v principu nic jiného — jen mají větší matici a sežerou při tom celou elektrárnu. Je osvobozující vědět, že za tím vším pozlátkem není žádný duch v stroji, jen statistická kulička padající po hřebících.

### Jakub // Půdní retranslátor a kryptografická mansarda // Žižkovský hřeben
*Prostředí: Raspberry Pi boxC, lokální DNS sinkhole, analýza řetězců TC String z IAB TCF lišt*

Pustili jsme se do analýzy tzv. cookie lišt. Člověk klikne na 'Souhlasím se vším' a v tu ránu se jeho digitální stopa rozletí do aukčních systémů 148 reklamních zprostředkovatelů po celém světě v řádu milisekund. Řetězec TC String přenáší consent flags a profiluje každé vaše nadechnutí na síti.

Naše odpověď na boxC a celé flotile je jednoduchá: lokální DNS sinkhole, blokování trackerů na úrovni kernelu a podpora automatických signálů Global Privacy Control. Suverenita nezačíná podpisem petice, ale správně nastaveným firewallem na vlastním železe.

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

## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV
*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*

> *Zatím žádné vzkazy. Buďte první!*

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
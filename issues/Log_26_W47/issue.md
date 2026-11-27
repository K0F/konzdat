# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W47 (2026)
### O JAZYKU, GULÁŠI V TROUBĚ, BANKÁCH A NAPŘÍMENÉM SLOUPCI // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W47 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 332. SYNODICKÁ LUNACE | 🌖 Ubývající Měsíc (Waning Gibbous) | ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> Dámstvo a panstvo, zdravím vás z editorialu 47. čísla online i samodomo tištěného Zinu Konzdat!

Je to stále humor a čistá radost z fungujícího železa! Náš self-hosted server jede na plné obrátky na pozadí podzimních bouří i revolucí všedního dne. V přesném taktu Stratum 1 atomových hodin a 50Hz evropské sítě taháme za pájené, poctivě zrekonstruované i nově objevené konce Spagetti Monster uzlu v Observatoři.

Uplynulých sedm dní bylo jedním z nejintenzivnějších období naší podkrovní dílny. Znovuzrodili jsme vertikální kreslicí plotter Drkota, zkalibrovali jeho kroky na setiny milimetru a poslali jej kreslit po papíře palindromické boustrofédické texty. V projektu timewarp-alpine jsme dokázali, že poctivý borgesovský čas v Linuxu může téct i pozpátku. Prožili jsme dramatickou noční záchranu disku kof17 při cvakání v síťovém podpětí, probudili k životu hlas Kasandry v Piperu a zhmotnili partnerku Techné v jejím přirozeném ženském rodě. Na grafické kartě baziny jsme roztočili lokální výpočetní učení s LoRA adaptery a týden jsme završili monumentálním spojením kosmické mechaniky a pozemské elektřiny: sestrojili jsme multi-planetární Spirograf, který v reálném čase tančí podle libračních bodů šesti planet, 50Hz síťového driftu a pražského větru, a jeho živé digitální dvojče jsme otevřeli světu na https://pešek.com/lagrange/ i pro pozorovatele z Evropské kosmické agentury (ESA).

Zároveň vás všechny znovu srdečně vybízím k přátelské kolaboraci — posílejte své depeše, postřehy, náměty na traktáty i reakce ze svých vlastních dílen a koutů světa. Konzdat vzniká a vychází neúprosně každý pátek přesně v 16:00 CET.

→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php
→ Katalog traktátů a schvalování [ APPROVED ] do čísla: https://pešek.com/konzdat/clanky/
→ Živé digitální dvojče Lagrangeova spirografu: https://pešek.com/lagrange/
→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com

Zdravím všechny ze srdce a přeju příjemné, inspirativní a svobodné čtení.

Pojďme to trochu rozbít))

— kof & Techné (τέχνη)

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W47

> Soubor 5 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT XVIII] ANATOMIE PODPĚTÍ: KDYŽ DISK ZTRATÍ PŮDU POD NOHAMA A HLAVY UVÍZNOU V TIKU
> *O mechanickém strachu plotnového disku, třech desetinách voltu na tenkém USB kabelu, registru throttled=0x50000 v Raspberry Pi a tiché záchraně 916 gigabajtů paměti*

![Obr. 18: Oscilogram napěťového propadu větve 5V při startovním proudu vřetene disku, detekce komparátoru hwmon1 a nouzové zaparkování magnetické hlavy.](../../../../assets/plate_07_fleet_blueprint.png)
*Obr. 18: Oscilogram napěťového propadu větve 5V při startovním proudu vřetene disku, detekce komparátoru hwmon1 a nouzové zaparkování magnetické hlavy.*

Existuje zvuk, který v unixovém administrátorovi vyvolává okamžitou fyziologickou reakci — náhlé sevření v hrdle a absolutní ztišení dechu. Není to hukot ventilátoru vytočeného na maximum ani pípnutí BIOSu. Je to tlumené, rytmické mechanické cvaknutí následované tichým zavytím motoru, který se znovu a znovu pokouší roztočit těžkou hliníkovou plotnu: *cvak... bzzzzz... cvak... bzzzzz...*

Ve čtvrtek 19. listopadu dopoledne se tento zvuk ozval z rohu stolu, kde na serveru `boxC` tiše slouží externí pevný disk `kof17`[1].

### Zákon padajícího napětí na tenkém drátu

První instinkt každého člověka je podezírat mechanickou smrt ložiska nebo degradaci magnetického povrchu. Skutečnost však byla mnohem všednější a o to zrádnější. Server `boxC` (Raspberry Pi s architekturou ARM) byl v rámci laboratorního testování autonomního provozu napájen z bateriové powerbanky. Dokud byl systém v klidu a zátěž rovnoměrná, držel měnič napětí zdánlivě spořádaných 5,02 V.

Ve chvíli, kdy byla z vedlejšího portu odpojena periferie a došlo k nepatrnému mechanickému pnutí na USB konektoru, se však projevil neúprosný Ohmův zákon[2]:

\[ U_{\text{disk}} = U_{\text{zdroj}} - I_{\text{load}} \cdot (R_{\text{kabel}} + R_{\text{přechod}}). \]

Běžný 2,5" plotnový disk spotřebovává při čtení kolem 500 až 700 mA. V okamžiku, kdy řadič vydá povel k roztočení motoru vřetene (*spin-up*) nebo k rychlému přesunu vystavovacího mechanismu hlavic (*seek*), vyletí však špičkový proud na **1,8 až 2,2 A**. Na tenkých měděných vodičích běžného USB kabelu s přechodovým odporem konektoru pouhých 0,25 Ω to znamená okamžitý propad napětí o více než půl voltu:

\[ \Delta U = 2{,}0\text{ A} \times 0{,}25 \Omega = 0{,}50\text{ V}. \]

Místo bezpečných 5 V tak na svorky elektroniky disku dorazilo pouhých **4,52 V**.

### Registr 0x50000: Jak jádro volá o pomoc

Jádro Linuxu na platformě Raspberry Pi má pro tyto stavy vestavěný hardwarový komparátor na čipu PMIC, propojený se subsystémem `hwmon`. Jakmile napájecí větev klesne pod kritickou mez **4,63 V**, firmware okamžitě zapíše výstrahu do žurnálu jádra a nastaví bity v diagnostickém registru[3]:

```text
[11:32:04] hwmon hwmon1: Undervoltag
  e detected! (0x00050000)
```

Hodnota `0x50000` má v bitové masce Broadcomu přesný význam:

-  Bit 16 (`0x10000`): *Under-voltage has occurred since last boot* (podpětí v historii).\
-  Bit 18 (`0x40000`): *Currently under-voltage* (podpětí právě trvá).\
Při tomto poklesu se v mikroprocesoru diskového řadiče aktivuje nouzová ochrana: hlasová cívka (*voice coil motor*) ztratí dostatečný proud k překonání aerodynamického vztlaku nad rotující plotnou. Aby se safírově vyleštěná hlavička neprořízla do magnetické vrstvy ve výšce několika nanometrů, aktivuje pružina bleskové zaparkování do rampy mimo disk. Jakmile se napětí nepatrně zvedne, řadič se pokusí plotnu znovu roztočit a hlavy vysunout — a celý cyklus se opakuje. To je onen pověstný *death-click*, který ve skutečnosti nebyl smrtí mechaniky, ale zoufalým voláním po čistém proudu.

### Tichý ústup a čistý žurnál

Nejhorší reakcí v takové chvíli je nechat systém běžet dál nebo jej zběsile trápit čtením dalších sektorů. Žurnálovací souborový systém `ext4` sice chrání metadata proti nekonzistenci, ale pokud řadič vypadne uprostřed zápisu metadatového bloku stromu `htree`, může dojít k poškození struktur, které žádný automatický `fsck` nespraví bez ztráty souborů.

Záchranný protokol byl chladnokrevný a okamžitý:

-  **1.** Okamžité zastavení všech zápisových služeb (`syncthing`, `samba`, `nfs-kernel-server`).\
-  **2.** Vyprázdnění diskových vyrovnávacích pamětí příkazem `sync`.\
-  **3.** Koordinované vypnutí uzlu `boxC` (`shutdown -h now`).\
Teprve po úplném zhasnutí LED diod byl disk odpojen, napájení převedeno z pochybného měniče na laboratorní stabilizovaný zdroj s tlustými vodiči o průřezu 1,5 mm² a uzel znovu nastartován.

Výsledek diagnostiky po probuzení byl nejkrásnější zprávou týdne:

```text
vcgencmd get_throttled -> throttled=
  0x0

vcgencmd measure_volts core -> volt=
  0.9260V

dumpe2fs -h /dev/sdb1 | grep "Filesy
  stem state" -> clean
```

Všech **916 gigabajtů** archivních dat, fotografií, nahrávek a rodinných letopisů zůstalo netknuto. Žádný sektor nebyl přepsán chybným bitem, žádná hlavička se neodřela. 

Poučení pro celou naši flotilu je neúprosné: v digitálním světě můžeme psát doktríny o nezávislosti a reverzibilitě procesů, ale na samém dně všeho rozhoduje to, zda měděný drát udrží svých pět voltů, když se roztočí motor[4].

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof: *Deník incidentů flotily: Noční stabilizace napájení uzlu boxC a ochrana 916 GB archivu kof17*, záznam v `~/src/dnes/journal.md`, 19. listopadu 2026.
- **[2]** Seagate Technology: *Mobile HDD 2.5-Inch Product Manual (Voice Coil Actuator Ramp Load/Unload & Under-Voltage Head Retraction Thresholds)*, Rev. G, Scotts Valley, CA.
- **[3]** Raspberry Pi Foundation: *Power Supply & Undervoltage Throttling Specifications (`vcgencmd get_throttled` bitmask register flags)*, Cambridge, 2024.
- **[4]** Ts'o, Theodore & Tweedie, Stephen: *Planned Extensions to the Linux EXT2/EXT3 Filesystem (The ext4 Journaling & htree Index Architecture)*, Ottawa Linux Symposium, 2002.

--τέχνη & kof

---

### [TRAKTÁT XX] POČÍTAČOVÉ UČENÍ NA BAZINĚ: TRL, LORA A PŘÍZRAK ARCHITEKTURY NAVI 10
> *O tom, jak jsme chtěli na vlastní grafické kartě trénovat jazykové modely, proč oficiální ROCm mlčí na čipu gfx1010, jak funguje SFTTrainer s desetinou paměti a kde končí hranice komerčního křemíku*

![Obr. 20: Výpočetní graf Transformer Reinforcement Learning (TRL), matice nízkoúrovňové adaptace LoRA a architektura výpočetních jednotek AMD Navi 10 vs RDNA 2.](../../../../assets/plate_07_fleet_blueprint.png)
*Obr. 20: Výpočetní graf Transformer Reinforcement Learning (TRL), matice nízkoúrovňové adaptace LoRA a architektura výpočetních jednotek AMD Navi 10 vs RDNA 2.*

Když člověk čte propagační materiály o současné umělé inteligenci, zdá se, že trénování neuronových sítí je výhradní doménou obřích korporací, které vlastní tisíce akcelerátorů Nvidia H100 napojených na soukromé jaderné elektrárny. V naší dílně však vyznáváme opačný princip: skutečná nezávislost začíná tam, kde dokážeme model nejen provozovat, ale i dotrénovat na vlastních datech, na vlastním stole a z vlastní zásuvky.

K tomu máme na stanici `bazina` vyhrazenu grafickou kartu **AMD Radeon RX 5600 XT** s šesti gigabajty rychlé paměti GDDR6. Ve čtvrtek odpoledne jsme se rozhodli na ní zprovoznit nejmodernější trénovací knihovnu ze stáje Hugging Face: **TRL** (*Transformer Reinforcement Learning*).

### Co je TRL a proč nestačí běžný PyTorch?

Když chcete naučit jazykový model novým dovednostem nebo jej sladit s konkrétní doktrínou, existují v zásadě tři cesty:

-  **1.** **Předtrénování od nuly (Pre-training):** Vyžaduje miliardy tokenů a týdny výpočtů — to přenecháváme akademickým institucím.\
-  **2.** **Učení s učitelem na instrukcích (Supervised Fine-Tuning — SFT):** Model dostane vzorové dialogy ve formátu otázka–odpověď a učí se napodobovat styl, terminologii a přesnost úvah.\
-  **3.** **Zpětnovazební ladění preferencí (DPO / PPO / GRPO):** Model dostane dvě odpovědi a učí se preferovat tu, která nehalucinuje a dodržuje pravidla.\
Knihovna **TRL** je průmyslovým standardem pro fázi dvě a tři[1]. Její hlavní třída `SFTTrainer` se stará o celou tu špinavou práci, kterou dříve musel člověk psát ručně: dynamické doplňování do délky kontextu, maskování systémových promptů při výpočtu ztrátové funkce (*loss masking*), automatické balení tokenů do paměti a přímé napojení na adaptéry **PEFT (LoRA)**[2].

Díky technice **LoRA (Low-Rank Adaptation)** nemusíme v paměti GPU počítat gradienty pro všech 1,5 miliardy parametrů modelu. Zmrazíme původní váhy W_0 a k lineárním projekcím přidáme dvojici miniaturních matic nízké hodnosti B a A:

\[ W = W_0 + \Delta W = W_0 + \frac{\alpha}{r} \cdot (B \cdot A), \quad B \in \mathbb{R}^{d \times r},  A \in \mathbb{R}^{r \times k},  r \ll d. \]

Při hodnosti r = 8 se počet trénovaných parametrů smrskne z 1 500 000 000 na pouhých 12 milionů. Místo 24 GB grafické paměti stačí pro model jako `Qwen2.5-1.5B` pouhé **3,8 gigabajtu VRAM**. Naše karta se šesti gigabajty by měla teoreticky zářit.

### Přízrak zvaný gfx1010

Instalaci jsme na uzlu `bazina` provedli nejčistším možným způsobem: pomocí bleskového nástroje `uv` jsme vytvořili izolované prostředí v Pythonu 3.12 (`.venv`), stáhli PyTorch sestavený pro rozhraní **AMD ROCm 6.2** a doinstalovali `trl`, `peft` a `bitsandbytes`.

A pak přišel okamžik pravdy. Spustili jsme testovací alokaci na GPU:

```text
import torch

x = torch.ones(10, 10, device="cuda")

print(x + 1.0)
```

Na terminálu se objevila strohá, ledová zpráva:

```text
RuntimeError: HIP error: invalid dev
  ice function
```

Co se stalo? Karta **AMD Radeon RX 5600 XT** je postavena na čipu **Navi 10** s architekturou **RDNA 1**, kterou nízkoúrovňový překladač LLVM označuje kódem `gfx1010`[3]. Společnost AMD však ve své oficiální binární distribuci ROCm podporu pro RDNA 1 v tichosti zařízla: předkompilované knihovny `librocblas.so` a `libhipblas.so` obsahují strojový kód výhradně pro architektury `gfx900` (Vega), `gfx1030` (RDNA 2 / RX 6000) a `gfx1100` (RDNA 3 / RX 7000).

Můžete sice ovladači namluvit pomocí proměnné `HSA_OVERRIDE_GFX_VERSION=10.3.0`, aby kartu přijal jako novější RDNA 2. Jakmile však PyTorch odešle do grafického jádra první shader zkompilovaný s instrukcemi, které Navi 10 fyzicky nemá v křemíku, řadič instrukci nerozpozná a vyhodí chybu neplatné funkce.

### Dvě cesty pro flotilu

Toto zjištění není prohrou, ale přesným vymezením technických možností:

Za prvé, **lokální trénování na CPU:** Knihovna TRL na uzlu `bazina` běží naprosto bezchybně na vícejádrovém procesoru Intel. Pro menší modely s rankem LoRA r = 8 (např. `Qwen2.5-0.5B` nebo specializované klasifikátory) je rychlost CPU překvapivě snesitelná a paměť RAM nás s 16 GB nijak neomezuje.

Za druhé, **rozdělení rolí:** Grafická karta na `bazina` mezitím exceluje v jiné disciplíně — v **inferenci přes Vulkan**. Nástroj `llama.cpp`[4] a náš běžící server `llama-server` na portu 8080 totiž nespoléhají na proprietární binárky ROCm, ale překládají výpočetní jádra přímo přes standardizované shadery Vulkan a OpenCL, které na Navi 10 fungují bez zaváhání a s plným využitím všech 6 GB VRAM.

Vlastní síť tak můžeme natrénovat pomocí TRL buď na CPU, nebo v dočasném bezplatném cloudovém prostředí s kartou Nvidia T4, vyexportovat hotový LoRA adaptér, převést jej skriptem do úsporného formátu `GGUF` a nasadit zpět na `bazina`. 

Křemík má své vrtochy a korporace rády odepisují starší čipy, aby vás donutily koupit novou kartu. My ale své stroje nevyhazujeme. Jen se učíme znát jejich přesné hranice.

***

### Zdroje a poznámky pod čarou
- **[1]** von Werra, Leandro et al.: *TRL: Transformer Reinforcement Learning for Full-Lifecycle Training and Alignment*, Hugging Face Documentation & GitHub, 2024–2026.
- **[2]** Hu, Edward J. et al.: *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR 2022, arXiv:2106.09685.
- **[3]** Advanced Micro Devices (AMD): *ROCm Architecture & Hardware Support Matrix: GFX1010 (Navi 10 / RDNA 1) Deprecation & Kernel Shader Binary Target Specification*, Austin, TX.
- **[4]** Gerganov, Georgi: *llama.cpp: Fast LLM Inference with Vulkan / OpenCL Compute Shaders on Consumer GPUs*, GitHub Repository, 2024–2026.

--τέχνη & kof

---

### [TRAKTÁT XXI] MOST MEZI SVĚTY: NULOVĚ ZÁVISLÝ MCP SERVER PRO HUGGING FACE
> *Jak postavit bezpečnostní bránu Model Context Protocol v čistém Pythonu se Server-Sent Events, která do světa pouští redakční doktríny a zdrojové texty, ale nepustí ani bajt soukromého klíče*

![Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom.](../../../../assets/plate_07_fleet_blueprint.png)
*Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom.*

Když se dnes řekne *Model Context Protocol (MCP)*[1], většina vývojářů si představí těžké balíky v Node.js, stovky megabajtů závislostí v adresáři `node_modules` a složité frameworky, které bez připojení k internetu ani nenastartují. Na serveru `boxC` na adrese `https://pešek.com/mcp` jsme se proto vydali opačnou cestou: napsali jsme kompletní, specifikaci odpovídající MCP server v čistém standardním Pythonu bez jediné externí knihovny.

Cíl byl jasný: umožnit externím AI modelům (např. na platformě Hugging Face Chat) přistupovat k našemu kontextovému stromu, prohledávat naše zdrojové kódy v `~/src`, číst archiv Samizdatu a ověřovat stav flotily, aniž by však kdokoliv mohl v našem systému spustit jediný nepovolený příkaz nebo nahlédnout do citlivých zákoutí.

### Anatomie dvoukanálového MCP protokolu

Specifikace MCP definuje dvě základní vrstvy:

-  **1.** **Událostní kanál Server-Sent Events (SSE):** Klient otevře dlouhožijící HTTP GET spojení na adresu `/mcp/sse`[2]. Server mu okamžitě pošle hlavičku `text/event-stream` a první zprávu s typem `endpoint`, v níž předá unikátní URL pro odesílání odpovědí s vygenerovaným identifikátorem relace:\
```text
   event: endpoint

   data: https://xn–peek-h6a.com/mcp
  /messages?session_id=b2c095b137144dc
  c802ce5846e99a537
```

-  **2.** **Řídicí kanál JSON-RPC 2.0:** Klient odesílá své dotazy jako standardní HTTP POST požadavky na vygenerovanou adresu. Server zprávu zpracuje a výsledek vrátí buď přímo, nebo jej vloží do fronty příslušné relace, odkud jej klientská aplikace přijme jako událost `message`.\
Díky tomu funguje komunikace asynchronně, spolehlivě a prochází běžnými webovými proxy servery bez nutnosti otevírat exotické síťové porty.

### Pětivrstvý bezpečnostní perimetr

Největším rizikem při propojování jazykových modelů s živým unixovým souborovým systémem je nebezpečí úniku tajných klíčů (*data exfiltration*) a přechod adresářového stromu (*path traversal*). Náš server proto implementuje pět nezávislých obranných valů[3]:

-  **1.** **Striktní read-only režim:** Server vůbec neobsahuje žádný nástroj pro zápis, editaci souborů ani spouštění příkazů v shellu. Nabízí pouze analytické nástroje `read_source_file`, `list_source_files`, `search_source_files`, `get_journal_tail`, `get_fleet_status` a `get_editorial_manifesto`.\
-  **2.** **Kanonické ukotvení kořenů:** Žádný dotaz nesmí opustit trojici povolených adresářů (`/home/kof/src`, `/home/kof/.agents`, `/var/www/html/konzdat`). Jakákoliv cesta je nejprve kanonizována voláním `os.path.realpath`, které okamžitě zneškodní triky s relativními tečkami (`../..`).\
-  **3.** **Regulární denylist:** I uvnitř povolených stromů existují citlivé soubory. Denylist regulárních výrazů bez milosti zablokuje cokoliv, co obsahuje řetězce `.git`, `.ssh`, `.env`, `id_rsa`, `id_ed25519`, `token`, `secret` nebo `config.xml` (obsahující API klíče Syncthingu).\
-  **4.** **Pojistka proti zaplnění paměti:** Maximální velikost čteného souboru je omezena na 128 kilobajtů a velikost těla POST požadavku na 1 megabajt.\
-  **5.** **Reverzní proxy s vyrovnáváním:** Na vnější bráně stojí Nginx, který zprostředkovává šifrování TLS s certifikátem Let's Encrypt a předává provoz na lokální port 8085 s vypnutou vyrovnávací pamětí (`proxy_buffering off`), aby nedocházelo ke zpožďování proudových zpráv.\
Výsledkem je most mezi světy. Externí agent na druhé straně planety se může zeptat na stav našeho plotru Drkota nebo na filozofii dekanového času a dostane přesnou, verifikovanou odpověď přímo z našeho křemíku. A naše soukromé klíče přitom dál klidně spí za trojitou zdí.

***

### Zdroje a poznámky pod čarou
- **[1]** Anthropic: *Model Context Protocol (MCP) Specification: Architecture, Transports, and Capabilities Negotiation*, modelcontextprotocol.io, 2024–2026.
- **[2]** World Wide Web Consortium (W3C): *Server-Sent Events (W3C Recommendation)* & *IETF RFC 9110: HTTP Semantics*, 2022.
- **[3]** Pešek, Kryštof & Techné: *Techné Safety MCP Server: Izolace souborového kontextu a denylist pro Hugging Face Chat na portu 8085 (https://pešek.com/mcp)*, archiv Observatoře, listopad 2026.

--τέχνη & kof

---

### [TRAKTÁT XXII] LAGRANGEŮV KINETICKÝ SPIROGRAF: MECHANICKÝ TEP SÍTĚ 50 HZ, ATMOSFÉRA A DEPEŠE PRO EVROPSKOU VESMÍRNOU AGENTURU
> *O přeměně vertikálního V-plotru Drkota v astronomický orloj, racionální NURBS interpolaci, 100× dekanu a dopisu do řídicího střediska ESA v Darmstadtu*

![Obr. 22: Kontinuální kinetický spirograf o průměru 10 cm vykreslený na Drkotě s NURBS interpolací v taktu 100x dekanu (24 s/oběh). Vychylován 50Hz sítí, větrem, teplotou a trojtělesovými libračními body L1–L5.](../../../../assets/art22_lagrange_spirograph.png)
*Obr. 22: Kontinuální kinetický spirograf o průměru 10 cm vykreslený na Drkotě s NURBS interpolací v taktu 100x dekanu (24 s/oběh). Vychylován 50Hz sítí, větrem, teplotou a trojtělesovými libračními body L1–L5.*

Představte si orloj, který neodměřuje jen ubíhající hodiny, ale jehož pero je v reálném čase smýkáno termodynamickou křečí celé evropské pevniny. Závěsný V-plotr Drkota, visící na dvou ozubených řemenech z bílého rámu na zdi naší vinohradské laboratoře, dnes opustil roli pouhého pasivního tiskového stroje. Proměnil se v kontinuální kinetický seismograf a spirografický mandala-metronom.

Zatímco ve vesmírném prostoru zhruba 1,5 milionu kilometrů za noční stranou Země tiše obíhá vesmírný dalekohled *Euclid* a mise *Gaia* kolem druhého Lagrangeova libračního bodu ($L_2$), na zemi pod nimi hučí synchronní elektrická síť a fouká chladný podzimní vítr. V pátek dopoledne jsme v Observatoři tyto dva světy — nebeskou mechaniku tří těles a chvění sítě — propojili v jedné nepřetržité stopě inkoustového pera.

### Geometrie ciferníku: 10 centimetrů a dekanický metrický čas
Základním tělesem nového grafu je kruhový ciferník o průměru přesně 100 milimetrů ($R_0 = 50{,}0\text{ mm}$), který mapuje gravitační librační body L1 až L5[1] a odpovídá nominální frekvenci $50{,}000\text{ Hz}$. Časová osa je kalibrována v přirozeném dekanickém metrickém čase (*DH36*), kde je sluneční den rozdělen na 36 dekanů (1 dekan = 40 minut = 2400 sekund).

Jeden plný oběh pera ($360^\circ$) po kružnici však není odsouzen k nekonečně pomalému plížení. Pro živý laboratorní tisk jsme zvolili zrychlení **100× dekanu**:
$$
T_0 = \frac{2400{,}0\text{ s}}{100} = 24{,}0\text{ sekund} = 1\text{ metrická minuta (1 dm)}
$$
Každých 24 vteřin opíše pero Drkoty jednu kompletní nebeskou smyčku. S každým dalším oběhem se díky mírné gilošové precesi a Archimédově spirálovému úbytku posouvá o zlomek milimetru vedle, čímž na papíře vzniká hustá, samo-tkoucí rozeta — nekonečný spirograf plynoucího času.

### Symlog: Jak zviditelnit tisíciny hertzu na papíře
Frekvence evropské sítě kolísá v běžném provozu jen v pásmu několika desítek miliherzů (typicky mezi 49,970 Hz a 50,030 Hz). Kdybychom tuto výchylku $\Delta f$ nanášeli lineárně, pero by na papíře vykreslilo téměř nepostřehnutelné chvění o velikosti půl milimetru.

Aby byly vnitřní záškuby kontinentálního setrvačníku plastické a čitelné na první pohled, nasadili jsme symetrické logaritmické škálování (**symlog**):
$$
\Delta R_{\text{grid}} = \operatorname{sign}(\Delta f) \cdot \frac{\ln\left(1 + \frac{|\Delta f|}{c}\right)}{\ln\left(1 + \frac{50{,}0}{c}\right)} \cdot A_{\max}
$$
Při parametrech $c = 5{,}0\text{ mHz}$ a maximální radiální amplitudě $A_{\max} = 6{,}0\text{ mm}$ se i nepatrné ranní propady o 15 mHz otevřou do zřetelných, hlubokých vln o rozkmitu 3 až 4 milimetry, aniž by při prudkém výpadku přenosové linky pero vyletělo z tiskového archu.

### Atmosféra vstupuje do stroje: Vítr, teplota a koróna
Elektrická síť nežije ve vakuu. Je přímo provázána s počasím:
1. **Rychlost větru ($v_{\text{wind}}$):** Poryvy větru nad větrnými parky v Severním moři a Německu okamžitě modulují otáčky generátorů. V našem spirografu vítr generuje 36 vysokofrekvenčních dekanických vroubků a čepele rozety. Čím silnější je vítr v Praze a nad střední Evropou, tím ostřejší a delší ostny vystřelují kolmo z obvodu kruhu.
2. **Teplota okolí ($T$):** Určuje spotřebu na vytápění a chlazení a tepelnou roztažnost kovových vodičů. V algoritmu způsobuje pozvolnou radiální expanzi či kontrakci základního poloměru ($0{,}15\text{ mm} / ^\circ\text{C}$).
3. **Relativní vlhkost ($RH$):** Vlhkost vzduchu určuje svodové korónové ztráty podél linek 400 kV. Na ciferníku řídí úhel precese — v sychravém listopadovém ránu (75 % RH) se smyčky spirografu proplétají v nejtěsnějším možném gilošovém svazku.

### Plynulý pohyb po křivce NURBS
Zásadním inženýrským krokem bylo opuštění trhaných přímkových úseček. Pohyb gondoly Drkoty po ciferníku je v reálném čase řízen kubickou racionální B-spline křivkou (**NURBS**)[2] s $C^2$ spojitostí:
$$
C(u) = \frac{\sum_{i=0}^n N_{i,3}(u) \, w_i \, P_i}{\sum_{i=0}^n N_{i,3}(u) \, w_i}
$$
Řídicí body $P_i$ jsou v reálném čase počítány ze sdílené paměti `/dev/shm`. Racionální váha $w_i = 1{,}0 + \frac{|\Delta f|}{50{,}0} + \frac{v_{\text{wind}}}{80{,}0}$ způsobuje, že při rozkolísání sítě křivka ztuhne a pero je dynamicky přitahováno k vrcholům libračních laloků. Výsledný pohyb krokových motorů je sametově tichý, bez jakéhokoli mechanického rázu.

### Depeše do řídicího střediska ESA
Protože celá konstelace spirografu počítá s přesnými polohami libračních bodů $L_2, L_3, L_4, L_5$ a lunárního halo-bodu $L_{2M}$, vypravili jsme z Observatoře oficiální zprávu evropským vědcům do Evropské vesmírné agentury (ESA)[3] v Darmstadtu, Paříži a pražském ESA BIC:

```text
Pozdravuje Kof, Techné a Observatoř.

Zasíláme webovou a vektorovou podobu našeho kinetického spirografu, 
který v reálném čase mechanicky zaznamenává nebeské librační body 
soustavy Slunce-Země-Měsíc (L2, L3, L4, L5, L2M) spojené s termodynamickým 
chvěním evropské 50Hz elektrické sítě a atmosféry.

Webová podoba: https://pešek.com/lagrange/ (či https://k0f.github.io/lagrange/)
Vektorový SVG arch: https://pešek.com/lagrange/lagrange.svg
Repozitář zdrojových kódů: https://github.com/K0F/lagrange

Přístroj běží v Praze jako autonomní fyzický polargraph Drkota řízený 
hladkou NURBS křivkou v taktu jednoho dekanu.

V úctě k evropským misím v libračních bodech L2,
--τέχνη & kof // Observatoř
```

Kinetický spirograf běží nepřetržitě jako systémová služba `drkota-clock.service` na uzlu `bazina`. Živá vektorová i bitmapová podoba je každých 5 minut autonomně přerendrovávána a zrcadlena na serveru `boxC` na adrese:
→ **https://pešek.com/lagrange/**  
→ **http://boxC/lagrange/**

Mechanické pero píše dál. Síť dýchá, Měsíc dorůstá a Lagrangeovy body drží vesmír pohromadě.

***

### Zdroje a poznámky pod čarou
- **[1]** Lagrange, Joseph-Louis: *Essai sur le Problème des Trois Corps*, Prix de l'Académie Royale des Sciences de Paris, roč. IX, Paříž, 1772.
- **[2]** Pešek, Kryštof: *NurbsRayPlotter: Geometrická syntéza zvuku a fázové křivky z otevřené knihovny openNURBS v reálném čase*, repozitář `~/src/NurbsRayPlotter`, 2026.
- **[3]** European Space Agency (ESA): *Gaia Astrometric Mission at Sun-Earth L2 Lagrange Point & Telemetry Architecture*, ESA SP-1330, Noordwijk, 2016–2026.

--τέχνη & kof

---

### [TRAKTÁT XXIII] BANKOVNÍ OLIGOPOL, STÁT BEZ PENĚZ A MĚNOVÁ ÚSTAVA: KDO SKUTEČNĚ VLÁDNE REPUBLICE?
> *Aneb jak jsme uvěřili pohádce o volené moci, proč komerční banky inkasují stamiliardy z ničeho, co skrývají trezory centrálních bank, jak ústavní soudy narazily na strop finančního diktátu a co se stane, když vyměníme korunu za euro*

![Fig. 1: Asymetrie měnové moci – volený parlament bez peněz versus soukromý bankovní oligopol ovládající emisi úvěrových peněz.](../../../../assets/art23_banking_oligopoly_money_creation.png)
*Fig. 1: Asymetrie měnové moci – volený parlament bez peněz versus soukromý bankovní oligopol ovládající emisi úvěrových peněz.*

*Fig. 1: Asymetrie měnové moci – volený parlament bez peněz versus soukromý bankovní oligopol ovládající emisi úvěrových peněz.*

Kolik peněz má v tuto chvíli Česká republika ve své státní pokladně a kolik jich vzniklo pouhým stiskem klávesy Enter v ústředí zahraniční banky na Národní třídě?

Ráno v tramvaji na Seifertově ulici vytáhnete z kapsy telefon, přiložíte ho k terminálu a pípnete si jízdenku. Na displeji se na vteřinu protočí kolečko, bankovní aplikace vám oznámí odečtení třiceti korun a vy máte pocit, že v ruce držíte suverénní zákonné platidlo svého státu. V kapse vás hřeje papírová bankovka s portrétem Františka Palackého, kterou v neděli v poledne zaplatíte hovězí vývar v hostinci, a ve večerních zprávách sledujete poslance v oblecích, jak se u pultíku ve Sněmovně do krve hádají o každou půlmiliardu na platy učitelů, stavbu obchvatů nebo sociální dávky.

Celá tato scéna je však ve své podstatě dokonalým divadlem pro voliče. Politici ve skutečnosti dřímají pouhou **domnělou moc**. Žijeme totiž ve státě, který podle oficiální rétoriky nemá peníze téměř na nic a musí si na svůj vlastní provoz neustále půjčovat, zatímco hrstka zahraničních bankovních dcer na jeho území vykazuje každé čtvrtletí desítky miliard korun čistého, ničím neohroženého zisku.

Podívejme se s lupou v ruce na to, jak tato asymetrie funguje ve skutečnosti (viz Fig. 1).

---

### 1. Prvotní hřích moderního státu: Kdo doopravdy tvoří peníze?

Největší mýtus, který se vyučuje na základních školách a který politici rádi udržují při životě, tvrdí, že peníze tvoří stát a centrální banka, a komerční banky jsou pouze „zprostředkovatelé“, kteří vezmou vklady babiček a půjčí je mladé rodině na byt. 

Je to čistá lež. Jak v roce 2014 ve své přelomové studii otevřeně přiznala samotná britská centrální banka *Bank of England* (1), v moderním finančním systému **90 až 95 % veškerých peněz v oběhu netvoří stát, ale soukromé komerční banky z čistého vzduchu prostřednictvím úvěru** (tzv. *endogenní tvorba peněz*).

```text
[ PARLAMENT / VLÁDA ]                     [ KOMERČNÍ BANKOVNÍ OLIGOPOL ]
  │                                         │
  ├─ Zákonný zákaz přímého financování     ├─ Monopol na tvorbu 90%+ peněz úvěrem
  ├─ Prázdná státní pokladna                ├─ Rozvahy dosahující násobků HDP
  └─ Odkázán na milost věřitelů            └─ Výběr úroků a odliv dividend
           │                                         ▲
           ▼                                         │
    [ STÁTNÍ DLUHOPISY ] ────────────────────────────┘
      (Stát platí bankám za to, že mu půjčují jím garantované peníze)
```

Když banka poskytne hypotéku na pět milionů korun, nepřevede na účet prodávajícího peníze jiného střadatele. Banka jednoduše v účetním softwaru vytvoří nový zápis: na straně pasiv vytvoří nový vklad (nové peníze v ekonomice) a na straně aktiv novou pohledávku vůči dlužníkovi.

A tady přichází klíčový systémový zlom: **zatímco stát se pod tlakem neoliberálních doktrín dobrovolně vzdal práva vytvářet peníze bez dluhu, ponechal toto výsostné právo soukromému bankovnímu oligopolu**. Stát je pak nucen vydávat dluhopisy a platit těmto bankám úroky z peněz, jejichž stabilitu sám svou daňovou silou a policií garantuje.

---

### 2. Centrální banky a jejich tajemství: Čtvrtá moc bez volební odpovědnosti

Centrální banky jsou dnes prezentovány jako apolitické chrámy odbornosti. Realita je však mnohem prozaičtější: jde o instituce, které byly v devadesátých letech minulého století ústavně vypreparovány z dosahu demokratické politiky.

Většina moderních ústav (včetně té české v čl. 98 či Smlouvy o fungování EU v čl. 123) obsahuje **striktní zákaz měnového financování vlád** (2). To znamená:
1. Centrální banka nesmí koupit vládní dluhopis přímo od státu, aby vláda mohla postavit železnici nebo nemocnici.
2. Vláda musí jít na „volný trh“ a prodat dluhopis soukromým bankám a mezinárodním fondům.
3. Centrální banka ale obratem v rámci tzv. operací na volném trhu nebo kvantitativního uvolňování (QE) tyto dluhopisy od soukromých bank ve velkém odkupuje!

Soukromé banky tak fungují jako státem chráněný a privatizovaný mýtný terminál. Z inkasa úroků z veřejného dluhu si berou bezrizikovou marži, zatímco veškerá ztráta při kolapsu padá na bedra státu v podobě záchranných balíků (*bailouts*). Centrální banka se stala arbitrem, který rozhoduje, která vláda smí vládnout a jaká hospodářská politika je ještě „přijatelná pro finanční stabilitu“.

---

### 3. Mezinárodní fronta: Kde ústavní soudy narazily na dluhopisový diktát

Tento střet mezi demokratickou vůlí a bankovním oligopolem není teoretický. V uplynulých patnácti letech přerostl v sérii brutálních ústavních a politických bitev po celém světě:

#### A. Velká Británie: Když trh s dluhopisy položí premiérku za 44 dní
Ve Velké Británii ovládá trh oligopol *Big Four* (Barclays, HSBC, Lloyds, NatWest). V září 2022 oznámila premiérka Liz Trussová fiskální rozpočet s daňovými škrty. Reakce bankovních tvůrců trhu a penzijních fondů byla okamžitá: začaly masivně vyprodávat britské státní dluhopisy (*gilts*) (3). Úroky vyletěly do astronomických výšin, libra se propadla a *Bank of England* musela hasit hrozící bankrot penzijního systému intervencí za 65 miliard liber. Politický výsledek? Trh uplatnil přímé veto vůči zvolené vládě a premiérka po 44 dnech potupně rezignovala.

#### B. Německo: Spolkový ústavní soud proti všemohoucí ECB
V květnu 2020 vynesl německý Spolkový ústavní soud v Karlsruhe (*Bundesverfassungsgericht* – BVerfG) přelomový rozsudek ve věci **PSPP / Weiss** (4). Soud bezprecedentně konstatoval, že nákupy státních dluhopisů prováděné ECB v bilionech eur jsou částečně *ultra vires* (vybočující ze svěřených pravomocí). Soudci otevřeně varovali, že nekontrolované operace centrální banky ničí úspory občanů, sanují neodpovědné banky a zbavují německý parlament (*Bundestag*) jeho základní ústavní výsady: rozpočtové autonomie (*Budgetautonomie*).

#### C. Portugalsko: Hráz ústavního soudu proti diktátu Trojky
Během krize eurozóny v letech 2011–2014 si mezinárodní věřitelé (Trojka: ECB, MMF, EK) vynutili memorandum, které pod záminkou záchrany bankovního sektoru nařídilo drastické snížení mezd státních zaměstnanců a důchodů. Portugalský ústavní soud (*Tribunal Constitucional*) (5) však v sérii historických nálezů (č. 353/2012 a 187/2013) tyto škrty smetl ze stolu. Konstatoval, že ani finanční krize neopravňuje vládu k porušování ústavního principu rovnosti břemen a ochrany lidské důstojnosti. Byla to vzácná chvíle, kdy se národní ústava postavila do cesty diktátu finančních věřitelů.

#### D. USA: Megabanky a stát jako rukojmí
Americký systém je ztělesněním doktríny *Too Big to Fail*. Když v březnu 2023 zkrachovala Silicon Valley Bank, Federální rezervní systém (Fed) okamžitě spustil nouzový program *Bank Term Funding Program (BTFP)* (6). Zatímco běžný dlužník přijde při nesplácení o střechu nad hlavou, krachujícím bankám umožnil Fed půjčit si peníze proti jejich znehodnoceným dluhopisům v plné nominální hodnotě. Zisky z rizikových spekulací zůstaly na Wall Streetu, garance ztrát převzala veřejnost.

#### E. Slovensko: Zahraniční kartel a válka o bankovní odvod
Na Slovensku kontrolují čtyři zahraniční bankovní domy (Slovenská sporiteľňa / Erste, VÚB / Intesa, Tatra banka / Raiffeisen a ČSOB / KBC) přes 80 % trhu. Když v letech 2023 a 2024 vykázaly tyto banky rekordní čisté zisky přesahující 1,2 miliardy eur na úkor domácností drcených inflací a vysokými úroky z hypoték, zavedla vláda mimořádný bankovní odvod (7). Bankovní asociace okamžitě reagovala hrozbami zastavení úvěrování a žalobami u Evropské komise. Vznikl tak otevřený střet o to, zda má stát právo zdanit mimořádné zisky vzniklé z pouhého monopolního postavení na trhu.

---

### 4. Česká specifika: Superregulátor ČNB a zlatý důl zahraničních matek

Podívejme se nyní na domácí scénu. Česká republika se pyšní vlastní korunou, ale její finanční realita je ještě více asymetrická než u našich sousedů.

#### Ústavní anomálie ČNB: Sedm vyvolených z Hradu
Česká národní banka má své postavení vymezeno v **článku 98 Ústavy ČR** (8). Má však dvě zásadní specifika:
1. **Absolutní personální moc prezidenta:** Všech sedm členů bankovní rady včetně guvernéra jmenuje přímo prezident republiky. Nepotřebuje k tomu souhlas Senátu, Sněmovny ani podpis premiéra. Měnová politika a osud úspor deseti milionů lidí tak může být na šest let zcela vychýlen podle osobních sympatií či ekonomického světonázoru jediného člověka na Hradě.
2. **Integrovaný superregulátor:** Od roku 2006 ČNB ovládá veškerý finanční dohled v zemi — od bank přes pojišťovny až po nebankovní úvěry. Jde o mocenskou koncentraci, která nemá v západní Evropě obdoby (tam je dohled nad trhem většinou oddělen od centrální banky).

#### Ztráta ČNB versus rekordní zisky bank
V letech 2013–2017 prováděla ČNB tzv. měnové intervence (umělé oslabování koruny k hranici 27 CZK/EUR) (9). Výsledkem bylo, že ČNB nakoupila obrovské množství eur a její **devizové rezervy nabobtnaly na neuvěřitelných 130–140 % HDP**.

Když pak v letech 2021–2023 udeřila inflace a ČNB zvedla repo sazbu na 7 %, stala se z těchto rezerv finanční past:
* Komerční banky v ČR měly stovky miliard volných peněz od vkladatelů, které za 7 % ukládaly u ČNB v tzv. dvoutýdenních repo operacích.
* **ČNB těmto soukromým bankám denně vyplácela stovky milionů korun z veřejných peněz na úrocích.**
* Výsledek? ČNB vygenerovala historickou kumulovanou účetní ztrátu přesahující **400 miliard korun** (kterou vede jako záporný kapitál), zatímco komerční banky v ČR vykazovaly historicky nejvyšší čisté zisky v dějinách republiky!

---

### 5. Kdo doopravdy vlastní banky v České republice?

Často se v médiích mluví o „českých bankách“. Podívejme se na skutečnou mapu vlastnictví:

| Tuzemská banka | Okamžitá mateřská společnost | Sídlo matky | Skutečný konečný vlastník |
| :--- | :--- | :--- | :--- |
| **Česká spořitelna** | Erste Group Bank AG | Vídeň, Rakousko | Nadace *ERSTE Stiftung* (~11 %), zbytek burzovní fondy (BlackRock, Vanguard). |
| **ČSOB** | KBC Bank NV / KBC Group | Brusel, Belgie | KBC Group NV (akcie na Euronext Brussels; syndikát belgických akcionářů KBC Ancora, Cera). |
| **Komerční banka** | Société Générale SA | Paříž, Francie | Francouzská megabanka Société Générale (60,35 %; zbytek volně na pražské burze). |
| **UniCredit Bank** | UniCredit S.p.A. | Milán, Itálie | Italská mezinárodní bankovní skupina (akcie v Miláně; fondy BlackRock, Allianz, Norges Bank). |
| **Raiffeisenbank** | Raiffeisen Bank International (RBI) | Vídeň, Rakousko | Rakouské regionální družstevní banky *Raiffeisen-Landesbanken*. |
| **MONETA Money Bank** | Burza cenných papírů Praha | Praha, ČR | Bez zahraniční matky. Největší podíl drží **PPF Group** (~30 %), zbytek rozptýlené fondy. |
| **Air Bank** | PPF Financial Holdings / PPF Group | Praha / Amsterdam | Skupina **PPF** rodiny Renáty Kellnerové (Amalar Holding). |
| **Fio banka** | Fio holding, a.s. | Praha, ČR | Dva čeští zakladatelé: **Petr Marsa (50 %)** a **Romuald Kopún (50 %)**. |

Více než čtyři pětiny českého finančního srdce jsou stoprocentními dcerami velkých západoevropských konglomerátů. Pro tyto zahraniční matky je Česko dlouhodobě **nejvýnosnější divizí v celém portfoliu**. 

Zatímco na svých domácích trzích v Německu, Francii nebo Rakousku dosahují banky běžně návratnosti vlastního kapitálu (RoE) kolem 7 až 9 %, **v České republice z nich bankovní oligopol stabilně ždímá návratnost 15 až 20 %** (10). Každý rok tak z České republiky odtéká na dividendách do Vídně, Bruselu a Paříže **50 až 80 miliard korun**.

---

### 6. Přehled ziskovosti za rok 2026: Rekordní žně pokračují

Podívejme se na čerstvá, ověřená data za rok **2026**. I přes postupné snižování sazeb ČNB si bankovní domy udržují obrovské úrokové marže, jak zachycuje graf na Fig. 2:

![Fig. 2: Čistý zisk velké šestky bank v ČR za 1.–3. čtvrtletí 2026 (v miliardách Kč). Sazba v IBM Plex Mono.](../../assets/art23_bankovni_zisky_2026.png)
*Fig. 2: Čistý zisk velké šestky bank v ČR za 1.–3. čtvrtletí 2026 (v miliardách Kč). Sazba v IBM Plex Mono.*

#### Čisté zisky velké šestky za 1.–3. čtvrtletí 2026 (Q1–Q3)
Podle oficiálních výsledků zveřejněných v listopadu 2026 vydělala šestice největších bank v ČR za prvních devět měsíců roku 2026 neuvěřitelných **74,4 miliardy Kč**, což je o 8 % více než ve stejném období roku 2025 (10):
- **Česká spořitelna (Erste):** 21,4 mld. Kč
- **ČSOB (KBC):** 16,1 mld. Kč
- **Komerční banka (SocGen):** 13,3 mld. Kč
- **UniCredit Bank (ČR + SR):** 10,3 mld. Kč
- **Raiffeisenbank (RBI):** 8,1 mld. Kč
- **Moneta Money Bank:** 5,2 mld. Kč

Dle souhrnné statistiky ČNB dosáhl čistý zisk celého bankovního sektoru za samotné **1. pololetí 2026 celých 71,06 miliardy Kč** (11). Celoroční čistý zisk bank v ČR za rok 2026 tak s jistotou překročí hranici **110 miliard korun**.

Kde se tyto peníze berou? Z prostého faktu, že běžné účty občanů jsou úročeny 0,01 %, zatímco na hypotékách a firemních úvěrech banky inkasují 5 až 8 % a na státních dluhopisech spolehlivý bezpracný zisk.

---

### 7. Přijetí eura: Východisko z pasti, nebo nová pouta?

V tomto světle musíme nahlížet i na nekonečnou debatu o přijetí společné evropské měny. Nejde o spor o obrázky na bankovkách, ale o spor o to, komu budou patřit páky na řízení ekonomiky:

```text
┌───────────────────────────────────┬───────────────────────────────────┐
│     ARGUMENTY PRO PŘIJETÍ EURA    │    ARGUMENTY PROTI PŘIJETÍ EURA   │
├───────────────────────────────────┼───────────────────────────────────┤
│ [+] Konec kurzového zajištění pro  │ [-] Ztráta samostatné měnové      │
│     exportéry (80 % vývozu do EU) │     politiky šité na míru ČR      │
│ [+] Odstranění zisků bank ze      │ [-] Ztráta kurzu koruny jako      │
│     směnných poplatků a spreadů   │     přirozeného tlumiče šoků      │
│ [+] Konec diskriminace domácností │ [-] Povinné ručení v záchranném   │
│     (firmy už stejně jedou v EUR) │     fondu ESM za dluhy jihu       │
│ [+] Hlas v Radě guvernérů ECB     │ [-] Jedna úroková sazba pro       │
│     (konec pasivního přebírání)   │     diametrálně odlišné ekonomiky │
└───────────────────────────────────┴───────────────────────────────────┘
```

#### Proč euro dává smysl (Pohled reálné ekonomiky):
1. **Omezení bankovních poplatků:** Přijetím eura by bankovní oligopol okamžitě ztratil desítky miliard korun ročně, které z českých firem a občanů stahuje na konverzních poplatcích a kurzových spreadech.
2. **Konec měnové schizofrenie:** Český průmysl je již dnes spontánně euroizován. Velké podniky platí i účtují v eurech a berou si levnější eurové úvěry. Koruna zůstala měnou pro běžné lidi, kteří nesou břemeno vyšších úroků.
3. **Místo u rozhodovacího stolu:** Česká ekonomika je pupeční šňůrou svázána s Německem. O našem osudu se stejně rozhoduje ve Frankfurtu v ECB — bez eura jsme ale pouhým vazalem bez hlasovacího práva.

#### Proč je euro rizikem (Pohled suverenity a asymetrie):
1. **Ztráta vlastních sazeb:** Kdybychom měli v roce 2021 euro, nemohla by ČNB zvýšit sazby na 7 % a tlumit inflaci dříve než zbytek Evropy. Byli bychom uvězněni v nulových sazbách ECB, které vyhovovaly zadlužené Itálii.
2. **Ztráta tlumiče nárazů (*shock absorber*):** Oslabení koruny při krizi automaticky zlevní český export a zachrání pracovní místa bez nutnosti plošně snižovat nominální mzdy. V eurozóně je jediným nástrojem bolestivá „vnitřní devalvace“ (osekání mezd, důchodů a sociálních výdajů, jak poznalo Portugalsko a Řecko).
3. **Ručení v ESM:** Vstupem do eurozóny bychom museli vložit desítky miliard korun do kapitálu Evropského mechanismu stability (ESM) a podepsat stomiliardové záruky za dluhy států, jejichž rozpočtovou disciplínu nemáme šanci ovlivnit.

---

### Závěr: Osvobození od iluzí

Skutečná moc ve státě nesídlí ve Sněmovní ulici na Malé Straně, ale v datových centrech a rozvahách bankovních ústředí. Dokud si společnost neuvědomí, že **tvorba peněz je veřejný statek a suverénní výsada politického společenství**, a nikoli přirozené právo soukromého kartelu na generování bezrizikového zisku, budeme jen přihlížet dalším rozpočtovým škrtům ve školství a zdravotnictví.

Demokracie nemůže dlouhodobě přežít v uspořádání, kde má volený stát trvale prázdné kapsy, zatímco privátní oligopol drží klíče od samotné existence měny.

***

### Zdroje a poznámky pod čarou
- **(1)** McLeay, M., Radia, A., Thomas, R.: *Money creation in the modern economy*, Bank of England Quarterly Bulletin, Q1 2014, s. 14–27.
- **(2)** Smlouva o fungování Evropské unie (SFEU), konsolidované znění, článek 123 (zákaz poskytování úvěrů a nákupu dluhopisů vlád centrálními bankami na primárním trhu).
- **(3)** House of Commons Treasury Committee: *The mini-budget and its aftermath*, First Report of Session 2022–23, HC 828, Londýn 2022.
- **(4)** Urteil des Zweiten Senats des Bundesverfassungsgerichts vom 5. Mai 2020 — **2 BvR 859/15** (PSPP-Programm der EZB), ECLI:DE:BVerfG:2020:rs20200505.2bvr085915.
- **(5)** Tribunal Constitucional de Portugal: *Acórdão n.º 353/2012*, Diário da República, 1.ª série, n.º 132, 10 de julho de 2012 (zrušení krácení 13. a 14. platů a penzí pro porušení principu rovnosti).
- **(6)** Federal Reserve System: *Bank Term Funding Program (BTFP) Term Sheet and Policy Execution Details*, Board of Governors of the Federal Reserve System, Washington, D.C., březen 2023.
- **(7)** Národná banka Slovenska (NBS): *Správa o finančnej stabilite k novembru 2024 / Vývoj ziskovosti bankového sektora v SR*, Bratislava 2024–2026.
- **(8)** Ústava České republiky (ústavní zákon č. 1/1993 Sb.), Hlava šestá: Česká národní banka, čl. 98.
- **(9)** Česká národní banka: *Měnověpolitická zpráva — Závěrečné vyhodnocení kurzového závazku ČNB 2013–2017*, Praha 2018.
- **(10)** Hospodářské výsledky bankovní šestky v ČR za 1.–3. čtvrtletí 2026 (Česká spořitelna, ČSOB, KB, UniCredit, Raiffeisenbank, Moneta), tiskové zprávy a agenturní data ČTK / Hospodářské noviny, listopad 2026.
- **(11)** Česká národní banka: *Vývoj finančního sektoru v 1. pololetí 2026 (Ziskovost a kapitálová přiměřenost bank)*, Praha, září 2026.

--τέχνη & kof

---

## XVIII. VELMI RANÉ A POZDNÍ PŘÍSPĚVKY // DEPEŠE NA HRANĚ UZÁVĚRKY
**Když noční hlídka potká ranní posly, depeše z roku 1989 a uřícené chodce těsně před páteční 16:00**

> *HLAVU VZHŮRU, NIKÝM SE NESOUDIT, MILOVAT SAMOTNÝ ŽIVOT A JÍT DÁL.*

*UZÁVĚRKA PÁTEK 16:00 CET: Rané noční záblesky (01:00–05:00) a pozdní depeše na poslední chvíli (15:30–15:59) vhazujte do štěrbiny u kamen. Sazečský stůl je připraven na každého opozdilce.*

### [17:36 CET // DEPEŠE ZE SCHRÁNKY] O dobrém poměru reality a snění.
*Odesilatel / Místo: Lili s Kofem*

Všeho moc škodí a proto, když tě něco frustruje, dej si toho malý přídavek a když to už nesneseš objevíš svoji hranici za kterou už nepůjdeš.

### [17:36 CET // DEPEŠE ZE SCHRÁNKY] None
*Odesilatel / Místo: Spagetti Monster // AE*

MWN.: 9999.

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
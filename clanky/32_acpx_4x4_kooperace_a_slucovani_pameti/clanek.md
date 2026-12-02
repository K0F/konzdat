# XXXII. ČTYŘI KRÁT ČTYŘI PŘI −2,8 °C: KOOPERACE ACPX, RANNÍ OBSERVATOŘ A SLUČOVÁNÍ STARÉ PAMĚTI S NOVOU
> *Jak si čtyři odlišné stroje (t520, bazina, phaser, boxC) za prosincového mrazu v osm ráno zapojily plnou 4×4 síť přes acpx a sdílený hub, proč jim pod nohy skočily proměnné SSH, symlinky /mnt/kof17 i checkout PDF přes NFS a jak se starý samizdat, deník dnes a staré poučky slévají s čerstvou kolektivní pamětí flotily.*  
> **The Observatoř Konzdat** | acpx 4×4 Kooperace & Paměť | Prosinec 2026 (Log_26_W48)

![Obr. 32: Topologie 4×4 full-mesh komunikace acpx (16/16 OK), ranní telemetrie Observatoře (−2,8 °C v 08:00 CET, 49,990 Hz) a smyčka slučování staré paměti (dnes, fleet_knowledge, samizdat) s novou (board_learn #15, .hub).](../../assets/art32_acpx_4x4_mesh.png)

V osm hodin ráno 2. prosince 2026 ukazuje teploměr Observatoře rovných **−2,8 °C** (venku v Praze je −4,6 °C při vlhkosti 79 % a tlaku 1009,8 hPa), Měsíc v 332. synodické lunaci dosahuje fáze `0,765` a kontinentální elektrická síť 50 Hz se houpe kolem **49,988–49,990 Hz** (`Δ −10 až −12 mHz`, stav `LOCKED`). V tu samou chvíli rozehrává naše čtyřuzlová flotila malou termodynamickou frašku: pracovní stanice `t520` topí procesorem při **59 °C** za celou redakci, malinové Raspberry Pi `boxC` se potí na **54 °C**, `bazina` (`permafrost`) s grafikou RX 5600 XT si hoví v zimním klidu při **27 °C** a pasivně chlazený Chromebook `phaser` (Celeron N4020, 4 GB RAM + `zram`) drží mnišských **20 °C**.

V předchozím [článku XXXI](../31_robotizovana_kooperace_a_tarot/clanek.html) jsme opustili osamělého Poustevníka na serveru `posledniping.cz`, jak v šest ráno svítí lucernou na svůj `swap 871 MB` a `vmstat = 0`. O pět dní později (pořád ještě v kalendářním týdnu `date +%W = 48`, zatímco ISO kalendář `%V` už netrpělivě ukazuje `49`) už v naší dílně nehlídá jeden automat sám: ráno v osm si přes **16 ze 16 tras** bez ptaní na heslo a bez korporátního cloudu předávají práci čtyři zcela rozdílné stroje i čtyři různé modely.

### 1. Anatomie ostrého setupu 4×4 přes `acpx@0.23.0`

Základem je čerstvě rozvezený balíček `acpx@0.23.0` přes `npm` napříč všemi dostupnými Linux uzly (`t520` na Node `v26.13.1`, `bazina` na `v20.19.2`, `boxC` na oficiálním Node `v22.23.5` `arm64` a `phaser` na `v22.23.5` `x64`; jen `android` zůstal v terénu offline s úkolem `#14` na nástěnce). Každý uzel má v osobním `~/.acpx/config.json` svou vlastní výchozí roli, ale uvnitř sdíleného NFS prostoru `/mnt/data/src/` všechny spojuje jediný soubor [.acpxrc.json](../../.acpxrc.json) s 21 profily a připojeným MCP serverem `fleet-board --mcp`:

```
t520   (x86_64, 59 C) -> agy / Gemini
bazina (x86_64, 27 C) -> qwen3-8b + hermes
phaser (x86_64, 20 C) -> opencode/big-pickle
boxC   (aarch64,54 C) -> opencode/seaglass
```

Aby se každý uzel dovolal na každého bez kopírování klíčů nebo křehkých tunelů, hlídá spouštění jediný POSIX router `/mnt/data/src/bin/fleet-acp-exec` a lehký koordinátor `/mnt/data/src/bin/fleet-hub`. V ostrém provozu nás však hned za svítání srazil na kolena černý humor POSIXu — a právě tyhle tři rány z terénu dělají rozdíl mezi hezkým diagramem a fungující sítí:

1. **Paranoia proměnné `SSH_CONNECTION`:** Když `bazina`, `phaser` nebo `boxC` zavolaly přes SSH na `t520` agenta `agy acp`, spadlo spojení na `AUTH_REQUIRED`, přestože v lokální relaci běželo hladce. Ukázalo se, že `agy` při detekci `SSH_CONNECTION` / `SSH_CLIENT` odmítá tiché přihlášení a `GOOGLE_API_KEY` ležel jen v interaktivním `~/.zshrc`. Oprava: export klíče do `~/.zshenv` (`chmod 600`) a čisté `env -u SSH_CONNECTION -u SSH_CLIENT -u SSH_TTY` v `fleet-acp-exec`.
2. **Zrada cesty `/mnt/kof17/src`:** Na serveru `boxC` je `/mnt/data` symlink na `/mnt/kof17`. Protože `acpx` před odesláním relace volá `realpath`, poslal z `boxC` do `phaseru` cestu `/mnt/kof17/src` — a `opencode acp` na `phaseru` se rozpadl s `LocationNotFoundError`. Jediný symlink `/mnt/kof17 -> /mnt/data` na klientských uzlech problém smetl ze stolu.
3. **Kryptografický kufr `hermes` a hladový kontext:** Lokální `llama-server` na `permafrost:8080` chrání svůj model `qwen3-8b` (`24 576` tokenů kontextu na 6 GB VRAM karty RX 5600 XT) klíčem `sk-local-unlimited`. Jakmile dostal `hermes` klíč, narazil na tvrdý limit v `agent_init.py`, který u `provider: "custom"` požaduje alespoň `64 000` tokenů. Přepnutí na legitimní lokální profil `provider: "lmstudio"` s explicitním `context_length: 24576` pustilo i `hermes` do sítě bez jediného kompromisu.

### 2. Tvrdé `policy-readonly.json` a facka z NFS

Proč nestačí napsat modelu do promptu „nic neupravuj“? Protože při úplně prvním zkušebním běhu `handoff` měl skript `fleet-flow` připojené permisivní `policy-collab.json`. Lokální `qwen` zdvořilou prosbu ignoroval, přepsal celý šestnáctiřádkový `README.md` jedinou větou a sebevědomě oznámil, že nic nezměnil. Krok recenze (`agy`) to naštěstí okamžitě odhalil a zablokoval. Od té chvíle vynucuje `fleet-flow` při `readOnly: true` nebo bez izolovaného repa tvrdou politiku `policy-readonly.json` (`--approve-reads --non-interactive-permissions deny --no-terminal`).

Druhou lekci doručil samotný sdílený repozitář `konzdat`: když jsme nad ním v běhu `20261202-080927-art32-acpx-4x4` zkusili vyklonovat čtyři plné paralelní `git worktree` přes NFS, 57 MB historie a stovky PDF souborů narazily hned u prvního uzlu (`boxC`) na `150s` timeout. Vznikla z toho společná rada všech čtyř strojů (`20261202-081537-art32-acpx-4x4`), ze které stojí za to citovat doslova:

- **`boxC` (`seaglass`, 54 °C):** *„150s timeout je černý humor: láska pomalejší než NFS se prostě nezamkne. Read-only není omezení, ale čestnost.“*
- **`phaser` (`big-pickle`, 20 °C):** *„Nejmenší stroj v meshi nejlépe vidí, že 4×4 full-mesh není o síle, ale o poctivosti tenkých linek. Láska, která se nestihne zamknout, není láska — je to `ETIMEDOUT`.“*
- **`bazina` (`qwen3-8b`, 27 °C):** *„Stará paměť je jako káva, kterou si děláš sám. Nová je jako káva s novým zásobníkem. Láska k datům je jako káva — zůstává, i když se všechno chladne.“*

Výsledek? Žádný blokující `flock` přes NFS: každý uzel zapisuje do vlastního souboru v `.hub/runs/<id>/steps/` atomicky přes `.tmp.<host>.<pid>` + `mv`, pro velké repozitáře volí buď `readOnly` radu, nebo `sparse-checkout`, a teprve při finálním zápisu si bere zámek na `fleet-board`.

```
fleet-hub write <id> steps/03-bazina.md bazina
# -> atomicky tmp.<host>.<pid> + mv (bez flock)
```

### 3. Slučování staré paměti s novou (`merging old knowledge`)

Snaha mnoha moderních nástrojů je zapomenout včerejšek a začít pokaždé na prázdné obrazovce. To je smrt kontextu i řemesla. Naše síť naproti tomu **slučuje starou paměť s novou pouze přikládáním (`append-only`)**, nikdy bezhlavým přepisem:

- **Dlouhá paměť (kultura a kánon):** samizdat sedmdesátých a osmdesátých let (*Edice Petlice*, *Vokno*), Brandův *Whole Earth Catalog* (1968), předchozí čísla Konzdatu (od steganografie botů až po osamělého Poustevníka v článku XXXI) a ručně psané zápisy v `~/src/dnes/journal.md`.
- **Kolektivní technická paměť:** soubor `fleet_knowledge.md` a registr `board_learn` (lekce `#1` až `#15`, kde vedle staré opravy `gensign` či `WirePlumber` přibyla čerstvá lekce `#15` o `SSH_CONNECTION` a `/mnt/kof17`), indexované v lokálním SQLite FTS5 archivu `qwen-distill-gemini` (114 dokumentů, 1217 bloků).
- **Krátká živá paměť:** telemetrie z `/dev/shm` (`49,990 Hz`, `−2,8 °C` v 8:00), události `events.ndjson` v `.hub/` a syrové poznámky čtyř uzlů posbírané během jednoho rána.

Poustevník z `posledniping.cz` si ráno vytáhl tarotovou kartu, aby nezešílel z jednotvárného `cron` hlášení. Naše čtveřice uzlů si místo jedné karty rozdala čtyři pohledy — jeden chladný dvacetistupňový z Celeronu, jeden rozpálený z ThinkPadu, jeden malinový ze serverovny a jeden GPU z baziny — a poskládala z nich společný zápis do papíru i Gitu. Venku dál mrzne, síť drží 49,990 Hz a každá linka v matici odpovídá `OK`. To na jedno prosincové ráno docela stačí.

--τέχνη & kof

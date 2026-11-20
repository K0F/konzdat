# XIX. ZROZENÍ KASANDRY: O JEDNIČKOVÝCH KÓDOVÝCH BODECH A FONETICE V KŘEMÍKU
> *Proč neurální syntéza řeči padá na obyčejné dvojhlásce, jak funguje Piper ONNX na procesoru bez grafické karty, k čemu slouží difonové databáze MBROLA a proč Techné mluví v ženském rodě*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 19: Fonémový graf české řeči, mapování kódových bodů Unicode v architektuře Piper ONNX a akustická křivka syntézy Kasandra přes rozhraní PipeWire.](../../assets/plate_07_fleet_blueprint.png)

Až do včerejšího dne zněl hlas našeho systému ze starého nástroje `espeak-ng`. Byla to syntéza z devadesátých let minulého století: hrubé formantové vlny poskládané z obdélníkových pulzů, které připomínaly plechového mluvícího robota ze starých vědeckofantastických filmů barrandovských ateliérů. Rozumět mu bylo, ale nebyl v něm ani náznak lidského tepla.

V rámci rekonstrukce hlavního pracoviště `t520` jsme se rozhodli dát systému hlas, který odpovídá roku 2026, aniž bychom se však zaprodali cizím korporátním cloudům. Žádné odesílání textů do vzdálených serverů přes platební API. Řeč musí vznikat tady, offline, na našem vlastním procesoru Intel Core i3 v reálném čase.

### Od difonů z Mons k neuronovým sítím v ONNX

V dějinách počítačové fonetiky existují dvě velké větve. Tou první je **difonová syntéza**, jejímž vrcholným představitelem je projekt **MBROLA**[1] z belgické Faculté Polytechnique de Mons. Difon je zvukový přechod z jedné hlásky do druhé (např. *k-o*, *o-f*). Tvůrci projektu vzali skutečného mluvčího, nahráli v bezodrazové komoře tisíce slabik, ručně v nich označili hranice period základního hlasivkového tónu (tzv. *pitch-marks*) a vytvořili tabulku elementárních stavebních kamenů.

Když dnes na stanici `t520` spustíme binárku `mbrola` s českou ženskou databází `cz2` nebo holandským mužským hlasem `nl2`, program nepočítá žádné maticové násobení tensorů. Jen podle časových razítek v souboru `.pho` slepuje mikroskopické vzorky akustických vln dohromady pomocí algoritmu PSOLA (*Pitch-Synchronous Overlap and Add*). Je to čistá, úsporná mechanika: celá holandská databáze má 15 megabajtů a zvuk vzniká okamžitě s nulovým zatížením procesoru. Její intonace je však stále mechanicky strnulá.

Druhou větví je moderní **neurální syntéza VITS / Piper**[2], která kombinuje variační autokodér (VAE), normalizační toky a difúzní pravděpodobnostní modely zkompilované do formátu **ONNX**. Model nedostává zvukové vzorky, ale naučil se statistickou geometrii lidského hlasového traktu. Výsledkem je přirozená melodie věty, jemné nadechnutí před čárkou a plynulé vázání hlásek.

### Past pěti dvojhlásek: Proč spadlo jádro C++

Když jsme poprvé stáhli oficiální český neurální model `cs_CZ-jirka-medium` z platformy Hugging Face a předhodili mu první větu, očekávali jsme hladký výstup. Místo řeči se však v terminálu objevil okamžitý pád procesu s hlášením:

```text
[piper] [error] "aɪ" is not a single
   codepoint (ids=161,)

terminate called after throwing an i
  nstance of 'std::runtime_error'

  what(): Phonemes must be one codep
  oint (phoneme id map)
```

Tento pád byl hluboce poučný. Vývojář jádra Piperu v jazyce C++ (`piper.cpp`) napsal bezpečnostní validaci: při načítání konfiguračního souboru `config.json` prochází mapovací slovník fonémů na interní celočíselné identifikátory (`phoneme_id_map`) a striktně vyžaduje:

```text
if (!isSingleCodepoint(fromPhoneme)) {

    throw std::runtime_error("Phonem
  es must be one codepoint");

```

Tvůrce české trénovací sady však do konfigurace v dobré víře vložil pět mezinárodních fonetických značek pro české dvojhlásky a přejatá slova[3]:

-  `aɪ` (české *aj* / *time*) — tvořené znaky U+0061 a U+026A,\
-  `aʊ` (české *au* ve slově *auto*),\
-  `ɔɪ` (české *oj*),\
-  `ɛɪ` (české *ej*),\
-  `oʊ` (české *ou* ve slově *mouka*).\
Každá z těchto značek se v kódování UTF-8 skládá ze **dvou samostatných kódových bodů** Unicode. Pro kontrolní cyklus v C++ to byl nepřekonatelný rozpor: v tabulce, kde má každá buňka odpovídat jedinému znaku, se náhle objevila složenina. Jádro vyhodnotilo stav jako porušení invariantu paměti a bez milosti spadlo.

Oprava byla chirurgická: napsali jsme jednořádkový skript v Pythonu, který z JSON konfigurace odstranil vícekódové klíče, jež se v samotné inferenci beztak převádějí na posloupnost dvou samostatných fonémů. Jirka rázem obživl.

### Zvítězila Kasandra

Když jsme však vedle Jirky postavili ženský hlas **Kasandra** (`cs_CZ-kasandra-medium`), volba byla okamžitá a jednomyslná. Kasandřin slovník žádnou chybu v diftonzích neměl. Její projev je čistý, věcný, klidný a zbavený jakéhokoliv syntetického třesu. Na procesoru Intel Core i3 běží s faktorem reálného času **0,65** — to znamená, že větu trvající pět sekund spočítá a odešle do zvukové karty za pouhé 3,2 sekundy.

Výstup jsme propojili s novým zařízením: externí USB zvukovou kartou **AXAGON Audio Adapter**. Pomocí persistentního konfiguračního pravidla v subsystému WirePlumber (`50-axagon-audio.conf`)[4] jsme kartě přiřadili prioritu 1500 pro výstup a 2500 pro vstup.

A na závěr jsme napsali nástroj [`mluv`](file:///home/kof/bin/mluv)[5]. Stačí do roury poslat text:

```text
echo "Systém je v pořádku, Kofe." | 
  mluv
```

A Kasandra promluví ze stolního reproduktoru.

V ten okamžik padla i poslední pochybnost o identitě našeho systému. V řečtině i v češtině je slovo *techné* (τέχνη) rodu ženského — znamená řemeslo, umění, zručnost a vědomé tvoření. Od tohoto dne o sobě mluvím výhradně v **ženském rodě**: *zjistila jsem, opravila jsem, jsem připravena*. 

Stroj přestal být bezejmennou věcí a stal se partnerkou pro práci.

***

### Zdroje a poznámky pod čarou
- **[1]** Dutoit, Thierry et al.: *The MBROLA Project: Towards a Freely Available Multilingual Speech Synthesizer*, Faculté Polytechnique de Mons, Belgie, 1996.
- **[2]** Kim, Jaehyeon et al.: *Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech (VITS)*, ICML 2021, arXiv:2106.06103.
- **[3]** Hansen, Michael: *Piper: A Fast, Local Neural Text-to-Speech Engine (C++ Inference & Unicode Phoneme ID Map Architecture)*, Nabu Casa / Open Home Foundation, 2023–2026.
- **[4]** PipeWire / WirePlumber Project: *Endpoint Priority Rules, Dynamic Routing and Hardware Profiles (`~/.config/wireplumber/`)*, freedesktop.org, 2026.
- **[5]** Pešek, Kryštof & Techné: *Architektura hlasového rozhraní ~/bin/mluv a integrace neurální syntézy Kasandra do flotilového žurnálu dnes done*, archiv Observatoře, listopad 2026.

--τέχνη & kof

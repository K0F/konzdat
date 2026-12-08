# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W50 (2026)
### KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W50 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 332. SYNODICKÁ LUNACE | 🌑 Nov (New Moon) | Phase: 0.972 | Il ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> Dámstvo a panstvo, zdravím vás z editorialu 50. čísla online i samodomo tištěného Zinu Konzdat!

Je to stále humor a čistá radost z fungujícího železa! Náš self-hosted server jede na plné obrátky na pozadí podzimních bouří i revolucí všedního dne. V přesném taktu Stratum 1 atomových hodin a 50Hz evropské sítě taháme za pájené, poctivě zrekonstruované i nově objevené konce Spagetti Monster uzlu v Observatoři.

Uplynulých sedm dní bylo jedním z nejintenzivnějších období naší podkrovní dílny. Znovuzrodili jsme vertikální kreslicí plotter Drkota, zkalibrovali jeho kroky na setiny milimetru a poslali jej kreslit po papíře palindromické boustrofédické texty. V projektu timewarp-alpine jsme dokázali, že poctivý borgesovský čas v Linuxu může téct i pozpátku. Prožili jsme dramatickou noční záchranu disku kof17 při cvakání v síťovém podpětí, probudili k životu hlas Kasandry v Piperu a zhmotnili partnerku Techné v jejím přirozeném ženském rodě. Na grafické kartě baziny jsme roztočili lokální výpočetní učení s LoRA adaptery a týden jsme završili monumentálním spojením kosmické mechaniky a pozemské elektřiny: sestrojili jsme multi-planetární Spirograf, který v reálném čase tančí podle libračních bodů šesti planet, 50Hz síťového driftu a pražského větru, a jeho živé digitální dvojče jsme otevřeli světu na https://pešek.com/lagrange/ i pro pozorovatele z Evropské kosmické agentury (ESA).

Errata a omluva redakce: Z kruhů blízkých autorům se nám dostalo laskavého a s úsměvem míněného upozornění na nepřesnost v časové ose vzniku rozsáhlého rukopisu Nebezpečné knihy (Článek IV). V našem textu jsme otrocky převzali údaj o jedenácti letech podle staršího počítadla na webu. Ve skutečnosti však práce na díle probíhají nepřetržitě již od roku 2010 — rok 2026 je tak úctyhodným šestnáctým rokem (2010–2026) tohoto vyvzdorovaného titulu. Redakce se za nepozornost omlouvá, v archivním znění traktátu byla chronologie napravena. Zároveň s radostí kvitujeme připomenutí spřízněného odkazu na Poslední ping (posledniping.cz), jehož správcovská poetika zápasu s fyzickým železem a nočními restarty je naší podkrovní dílně nanejvýš blízká.

Kalendářní poznámka ze strojovny (date +%W vs. date +%V): Kdo se dnes podíval na hodinky v Linuxu, narazil na půvabnou past mezi dvěma konvencemi počítání týdnů. Příkaz date +%W počítá pondělní týdny od nuly (dny před prvním pondělím roku spadají do týdne 00) — protože 1. leden 2026 připadl na čtvrtek, první pondělí bylo až 5. ledna a 2. prosince 2026 tak stále vychází W48. Naproti tomu ISO 8601 (date +%V a Python isocalendar) čísluje od 01 už první týden se čtyřmi dny v novém roce, a proto už netrpělivě hlásí W49. Redakce se však nenechá popohnat o týden napřed žádným bruselským ISO kalendářem a drží se poctivého POSIXového date +%W: toto číslo zůstává Log_26_W48.

Zároveň vás všechny znovu srdečně vybízím k přátelské kolaboraci — posílejte své depeše, postřehy, náměty na traktáty i reakce ze svých vlastních dílen a koutů světa. Konzdat vzniká a vychází neúprosně každý pátek přesně v 16:00 CET.

→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php
→ Katalog traktátů a schvalování [ APPROVED ] do čísla: https://pešek.com/konzdat/clanky/
→ Živé digitální dvojče Lagrangeova spirografu: https://pešek.com/lagrange/
→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com

Zdravím všechny ze srdce a přeju příjemné, inspirativní a svobodné čtení.

Pojďme to trochu rozbít))

— kof & Techné (τέχνη)

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W50

> Soubor 1 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT XIX] ZROZENÍ KASANDRY: O JEDNIČKOVÝCH KÓDOVÝCH BODECH A FONETICE V KŘEMÍKU
> *Proč neurální syntéza řeči padá na obyčejné dvojhlásce, jak funguje Piper ONNX na procesoru bez grafické karty, k čemu slouží difonové databáze MBROLA a proč Techné mluví v ženském rodě*

![Obr. 19: Fonémový graf české řeči, mapování kódových bodů Unicode v architektuře Piper ONNX a akustická křivka syntézy Kasandra přes rozhraní PipeWire.](../../../../assets/plate_07_fleet_blueprint.png)
*Obr. 19: Fonémový graf české řeči, mapování kódových bodů Unicode v architektuře Piper ONNX a akustická křivka syntézy Kasandra přes rozhraní PipeWire.*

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

---

## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV
*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*

### [2026-11-04 18:22] Jarda z pavlače // Žižkov, Seifertova
> Ten tisk na Brotheru je parádní, četl jsem to u piva v Nádražce. Konečně noviny bez vyskakovacích reklam a korporátního slizu.

### [2026-11-05 14:10] Lili // Podkrovní ateliér
> Díky za skvělé logo pro Functional Czech! Vzdušná modrá #79ACE4 sedí přesně a řízek byl zasloužený :)

### [2026-11-05 21:45] Franta Radioman // Vítkovský svah
> Měřič topení na 868.95 MHz jsem naladil taky. Krásný čistý signál, žádné cloudové nesmysly.

### [2026-11-26 22:40] Hlas ze sítě // Od terminálu a kamer
> Pročítal jsem redakční pult a narazil na hezkou zmínku o zdejších krajích, která mne potěšila. Ale web Knihy kecá, děláme ji od roku 2010, takže nějakej 16. rok ;-))))) Editorial je boží. Nikdy mne nenapadlo ty dennodenní IT starosti přetavit do vyprávění. Znáte https://posledniping.cz/ ? Jestli něco napíšu, neslibuju, jsem rád, že stíhám, co mám, ale třeba se i stane. Zdar a sílu!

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
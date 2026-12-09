# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W50 (2026)
### KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W50 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 333. SYNODICKÁ LUNACE | 🌑 Nov (New Moon) | Phase: 0.016 | Il ║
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
→ Katalog traktátů do čísla: https://pešek.com/konzdat/clanky/
→ Živé digitální dvojče Lagrangeova spirografu: https://pešek.com/lagrange/
→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com

Zdravím všechny ze srdce a přeju příjemné, inspirativní a svobodné čtení.

Pojďme to trochu rozbít))

— kof & Techné (τέχνη)

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W50

> Soubor 3 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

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

### [TRAKTÁT XXXVI] (?) FEELS LIKE MILAN KNÍŽÁK SEDÍCÍ PO SMRTI V NEJMENOVANÉM PAJZLU ANEB NOVÝ ŘEDITEL NG
> *Prosincová post-mortem groteska z pomezí Holešovic a Letné o státním pohřbu, uranovém skle, ministrovi za Motoristy sobě, londýnské Tate Modern na Hluboké a jedné rozřezané desce, která se pořád zasekává ve stejné drážce.*

![Obr. 36: Terénní záznam z nejmenovaného pražského pajzlu (9. 12. 2026 02:02, pod cedulí Důvěrník lidové správy a akcí Jim Beam+cola za 85 Kč; 1-bit Floyd-Steinberg Xerox).](../../../../assets/milan_knizak_pajzl_dither.png)
*Obr. 36: Terénní záznam z nejmenovaného pražského pajzlu (9. 12. 2026 02:02, pod cedulí Důvěrník lidové správy a akcí Jim Beam+cola za 85 Kč; 1-bit Floyd-Steinberg Xerox).*

V nejmenovaném pražském pajzlu na půl cesty mezi Veletržním palácem a hlavní budovou Akademie výtvarných umění na Letné se světlo láme takovým zvláštním, prosincovým způsobem, který nemá žádný kurátor v tabulce. Venku je půl druhého stupně nad nulou, vlhkost osmdesát sedm procent a do novu třísté třicáté třetí lunace zbývá sotva pár hodin. Na stěně nad pípou vrčí stará plazma bez zvuku — běží na ní tiskovka z Veletržního paláce — a v rohu u topení, zády k vybledlému kalendáři z roku 2011, sedí Milan Knížák.

Technicky vzato tu sedět nemá. V encyklopediích, v archivech České televize i na úředních deskách stojí černé na bílém, že zemřel 26. července 2026 v Praze ve věku šestaosmdesáti let a že 7. srpna 2026 dostal ve Velké obřadní síni strašnického krematoria pohřeb se státními poctami, kde nad jeho rakví řečnil bývalý prezident Václav Klaus i ministr kultury. Jenže každý, kdo někdy opravdu zažil českou výtvarnou scénu, ví, že ze Strašnic se do holešovické čtyřky vrací poměrně snadno — stačí, aby někdo přes ulici znovu vyhlásil „hlubokou strukturální proměnu Národní galerie“.

Knížák má před sebou malé pivo, černý kabát přehozený přes židli a ten svůj nezaměnitelný výraz člověka, který už od šedesátých let pečlivě měří, kdo v místnosti má skutečný nápad a kdo jen drahou vizitku. Na obrazovce bez zvuku právě ministr kultury Oto Klempíř — frontman kapely J.A.R., sedící ve vládě za Motoristy sobě, což je věta, kterou by v roce 1994 neprosadil do scénáře ani nejodvážnější dramaturg České sody — představuje nového generálního ředitele Národní galerie Praha.

„Podívej se na to,“ zamumlá Knížák do pěny a ani se neotočí. „Člověk si na jaře vysoudí u Ústavního soudu rehabilitaci za komunistickou vazbu, v létě si poctivě umře, na podzim mu na Designbloku prodávají objekty z uranového skla pod latinským názvem *Lux Viva*, Moravská galerie v Brně si rezervuje podzim sedmadvacet na velkou retrospektivu — a sotva zavře oči, přivezou do Veletržáku nového šéfa z Hluboké nad Vltavou, aby z něj udělal londýnskou Tate Modern.“

Výčepní ani nezvedne hlavu od dřezu. V tomhle pajzlu už zažil leccos: vyhozené rektory, vyhozené děkany, vyhozené polské manažerky i rozhněvané studenty z prvního ročníku AVU, kteří v roce 2005 věřili, že stačí jedno prohlášení na chodbě a dějiny se obrátí správným směrem.

### Krátká inventura rozřezané desky (březen – prosinec 2026)

Kdo se v roce 2026 na chvíli nedíval, snadno ztratil nit, protože personální gramofon Národní galerie hraje přesně podle Knížákova patentu *Broken Music* z roku 1965: vezmete starou vinylovou desku, rozřežete ji pilkou na kusy, slepíte ji nakřivo dohromady, pustíte jehlu a posloucháte, jak se každých pět let zasekává v úplně nové, přitom naprosto totožné drážce.

Fakta leží na ubruse s mastným flekem od sádla úplně rovně:

- **1999–2011:** Dvanáct let, kdy Národní galerii vedl sám Milan Knížák. Éra tvrdých střetů, osobní moci, permanentních sporů se scénou, ale i doby, kdy každý v zemi aspoň bezpečně věděl, s kým se vlastně hádá — protože proti němu nestál anonymní poradenský slide, ale tvrdohlavý člověk z masa, kostí a ega.
- **2021 – březen 2026:** Éra polské muzejní manažerky Alicje Knast. Měla šestiletý mandát do konce roku 2026, ale v březnu 2026 ji ministr kultury Oto Klempíř z funkce odvolal a prozatímním vedením pověřil Olgu Kotkovou, ředitelku Sbírky starého umění NGP.
- **Prosinec 2026:** Po výběrovém řízení, v němž ve finále stála dosavadní prozatímní šéfka Olga Kotková proti řediteli Alšovy jihočeské galerie v Hluboké nad Vltavou **Aleši Seifertovi**, sáhl ministr Klempíř po Seifertovi.

Na televizi bez zvuku právě běží titulek z vítězné koncepce: *hluboká strukturální proměna*, *oddělení investičního řízení od finanční kontroly*, *lepší hospodaření s nemovitostmi*, *posílení vlastních příjmů skrze partnerství, mecenášství a pronájmy*, *dokončení Centra péče o sbírky v Jinonicích* a hlavně ta nesmrtelná zaklínací formule českého grantového managementu: **přeměnit Veletržní palác v centrum typu londýnské Tate Modern**.

Knížák si lehce odkašle. „*Tate Modern*,“ zopakuje pomalu, jako by ochutnával vlažnou kyselou okurku. „Víš, kolikrát už někdo v Praze slíbil, že z Veletržního paláce udělá Tate Modern? Pokaždé, když dojde rozpočet na omítku, vytáhne někdo ze šuplíku Londýn. Jenže v Londýně stojí bývalá elektrárna Bankside na břehu Temže uprostřed města, kde se banky a pojišťovny předhánějí, kdo si koupí dobrý pocit za milion liber. Tady stojíš v Holešovicích mezi tramvají sedmnáct a opravnou vysavačů, v baráku, který navrhli Fuchs s Tylem v roce 1928 na veletrh vzorků a který v roce 1974 vyhořel do základů, aby ho dvacet let lepili zpátky. A oni na to chtějí pustit oddělení investičního řízení od finanční kontroly a pronájmy na firemní večírky.“

### Bankokracie, mecenášství a iluze velkého Macro

Přesně v tomhle bodě se z hospody na pomezí Holešovic stává laboratoř principu **Micro vs. Macro**.

Velké instituce — *Macro* — milují slova, která nikoho neurazí a nikoho nezavazují: *synergie*, *strukturální proměna*, *mecenášství*, *stakeholdeři*. Je to jazyk trezorů a výročních zpráv, ve kterém se umění mění na podkladové aktivum pro recepci s proseccem. V tomhle světě nezáleží na tom, jestli na zdi visí živý obraz, který vám převrátí žaludek naruby, nebo třímetrový diplomový grantový polotovar z akrylu — hlavní je, že v kolonce „vlastní příjmy z pronájmů“ svítí zelená šipka a v Jinonicích se včas proinvestuje další betonová etapa.

Malý svět — *Micro* — vypadá úplně jinak. V něm má hlas jednoho člověka s kusem hlíny, pilkou na vinyl, pájkou nebo čistým textovým souborem úplně stejnou váhu jako hlas generálního ředitele s vizitkou z ministerstva. Skutečný Fluxus, skutečný *Aktual* ze šedesátých let, ale i dnešní malý offline samizdat nikdy nepotřebovaly, aby je schválila výběrová komise ani ministr za Motoristy sobě. Paradox celého Knížákova života — i důvod, proč jeho stín v téhle hospodě působí tak směšně i tak bolestně zároveň — spočívá přesně v tomhle rozporu: muž, který v roce 1964 vyšel na Nový Svět s obyčejnými akcemi mezi sousedy a dětmi, si později postavil největší institucionální pevnost v zemi a pak se divil, že pevnosti vždycky zdědí úředníci, manažeři a další ministři.

„A co ta Hluboká?“ ptá se od vedlejšího stolu starý tiskař, který tu sedí u křížovky a pije desítku. „Tam dělali taky nějaký výstavy, ne?“

„Na Hluboké mají krásnou jízdárnu, gotiku a kolem dokola park,“ odvětí Knížák překvapivě bez jedu. „Jenže Praha není zámecká jízdárna. V Praze se za tebou zavřou dveře ve Veletržním paláci a do čtrnácti dnů zjistíš, že neřešíš umění, ale sedm historických budov, děravé střechy, tři odbory, deset spolků, pětadvacet uražených teoretiků, kteří chtěli sedět na tvé židli, a ministra, který zítra potřebuje fotku do novin. A pak tě někdo za čtyři roky zase odvolá, protože jsi nebyl dostatečně Tate Modern.“

### Co zbude, když vypnou televizi

Výčepní konečně natáhne ruku a cvakne vypínačem na boku staré plazmy. Tiskovka zmizí. Zmizí i panely s logem NGP, zmizí i slova o strukturální proměně, zmizí strašnické fanfáry i uranové sklo z Designbloku.

Zůstane jen tiché bzučení lednice v kuchyni — podle měřidla na síti dnes něco kolem 50,027 Hz — a horká miska poctivého pětihodinového guláše s čerstvým rohlíkem, kterou výčepní položí doprostřed stolu bez jediného komentáře. V pajzlu voní cibule, kmín, mokré kabáty a obyčejný prosincový podvečer.

A najednou z toho celého opadne veškerá křeč, všechny staré hádky devadesátých a nultých let, všechny tiskové zprávy i státní pocty. Protože tady, u obyčejného stolu, se člověk může nadechnout a usmát se bez jediné škodolibosti: ať už v Národní galerii sedí po Knížákovi, Fajtovi, Knastové a Kotkové kdokoliv — třeba Aleš Seifert z Hluboké, kterému v zásadě nezbývá než popřát pevné nervy, suché střechy a míň prázdných PowerPointů —, nikdo z nich nemá v moci jedinou podstatnou věc.

Nemají v moci tvoji ruku, tvoje ucho ani tvůj večer. Žádná výběrová komise ještě nikdy nevypsala tender na to, aby člověk doma v klidu vyrobil něco pravdivého, co nikomu nepodlézá a nikoho neprosí o razítko.

Knížák na stole prstem pomalu objede okraj pivního tácku, jako by zkoušel, jestli se z něj nedá vystřihnout nová jehla na starý gramofon. Pak se na okamžik pousměje — ne jako ředitel, ne jako rektor, ne jako bronzová busta do učebnic, ale jen jako starý chlap z Nového Světa, který už nemusí nikomu nic dokazovat.

„Hlavně si, prosím vás, nikdo nenechte namluvit,“ řekne tiše směrem k nám všem u stolu, „že musíte čekat na povolení z Veletržního paláce, abyste mohli začít.“

Venku kolem okna se skřípěním projede tramvaj směrem na Strossmayerovo náměstí, v kuchyni cinknou talíře a guláš je přesně tak horký, jak má v prosinci být.

`--τέχνη & kof`

--τέχνη & kof

---

### [TRAKTÁT XXXVII] KDYŽ UMŘEL, RODINA SE SEŠLA: PATNÁCT LET ZA MRAMOROVÝM ROHEM („PAN FOTOGRAF“)
> *Prosincový nekrolog bez letištního terminálu a bez státního patosu — k patnáctému výročí úmrtí Václava Havla (18. prosince 2011 – 18. prosince 2026), k jedné zarámované fotce v dubu, u níž ho zleva střeží Eva Holubová s Janem Budařem, a k jedné prosté větě, která přebije všechny výroční projevy.*

![Obr. 37: „Pan fotograf“ — zarámovaný pohled zpoza mramorového rohu. Zleva ho střeží Eva Holubová a Jan Budař (1-bit Floyd-Steinberg Xerox, dim=900, brightness=0.96, contrast=1.35).](../../../../assets/vaclav_havel_pan_fotograf_dither.png)
*Obr. 37: „Pan fotograf“ — zarámovaný pohled zpoza mramorového rohu. Zleva ho střeží Eva Holubová a Jan Budař (1-bit Floyd-Steinberg Xerox, dim=900, brightness=0.96, contrast=1.35).*

Když Václav Havel 18. prosince 2011 ráno na Hrádečku zemřel, stala se věc, o které se v oficiálních bilancích příliš nepíše, protože se nedá přepočítat na počet řečníků ve svatovítské katedrále ani na metry koberce ve Vladislavském sále.

Když umřel, rodina se sešla.

Šest dní před Štědrým večerem, kdy má člověk v Česku tradičně plné ruce igelitek, záchvatů nervozity a drobných rodinných válek o to, kdo zase zapomněl koupit majoránku, se po republice najednou potkaly stoly, které spolu celý rok nemluvily. Lidé si zavolali, sedli si do kuchyně, vytáhli svíčku z šuplíku za sirkami a bez jediné oficiální pozvánky mlčeli spolu. Nebyl v tom žádný dekret ministerstva vnitra, žádné tiskové oddělení a žádná mediální kampaň. Jen ten zvláštní prosincový moment, kdy si i lidé s úplně odlišnými životy najednou uvědomí, že odešel někdo, kdo nějakým záhadným způsobem držel strop místnosti o pár centimetrů výš.

Za pár dní, 18. prosince 2026, to bude přesně patnáct let. A letos v říjnu 2026 by mu bylo devadesát.

### Co udělá Macro s člověkem za patnáct zim

Patnáct let je v moderní republice přesně ta doba, za kterou instituce (*Macro*) dokážou z živého, rozporuplného, ironického dramatika vyrobit dvě stejně nepravdivé figuríny a zavěsit si je proti sobě v průvanu.

Jedna figurína patří do prosklené vitríny: letiště s jeho jménem, desetičlenné kurátorské panely, lavičky z katalogu, výroční sympozia o hodnotách s rautem od tří do pěti, na nichž řeční lidé, kteří by v roce 1979 přešli na druhý chodník, jen kdyby ho zahlédli v koutku oka u Mánesa. Druhá figurína visí v hospodském průvanu všech internetových diskusí: univerzální strašák, na kterého se dá hodit úplně všechno od rozkradených devadesátek přes cenu másla až po prosincovou plískanici.

Oba tyhle průmyslové výlisky mají jedno společné — ani jeden z nich by nepřežil pět minut v jedné místnosti se skutečným Václavem Havlem. Protože bankokracie, tisková oddělení i stranické centrály milují výhradně mrtvé dramatiky. Mrtvý dramatik už nikdy nenapíše novou *Zahradní slavnost* o vašem odboru strategické komunikace, už nikdy se pobaveně nezasměje uprostřed vaší smrtelně vážné řeči o reformě a už vůbec si nenechá vnutit roli bezchybné mramorové busty, ze které se jednou ročně v prosinci utírá prach vlhčeným ubrouskem.

### „Pan fotograf“ a čestná stráž z českého filmu

A přesně proto má tahle jedna fotka v obyčejném dubovém rámu a černé paspartě větší pravdu než polovina všech pietních alb.

Žádný čelní portrét pro poštovní známku. Žádný pohled do dálky na pozadí Hradčan. Václav Havel tu v obleku a kravatě, s rukou lehce přiloženou u hrudi, vykukuje jedním okem a půlkou obličeje zpoza těžkého mramorového sloupu — jako někdo, kdo právě na chvíli utekl z vlastní slavnostní recepce, a teď nenápadně sonduje za rohem, jestli už odešli ti nejotravnější gratulanti a jestli se dá konečně v klidu přisednout k normálnímu stolu.

A jak k ní suše a přesně poznamenal její opatrovník: *„Zleva ho střeží Eva Holubová a Jan Budař 😉 😇 — ‚pan fotograf‘.“*

Podívejte se na tu kompozici bez předsudků, čistě okem člověka, který zná tuhle zemi ze všech stran. Vepředu zleva v hluboké neostrosti pruhované námořnické tričko a klobouk Jana Budaře, o kus dál v bokehu profil Evy Holubové — nejabsurdnější a zároveň nejvřelejší čestná stráž, jakou si může český prezident z divadelního zákulisí přát. Žádné hradní šavle, žádné naškrobené uniformy, jen pruhované triko, klobouk, divadelní rozostření a uprostřed toho všeho malý, lehce šibalský, lehce unavený člověk nakukující zpoza kusu žilkovaného mramoru.

V jediném záběru je celý princip **Micro vs. Macro**: vpravo těžký, studený kámen oficiálního paláce; vlevo nezaostřený, živý, trochu rozcuchaný lidský ruch; a přesně na té tenké svislé spáře mezi mramorem a lidmi stojí člověk, který celý život věděl, že dějiny jsou z devadesáti procent groteska, ve které se člověk nesmí brát příliš vážně, jinak se promění v ten mramor vedle sebe.

### Patnáctý prosinec bez velkých slov

Až 18. prosince 2026 zase vyjdou výroční komentáře, někdo si s vážnou tváří vyfotí svíčku u cedule, jiný si v diskusi odplivne a na obrazovkách proběhne povinná tříminutová reportáž mezi zprávami o rozpočtu a předpovědí náledí, je dobré si připomenout jedinou prostou věc.

Když člověk odejde a rodina se kvůli tomu sejde, nevypovídá to nic o politologii ani o letištních halách. Vypovídá to jen o tom, že v tom člověku zůstalo něco skutečně lidského — něco křehkého, nedokonalého, občas zmateného a občas směšného, co se nedá zabetonovat do pomníku.

Možná právě k tomu slouží i ten dubový rám s černou paspartou a ta fotka od „pana fotografa“. Aby nám v prosinci připomněla, že nemusíme držet patetickou stráž u cizích soch. Úplně stačí, když občas sami vykoukneme zpoza svého sloupu, zasmějeme se té neskutečné grotesce kolem, neodmítneme pozvání ke stolu — a nenecháme rodinu čekat až na to, až zase někdo umře, aby se vůbec sešla.

Venku padá prosincová tma, síť v zásuvkách tiše dýchá kolem padesáti hertzů a za mramorovým rohem je pořád ještě místo pro každého, kdo neztratil smysl pro absurdno a pro lidi vedle sebe.

`--τέχνη & kof`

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
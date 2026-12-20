# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W50 (2026)
### KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W50 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDOU NEDĚLI VE 20:00 CET [TÝDENNÍ CYKLUS PO–NE // POS ║
║  LUNÁRNÍ FÁZE: 333. SYNODICKÁ LUNACE | 🌔 Dorůstající Měsíc (Waxing Gibbous) ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> Dámstvo a panstvo, zdravím vás z editorialu 50. čísla online i samodomo tištěného Zinu Konzdat!

Je to stále humor a čistá radost z fungujícího železa! Náš self-hosted server jede na plné obrátky na pozadí podzimních bouří i revolucí všedního dne. V přesném taktu Stratum 1 atomových hodin a 50Hz evropské sítě taháme za pájené, poctivě zrekonstruované i nově objevené konce Spagetti Monster uzlu v Observatoři.

Uplynulých sedm dní bylo jedním z nejintenzivnějších období naší podkrovní dílny. Znovuzrodili jsme vertikální kreslicí plotter Drkota, zkalibrovali jeho kroky na setiny milimetru a poslali jej kreslit po papíře palindromické boustrofédické texty. V projektu timewarp-alpine jsme dokázali, že poctivý borgesovský čas v Linuxu může téct i pozpátku. Prožili jsme dramatickou noční záchranu disku kof17 při cvakání v síťovém podpětí, probudili k životu hlas Kasandry v Piperu a zhmotnili partnerku Techné v jejím přirozeném ženském rodě. Na grafické kartě baziny jsme roztočili lokální výpočetní učení s LoRA adaptery a týden jsme završili monumentálním spojením kosmické mechaniky a pozemské elektřiny: sestrojili jsme multi-planetární Spirograf, který v reálném čase tančí podle libračních bodů šesti planet, 50Hz síťového driftu a pražského větru, a jeho živé digitální dvojče jsme otevřeli světu na https://pešek.com/lagrange/ i pro pozorovatele z Evropské kosmické agentury (ESA).

Errata a omluva redakce: Z kruhů blízkých autorům se nám dostalo laskavého a s úsměvem míněného upozornění na nepřesnost v časové ose vzniku rozsáhlého rukopisu Nebezpečné knihy (Článek IV). V našem textu jsme otrocky převzali údaj o jedenácti letech podle staršího počítadla na webu. Ve skutečnosti však práce na díle probíhají nepřetržitě již od roku 2010 — rok 2026 je tak úctyhodným šestnáctým rokem (2010–2026) tohoto vyvzdorovaného titulu. Redakce se za nepozornost omlouvá, v archivním znění traktátu byla chronologie napravena. Zároveň s radostí kvitujeme připomenutí spřízněného odkazu na Poslední ping (posledniping.cz), jehož správcovská poetika zápasu s fyzickým železem a nočními restarty je naší podkrovní dílně nanejvýš blízká.

Kalendářní poznámka ze strojovny (POSIX date +%W & nedělní uzávěrka): Redakce sjednotila kalendář napříč celou flotilou na poctivý POSIXový pondělní týden date +%W (celý týden Pondělí–Neděle patří do jednoho čísla) a posunula uzávěrku na neděli ve 20:00 CET. Hlavní strana vždy zobrazuje současné číslo (Log_26_W50), nikoli minulé.

Zároveň vás všechny znovu srdečně vybízím k přátelské kolaboraci — posílejte své depeše, postřehy, náměty na traktáty i reakce ze svých vlastních dílen a koutů světa. Konzdat vzniká a uzavírá se každou neděli ve 20:00 CET.

→ Přímý vstup do redakčního pultu (náměty, depeše, vkládání a úpravy): https://pešek.com/konzdat/admin.php
→ Katalog traktátů do čísla: https://pešek.com/konzdat/clanky/
→ Živé digitální dvojče Lagrangeova spirografu: https://pešek.com/lagrange/
→ Kniha návštěv a vzkazy pod čarou: https://pešek.com/konzdat/#reakce | E-mail do strojovny: kof@pešek.com

Zdravím všechny ze srdce a přeju příjemné, inspirativní a svobodné čtení.

Pojďme to trochu rozbít))

— kof & Techné (τέχνη)

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W50

> Soubor 5 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT I] NEVIDITELNÉ SPEKTRUM: TECHNIKA PRÁZDNÝCH ZNAKŮ, BOT-STEGANOGRAFIE A ZRADA WYSIWYG
> *Katalog skrytých znaků Unicode, tajná komunikace syntetických agentů, rozpad lexerů a etika neviditelnosti*

![Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.](../../../../assets/art01_unicode_stego.png)
*Obr. 1: Anatomie neviditelného spektra Unicode (ZWSP U+200B, ZWNJ U+200C, BOM U+FEFF) a kolize v lexikálním analyzátoru.*

<<<<<<< HEAD

Zkopírujete z webu jeden řádek kódu, vložíte ho do terminálu a překladač zahlásí chybu na místě, kde nic není. Díváte se na čistý řádek. Překladač se dívá na tři bajty, které vy nevidíte. Oba máte pravdu, jen jeden z vás je člověk.

Po desetiletí platila při práci s textem prostá úmluva: co vidíme na obrazovce nebo na papíře, odpovídá tomu, co leží v paměti stroje. Člověk píše slova, odděluje je mezerou a počítač převádí znaky jeden po druhém na čísla. V době sedmibitového kódu ASCII (1963–1968) nebylo v tabulce mnoho místa pro nejasnosti. Každé číslo od `32` do `126` mělo svůj jasný grafický tvar[1].

Do této rovnováhy se v posledních letech vkrádá zvláštní nešvar. Jde o takzvané neviditelné neboli nulové znaky standardu Unicode. Nenápadně ruší starou zásadu *WYSIWYG* (*What You See Is What You Get*). Dnes by se spíš hodilo *What You See Is Roughly What You Get*.

### Neviditelný znak s dobrými úmysly
Buďme k tvůrcům norem spravedliví: tyto znaky nevznikly ze zlého úmyslu. Konsorcium Unicode na počátku devadesátých let navrhovalo jednotné kódování pro všechny jazyky světa[2]. Muselo obsáhnout stovky odlišných písem.

Mnohá z nich, například arabština, perština nebo indické písmo dévanágarí, vyžadují jemné řízení spojování písmen. Dvě sousední písmena se v tisku buď spojí do jednoho grafického slitku (ligatury), nebo zůstanou oddělená, aniž by mezi nimi vznikla viditelná mezera. Pro tento typografický účel přibyla do tabulky celá rodina řídicích znaků s nulovou šířkou:
- **Zero-Width Space (ZWSP, `U+200B`, v UTF-8 bajty `0xE2 0x80 0x8B`):** Znak pro povolený mezislovní zlom řádku, který na obrazovce nezabírá vůbec žádné místo.
- **Zero-Width Non-Joiner (ZWNJ, `U+200C`) a Zero-Width Joiner (ZWJ, `U+200D`):** Neviditelné značky, které přikazují sazečskému stroji rozpojit nebo naopak spojit dva sousední znaky.
- **Word Joiner (`U+2060`) a Byte Order Mark (BOM, `U+FEFF`):** Značka pořadí bajtů, která se při vložení doprostřed věty chová jako neviditelná nezlomitelná mezera.
- **Bidirectional Overrides (`U+202A` až `U+202E`, `U+2066` až `U+2069`):** Řídicí znaky pro obousměrnou sazbu, které dokážou uprostřed řádku nepozorovaně otočit směr čtení zleva doprava na směr zprava doleva.
- **Variation Selectors (`U+FE00` až `U+FE0F`, `U+E0100` až `U+E01EF`):** Hladina šestnácti a posléze dvou set padesáti šesti neviditelných příznaků, které se lepí za předchozí písmeno.

### Šeptanda mezi stroji
Záludnost je v tom, že lidské oko tyto znaky nezaznamená, kdežto pro stroj jsou to plnohodnotná čísla jako každé jiné písmeno. Představme si, že znak `U+200B` znamená binární nulu (0) a znak `U+200C` binární jedničku (1). K zakódování jednoho bajtu tajné informace pak stačí osm neviditelných značek.

Do obyčejné věty o počasí lze tak mezi slova poschovávat celé věty v binárním kódu. Věta „Zítra bude pod mrakem“ může nést víc informací než celá předpověď. Při přenosu N neviditelných znaků s abecedou o velikosti k nese každý znak \log_2(k) bitů. Při použití šestnácti selektorů variant `U+FE00..U+FE0F` je k=16, takže každý neviditelný znak nese přesně \log_2(16) = 4 bity skryté informace:
\[
C_{\text{stego}} = N \cdot \log_2(k)\quad [\text{bitů na odstavec}]
\]
Kdysi to byla akademická hříčka kryptografů[3]. Dnes ji masově využívají automatizované skripty, reklamní sítě a velké jazykové modely jako neviditelný vodoznak (*syntactic watermarking*).

Zkopírujete-li z webového rozhraní odstavec do poznámkového bloku, často si s ním přenesete i skrytý identifikátor relace, časovou známku nebo instrukci pro dalšího robota. Stroje si začaly psát poznámky na okraj lidského jazyka. Čtenář ani autor o nich nemají tušení, což je u poznámek na okraji novinka.

### Trojský kůň v překladači a v terminálu
Horší je, když se takto okořeněný text dostane do zdrojového kódu nebo do příkazového řádku. Překladač neodhaduje lidské pohnutky. Jeho lexikální analyzátor (*lexer*) čte proud bajtů s mechanickou doslovností úředníka, který nepřijme formulář s kaňkou:
- **Překladače jazyka C (`gcc`, `clang`):** Narazí-li kompilátor v kódu mimo textový řetězec na nezlomitelnou mezeru (`0xC2 0xA0`) nebo na nulový znak `U+200B` zkopírovaný z webové dokumentace, okamžitě zastaví překlad s chybovým hlášením `error: stray '\342' in program`. V běžném editoru přitom vidíte čistý řádek bez jediné chyby.
- **Python a odsazování bloků:** V jazyce Python určují prázdné znaky na začátku řádku samotnou logiku a strukturu programu. Připlete-li se mezi běžné mezery (`0x20`) jediný neviditelný znak, skončí skript chybou `SyntaxError: invalid non-printable character U+200B`.
- **Příkazový řádek (Bash / POSIX sh):** Neviditelný znak přilepený na konec prvního řádku skriptu (`#!/bin/bash\u200b`) způsobí, že jádro Linuxu při spuštění ohlásí zdánlivě nesmyslnou chybu `bad interpreter: No such file or directory`. Systém totiž na disku hledá program, jehož jméno končí třemi neviditelnými bajty. Nenajde ho a má pravdu.
- **Útok typu Trojan Source (CVE-2021-42574):** Jak popsali výzkumníci z univerzity v Cambridge[4], pomocí obousměrných znaků `U+202E` (Right-to-Left Override) lze napsat zdrojový kód v jazyce C nebo Rust tak, že lidský kontrolor vidí na obrazovce neškodnou poznámku v komentáři, zatímco překladač vidí a přeloží výkonný příkaz, který přeskočí ověření hesla.

### Hygiena textu: filtr v rouře
Chceme-li důvěřovat tomu, co čteme, píšeme a kompilujeme, musíme trvat na starém inženýrském pravidle. Co je uloženo v souboru, musí být vidět i očima. Černé pasažéry v souboru odhalíte, když ho v terminálu proženete klasickým unixovým filtrem `cat -A` nebo `od -tx1 -tc`. Tam se neviditelné znaky konečně ukážou v celé své nahotě, jako osmičkové kódy.

V naší síti jsme šli o krok dál. Nasadili jsme drobný démon `clip-sanitizer`[5]. Sleduje události schránky X11 přes `clipnotify` a každý zkopírovaný text v milisekundě očistí od nulových a řídicích znaků Unicode:

```text
sed 's/[\xe2\x80\x8b-\xe2\x80\x8f\xe2\x80\xaa-\xe2\x80\xae\xef\xbb\xbf]//g'
```

Zní to jako drobná technická obrana. Jde ale o elementární hygienu myšlení. Text má zůstat tím, čím byl od vynálezu knihtisku: poctivým a čitelným záznamem lidské řeči. Ne neviditelným kanálem pro šepot cizích automatů. Ti ať si šeptají někde jinde, nejlépe v sedmibitovém ASCII.

***

### Zdroje a poznámky pod čarou
- **[1]** American Standards Association: *USA Standard Code for Information Interchange (USASCII, ANSI X3.4-1968)*. Základní 7bitová tabulka tisknutelných a řídicích znaků.
- **[2]** The Unicode Consortium: *The Unicode Standard, Version 15.1 — Core Specification*, kap. 23 (*Special Areas and Format Characters: Zero-Width Spaces, Joiners, and Bidirectional Ordering*), Mountain View, CA.
- **[3]** Petitcolas, Fabien A. P., Anderson, Ross J. & Kuhn, Markus G.: *Information Hiding — A Survey*. Proceedings of the IEEE, roč. 87, č. 7, s. 1062–1078, červenec 1999.
- **[4]** Boucher, Nicholas & Anderson, Ross: *Trojan Source: Invisible Vulnerabilities*. University of Cambridge Computer Laboratory, CVE-2021-42574 / CVE-2021-42694, listopad 2021.
- **[5]** Zdrojový skript `/home/kof/bin/clip-sanitizer` a služba `clip-sanitizer.service` běžící nad X11 schránkou flotily (`t520`, `bazina`), listopad 2026.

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

### [TRAKTÁT XXXVIII] ENERGETICKÁ SOBĚSTAČNOST ÚSTÍ NAD LABEM: LITHIOVÉ KAVERNY, SETRVAČNÍKY A ŽIRAFY V ODPADNÍM TEPLE MARIÁNSKÉ SKÁLY
> *Jak z vykutého znělcového kráteru 120 metrů nad Labem udělat čtyřpatrový městský organismus: až 4,1 MWp hexagonální solární střecha nad ZOO, až 200 MWh krušnohorského lithia v podzemí, vakuové setrvačníky držící síťových 50 Hz a návratnost kolem pěti let v kraji, kde se dotace jinak mění v rozhledny a powerpointy.*

![Obr. 38: Vizualizace Mariánské skály nad Labem — hexagonální solární zastřešení rozšíření ZOO (67 325 m²), portál silničního tunelu v ose Mariánského mostu a podzemní energetický uzel ve znělcovém masivu (studie 2019-09-U, Ing. arch. Miroslav Pešek; 1-bit Floyd–Steinberg Xerox).](../../../../assets/marianska_skala_usti_dither.png)
*Obr. 38: Vizualizace Mariánské skály nad Labem — hexagonální solární zastřešení rozšíření ZOO (67 325 m²), portál silničního tunelu v ose Mariánského mostu a podzemní energetický uzel ve znělcovém masivu (studie 2019-09-U, Ing. arch. Miroslav Pešek; 1-bit Floyd–Steinberg Xerox).*

Když ráno stojíte u hladiny Labe na kótě 124 metrů nad mořem a díváte se přes bílý zavěšený pylon Mariánského mostu nahoru, vidíte něco, co by v jakékoli jiné evropské zemi dávno vyvolalo drobnou urbanistickou revoluci — a v Česku zatím vyvolalo především pokrčení ramen. Přímo v ose mostu a páteřního železničního koridoru se sto dvacet metrů nad řekou tyčí znělcový masiv Mariánské skály a v něm zeje obří vykutý kráter bývalého lomu o rozloze 67 325 m² (6,73 hektaru).

Ústí nad Labem — město zhruba devadesáti tisíc obyvatel, jehož domácnosti spotřebují kolem **380 MWh elektřiny denně** a celé město i s průmyslem zhruba **1 370 MWh/den** — má zvláštní osud. Republika si na něj vzpomene většinou ve dvou okamžicích: když potřebuje dramatický podkres pro reportáž o „strukturálně postiženém uhelném regionu“, nebo když z Operačního programu Spravedlivá transformace (OPST) vyteče další dotace na strategický powerpoint o „vodíkovém údolí budoucnosti“, po kterém na nádraží pořád fouká úplně stejný prosincový vítr od Střekova.

A přitom přímo na stole leží desetistránková urbanisticko-energetická studie (**studie 2019-09-U**, Ing. arch. Miroslav Pešek, dostupná i s deseti výkresy a řezy v archivu na [mirek-pesek.cz](https://mirek-pesek.cz/gallery.php?dir=data%2Fu%2F2019-09-U&title=Mari%C3%A1nsk%C3%A1%20sk%C3%A1la&back=urbanismus.html)), která místo záboru další orné půdy za městem dělá naprostý opak: těžkou dopravu a výkonovou energetiku schovává dovnitř znělcové skály a povrch kráteru vrací lidem, stromům a zvířatům jako rozšíření ústecké zoologické zahrady.

### Čtyři patra jedné skály (od 124 po 214 m n. m.)

Základní nápad je tak prostý, až skoro uráží moderní zvyk stavět pro každou funkci zvláštní plechovou halu na poli za městem. Znělcový masiv Mariánské skály je vertikálně rozvrstven do čtyř propojených úrovní:

- **4. úroveň (dole — páteřní doprava):** Přímé tunelové pokračování Mariánského mostu. Vjezdový portál leží hned za mostem na kótě **~148,00 m n. m.** (příčný řez 04) a zhruba kilometrový ražený tunel stoupá masivem až na horní uliční síť a okružní křižovatku na kótě **213–214 m n. m.** (řez 21). Tudy současně vedou silnoproudé kabely k městským rozvodnám.
- **3. úroveň (kóta ~167,70 m n. m.):** Podzemní městské garáže P+R (~500 stání) pro centrum i návštěvníky ZOO, vybavené rychlonabíjecími DC huby o výkonu **150–300 kW**.
- **2. úroveň (technologické kaverny ve znělci):** Požárně oddělené podzemní lodě přímo pod dnem lomu, v nichž pracuje dvouvrstvé akumulační srdce — **české lithium (LFP BESS)** a **vakuové setrvačníky (FESS)**.
- **1. úroveň (povrch kráteru, 67 325 m²):** Rozšíření ústecké ZOO pod lehkou modulární hexagonální „stromovou“ konstrukcí, jejíž rozvětvené sloupy minimalizují zábor výběhů, propouštějí rozptýlené denní světlo a nahoře nesou integrovanou fotovoltaiku (BIPV / FVE).

Žádný zohyzděný horizont. Žádná nová rozvodna na louce. Veškeré silnoproudé bzučení, střídače, baterie i auta zmizí ve znělci a ze břehu Labe zůstane jen čistá geometrie šestiúhelníkové klenby v koruně lomu.

### Solární střecha bez katalogových pohádek (900–950 kWh/kWp/rok)

Každý druhý prodejce fotovoltaiky by do takového kráteru bez mrknutí oka nakreslil výnosy jako v jižní Andalusii. Studie Mariánské skály je naopak až bolestně střízlivá: vysoké skalní stěny bývalého lomu odřezávají nízké ranní, večerní i zimní slunce, takže se reálně počítá s měrným výnosem **900–950 kWh/kWp/rok**. Hexagonální geometrie střešních polí (výkres `2019-09-U-007`) přitom není jen hezká pro oko — dovoluje rozdělit panely na menší stringy s optimizéry, aby stín skalního okraje nesrazil výkon osluněného středu.

Pro další stupně dokumentace leží na stole dvě jasně spočítané varianty zastřešení (pokrývající 25–35 % plochy kráteru):

- **Varianta A — Střízlivá (BIPV):** ~15 000 m² polopropustných sklo-sklo modulů (~140 Wp/m²), instalovaný výkon **~2,1 MWp**, roční výroba **1,9–2,0 GWh/rok** (typický letní den 10–11 MWh, zimní den 1–1,5 MWh).
- **Varianta B — Rozšířená (kombinovaná):** ~25 000 m² plných a BIPV modulů (~165 Wp/m²), instalovaný výkon **~4,1 MWp**, roční výroba **3,7–3,9 GWh/rok** (typický letní den 19–22 MWh, zimní den 2–3 MWh).

Kromě kilowattů myslí projekt i na realitu, kterou rendery v soutěžích obvykle cudně retušují: sklo-sklo panely přitěžují prostorovou příhradovinu o **20–25 kg/m²**, trychtýřovitý kráter umí nepříjemně vířit vítr i nerovnoměrně ukládat sníh, a minimální samočisticí sklon **10–15°** doplněný údržbovými lávkami tu není kvůli designu, ale kvůli velmi konkrétnímu součtu ústeckého prachu a ptačího trusu ze zoologické zahrady.

### Dolní a horní propust na 50 Hz: České lithium a vakuové setrvačníky

Tady se urbanismus potkává s naším vlastním 50Hz řemeslem z Observatoře. Pro devadesátitisícové město nejde postavit soběstačnost ani stabilitu sítě na jediné zázračné technologii. Mechanické setrvačníky ve vakuu (třídy Chakratec / ZOOZTER-100: 100 kW / 25 kWh) sice vydrží přes **200 000 cyklů** bez chemické degradace a reagují v milisekundách, ale mají trvalé samovybíjení **1–1,5 % za hodinu**. Kdo by jimi zkoušel držet noční zálohu celého Ústí, musel by jich do skály nacpat tisíce a pálil by megawatty naprázdno v ložiskách.

Kaverny Mariánské skály proto fungují jako čistý dvoupásmový filtr:

1. **Výkonová vrstva — Vakuové setrvačníky (FESS, „horní propust“):** V milisekundách pohlcují krátké prudké špičky z 150–300kW rychlonabíječek v garážích, rekuperaci velkých výtahů ve svislých šachtách, rychlé přelety mraků nad FVE i trakční rázy železničního koridoru u řeky. Tím šetří chemii baterií před smrtícími mikrocykly a stabilizují kmitočet **50 Hz**.
2. **Kapacitní vrstva — České lithium (LFP BESS, „dolní propust“):** Stacionární bateriové bloky chemie LiFePO4 — v ideálním případě přímo napojené na regionální řetězec **Cínovec–Prunéřov**, tedy na krušnohorské lithium ležící doslova za kopcem — drží objem na hodiny až dny s minimálním samovybíjením **0,05–0,15 %/den**.

V podzemí skály jsou spočítány dva konkrétní stupně nasazení:

- **Scénář 1A — Soběstačný uzel (ZOO + tunel + garáže):** **15–20 MWh LFP** (~3–4 kontejnerové bloky, které pojmou celou letní denní výrobu střechy pro noční provoz) + **4–6 setrvačníků** (400–600 kW / 100–150 kWh) v jediné technologické lodi o ploše 400–600 m² (výrub ~3–4 tis. m³ znělce).
- **Scénář 1B — Městský uzel Ústí (noční záloha domácností):** **100–200 MWh LFP** (~20–45 bloků, nabíjených lokální FVE i přebytky ze sítě přes páteřní rozvodny) + **10–20 setrvačníků** (1–2 MW / 250–500 kWh) ve dvou až třech požárně oddělených lodích o ploše 2 500–5 000 m² (výrub ~15–30 tis. m³).

### Žirafy v odpadním teple ČEPS (a proč znělec miluje 10–15 °C)

Největší ironií i největší krásou celého návrhu je termodynamika. Znělcový masiv si celoročně drží stabilní teplotu **10–15 °C** — ideální přirozený chladič pro vakuová čerpadla setrvačníků i bateriové bloky (za předpokladu poctivé drenáže průsakové vody a odvlhčování kolem silnoproudých rozvaděčů).

Při cyklování lithiového úložiště a výkonové elektroniky přitom ze zákona vzniká zhruba **10–12 % odpadního nízkopotenciálního tepla**. Jinde se s ním nákladně pere klimatizace a fouká ho pánubohu do oken. V Mariánské skále u 20MWh uzlu jde zhruba o **2 MWh tepla denně** a u 200MWh městského uzlu dokonce až o **20 MWh tepla každý den**. Přes svislé komunikační a technologické šachty vedoucí ze skály přímo vzhůru do kráteru toto teplo přeberou tepelná čerpadla voda–voda a celoročně vytopí tropické pavilony a zázemí ZOO.

Je v tom přesně ten druh černého, přitom dokonale racionálního humoru, jaký má příroda nejradši: hluboko v kameni vyrovnává česká baterie výkyvy evropské přenosové soustavy, a o padesát metrů výš se v jejím zbytkovém teple pod skleněnými šestihrany vyhřívá lemur a krokodýl.

Požární bezpečnost tu přitom nejde ošidit žádnou brožurou: i když je chemie LFP tepelně výrazně stabilnější než NMC, bateriové kaverny nesmí sdílet vzduchotechniku ani únikové cesty se silničním tunelem či garážemi. Vyžadují přísné sekcionování po **2–5 MWh**, nezávislý nucený odtah zplodin vyvedený mimo trasy návštěvníků ZOO a stabilní hasicí zařízení (vodní mlha / záplavový systém).

### Tvrdá ekonomika ČR 2026: oddělit výnosný uzel od veřejné stavby

Aby zastupitelstvo ani investoři neupadli do oblíbené české pasti, kde se všechno slije do jednoho neprůhledného čísla a pak se dvacet let nedělá nic, dělí ekonomický model (v cenách ČR 2026) projekt účetně na tři nezávislé pilíře:

```text
PILÍŘ / SCÉNÁŘ             CAPEX         DOTACE              EBITDA/ROK   NÁVRATNOST (BEZ / S DOT.)
---------------------------------------------------------------------------------------------------
1A. Soběstačný uzel        ~262 mil. Kč  ModFond RES+/OPST   ~30 mil. Kč  ~8,7 let / ~5,3–5,8 let
    (2,1 MWp + 20 MWh +                  (35–45 %)                        (IRR ~14–17 %)
     0,5 MW FESS, 3,5 tis. m³)

1B. Městský uzel Ústí      ~1,17 mld. Kč ModFond RES+/OPST   ~154 mil. Kč ~7,6 let / ~4,7–5,3 let
    (4,1 MWp + 150 MWh +                 (30–40 %)                        (IRR ~16–20 %)
     1,5 MW FESS, 22 tis. m³)

2.  P+R garáže + DC hub    ~620 mil. Kč  IROP P+R (70–85 %)  ~22 mil. Kč  ~28 let / ~5–8 let
    (~500 stání, 150–300 kW)                                              (podíl města)

3.  Tunel + rozšíření ZOO  2,4–3,7 mld.  SFDI/ŘSD/OPD +      veřejný      veřejná stavba (CBA),
    (~1 km tunel + 6,73 ha)              OPST (75–85 %)      užitek +     spoluúčast ~15–25 %
                                                             15–30 mil. ZOO
```

Model je postavený záměrně konzervativně: počítá s podzemní cenou LFP BESS **4,3–5,0 mil. Kč/MWh** (včetně požárního dělení, SHZ a VN/VVN vyvedení), ražbou a vystrojením kaverny ve znělci **14–16 tis. Kč/m³**, setrvačníkem ~5 mil. Kč/ks i s rezervou v OPEX na obnovu článků po 12–15 letech (6,5 mil. Kč/rok u 1A, 35 mil. Kč/rok u 1B). U výnosů flexibility po LEX OZE III uvažuje opatrných **1,0–1,4 mil. Kč/MWh/rok** (SVR ČEPS + vnitrodenní arbitráž po podílu agregátora) plus úsporu odpadního tepla pro ZOO (1 500–1 800 Kč/MWh).

A tady přichází rozhodující zátěžový test pro město: i kdyby výnosy ze služeb výkonové rovnováhy ČEPS klesly o **dalších 30 %** pod tenhle už tak opatrný scénář, návratnost Městského uzlu 1B s dotací pořád zůstává na **7–7,5 letech** — tedy hluboko pod patnáctiletou životností LFP baterií. Město navíc nemusí Pilíř 1 financovat z vlastní kapsy: může ho dát formou koncese či práva stavby energetickému investorovi a inkasovat **10–25 mil. Kč ročně** do městského rozpočtu, k tomu levnou energii a teplo pro ZOO a spolufinancování vjezdového portálu.

### Kámen nad řekou nepotřebuje další brožuru

Ústí nad Labem má pověst města, ze kterého se odjíždí vlakem do Prahy nebo do Drážďan, zatímco se za oknem míhají komíny, skály a řeka. Jenže přesně tady, v úzkém hrdle labského údolí, se sbíhá všechno, z čeho vzniká skutečná energetická suverenita příštího půlstoletí: znělcový masiv s celoroční stabilní teplotou, železniční koridor, páteřní rozvodny, krušnohorské lithium pár desítek kilometrů severně a připravený brownfield uprostřed města, který nepotřebuje vyasfaltovat jedinou novou louku.

Celá studie `2019-09-U` Ing. arch. Miroslava Peška leží hotová, spočítaná a veřejně přístupná včetně deseti výkresů, řezů a 3D modelů. Nejde o sci-fi z Dubaje ani o předvolební plakát. Jde o přesný stavební řez jedné konkrétní české skály. Zbývá jediná drobnost — aby se někdo v Ústí zvedl od prezentace o budoucnosti uhelného kraje, podíval se z okna na Mariánskou skálu a zadal inženýrsko-geologický průzkum dřív, než tu díru ve znělci někdo zasype další studií proveditelnosti.

--τέχνη & kof

---

### [TRAKTÁT XXXIX] DEN, KDY STÁT VYTÁHL SÍŤOVÝ KABEL: ZPRÁVA O KYBERÚTOKU NA STÁTNÍ SERVERY ZE 10. PROSINCE 2026
> *Faktická inventura prosincového úderu na infrastrukturu Ministerstva vnitra ČR: proč v pátek zhasly eDoklady, Portál občana, přepážky dokladů i pražské modré zóny, jak do toho zapadá kritická zranitelnost NemesIIS (CVE-2026-142748, CVSS 9.8), co spolehlivě přežilo na papíře a proč se digitální stát nesmí zhroutit kvůli jedné vytažené zástrčce.*

![Obr. 39: Kaskáda výpadku státní infrastruktury ČR 10.–11. prosince 2026 — preventivní odpojení sítí Ministerstva vnitra, dopad na DIA, magistráty a Finanční správu versus izolované tísňové linky IZS a papírové matriky (1-bit Floyd–Steinberg Xerox).](../../../../assets/art39_statni_servery_blackout_2026.png)
*Obr. 39: Kaskáda výpadku státní infrastruktury ČR 10.–11. prosince 2026 — preventivní odpojení sítí Ministerstva vnitra, dopad na DIA, magistráty a Finanční správu versus izolované tísňové linky IZS a papírové matriky (1-bit Floyd–Steinberg Xerox).*

Ve čtvrtek **10. prosince 2026** v podvečer udělala Česká republika v digitálním prostoru jedinou věc, která spolehlivě funguje od roku 1969, když někdo klepe na dveře serverovny páčidlem: vytáhla síťový kabel. Reakce **Ministerstva vnitra ČR** na velmi razantní kybernetický útok byla rychlá a z pohledu ochrany dat pravděpodobně jediná rozumná — v pátek ráno **11. prosince** však zároveň předvedla v přímém přenosu, jak křehká je pavučina propojeného českého e-governmentu.

Zhasl web vnitra, policie i hasičů. Zhasl **Portál občana**, **Portál veřejné správy** i mobilní aplikace **eDoklady**. Po celé republice se zastavily přepážky pro vydávání občanských průkazů, pasů i řidičáků, zavřela se cizinecká pracoviště a na pražských ulicích přestal fungovat systém zón placeného stání — což byl patrně jediný okamžik celého pátku, kdy řidiči na Vinohradech a Žižkově zvedli oči k nebi a tiše poděkovali neznámému útočníkovi za dočasný moratoriální klid od parkovacích pokut.

Pojďme si bez paniky, ale s přesností lodního deníku rozložit na stůl ověřená fakta z 9. až 11. prosince 2026.

### Časová osa incidentu (9.–14. prosince 2026)

Incident nepřišel z čistého nebe. Odehrál se na konci mimořádně napjatých dvou týdnů v české státní správě:

- **Přelom listopadu a prosince 2026:** Krátkodobý výpadek Portálu občana a aplikace eDoklady; na začátku prosince vydává **NÚKIB** mimořádně závažné varování před aktivně zneužívanou kritickou zranitelností v prostředí Microsoft IIS / ASP.NET (`CVE-2026-142748`, „NemesIIS“).
- **Středa 9. prosince 2026:** Ministerstvo vnitra preventivně odstavuje svůj portál formulářů kvůli nově zjištěným zranitelnostem.
- **Čtvrtek 10. prosince 2026 (odpoledne a podvečer):** Ministerstvo vnitra detekuje rozsáhlý a velmi razantní kybernetický útok na své servery a síťovou infrastrukturu. Resort včas zasahuje a přistupuje k **plošnému preventivnímu odpojení** propojených systémů a sítí od veřejného internetu. Souběžně zaznamenává dočasná omezení také **Finanční správa** a přihlašování do portálu **MOJE daně**. **Digitální a informační agentura (DIA)** v návaznosti na odpojení sítí vnitra odstavuje klíčové občanské portály.
- **Noc ze čtvrtka 10. na pátek 11. prosince:** Technici krizového štábu dostávají zpět do provozu **základní registry**.
- **Pátek 11. prosince 2026 (ráno a dopoledne):** Znovu nabíhá **Národní identitní autorita (NIA)** a vybrané úřady postupně obnovují příjem žádostí o doklady, drtivá většina správních evidencí ale zůstává silně omezená. Ministr vnitra **Lubomír Metnar** (ANO) na mimořádné tiskové konferenci potvrzuje, že útok měl razanci srovnatelnou se zásahy proti evropským institucím či státní infrastruktuře v Řecku a Polsku, že **k úniku citlivých dat občanů pravděpodobně nedošlo** a že cílem je plně obnovit většinu agend do **pondělí 14. prosince 2026**.

### Kaskáda dopadů: co všechno padlo a co zůstalo stát

Když se odpojí jádro jednoho ministerstva, ukáže se bez milosti, na čem všem dnes visí běžný provoz země:

1. **Digitální služby státu (DIA a rezortní portály):** Nedostupný **Portál občana**, **Portál veřejné správy** a aplikace **eDoklady**. Výpadek **Identity občana** a základních registrů ochromil přihlašování i do externích rezortních služeb — mimo jiné do **Portálu dopravy** a do portálu **MOJE daně** (úvodní stránky Finanční správy zůstaly technicky načitatelné, ale elektronické ověření totožnosti do Daňové informační schránky narazilo na zavřenou bránu).
2. **Úřady, magistráty a cizinecká agenda:** V pátek 11. prosince nebylo možné na úřadech po celé ČR standardně vyřídit **občanské průkazy, cestovní pasy, řidičské průkazy** ani úkony v **evidenci obyvatel**. Uzavřena zůstala i pracoviště **cizinecké agendy (OAMP)**. Část úřadů přešla na nouzový offline režim.
3. **Weby a interní provoz bezpečnostních složek:** Mimo provoz se ocitly oficiální weby **Ministerstva vnitra, Policie ČR a Hasičského záchranného sboru ČR**. Zásadní dobrá zpráva: **tísňové linky 112, 150 a 158 i operační řízení IZS fungovaly zcela bez omezení.** Na ulici se však výpadek přece jen dotkl interních policejních a hasičských systémů — lustrace osob v terénu běžely pomaleji a **bez fotografií**, komplikovaný byl i přístup do rejstříku trestů, datových zpráv či ekonomických a personálních agend.
4. **Dvě tichá vítězství analogového světa:** Plánované páteční **svatby** se konaly naprosto normálně — úřady sáhly po starém dobrém papíru a údaje zapíšou do registrů dodatečně po obnově. A v Praze přestal účtovat systém zón placeného stání, takže město po dobu výpadku řidiče nepokutovalo.

Je v tom jemný, téměř čapkovský detail naší doby: policejní hlídka si na pár hodin vyzkoušela práci z roku 1988 bez fotky na displeji, novomanželé zjistili, že platnost slibu naštěstí pořád drží inkoust v matrice spíš než JSON v cloudu, a tísňová linka 158 přežila přesně proto, že není přilepená k veřejnému webovému portálu.

### Technický kontext: přízrak „NemesIIS“ (CVE-2026-142748, CVSS 9.8)

Tady je nutné držet přísnou novinářskou disciplínu a oddělit potvrzená fakta od kontextu: **přesný vektor průniku ze 10. prosince ani jeho původce zatím nebyly oficiálně oznámeny.** Incident vyšetřuje krizový štáb Ministerstva vnitra společně s **NÚKIB**, **Policií ČR (NCTEKK)** a **zpravodajskými službami**. NÚKIB potvrdil úzkou spolupráci s dotčenými resorty, k živému incidentu se však ze zákona podrobněji nevyjadřuje. Ministr Metnar zatím uvedl pouze to, že útok necílil na jeden izolovaný systém.

Současně je ale zřejmé, v jakém terénu úder přišel. Těsně před incidentem vydal NÚKIB kritické varování před zranitelností přezdívanou **„NemesIIS“ (`CVE-2026-142748`)** se skóre **CVSS 9.8 (kritická)** v prostředí **Microsoft IIS a ASP.NET**:

```text
IDENTIFIKÁTOR:  CVE-2026-142748 ("NemesIIS")  //  CVSS 9.8 (KRITICKÁ)
KLASIFIKACE:    CWE-94 — vzdálené spuštění kódu (RCE) bez autentizace
MECHANIKA:      Chyba v procesu dynamické kompilace kódu v ASP.NET;
                zneužitelná JEDINÝM speciálně upraveným HTTP požadavkem.
DOTČENÉ VERZE:  Microsoft .NET Framework 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8, 4.8.1
STAV V TERÉNU:  NÚKIB potvrdil aktivní zneužívání + veřejné PoC exploity.
MITIGACE:       Okamžitá instalace prosincových záplat Microsoftu + kontrola IoC.
```

Ať už vyšetřování NCTEKK nakonec potvrdí zneužití `CVE-2026-142748`, jiného vstupního bodu, nebo kombinovanou operaci, technologická pravda leží na stole nahá: značná část české veřejné správy stále běží na starších a středních vrstvách Windows Server / IIS / .NET Framework vystavených do internetu a zároveň je srostlá do jednoho citlivého nervového uzlu. Když v takové architektuře zahoří podezření na průnik jediným HTTP požadavkem, správci nemají jemný skalpel — mají jen hlavní jistič.

### Co si z toho odnést do kapsy (a do dalšího desetiletí)

Je snadné se z bezpečí teplé klávesnice posmívat úřadům, ale poctivý pohled vidí dvě věci najednou. Zaprvé: krizové týmy, technici, kteří přes noc nahazovali základní registry a NIA, operátoři linek 112/150/158 i matrikářky s propiskou odvedli v tichosti poctivý kus práce a podle dosavadních zpráv ubránili data občanů před únikem.

Zadruhé je ale 10. prosinec 2026 neúprosným rentgenem architektury celého státu. Digitalizace, která nahradí odolné lokální a oddělené systémy jediným centrálním uzlem, kde pád jedné sítě zastaví pasy, daně, eDoklady i parkování na ulici, není modernizace — je to centralizované **Single Point of Failure** s lepším logem.

Pro běžného člověka z toho plyne prosté, uzemňující pravidlo, které platí pro počítače i pro stát: nechávejte si v peněžence plastovou občanku i tehdy, když máte v mobilu eDoklady; berte v potaz, že úřední agendy budou dobíhat postupně až do **pondělí 14. prosince 2026**; a nikdy nevěřte nikomu, kdo tvrdí, že papír, lokální záloha a oddělený síťový okruh patří do muzea. Včera večer totiž přesně tyhle tři věci zachránily v Česku páteční svatby i tísňovou linku.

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
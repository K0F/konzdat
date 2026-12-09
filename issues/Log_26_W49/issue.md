# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W49 (2026)
### KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W49 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 332. SYNODICKÁ LUNACE | 🌘 Ubývající srpek (Waning Crescent)  ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> Dámstvo a panstvo, zdravím vás z editorialu 49. čísla online i samodomo tištěného Zinu Konzdat!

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

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W49

> Soubor 2 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT XXXIV] VYVRÁCENÍ MÝTU: NEDOSTATEK TVORBĚ ŠKODÍ
> *Proč nouze není múza, proč zoufalství nerozšiřuje tvorbu a proč je třeba zadusit osvícenskou iluzi o ojedinělém géniu, který vše vytvoří sám ze sebe.*

Často slýcháme, že umění vzniká z nouze. Že hlad, tlak a nedostatek jsou palivem, bez kterého tvorba vyhasne. Je to romantický obraz — hladový básník v podkroví, génius vykovaný krizí. Jenže jako obecné pravidlo neplatí. Nedostatek tvorbě většinou neprospívá. Škodí jí.

### 1. Tlak vytváří diamanty

Tlak někdy vytváří rozhodnutí. Diamanty ale nevznikají z chaosu, nýbrž z velmi konkrétních podmínek. Tvorba je podobná: potřebuje napětí, otázku, tření — ale také čas, klid a základní jistotu. Když člověk řeší, jak zaplatí nájem, kde bude spát nebo zda si může dovolit nemoc, jeho pozornost se nerozšiřuje. Zužuje se. Mozek přepne do režimu přežití.

Z přežití může vzniknout silná výpověď. Nevzniká z něj ale spolehlivý prostor pro experiment, omyl a návrat. A právě to je pro tvorbu podstatné.

### 2. Když to chceš dost, uděláš to i bez podmínek

Tohle je spíš morální soud než popis reality. Touha nestačí tam, kde chybí nástroje, čas, energie nebo přístup. Bez podmínek se netvoří hůř proto, že by tvůrce „nechtěl dost“. Tvoří se hůř proto, že tvorba má materiální náklady: hodiny soustředění, prostor, vybavení, odpočinek, možnost selhat.

Nedostatek nevylučuje tvořivost. Ztěžuje ale její přeměnu v dílo.

### 3. Pohodlí dělá z lidí měšťáky

Pohodlí a jistota nejsou totéž co prázdnota. Základní bezpečí neubere dílu pravdivost; ubere jenom šum, který nutí člověka hasit neustálé havárie. Pohodlí se nevylučuje s duševním bohatstvím. Jistota nevyprázdní vnitřní život — často ho teprve zbaví neustálého hluku nouze, aby se mohl projevit.

Preference povrchu neznamená nutně vyprázdněnost, ale často je za ni zaměňována. Z této záměny vzniká série podvodů: povrch se odsoudí jako hloupost, nouze se povýší na hloubku a utrpení na důkaz pravosti. Tvůrce, který nemusí každý den bojovat o přežití, nemá méně co říct. Má víc kapacity naslouchat, zkoušet, přepisovat, zahodit a začít znovu.

Dobré podmínky nevyrábějí automaticky dobré dílo. Ale špatné podmínky spolehlivě plýtvají talentem.

### 4. Zoufalé pozice nevytvářejí lepší díla

Nedostatek člověka nežene k lepší tvorbě. Žene ho do zoufalých pozic, kde nic lepšího nevzniká. Do míst, kde se nevolí podle smyslu, ale podle tlaku. Kde se přijímá zakázka, která ubíjí, spolupráce, která ponižuje, nebo kompromis, který už není tvůrčí, jen přežitkový.

Zoufalství nezpřesňuje vizi. Rozbíjí ji. Místo otázky „co chci říct?“ nastupuje otázka „co musím udělat, abych to přežil?“. A to je jiný režim práce. Může z něj vzejít svědectví o tíži doby, ale jen zřídka svobodná, rozvinutá tvorba.

### 5. Je třeba zadusit ideu 18. století o ojedinělém géniu

Mýtus nedostatku drží pohromadě ještě starší představa: idea ojedinělého génia z 18. století. Výjimečný jedinec, který ze sebe sám vytvoří velké dílo, bez zázemí, bez společenství, bez viditelné práce druhých. Tahle představa je líbivá, ale škodlivá.

Zneviditelňuje podmínky tvorby. Připisuje dílo jedné osobě a maže infrastrukturu, která ho nesla: učitele, nástroje, domácnost, pečující práci, přátele, editory, instituce, čas. A když jsou podmínky neviditelné, je pak snadné tvrdit, že na nich nezáleží. Že stačí talent. Že stačí trpět.

Žádné dílo nevzniká osamoceně. Je to iluze, která chrání mýtus a skrývá práci i podporu kolem.

Právě proto je potřeba tuhle ideu zadusit. Ne proto, aby zmizela individualita, ale aby se přestala zaměňovat s osamělostí a soběstačností. Tvorba nevzniká ve vakuu. Vzniká ve vztazích, v materiálním světě a v podmínkách, které se dají — a mají — budovat.

### 6. Co nedostatek obvykle opravdu dělá

- **Krátí čas.** Tvorba ustupuje výdělku, administrativě a únavě.
- **Oslabuje risk.** Kdo nemá rezervu, nemůže si dovolit experiment, který nevyjde.
- **Zvyšuje cenu chyby.** Omyl se mění z učebního kroku v hrozbu.
- **Izoluje.** Bez prostředků je těžší sdílet práci, cestovat, spolupracovat, být vidět.
- **Vyčerpává tělo.** A vyčerpané tělo není neutrální nástroj — je to hranice myšlení.

### 7. Skutečné palivo tvorby

Tvorbu neživí nedostatek samotný. Živí ji potřeba něco vyjádřit a možnost tomu dát tvar. Potřeba může přijít odkudkoli — z bolesti, radosti, hněvu, zvědavosti. Možnost ale vyžaduje podmínky: čas, pozornost, přístup, podporu, klid.

Když vidíme silná díla vzniklá v těžkých časech, neznamená to, že těžké časy tvorbě pomáhaly. Znamená to, že se někdo dokázal tvořit i navzdory nim. To je rozdíl, který bychom neměli zaměňovat.

Vzdělanost nespočívá v pohrdání obyčejným životem. Spočívá v tom, že člověk začne cenit obyčejnost: klid, čas, opakování, péči, nespěch. Právě v nich se často ukazuje skutečné bohatství — a právě ony dávají tvorbě prostor vzniknout.

A možná právě proto má cenu důvěřovat spíš zkušenosti než romantické pozlátko. Kdo toho v životě hodně zkusil na své kůži i na kůži druhých, může posoudit, že něco je blahodárné. (Vypůjčuji si slova bůhvíčího blázna Mojmíra Pukla.) Nejsou to zoufalé pozice ani oslava nedostatku, ale obyčejné podmínky, ve kterých se dá dýchat, myslet a tvořit.

Nedostatek není múza. Je překážka, která žene člověka do zoufalých pozic — a z nich nevzniká lepší tvorba, jen dražší přežití. Čím méně energie stojí její překonávání, tím víc jí zbývá na práci, která má vlastně vzniknout. A čím dřív opustíme pohádku o ojedinělém géniu, tím snáz začneme budovat podmínky, kde může tvořit víc lidí než jen ti, kteří přežili.

--τέχνη & kof

---

### [TRAKTÁT XXXV] MUŽI, KTEŘÍ CHTĚLI PLAKAT
> *Vídeňská ranní groteska o třech ženách, třech mužích a jednom tichém rozpočtu, ze kterého se vytratilo svobodné dílo.*

![Obr. 1: Vídeňská mapa / situace kolem Grauen Haus.](../../../../assets/muzi_kteri_chteli_plakat_wien.png)
*Obr. 1: Vídeňská mapa / situace kolem Grauen Haus.*

V sedm třicet ráno má vídeňská Ringstraße barvu nevylouhovaného čaje a mokrého popela. Po kolejích u parlamentu drnčí červenobílá tramvaj linky D a v kolejových žlabech se leskne rozbředlý déšť. Zatímco muž v promočeném tmavém kabátě míjí průčelí Justizpalastu a zahýbá kolem mlžného Rathausparku na Landesgerichtsstraße číslo 11 — před rozlehlou, šedou budovu zemského trestního soudu, které Vídeň už od dob monarchie neřekne jinak než das Graue Haus —, sedí o tři sta metrů dál, v teplém přítmí Café Landtmann, tři ženy, které by spolu za normálních okolností nečekaly ani na stejné zastávce. Přesto dnes ráno sdílejí jeden mramorový stolek, jednu tequilu se solí a citronem (nutně, bez vyjednávání) a jediné tiché tajemství: ani jedna z nich nikdy nestane před soudem.

Klára sedí zády ke zrcadlu, v černém pánsky střiženém saku a těžkých kožených botách, s nakrátko ostříhanými vlasy a tenkými stříbrnými prsteny na každém druhém prstu. Na displeji telefonu pod stolem jí právě blikla zpráva od Niny z ateliéru v sedmém obvodu — Už máš ty klíče? — a Klára se nad šálkem hořkého espressa sotva znatelně pousměje. Naproti ní si Helene s dokonalým klidem sundává rukavice z jemné kůzlečí kůže. Pochází z dobrých kruhů z Döblingu, kde dědeček býval ministerským radou, matka dodnes chodí v neděli na mši a na rodinných večeřích se o penězích zásadně nemluví, protože se předpokládá, že zkrátka jsou. Má na sobě světlý kašmírový kabát, perlové náušnice po babičce a na číšníka se nemusí ani podívat, aby přesně věděl, jak horké má přinést mléko k její Melange. A vedle nich, lehce na kraji červeného plyšového boxu, sedí Petra — úplně obyčejná ženská v prošívané bundě z obchodního řetězce, s praktickou kabelkou na klíně, krátkými nenalakovanými nehty a dvěma sáčky cukru, které si pečlivě vysypává do obyčejného prodlouženého kafe. Pracuje na přepážce v pojišťovně na okraji města, operu nesnáší, umělecké ateliéry nechápe a klenotnictví na Kohlmarktu se bojí i zvenčí. Přesto je z těch tří možná nejvytrvalejší.

V jednací síni v prvním patře Šedého domu zatím bzučí zářivka tónem, který není ani úplně padesát hertzů, ani úplné ticho. Vzduch páchne voskem na parkety, starými radiátory a mokrou vlnou. Na dřevěné lavici obžalovaných sedí Anthony, v digitálních kronikách zapsaný jen dlouhou šifrovanou stopou AC18841E56CCDEE16E93E10E6AB2765BE54277D67F1372921B5B418A6B330D3D3FAFA60B0931. Sedí vzpřímeně, ruce složené na kolenou, a vypadá jako muž, který by chtěl plakat, ale zjistil, že v rakouském soudním protokolu na slzy není kolonka. V úplně poslední řadě pro veřejnost, přikrčení v límcích šedých plášťů, sedí dva mlčící diváci: nenápadný místní Rakušan Lukas a o dvě židle dál Dmitrij. Nemluví spolu, ani se po sobě neohlédnou. Pojí je jen trapná, němá solidarita tří mužů, kteří ze svých životů nechali vytáhnout všechno podstatné a teď raději snesou pohrdání cizích lidí, než aby nahlas vyslovili jediné ženské jméno.

Státní zástupce rozvazuje tkanice úředních desek a chladným hlasem předčítá první důkaz: blogový příspěvek Year of full time development z patnáctého února 2022 na stránkách qtox.github.io. Obžalovaný v něm oznámil, že díky štědrému dárci odchází ze zaměstnání, aby se celý rok, přinejmenším do konce září, věnoval vývoji šifrovaného komunikátoru qTox. Sliboval uzdravit rozbitou historii zpráv, vymýtit pády programu a naučit přenosy souborů navazovat tam, kde se spojení přetrhlo. Desátého března téhož roku dohodu veřejně potvrdil na blogu projektu i vývojář Daniel.

Žalobce si myslí, že rozplétá obyčejnou zpronevěru. Netuší, že předčítá účtenku za to nejpodivnější jaro v Anthonyho životě.

Klára vstoupila do jeho bytu téměř přesně ve chvíli, kdy od dárce dorazily první peníze. Pět let předtím Anthony seděl po nocích u svítícího monitoru, zadarmo napsal pět set šedesát devět commitů, přidal osmdesát osm tisíc tři sta padesát čtyři řádků kódu a podepisoval vydání od v1.15.0 po v1.17.6, zatímco původní zakladatel Martin dávno zmizel a přísný hlídač disciplíny Jakub odešel po svém. Nikdo mu za to nikdy ani nepodal sklenici vody. A pak se objevila Klára — bystrá, ironická, s ostrým smíchem, který dokázal rozbít ticho jeho pokoje během pěti vteřin. Od prvního večera se netajila tím, že muže vlastně nechce; jenže v Anthonyho zoufalé samotě jí stačilo být o půl kroku blíž, než byl kdokoli jiný, opřít mu občas hlavu o rameno v taxíku a říkat mu ty můj dobráku. Když sedmého března 2022 podepsal svým klíčem 2AA8E0DA1B31FB3C drobnou bezpečnostní záplatu pro Windows, byla to poslední noc, kdy v jeho bytě hučel kompilátor.

Od té chvíle se každý nedopsaný kus kódu měnil v něco, co Klára potřebovala pro svůj skutečný život — pro život, do kterého Anthony nikdy nesměl vstoupit. Platil jí zálohy na velký světlý byt v Neubau, kam se údajně měla „jednou přestěhovat na zkoušku“, platil drahé objektivy, pozdní večeře, lístky do divadla a pronájem ateliéru pro „kamarádku Ninu“, se kterou Klára trávila všechny víkendy. Nebyla hrubá, nikdy nelhala přímo; jen vždycky přesně věděla, jak se na něj podívat, aby znovu zaklapl notebook a vytáhl kartu s tichou, směšnou nadějí, že si jednou koupí alespoň malý kousek její přízně. Když v únoru 2023 přibyl v archivu zoufalý zápis Issue #6676 s otázkou „Still under active development?“, účet už byl prázdný. O týden později si Klára přišla pro poslední tašku, lehce ho políbila na tvář, pochválila mu kabát a odjela taxíkem k Nině do bytu, na jehož podlaze voněl nový olej zaplacený z grantu na šifrovanou komunikaci.

V soudní síni mezitím obhájce klade na pult tlustý svazek z Gitu a cituje závěrečný zápis v souboru README.md ze šestnáctého února 2025. Tehdy Lukas otočil klíčem v zámku, převedl celý repozitář do režimu jen pro čtení, poslal poslední uživatele k novému forku, rozloučil se lakonickým poděkováním za všechny ty ryby a jména Anthony a Dmitrij postavil hned na první řádek.

V poslední řadě si Lukas tiskne prsty k sobě a v duchu vidí Helene, jak právě teď v Landtmannu odkládá stříbrnou lžičku na podšálek bez jediného cinknutí. Helene nikdy neudělala scénu. Ženy z dobrých vídeňských domů scény nedělají — stačí jim ten ledový, naprosto zdvořilý údiv, když na rodinném nedělním obědě na okraji Vídeňského lesa někdo zmíní, že její snoubenec „dělá po nocích jakýsi program pro lidi, kteří mu ani neřeknou své jméno“. Stačila jedna tichá poznámka její matky o tom, kolik dnes stojí solidní adresa a jak vypadá muž, který si ve čtyřiceti neváží vlastního času. Helene nikdy nečetla jediný řádek zdrojového kódu, nezajímalo ji šifrování databází ani paralelní výpočty v jazyce C. Ale s chirurgickou trpělivostí své třídy mu roky vštěpovala, že zadarmo pracují jen prosťáčci, až jednoho únorového večera s úlevou zamkl starý repozitář a podepsal smlouvu v soukromé bance na Herrengasse — tak, aby si mohli dovolit letní pronájem u Attersee a aby se za něj v Döblingu už nikdo nemusel červenat.

A o dvě židle vedle něj sedí Dmitrij a dívá se do špiček svých lehce ochozených bot. Obhájce právě zmiňuje jeho práci — roky úmorného úklidu cizího kódu, rozplétání srostlého grafického rozhraní od samotného jádra, stovky tichých revizí, které nikdo neoslavoval. Soudce se na chvíli podívá do sálu, ale samozřejmě neví, že Dmitrij sedí přímo před ním. A už vůbec netuší nic o Petře.

Petra nebyla žádná osudová múza ani dáma z lepší společnosti. Nechtěla ateliér v Neubau ani vilu u jezera. Chtěla jen obyčejný, nekonečný, dusivý komfort katalogového štěstí, který stojí úplně stejně jako šampaňské na Grabenu, jen po menších, mnohem častějších splátkách. Každou neděli mu u kuchyňského stolu otvírala letáky z obchodů s nábytkem a poklepávala prstem na novou kuchyňskou linku s ostrůvkem, na sušičku, na nové plovoucí podlahy, na lepší auto na leasing a na deset dní s plnou penzí u moře, protože „kolegyně z kanclu tam jezdí každý rok“. Když v noci seděl u testů a oprav, nestála za ním s ironickým úsměvem jako Klára ani s povzdechem dobře vychované dámy jako Helene — prostě stála ve dveřích ve flanelovém županu s hrnkem čaje a unaveným, neodbytným hlasem se ptala: „A kolik ti za to vlastně dají? Zase nic?“ Chamtivost v prošívané bundě nemá žádné kouzlo, ale má váhu litinového radiátoru. Jednou v úterý Dmitrij jednoduše přestal odpovídat na hlášení chyb, vzal nudnou, dobře placenou zakázku pro místní účetní firmu a o měsíc později už společně vybírali šedé obklady do koupelny.

„Obžalovaný, máte právo posledního slova,“ přeruší ticho předseda senátu a sundá si brýle.

Anthony nevstane. Jen zvedne pohled k vysokému oknu, za nímž se nad střechami Josefstadtu pomalu rozpouští ranní mlha. V kapse kabátu cítí tvrdý roh staré účtenky z květinářství, kterou už dva roky nedokáže vyhodit. Ví, že stačí říct pár vět — popsat tenhle malý vídeňský trojúhelník, ve kterém se svobodný software rozpustil na nájem pro dvě zamilované ženy v sedmém obvodu, na dobrý vkus z Döblingu a na novou kuchyňskou linku na předměstí. Zapisovatelka by zrychlila, soudce by se narovnal a celá ta prázdná digitální kauza by konečně dostala lidskou tvář.

Anthony se ale jen krátce ohlédne do zadní řady. Vidí Lukase, jak sklopí oči ke svému drahému, čerstvě vyžehlenému plášti, a vedle něj Dmitrije, jak si nepřítomně mne klouby prstů. Všichni tři vědí, že o tomhle se před soudem nemluví.

„Nemám co dodat,“ řekne Anthony tak potichu, že zářivka nad jeho hlavou na zlomek vteřiny vyhraje.

Senát se vrací z porady s bezchybným středoevropským alibi: řízení se na neurčito přerušuje kvůli předběžné otázce Soudnímu dvoru v Lucemburku, zda přepnutí dobrovolnického repozitáře do režimu jen pro čtení představuje přeshraniční odepření služby. Úřední desky se znovu svazují tkanicí a v archivu zůstává jen otisk 7EB3 39FE 8817 47E7 01B7 D472 EBE3 6E66 A842 9B99.

Přesně v tu chvíli se na Ringstraße otevírají těžké dveře Café Landtmann. Na mokrý chodník vycházejí tři ženy, zaplatí každá přesně to svoje a na rohu se s krátkým, téměř věcným pokývnutím rozcházejí do tří různých Vídní. Klára si zastrčí ruce do kapes a rychlým krokem míří nahoru k Neubau za Ninou, Helene si přes ruku přehodí hedvábnou šálu a klidně vykročí směrem ke Kohlmarktu a Petra si přidrží kabelku s letákem z hobbymarketu a lehce popoběhne, aby stihla tramvaj linky D. Před žádný soud nikdy nepůjdou. Není k tomu nejmenší důvod — všechno, co si kdy vzaly, jim přece ti tři dali naprosto dobrovolně.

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
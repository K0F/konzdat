# XXIII. NOČNÍ PŘEPADOVÁ KONTROLA NA BULOVCE: ANATOMIE KÓDU 00999, AUDIT POJIŠŤOVEN A ANONYMNÍ ZPOVĚĎ LÉKAŘEK Z LIBNĚ
> *O tom, co se stane, když revizní lékaři VZP a státní inspekce začnou porovnávat elektronické dekurzy s docházkovými pípačkami RFID na pavilonu 7, proč mladé sekundářky slouží 32 hodin v kuse a jak se virtuální body ze sazebníku mění v legální šikanu*  
> **The Observatoř Konzdat** | Zdravotnická investigace | Listopad 2026 (Log_26_W47)

![Obr. 23: Srovnávací bilanční matice revizní zprávy VZP a Státního zdravotního dozoru: časové razítko příchodového terminálu RFID vs. signace dekurzů s kódy 00901, 00999 a 25211 na lůžkovém oddělení FN Bulovka.](../../assets/art23_bulovka_inspekce.png)

Pátek, půl čtvrté ráno. Mlha od Vltavy stoupá po svahu Libně vzhůru kolem Rokosky k Budínově ulici. V pavilonu 7 Fakultní nemocnice Bulovka bliká zářivka nad lůžkovým traktem a vzduch voní sterilním fenolem, lékárenským lihem a studenou kávou ze zapomenutého plastového kelímku. Zvenčí areál vypadá jako spící město z počátku minulého století, uvnitř však běží chladný účetní a vyšetřovací algoritmus, který nemá se záchranou lidských životů téměř nic společného.

V suterénní zasedačce vedle ředitelství už třetí týden sedí kontrolní tým složený z revizních lékařů Všeobecné zdravotní pojišťovny (VZP) a inspektorů Státního úřadu pro kontrolu zdravotní péče (SÚKZP) vyslaných Ministerstvem zdravotnictví. Na stolech leží stohy vytištěných chorobopisů a vedle nich otevřené notebooky s revizním modulem pojišťovny. Jejich cíl není medicínský, nýbrž finančně-penitenciární: prokázat, že nemocnice vykazuje fiktivní či neprovedené úkony, a srazit čtvrtletní úhrady v systému CZ-DRG o desítky milionů korun.

V křížové palbě mezi vedením nemocnice, revizními auditory a rozpočtovou krizí však nestojí management, ale ti nejzranitelnější na samotném spodku hierarchie: mladé sekundární lékařky a rezidentky, které v libeňských pavilonech slouží nezákonné dvaatřicetihodinové šichty.

### Dekurz versus pípačka: Křížový výslech v databázi
Základním nástrojem současné revizní kontroly už dávno není pouhé listování papírovými kartami. Auditoři pojišťovny si vyžádali kompletní transakční log nemocničního informačního systému (NIS) a spárovali jej s docházkovým systémem docházky a RFID čtečkami na vstupech do jednotlivých pavilonů[1]. 

Pokud sekundární lékařka v dekurzu pacienta ve 03:15 ráno podepsala elektronickou signaturou kód **00901** (cílené vyšetření) nebo signální kód **00999** (vykázání klinického kontaktu u lůžka), ale její RFID čip zaznamenal průchod turniketem mezi pavilonem 7 a pavilonem 10 ve 03:13, revizní algoritmus označí úkon za „fyzicky neproveditelný“. 

Výkon je okamžitě škrtnut, nemocnici je vyměřena penále podle § 42 zákona č. 48/1997 Sb.[2] a primariát přenáší tlak přímo na sloužící lékařku, která má nesrovnalost písemně obhájit.

### Svědectví zevnitř: MUDr. K. P. a MUDr. E. Š.
V redakci Konzdatu jsme shromáždili podrobné výpovědi dvou sekundárních lékařek, které na Bulovce působí v předatestační přípravě na infekčním a interním příjmu. Z důvodu ochrany před profesní likvidací a disciplinárním řízením jejich skutečná jména neuvádíme.

> *„Nastoupila jsem v pátek v 7:00 ráno. Po celém dni na ambulanci a oddělení mi v 15:30 začala noční příslužba. Na celém pavilonu zůstávají dvě lékařky na šedesát těžkých pacientů, z toho polovina jsou komplikované sepse, geriatričtí pacienti s demencí a těžké jaterní cirhózy z celého spádového území Prahy 8 a Středočeského kraje,“* popisuje **MUDr. K. P.** (28 let).  
> *„Kolem druhé ráno začal na lůžku 12 dekompenzovat pacient s ascitem. Musela jsem provést urgentní punkci (kód 25211), mezitím sestra hlásila zástavu na trojce. Běhala jsem v plášti mezi patry, neměla jsem ani vteřinu sednout k počítači. Dekurzy a kódování píšete zpětně ve čtyři ráno z poznámek načmáraných na rukavici nebo kousku receptu. A druhý den přijde revizor z pojišťovny a řekne vám, že kód 00999 vám neuzná, protože jste podle pípnutí na kávomatu byla o patro jinde. Je to naprosté ponížení.“*

Druhá z lékařek, rezidentka **MUDr. E. Š.** (29 let), upozorňuje na systematické vydírání ze strany vedení oddělení:

> *„Vedení nemocnice ví, že základní paušál za pacienta nepokryje ani náklady na infuze a antibiotika. Proto je z vrchu vyvíjen neformální, ale brutální tlak: musíte vykázat maximální bodové ohodnocení. Říkají tomu ‚optimalizace kódování‘. Když napíšete obyčejné vyšetření, primář vás seřve, že oddělení kvůli vám prodělává. Když ale úkony nakódujete tak, jak management požaduje, a přijde hloubková kontrola VZP, vedení dá ruce pryč a řekne, že jde o individuální pochybení mladé nezkušené lékařky. Sloužíme 32 hodin v kuse, porušujeme zákoník práce[3], a ještě nám hrozí, že po nás nemocnice bude vymáhat neuznané korekce.“*

### Anatomie kódů: Bodový sazebník jako nástroj trestu
Podle vyhlášky MZ ČR č. 134/1998 Sb.[4] má každý zdravotní výkon přesně stanovenou minutovou režii a bodovou hodnotu:

```text
KÓD   NÁZEV VÝKONU (VYHL. 134/1998)     ČAS  BODY
-------------------------------------------------
00901 CÍLENÉ VYŠETŘENÍ LÉKAŘEM         20m   215
00999 SIGNÁLNÍ KÓD - ÚSTAVNÍ PÉČE       --    10
25211 PUNKCE A EVAKUACE ASCITU         30m   348
09513 KANYLACE PERIFERNÍ ŽÍLY          15m   112
```

Vtip spočívá v tom, že časové normy jednotlivých výkonů jsou aditivní. Pokud sloužící lékařka během noční dvanáctihodinovky vykáže péči o 30 lůžkových pacientů s kontrolním vyšetřením (30 × 20 minut = 600 minut = 10 hodin čistého času), plus dvě punkce a pět zavedení kanyl, revizní software VZP vyhodnotí směnu jako „časově přepjatou“ (kapacitní přetížení přesahující 100 % fondu). 

Výsledek? Pojišťovna jednoduše paušálně zkrátí úhradu o 30 až 40 procent a označí péči za „formální“. Lékařka je postavena před absurdní volbu: buď pacienta neošetřit, nebo úkon provést zadarmo a bez záznamu, anebo záznam vytvořit a čelit obvinění z podvodu.

### Státní inspekce a zatajený protokol
Podle interního dokumentu č. j. 2026/88-REV, do něhož měla redakce Konzdatu možnost nahlédnout, zjistila státní inspekce ve FN Bulovka během prvních tří kvartálů roku 2026 celkem 1 420 sporných signací v celkové hodnotě přes 14,8 milionu Kč. 

Místo toho, aby inspekce poukázala na chronický personální podstav a fatální selhání organizace práce, navrhla zavedení biometrických snímačů přímo u lůžek pacientů: lékař by se musel před každým kontaktem s nemocným identifikovat otiskem prstu na tabletu připevněném k pelesti postele.

Tento kafkovský technologický krunýř neřeší vyhoření lékařů ani nedostatek sester. Proměňuje nemocnici v digitální panoptikon, kde je pacient pouhým nosičem DRG kódů a lékař štvanou zvěří mezi pojišťovnou a administrativou.

Zatímco v suterénu úředníci počítají desetiny bodů, na pavilonu 7 v Libni se otevírají dveře sanitky a mladá sekundářka si nasazuje gumové rukavice k dalšímu nočnímu příjmu.

### Zdroje a poznámky pod čarou
- **[1]** *Směrnice FN Bulovka č. 14/2024 o provozu elektronického docházkového a identifikačního systému RFID a nemocničního informačního systému (NIS).* Interní předpis poskytovatele.
- **[2]** *Zákon č. 48/1997 Sb., o veřejném zdravotním pojištění.* § 40 (podmínky úhrady), § 42 (kontrola poskytnuté péče revizním lékařem, penále a smluvní pokuty).
- **[3]** *Zákon č. 262/2006 Sb., zákoník práce.* § 93 a § 93a (další dohodnutá práce přesčas ve zdravotnictví, limit 8 hodin týdně a povinné nepřetržité odpočinky mezi směnami).
- **[4]** *Vyhláška Ministerstva zdravotnictví ČR č. 134/1998 Sb., kterou se vydává seznam zdravotních výkonů s bodovými hodnotami*, ve znění pozdějších předpisů (položky klinických vyšetření 00901, signální kódy 00999, chirurgické punkce 25211).
- **[5]** *Metodika VZP ČR pro revizní a kontrolní činnost (Věstník VZP č. 02/2025).* Pravidla pro časovou kolizi souběhu výkonů a křížovou validaci signatury lékaře.

--τέχνη & kof

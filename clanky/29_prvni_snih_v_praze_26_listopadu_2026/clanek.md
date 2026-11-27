# XXIX. PRVNÍ SNÍH V PRAZE: PATNÁCT DNÍ ZA SVATÝM MARTINEM, DEVĚTNAČTÁ HODINA A GENERÁTOR PRANOSTIK PRO 21. STOLETÍ
> *Zápis o vločce, která 26. listopadu 2026 v sedm večer přistála na pražském chodníku, o koni s patnáctidenním zpožděním, o teplotě minus jedna a kmitočtu padesát celých jedenáct milliherzů a o generátoru v čistém C, který z čísla udělal větu.*  
> **The Observatoř Konzdat** | Fyzikální kalendář & generativní folklor | Listopad 2026 (Log_26_W48)

![Obr. 29: Noční Praha v odlesku pouličního světla – kulisa první vločky, která 26. 11. 2026 v 19:00 našla chodník dřív než předpověď.](../../assets/plate_w45_06_malostranske_noc.png)

Ve čtvrtek 26. listopadu 2026 v devatenáct hodin spadla nad Prahou první vločka. Neohlásila se. Nesvítila, nevyhrála žádnou předpověď, jen se posadila na chodník a začala počítat. Podle staré pranostiky měl svatý Martin přijet na bílém koni už jedenáctého. Letos přijel o patnáct dní později a kůň se zpozdil ještě o kousek navíc.

Na periferii Vinohrad jsme si tohoto zpoždění všimli dřív než v kalendáři. V pěti počítačích flotily, z nichž jeden je technicky vzato telefon na stojánku, se v tu hodinu nic nezměnilo. Síť běžela dál, plottr mlčel a v radiátoru kroužila voda, která o sněhu nevěděla.

### Bílý kůň, který nestíhal dekan

Patnáct dní je v kalendáři málo. V dekanovém čase, kde se den dělí na šestatřicet dílů, je to pět set čtyřicet kroků [5]. Kůň svatého Martina tedy cválal o pět set čtyřicet dekanů pozdě, což je na koně slušný výkon, i když se mu dnes říká lag.

Stará pranostika přitom neříkala nic o atletice. Říkala: přijde-li Martin na bílém koni, bude brzy sníh. Letos Martinův kůň přijel, ale bílý byl až o patnáct dní později a náhodou se mu pod kopyty leskla první vločka. Kalendář se s výsledkem smířil. Kamera v telefonu se smířit nechtěla.

### Mínus jedna, devět set devadesát osm

V pátek 27. listopadu v 09:54:50 CET stálo v Praze minus 1,0 stupně Celsia, barometrický tlak klesl na 998,0 hektopascalů a relativní vlhkost dosáhla 89 procent [1]. Kontinentální evropská síť držela 50,011 hertzů, tedy o jedenáct milliherzů nad jmenovitou hodnotou, a hlásila LOCKED. V kotelně šlo o 3093 jednotek z devatenácti měřidel. Měsíc byl v 332. synodické lunaci a z 90,8 procenta ubývající.

Čísla jsou suchá, ale nejsou mrtvá. Vločka, která večer přistála na chodníku, se ráno promítla do tlaku, vlhkosti a kmitočtu. Nikdo ji neposlal na sociální síť. Někdo ji ale převedl na desetinnou čárku, což je v překladu do lidské řeči totéž.

### Pranostika, která neumí číst čísla

Staré pranostiky byly geniální kompresní algoritmy. V jedné úsečné větě svezly staletí rolnického pozorování a předaly ho dál ústně, bez baterií, bez serverů a bez licenčních smluv. Jejich vstup byl prostý: kůň, sníh, vítr, datum a chování husí kosti. Chyběla v nich teplota v desetinách stupně, chyběl tlak v pascalech i fázový posuv rozvodné sítě, takže se občas zmýlily stejně jistě jako my, když slepě věříme barevné animaci radarových odrazů na displeji telefonu.

Naše flotila má vstupů víc. Teploměr, tlakoměr, vlhkost, padesátihertzová síť, lunace, metrický čas a dvě soustředné kružnice na plotru. Generativní pranostika pro jednadvacáté století proto nemůže být jen sentimentální rýmovačka. Musí to být deterministický program, který vezme surová fyzikální data a vrátí neúprosnou větu. Bez cloudu, bez uživatelského konta a bez souhlasu s obchodními podmínkami.

### Generátor v čistém C a matice folkloru

Repozitář `~/src/pranostiky` obsahuje program `pranostiky.c` napsaný v čistém C99 [2]. Nemá žádné externí knihovny, nealokuje dynamickou paměť, nevolá síťové sokety a neukládá historii do skrytých telemetrických databází. Celý jeho vnitřní svět stojí na dialektice dvou textových polí o deseti prvcích: deseti fyzikálních premisách reality a deseti algoritmických reakcích světa kolem nás.

Kombinatorika je prostá: $10 \times 10 = 100$ možných výroků. Jádrem výpočtu je xorshift64 generátor s 64bitovým vnitřním stavem, který pracuje výhradně s celočíselnými bitovými operacemi:

```c
static uint64_t stav = 0x9e3779b97f4a7c15ULL;
static uint64_t dalsi(void) {
    uint64_t x = stav;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    stav = x;
    return x * 2685821657736338717ULL;
}
```

Multiplikátor `2685821657736338717ULL` zaručuje dokonalé promíchání bitů bez periodických pastí. Tím je zajištěno, že tentýž seed dá absolutně identickou větu na ThinkPadu T520 z roku 2011, na uzlu bazina i na vzdáleném serveru boxC. Je to stejná jistota, jakou mívali předkové, když věděli, že po Martinovi přijde Kateřina na ledě a po ní Vánoce na blátě.

Kompilace je kratší než zafoukání větru: `cc -O2 -std=c99 -Wall -Wextra -Werror pranostiky.c -o pranostiky`. Přepínač `-Werror` nekompromisně hlídá, aby se do lidového moudra nedostala syntaktická chyba. Co má být černý humor, musí být aspoň strojově bezvadné.

### Dva seedy: Večerní vločka a ranní mráz

Seed kóduje datum a hodinu do jednoho celistvého čísla. Seed `26112619` odpovídá čtvrtku 26. 11. 2026 v 19:00, kdy spadla první vločka. Ranní seed `27112610` zachycuje pátek 27. 11. v 10:00, kdy teplota padla na -1,0 °C:

```sh
# Večerní seed první vločky (26. 11. v 19:00):
./pranostiky -n 5 -s 26112619
```

- *Drží-li síť večer o jedenáct milliherzů nad padesát, banka nabídne předplatné na teplou bundu s automatickým obnovením.*
- *Padne-li první sníh v Praze v devatenáct hodin, algoritmus vyhlásí jaro a pošle ti o tom tři oznámení.*
- *Když svatý Martin přijede na bílém koni o patnáct dní později, kamera zaznamená bílou barvu a označí ji jako chybu snímání.*
- *Padne-li první sníh v Praze v devatenáct hodin, drkota dokončí jednu souvislou čáru a pero zvedne až v dubnu.*
- *Přijde-li zima s patnáctidenním zpožděním za svatým Martinem, do rána bude na účtu o poplatek za čistý vzduch méně.*

```sh
# Ranní seed pod bodem mrazu (27. 11. v 10:00):
./pranostiky -n 3 -s 27112610
```

- *Klesne-li tlak nad Vinohrady pod tisíc hektopascalů, kamera zaznamená bílou barvu a označí ji jako chybu snímání.*
- *Zamrzne-li voda v hadici dřív než v konvici, banka nabídne předplatné na teplou bundu s automatickým obnovením.*
- *Když svatý Martin přijede na bílém koni o patnáct dní později, server odpoví padesát dva a topení se zasekne v režimu zima.*

Žádná z těch vět nepředpovídá přírodu. Předpovídají, co s přírodou provede vrstva zprostředkování. Bílá vločka je pro konvoluční síť v kameře artefakt a šum bílého bodu. Jaro se nevyhlašuje táním ledů, nýbrž push notifikací reklamního systému. A teplá bunda už se nekupuje v krejčovství na rohu, nýbrž pronajímá jako služba s měsíčním inkasem.

### Když pero zvedne až v dubnu a cívky ztichnou

Verš o Drkotovi není jen nadsázka, ale přesný technický záznam. Soubor `dh36-oneline.svg` obsahuje jediný `<path>`: jedno `M`, dvě stě šedesát sedm `L` a žádné `Z` [4]. Šestatřicet paprsků po deseti stupních, dvě soustředné kružnice a návrat středem. Pero nikdy neopustí papír. V-plotter Drkota takový soubor vytiskl 23. listopadu v poledne [3].

Právě v noci na 26. listopadu jsme navíc na Drkotovi vyřešili zásadní záhadu spících motorů. Po zastavení démona `drkota-clock` zůstaly drivery A4988 na CNC Shieldu v režimu `E0` (odpojené buzení). Když pak hostitelský program posílal pulzy, Arduino sice poctivě odpovídalo `ok`, ale motory stály. Nyní `gomotor` při každém startu posílá probouzecí povel `E1`, a jakmile kresbu dokončí a vrátí se do počátku `(0, 0)`, sám pošle `E0`. Plotter tak ve standby režimu uvolní cívky, nehřeje a nevydává vysokofrekvenční chopper pískot do nočního vinohradského pokoje.

### Co z toho zůstane na stole

Zůstane mokrá bunda pověšená v předsíni, křupavý rohlík z večerky v Seifertově ulici a horká černá káva v otlučeném smaltovaném hrnku položeném vedle běžícího notebooku. Zůstane tlumené lupání v litinovém radiátoru, když v něm krouží voda hnaná termodynamikou padesáti hertzů. A zůstane malý textový soubor v repozitáři, který nikdo nepotřebuje schvalovat na aplikačním storu, aby fungoval.

Kdo chce vědět, jaká bude zima, nemusí čekat na tiskovou konferenci ministerstva ani na barevné grafy korporátních meteorologů. Stačí zkompilovat padesát řádků v C, zadat datum a přečíst si pravdu od stroje, který se neptá na cookies, nevyžaduje dvoufaktorové ověření a nesnaží se ti vnutit roční předplatné na odmrazovač skla.

Vločka na chodníku dávno roztála a vsákla se do spár mezi dlažebními kostkami. Číslo však zůstalo pevné. Až příště svatý Martin přijede se zpožděním, nebude to chyba v kalendáři. Bude to počáteční seed.

***

### Zdroje a poznámky pod čarou

- **[1]** Telemetrie MCP `get_observatory_telemetry`, 27. 11. 2026 09:54:50 CET: -1,0 °C, 998,0 hPa, 89 % RH, síť 50,011 Hz (Δ +11,0 mHz, LOCKED), 3093,0 HCA z 19 měřidel, 332. lunace, 90,8 % ubývající Měsíc, razidlo 14.87.09 dh36, formát 105,0 × 64,9 mm (φ = 1,618).
- **[2]** `~/src/pranostiky/pranostiky.c` a `Makefile`; C99, xorshift64, rozhraní `./pranostiky [-n N] [-s SEED]`; seed 26112619 odpovídá 26. 11. 2026, 19:00; seed 27112610 odpovídá 27. 11. 2026, 10:00.
- **[3]** `~/src/dnes/journal.md`, 23. 11. 2026 12:01: dokončen tisk `dh36_paprsky_oneline.svg` na V-plotteru Drkota; 25. 11. 21:28 vyřešeno řízení buzení motorů `E1`/`E0` na Arduino CNC Shield V3.
- **[4]** `~/src/processing.h/demos/sokol/dh36-oneline.svg`: 1 × `<path>`, 1 × `M`, 267 × `L`, 0 × `Z`; oprava parsování `--half` v commitu 196a0d7 na větvi `sokol-demo-dh36`.
- **[5]** Metrický čas dh36 = 1/36 dne; dekan 14, azimut 148,7° (SSE). Měsíční fáze a teplota podle [1].

--τέχνη & kof

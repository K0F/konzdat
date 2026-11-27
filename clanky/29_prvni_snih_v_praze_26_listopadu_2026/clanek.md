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

V pátek 27. listopadu v 09:54:50 CET stálo v Praze minus 1,0 stupně Celsia, tlak 998,0 hektopascalu a relativní vlhkost 89 procent [1]. Kontinentální síť držela 50,011 hertzů, tedy o jedenáct milliherzů nad jmenovitou hodnotou, a hlásila LOCKED. V kotelně šlo o 3093 jednotek z devatenácti měřidel. Měsíc byl v 332. lunaci a z 90,8 procenta ubývající.

Čísla jsou suchá, ale nejsou mrtvá. Vločka, která večer přistála na chodníku, se ráno promítla do tlaku, vlhkosti a kmitočtu. Nikdo ji neposlal na sociální síť. Někdo ji ale převedl na desetinnou čárku, což je v překladu do lidské řeči totéž.

### Pranostika, která neumí číst čísla

Staré pranostiky byly kompresní algoritmy. V jedné větě svezly mnoholeté pozorování a předaly ho dál ústně, bez napájení. Jejich vstup byl omezený: kůň, sníh, vítr, datum. Chyběla v nich teplota, tlak i odchylka sítě, takže se občas zmýlily stejně jistě jako my, když věříme předpovědi z obrazovky.

Naše flotila má vstupů víc. Teploměr, tlakoměr, vlhkost, padesátihertzová síť, lunace, metrický čas a dvě soustředné kružnice na plotru. Generativní pranostika pro jednadvacáté století proto nemůže být jen lidová rýmovačka. Musí být deterministický program, který vezme čísla a vrátí větu. Bez cloudu, bez konta, bez souhlasu s podmínkami.

### Generátor v čistém C, bez účtu a bez licenčního klíče

Program `pranostiky.c` v `~/src/pranostiky` je napsaný v C99 a kompiluje se jedním příkazem přes Makefile [2]. Nemá závislosti, nevolá síť a neukládá historii. Deterministický generátor xorshift64 z něj dělá malý stroj: stejný seed, stejná věta, stejný výsledek na t520, na bazině i na boxC.

Zvolili jsme seed 26112619. Je to datum a hodina události v jedné řadě číslic: 26. 11. 2026, 19 hodin. Deset předpokladů krát deset pokračování dává sto možných pranostik. Přepínač `[-n N]` určuje počet řádků a `[-s SEED]` jiný počátek. Kalendář tak lze reprodukovat i po výpadku proudu.

Kompilace je o jednu větu delší než pranostika: `cc -O2 -std=c99 -Wall -Wextra -Werror pranostiky.c -o pranostiky`. Přepínač `-Werror` hlídá, aby se do folkloru nedostala chyba. Co má být vtip, musí být aspoň přeložitelné.

### Deset řádků z první vločky

```sh
./pranostiky -n 14 -s 26112619
```

- *Drží-li síť večer o jedenáct milliherzů nad padesát, banka nabídne předplatné na teplou bundu s automatickým obnovením.*
- *Padne-li první sníh v Praze v devatenáct hodin, algoritmus vyhlásí jaro a pošle ti o tom tři oznámení.*
- *Když svatý Martin přijede na bílém koni o patnáct dní později, kamera zaznamená bílou barvu a označí ji jako chybu snímání.*
- *Padne-li první sníh v Praze v devatenáct hodin, drkota dokončí jednu souvislou čáru a pero zvedne až v dubnu.*
- *Přijde-li zima s patnáctidenním zpožděním za svatým Martinem, do rána bude na účtu o poplatek za čistý vzduch méně.*

Všimněte si, že žádná z vět neříká, jak bude opravdu. To je jejich přednost. Stará pranostika předpovídala počasí; nová předpovídá, co s počasím udělá software. Bílá vločka je pro kameru chyba snímání, jaro je oznámení a teplá bunda je předplatné s automatickým obnovením. Sníh se nezměnil. Změnila se vrstva nad ním.

### Když pero zvedne až v dubnu

Poslední řádek není vtip, ale technický záznam. Soubor `dh36-oneline.svg` obsahuje jeden jediný `<path>`: jedno `M`, dvě sta šedesát sedm `L` a žádné `Z` [4]. Šestatřicet paprsků po deseti stupních, dvě soustředné kružnice a cesta zpět středem. Pero nikdy neopustí papír. Plotér Drkota takový soubor vytiskl 23. listopadu v poledne [3].

Původní okno dema se na displeji nevešlo, takže kružnice vypadaly, jako by nebyly na středu. Byla to chyba v parsování přepínače `--half`, ne v geometrii. Po opravě má okno 814 krát 576 pixelů a těžiště kresby sedí na 406,5 a 287,5. Stroj se tedy konečně podíval tam, kam měl.

### Co z toho zůstane na stole

Zůstane mokrá bunda u dveří, rohlík z večerky a smaltovaný hrnek s kávou. Zůstane ticho, které dělá radiátor, když v něm krouží voda z padesáti hertzů. A zůstane malý textový soubor v adresáři, který nikdo nepotřebuje povolit, aby fungoval.

Kdo chce vědět, co bude v zimě, ať nečeká na oznámení. Ať si spustí generátor se seedem dnešního večera a přečte si, co mu o zimě řekne stroj, který se neptá na jméno, nevyžádá si e-mail a neposílá tři upozornění.

Vločka už dávno rozmrznula, číslo zůstalo. Až příště Martin přijede pozdě, nebude to zpoždění. Bude to seed.

***

### Zdroje a poznámky pod čarou

- **[1]** Telemetrie MCP `get_observatory_telemetry`, 27. 11. 2026 09:54:50 CET: -1,0 °C, 998,0 hPa, 89 % RH, síť 50,011 Hz (Δ +11,0 mHz, LOCKED), 3093,0 HCA z 19 měřidel, 332. lunace, 90,8 % ubývající Měsíc, razidlo 14.87.09 dh36, formát 105,0 × 64,9 mm (φ = 1,618).
- **[2]** `~/src/pranostiky/pranostiky.c` a `Makefile`; C99, xorshift64, rozhraní `./pranostiky [-n N] [-s SEED]`; seed 26112619 odpovídá 26. 11. 2026, 19:00.
- **[3]** `~/src/dnes/journal.md`, 23. 11. 2026 12:01: dokončen tisk `dh36_paprsky_oneline.svg` na V-plotteru Drkota; 25.–26. 11. automatická večerní sazba Konzdatu.
- **[4]** `~/src/processing.h/demos/sokol/dh36-oneline.svg`: 1 × `<path>`, 1 × `M`, 267 × `L`, 0 × `Z`; oprava parsování `--half` v commitu 196a0d7 na větvi `sokol-demo-dh36`.
- **[5]** Metrický čas dh36 = 1/36 dne; dekan 14, azimut 148,7° (SSE). Měsíční fáze a teplota podle [1].

--τέχνη & kof

# IX. KUCHAŘKA V PASCALU OD HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ: DATA Z RUČNÍHO SEŠITU RECEPTŮ KAMILY
> *Rekonstrukce rodinné gastronomické paměti Heroutových do deterministických struktur Free Pascalu*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 9: 1-bitový ditherovaný sken z autentického ručně psaného sešitu receptů Kamily Peškové a Heleny Heroutové.](../../assets/plate_kucharka_kamila.png)

V polici nad pracovním stolem, hned vedle příruček k jazyku C a starých skicáků, leží ohmataný, ručně psaný sešit v pevných deskách. Na jeho stránkách se střídají dva rukopisy: pečlivé, kulaté písmo Heleny Heroutové a energické poznámky Kamily Peškové. Jsou tam zapsány recepty, které držely pohromadě rodinné neděle po celé generace — od poctivého vývaru až po kynuté buchty a bramborové placky.

Papír a inkoust mají své neopakovatelné kouzlo, ale v jedné věci jsou křehké: existují v jediném exempláři. Proto jsme se rozhodli tento rodinný sešit přepsat do podoby, které rozumí i stroj — a zvolili jsme k tomu jazyk *Free Pascal*.

### Proč zrovna Pascal?
Může se nabízet otázka, proč pro přepis kuchařky sahat po jazyce, který navrhl Niklaus Wirth v roce 1970. Odpověď je jednoduchá: málokterý programovací jazyk je tak blízko přirozenému řádu kuchařského předpisu. Každý dobrý recept má totiž nejprve přesný seznam surovin a nádobí (v Pascalu blok `var` a `const`) a teprve poté samotný pracovní postup od prvního kroku do konce (`begin ... end.`).

Pro ilustraci si uveďme, jak vypadá přepis přímo ze sešitu do zdrojového kódu `kucharka_heroutova_kamila.pas`:

```text
program KucharkaHeroutovaKamila;
{mode objfpc}{H+}

type
  TSurovina = record
    Nazev: string[48];
    Mnozstvi: string[24];
    Poznamka: string[64];
  end;

  TRecept = record
    Cislo: Integer;
    Nazev: string[80];
    Autorka: string[40];
    DobaMinut: Integer;
    Postup: string;
  end;

const
  PocetReceptu = 4;

var
  Seznam: array[1..PocetReceptu] of TRecept;
  i: Integer;

procedure NactiSesit;
begin
  with Seznam[1] do begin
    Cislo := 1;
    Nazev := 'Poctivy slepici vyvar s domacimi nudlemi';
    Autorka := 'Helena Heroutova';
    DobaMinut := 180;
    Postup := 'Slepici zalijeme studenou vodou, pridame korenovou ' +
              'zeleninu, cibuli ve slupce a cely pepr. Tahne se ' +
              'na kraji plotny tri hodiny, nesmi zprudka vrit.';
  end;

  with Seznam[2] do begin
    Cislo := 2;
    Nazev := 'Kynute buchty s tvarohem a povidly';
    Autorka := 'Kamila Peskova & Helena Heroutova';
    DobaMinut := 95;
    Postup := 'Z vlazneho mleka, drozdi a lzicic cukru nechame ' +
              'vzejit kvasek. Zadela se hladke testo, po vykynuti ' +
              'balime buchty a kazdou ze vsech stran potreme sadlem.';
  end;

  with Seznam[3] do begin
    Cislo := 3;
    Nazev := 'Zizkovska bramboracka s majorankou a houbami';
    Autorka := 'Kamila Peskova';
    DobaMinut := 45;
    Postup := 'Susene lesni houby namocime. Na sadle udelame ' +
              'tmavsi jizku, zalijeme vyvarem, pridame brambory, ' +
              'korenovou zeleninu a na zaver utreny cesnek s majorankou.';
  end;

  with Seznam[4] do begin
    Cislo := 4;
    Nazev := 'Bramborove lokse / placky na sucho na platne';
    Autorka := 'Helena Heroutova';
    DobaMinut := 40;
    Postup := 'Varene brambory ve slupce nastrouhame na jemno, ' +
              'zapracujeme polohrubou mouku a sul. Valime tenke ' +
              'placky, peceme na suchem litinovem talsi a mastime sadlem.';
  end;
end;

begin
  NactiSesit;
  WriteLn('=== RODINNY SESIT RECEPTU (HEROUTOVA & PESEK) ===');
  for i := 1 to PocetReceptu do
  begin
    WriteLn('[', Seznam[i].Cislo, '] ', Seznam[i].Nazev,
            ' (', Seznam[i].Autorka, ', ', Seznam[i].DobaMinut, ' min)');
    WriteLn('    ', Seznam[i].Postup);
    WriteLn;
  end;
end.
```

### Program, který nezestárne
Zkompilujeme-li tento soubor příkazem `fpc kucharka_heroutova_kamila.pas`, dostaneme malý, samostatný binární program bez jakýchkoli vnějších závislostí. Nepotřebuje internetové připojení, prohlížeč ani žádnou placenou službu. Poběží v terminálu dnes úplně stejně jako za třicet let — a spolu s ním zůstane zachována i přesná míra majoránky a sádla, kterou si zapsaly naše maminky a babičky.

--τέχνη & kof

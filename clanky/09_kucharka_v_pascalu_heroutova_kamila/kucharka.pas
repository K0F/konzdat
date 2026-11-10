program KucharkaHelenyAKamilyHeroutove;
{$codepage UTF8}
{=============================================================================}
{  KUCHAŘKA HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ // REKONSTRUKCE V PASCALU               }
{  Včetně modulu: VAŘENÍ PODLE SUROVIN (Doporučení dle špajzu a lednice)      }
{  Původní koncept: Ing. Helena Heroutová (Software-salon ALTÁN, Praha 6)     }
{  Kulinářská data: Rodinný sešit Kamily Peškové & Databáze JÍDLA (1998-2021)}
{=============================================================================}

uses cwstring, crt, sysutils;

const
  MAX_RECEPTY = 8;
  MAX_JIDLA = 24;
  MAX_INGR = 10;

type
  TTypJidla = (DruhObed, DruhVecere, DruhOslava, DruhVse);

  TRecept = record
    Nazev: string;
    Kategorie: string;
    DobaPripravy: integer; { v minutách }
    PocetSurovin: integer;
    Suroviny: array[1..MAX_INGR] of string;
    Postup: string;
    TajemstviKamily: string;
  end;

  TJidloZaznam = record
    Nazev: string;
    Typ: TTypJidla;
    PosledneVareno: string;
    PocetVareni: integer;
    PocetTagu: integer;
    Tagy: array[1..MAX_INGR] of string;
  end;

var
  KnihaReceptu: array[1..MAX_RECEPTY] of TRecept;
  DatabazeJidel: array[1..MAX_JIDLA] of TJidloZaznam;
  Volba: char;
  i, j: integer;

{ Odstranění diakritiky a převod na malá písmena pro robustní vyhledávání }
function Normalizuj(s: string): string;
var
  k: integer;
  res, c: string;
begin
  res := '';
  k := 1;
  while k <= length(s) do
  begin
    { Základní ASCII převod na malá }
    if (s[k] >= 'A') and (s[k] <= 'Z') then
      res := res + chr(ord(s[k]) + 32)
    else if ord(s[k]) < 128 then
      res := res + s[k]
    else
    begin
      { UTF-8 2-bajtové znaky pro českou diakritiku }
      if k < length(s) then
      begin
        c := copy(s, k, 2);
        if (c = 'á') or (c = 'Á') then res := res + 'a'
        else if (c = 'č') or (c = 'Č') then res := res + 'c'
        else if (c = 'ď') or (c = 'Ď') then res := res + 'd'
        else if (c = 'é') or (c = 'É') or (c = 'ě') or (c = 'Ě') then res := res + 'e'
        else if (c = 'í') or (c = 'Í') then res := res + 'i'
        else if (c = 'ň') or (c = 'Ň') then res := res + 'n'
        else if (c = 'ó') or (c = 'Ó') then res := res + 'o'
        else if (c = 'ř') or (c = 'Ř') then res := res + 'r'
        else if (c = 'š') or (c = 'Š') then res := res + 's'
        else if (c = 'ť') or (c = 'Ť') then res := res + 't'
        else if (c = 'ú') or (c = 'Ú') or (c = 'ů') or (c = 'Ů') then res := res + 'u'
        else if (c = 'ý') or (c = 'Ý') then res := res + 'y'
        else if (c = 'ž') or (c = 'Ž') then res := res + 'z'
        else res := res + c;
        inc(k);
      end;
    end;
    inc(k);
  end;
  Normalizuj := res;
end;

{ Otestuje, zda řetězec obsahuje zadanou surovinu }
function Obsahuje(Kde, Co: string): boolean;
begin
  Obsahuje := pos(Normalizuj(Co), Normalizuj(Kde)) > 0;
end;

procedure InicializujData;
begin
  { --- 1. Plné recepty z ručního sešitu Kamily Peškové --- }
  with KnihaReceptu[1] do
  begin
    Nazev := 'Zavářená kmínová polévka pro dva';
    Kategorie := 'Polévka';
    DobaPripravy := 30;
    PocetSurovin := 6;
    Suroviny[1] := '1 malá cibule jemně nasekaná';
    Suroviny[2] := 'Kousek másla na zpěnění';
    Suroviny[3] := '2 brambory nakrájené na drobné kostičky';
    Suroviny[4] := '1 lžička sladké a špetka pálivé papriky';
    Suroviny[5] := 'Celý český kmín a sůl';
    Suroviny[6] := '1 litr mléka (nebo kysaná smetana) s lžící mouky';
    Postup := 'Cibuli zpěnit na másle do sklovata. Přidat brambory, papriku a kmín. Zalít vodou a uvařit doměkka. V mléce rozkvedlat lžíci hrubé mouky, vlažné vlít do vroucí polévky a nechat provařit.';
    TajemstviKamily := 'Před podáváním zjemnit lžící poctivé kysané smetany a celý kmín před vhozením promnout v dlani.';
  end;

  with KnihaReceptu[2] do
  begin
    Nazev := 'Babiččino kuře na česneku a slanině';
    Kategorie := 'Hlavní chod';
    DobaPripravy := 85;
    PocetSurovin := 5;
    Suroviny[1] := '1 celé kuře naporcované na čtvrtky';
    Suroviny[2] := '15 dkg domácí uzené slaniny na kostičky';
    Suroviny[3] := '1 celá hlavička třeného českého česneku';
    Suroviny[4] := 'Kousek másla a sůl s černým pepřem';
    Suroviny[5] := 'Příloha: vařené brambory s petrželkou';
    Postup := 'Do litinového pekáče nasypat kostičky slaniny a česnek. Čtvrtky kuřete osolit, opepřit, položit kůží nahoru na lůžko, poklást plátky másla a pomalu péct přikryté.';
    TajemstviKamily := 'Posledních 15 minut odklopit poklop a zvednout žár, aby kůžička dokonale zkřupala.';
  end;

  with KnihaReceptu[3] do
  begin
    Nazev := 'Vosí hnízda s rumovým krémem';
    Kategorie := 'Vánoční cukroví';
    DobaPripravy := 50;
    PocetSurovin := 7;
    Suroviny[1] := '16 dkg jemně rozdrcených piškotů';
    Suroviny[2] := '16 dkg moučkového cukru';
    Suroviny[3] := '6 dkg másla, 2 lžíce kakaa';
    Suroviny[4] := '2 lžíce mléka a pořádná dávka tuzemského rumu';
    Suroviny[5] := 'Krém: 5 dkg másla utřeného se žloutkem';
    Suroviny[6] := 'Vanilkový cukr a lžíce rumu do krému';
    Suroviny[7] := 'Celé dětské piškoty na přiklopení';
    Postup := 'Z těsta vyválet váleček. Kousky vmačkat do formiček vysypaných moučkovým cukrem, udělat důlek, naplnit žloutkovým krémem a zaklopit piškotem.';
    TajemstviKamily := 'Formičku před každým kouskem vyprášit moučkovým cukrem, hnízdo pak vyklouzne jedním klepnutím.';
  end;

  with KnihaReceptu[4] do
  begin
    Nazev := 'Dělové koule (nepečené kakao)';
    Kategorie := 'Cukroví';
    DobaPripravy := 40;
    PocetSurovin := 6;
    Suroviny[1] := '10 dkg pravého změklého másla';
    Suroviny[2] := '10 lžic moučkového cukru';
    Suroviny[3] := '1 sáček vanilkového cukru';
    Suroviny[4] := '1 čerstvý vaječný žloutek';
    Suroviny[5] := '2 plné lžíce holandského kakaa';
    Suroviny[6] := 'Strouhaný kokos nebo mleté vlašské ořechy';
    Postup := 'Máslo utřít s cukrem, kakaem a žloutkem do kompaktní hmoty. Tvarovat kuličky a obalovat v kokosu či ořeších. Nechat odležet v chladu.';
    TajemstviKamily := 'Přímo do kakaového základu kápnout tři kapky rumu pro lesk a plnost chuti.';
  end;

  with KnihaReceptu[5] do
  begin
    Nazev := 'Kočičí oči s rybízovou marmeládou';
    Kategorie := 'Pečení';
    DobaPripravy := 45;
    PocetSurovin := 5;
    Suroviny[1] := '10 dkg hladké mouky';
    Suroviny[2] := '8 dkg másla';
    Suroviny[3] := '3 dkg moučkového cukru';
    Suroviny[4] := '1 vaječný žloutek';
    Suroviny[5] := 'Ostrá domácí rybízová marmeláda';
    Postup := 'Křehké těsto nechat odpočinout v chladu. Vyválet na tenko, vykrajovat plná kolečka a kolečka se třemi dírkami. Péct do světle růžova a slepovat rybízem.';
    TajemstviKamily := 'Marmeládu před mazáním mírně nahřát, aby se spojila s těstem.';
  end;

  with KnihaReceptu[6] do
  begin
    Nazev := 'Sváteční taštičky s vepřovým masem';
    Kategorie := 'Sváteční pečení';
    DobaPripravy := 55;
    PocetSurovin := 6;
    Suroviny[1] := '2 balíčky listového těsta';
    Suroviny[2] := '30 dkg mletého vepřového masa';
    Suroviny[3] := '1 cibule nasekaná najemno';
    Suroviny[4] := 'Domácí slanina na kostičky';
    Suroviny[5] := '1 vejce do náplně, 1 vejce na potření';
    Suroviny[6] := 'Jemně strouhaná citronová kůra';
    Postup := 'Mleté maso orestovat na cibulce se slaninou a citronovou kůrou. Z těsta vyválet čtverce, plnit masem, okraje stisknout vidličkou, potřít vejcem a péct v horké troubě.';
    TajemstviKamily := 'Citronová kůra dodá vepřové náplni neuvěřitelnou svěžest a lehkost.';
  end;

  with KnihaReceptu[7] do
  begin
    Nazev := 'Zapečené fleky se špenátem a uzeným masem';
    Kategorie := 'Hlavní chod';
    DobaPripravy := 40;
    PocetSurovin := 5;
    Suroviny[1] := 'Těstoviny fleky';
    Suroviny[2] := 'Listový špenát';
    Suroviny[3] := 'Uzené maso nebo klobása na kostičky';
    Suroviny[4] := 'Vejce a trochu mléka';
    Suroviny[5] := 'Stroužky českého česneku';
    Postup := 'Fleky uvařit, špenát podusit na česneku. Promíchat s uzeným masem, rozprostřít do vymazaného pekáčku a zapéct zalité rozšlehaným vejcem.';
    TajemstviKamily := 'Do vaječné zálivky přistrouhnout špetku muškátového oříšku.';
  end;

  with KnihaReceptu[8] do
  begin
    Nazev := 'Kuřecí srdíčka na smetaně s rýží';
    Kategorie := 'Hlavní chod';
    DobaPripravy := 50;
    PocetSurovin := 5;
    Suroviny[1] := 'Kuřecí srdíčka čerstvá';
    Suroviny[2] := 'Hustá smetana ke šlehání';
    Suroviny[3] := 'Rýže parboiled';
    Suroviny[4] := 'Cibule a máslo';
    Suroviny[5] := 'Nové koření a bobkový list';
    Postup := 'Srdíčka očistit a podusit na cibulce s divokým kořením doměkka. Vyjmout koření, zalít smetanou a nechat zredukovat do sametové omáčky.';
    TajemstviKamily := 'Omáčku nezahušťovat moukou, nechat ji zhoustnout pouhou redukcí poctivé smetany.';
  end;

  { --- 2. Databáze jídel rekonstruovaná z Delphi KUCHARKA.EXE & JIDLA.TXT --- }
  with DatabazeJidel[1] do
  begin
    Nazev := 'Smažený vepřový řízek s bramborovým salátem';
    Typ := DruhObed; PosledneVareno := '23.02.2019'; PocetVareni := 24; PocetTagu := 3;
    Tagy[1] := 'maso'; Tagy[2] := 'brambory'; Tagy[3] := 'vejce';
  end;
  with DatabazeJidel[2] do
  begin
    Nazev := 'Kuře, nudle, ananas (Kryštofovo oblíbené z Bohnic 1998)';
    Typ := DruhObed; PosledneVareno := '06.09.1998'; PocetVareni := 18; PocetTagu := 3;
    Tagy[1] := 'kure'; Tagy[2] := 'nudle'; Tagy[3] := 'ananas';
  end;
  with DatabazeJidel[3] do
  begin
    Nazev := 'Smažený sýr, vařené brambory a tatarská omáčka';
    Typ := DruhVecere; PosledneVareno := '14.05.2021'; PocetVareni := 32; PocetTagu := 3;
    Tagy[1] := 'syr'; Tagy[2] := 'brambory'; Tagy[3] := 'tatarka';
  end;
  with DatabazeJidel[4] do
  begin
    Nazev := 'Vepřové plátky se špenátem a bramborovým knedlíkem';
    Typ := DruhObed; PosledneVareno := '04.08.1998'; PocetVareni := 19; PocetTagu := 3;
    Tagy[1] := 'maso'; Tagy[2] := 'spenat'; Tagy[3] := 'knedlik';
  end;
  with DatabazeJidel[5] do
  begin
    Nazev := 'Domácí lečo s klobásou a čerstvým chlebem';
    Typ := DruhVecere; PosledneVareno := '24.02.2019'; PocetVareni := 27; PocetTagu := 4;
    Tagy[1] := 'klobasa'; Tagy[2] := 'zelenina'; Tagy[3] := 'vejce'; Tagy[4] := 'chleba';
  end;
  with DatabazeJidel[6] do
  begin
    Nazev := 'Hovězí maso s jemnou kaparovou omáčkou a knedlíkem';
    Typ := DruhObed; PosledneVareno := '18.08.1998'; PocetVareni := 14; PocetTagu := 3;
    Tagy[1] := 'maso'; Tagy[2] := 'smetana'; Tagy[3] := 'knedlik';
  end;
  with DatabazeJidel[7] do
  begin
    Nazev := 'Křupavý bramborák s česnekem a majoránkou';
    Typ := DruhVecere; PosledneVareno := '28.02.2019'; PocetVareni := 22; PocetTagu := 3;
    Tagy[1] := 'brambory'; Tagy[2] := 'cesnek'; Tagy[3] := 'mouka';
  end;
  with DatabazeJidel[8] do
  begin
    Nazev := 'Rybí karbanátky z tresky s bramborovou kaší';
    Typ := DruhVecere; PosledneVareno := '04.09.1998'; PocetVareni := 11; PocetTagu := 3;
    Tagy[1] := 'ryba'; Tagy[2] := 'brambory'; Tagy[3] := 'mleko';
  end;
  with DatabazeJidel[9] do
  begin
    Nazev := 'Kuřecí stehýnka na smetaně a másle s rýží';
    Typ := DruhObed; PosledneVareno := '27.02.2019'; PocetVareni := 21; PocetTagu := 3;
    Tagy[1] := 'kure'; Tagy[2] := 'smetana'; Tagy[3] := 'ryze';
  end;
  with DatabazeJidel[10] do
  begin
    Nazev := 'Špagety milánské se strouhaným sýrem';
    Typ := DruhVecere; PosledneVareno := '15.09.1998'; PocetVareni := 29; PocetTagu := 3;
    Tagy[1] := 'testoviny'; Tagy[2] := 'rajcata'; Tagy[3] := 'syr';
  end;
  with DatabazeJidel[11] do
  begin
    Nazev := 'Segedínský guláš z vepřového s houskovým knedlíkem';
    Typ := DruhObed; PosledneVareno := '20.03.2019'; PocetVareni := 17; PocetTagu := 4;
    Tagy[1] := 'maso'; Tagy[2] := 'zeli'; Tagy[3] := 'smetana'; Tagy[4] := 'knedlik';
  end;
  with DatabazeJidel[12] do
  begin
    Nazev := 'Uzený jazyk s křenem a vařeným bramborem';
    Typ := DruhOslava; PosledneVareno := '13.09.1998'; PocetVareni := 9; PocetTagu := 2;
    Tagy[1] := 'maso'; Tagy[2] := 'brambory';
  end;
  with DatabazeJidel[13] do
  begin
    Nazev := 'Fazolky na smetaně s novým bramborem a vejcem';
    Typ := DruhObed; PosledneVareno := '01.04.2021'; PocetVareni := 15; PocetTagu := 3;
    Tagy[1] := 'fazole'; Tagy[2] := 'smetana'; Tagy[3] := 'brambory';
  end;
  with DatabazeJidel[14] do
  begin
    Nazev := 'Květák smažený v trojobalu s tatarkou a bramborem';
    Typ := DruhVecere; PosledneVareno := '20.06.2019'; PocetVareni := 16; PocetTagu := 3;
    Tagy[1] := 'zelenina'; Tagy[2] := 'brambory'; Tagy[3] := 'vejce';
  end;
  with DatabazeJidel[15] do
  begin
    Nazev := 'Pečený pstruh na kmíně a másle se salátem';
    Typ := DruhObed; PosledneVareno := '04.04.2021'; PocetVareni := 12; PocetTagu := 3;
    Tagy[1] := 'ryba'; Tagy[2] := 'maslo'; Tagy[3] := 'brambory';
  end;
  with DatabazeJidel[16] do
  begin
    Nazev := 'Slané palačinky plněné pórkem a sýrem';
    Typ := DruhVecere; PosledneVareno := '23.07.2019'; PocetVareni := 13; PocetTagu := 3;
    Tagy[1] := 'mouka'; Tagy[2] := 'porek'; Tagy[3] := 'syr';
  end;
  with DatabazeJidel[17] do
  begin
    Nazev := 'Královská drůbeží sekaná s bramborovou kaší';
    Typ := DruhVecere; PosledneVareno := '13.03.2019'; PocetVareni := 23; PocetTagu := 3;
    Tagy[1] := 'maso'; Tagy[2] := 'brambory'; Tagy[3] := 'cibule';
  end;
  with DatabazeJidel[18] do
  begin
    Nazev := 'Rizoto se zeleninou, kuřecím masem a sýrem';
    Typ := DruhObed; PosledneVareno := '07.04.2021'; PocetVareni := 25; PocetTagu := 3;
    Tagy[1] := 'ryze'; Tagy[2] := 'kure'; Tagy[3] := 'zelenina';
  end;
  with DatabazeJidel[19] do
  begin
    Nazev := 'Francouzské brambory zapečené s uzeninou a okurkou';
    Typ := DruhVecere; PosledneVareno := '05.08.1998'; PocetVareni := 20; PocetTagu := 4;
    Tagy[1] := 'brambory'; Tagy[2] := 'klobasa'; Tagy[3] := 'vejce'; Tagy[4] := 'smetana';
  end;
  with DatabazeJidel[20] do
  begin
    Nazev := 'Asijská kudrnková polévka s hovězím masem';
    Typ := DruhVecere; PosledneVareno := '07.08.1998'; PocetVareni := 15; PocetTagu := 3;
    Tagy[1] := 'maso'; Tagy[2] := 'nudle'; Tagy[3] := 'zelenina';
  end;
  with DatabazeJidel[21] do
  begin
    Nazev := 'Švestkové knedlíky sypané tvarohem a máslem';
    Typ := DruhVecere; PosledneVareno := '14.09.1998'; PocetVareni := 18; PocetTagu := 3;
    Tagy[1] := 'mouka'; Tagy[2] := 'tvaroh'; Tagy[3] := 'maslo';
  end;
  with DatabazeJidel[22] do
  begin
    Nazev := 'Vepřové plátky na šalvěji s dušenou rýží';
    Typ := DruhVecere; PosledneVareno := '22.09.1998'; PocetVareni := 14; PocetTagu := 3;
    Tagy[1] := 'maso'; Tagy[2] := 'ryze'; Tagy[3] := 'cibule';
  end;
  with DatabazeJidel[23] do
  begin
    Nazev := 'Domácí pizza se šunkou, sýrem a žampiony';
    Typ := DruhVecere; PosledneVareno := '25.09.1998'; PocetVareni := 26; PocetTagu := 4;
    Tagy[1] := 'mouka'; Tagy[2] := 'syr'; Tagy[3] := 'klobasa'; Tagy[4] := 'rajcata';
  end;
  with DatabazeJidel[24] do
  begin
    Nazev := 'Kuřecí játra na cibulce s rýží a kyselou okurkou';
    Typ := DruhVecere; PosledneVareno := '08.03.2019'; PocetVareni := 16; PocetTagu := 3;
    Tagy[1] := 'kure'; Tagy[2] := 'cibule'; Tagy[3] := 'ryze';
  end;
end;

{ --- MODUL: VAŘIT PODLE SUROVIN --- }
procedure VaritPodleSurovin;
var
  ZadaneSuroviny: string;
  Polozky: array[1..10] of string;
  PocetPolozek: integer;
  AktSurovina: string;
  k, idx, shody: integer;
  Nasel: boolean;
begin
  ClrScr;
  writeln('================================================================');
  writeln('   VAŘENÍ PODLE SUROVIN // ALGORITMUS ZE ŠPAJZU A LEDNICE       ');
  writeln('================================================================');
  writeln('Zadejte suroviny, které máte doma k dispozici (oddělené čárkou).');
  writeln('Příklady: brambory, maso, smetana, kure, ryze, spenat, vejce, syr');
  writeln('----------------------------------------------------------------');
  write('Dostupné suroviny > ');
  readln(ZadaneSuroviny);

  if length(trim(ZadaneSuroviny)) = 0 then
    exit;

  { Rozparsování čárkami oddělených surovin }
  PocetPolozek := 0;
  AktSurovina := '';
  for k := 1 to length(ZadaneSuroviny) do
  begin
    if ZadaneSuroviny[k] = ',' then
    begin
      if length(trim(AktSurovina)) > 0 then
      begin
        inc(PocetPolozek);
        Polozky[PocetPolozek] := trim(AktSurovina);
      end;
      AktSurovina := '';
    end
    else
      AktSurovina := AktSurovina + ZadaneSuroviny[k];
  end;
  if length(trim(AktSurovina)) > 0 then
  begin
    inc(PocetPolozek);
    Polozky[PocetPolozek] := trim(AktSurovina);
  end;

  writeln;
  writeln('Hledám recepty a jídla vyhovující vašim zásobám...');
  writeln('----------------------------------------------------------------');

  { 1. Prohledání podrobných receptů Kamily }
  Nasel := false;
  writeln('[1] DOPORUČENÉ PLNÉ RECEPTY KAMILY:');
  for idx := 1 to MAX_RECEPTY do
  begin
    shody := 0;
    for k := 1 to PocetPolozek do
    begin
      for j := 1 to KnihaReceptu[idx].PocetSurovin do
      begin
        if Obsahuje(KnihaReceptu[idx].Suroviny[j], Polozky[k]) then
          inc(shody);
      end;
    end;
    if shody > 0 then
    begin
      Nasel := true;
      writeln('  * [', idx, '] ', KnihaReceptu[idx].Nazev, ' (Shoda: ', shody, ' surovin)');
    end;
  end;
  if not Nasel then
    writeln('  (Žádné primárkové recepty Kamily přímo neodpovídají)');

  { 2. Prohledání rodinné databáze jídel z Bohnic }
  writeln;
  writeln('[2] JÍDLA Z HISTORICKÉ DATABÁZE JIDLA.TXT (1998-2021):');
  Nasel := false;
  for idx := 1 to MAX_JIDLA do
  begin
    shody := 0;
    for k := 1 to PocetPolozek do
    begin
      for j := 1 to DatabazeJidel[idx].PocetTagu do
      begin
        if Obsahuje(DatabazeJidel[idx].Tagy[j], Polozky[k]) or
           Obsahuje(DatabazeJidel[idx].Nazev, Polozky[k]) then
          inc(shody);
      end;
    end;
    if shody > 0 then
    begin
      Nasel := true;
      write('  * ', DatabazeJidel[idx].Nazev);
      if DatabazeJidel[idx].Typ = DruhObed then write(' [OBĚD]')
      else if DatabazeJidel[idx].Typ = DruhVecere then write(' [VEČEŘE]')
      else write(' [OSLAVA]');
      writeln(' - Shoda: ', shody, ' ingrediencí');
    end;
  end;
  if not Nasel then
    writeln('  (Žádné záznamy z databáze jídel neodpovídají)');

  writeln('----------------------------------------------------------------');
  write('Stiskněte ENTER pro návrat do hlavního menu...');
  readln;
end;

{ --- MODUL: DOPORUČENÍ DÁVNO NEVAŘENO (KUCHARKA.EXE Form1 DoporucD) --- }
procedure DoporucDavnoNevareno;
var
  k: integer;
begin
  ClrScr;
  writeln('================================================================');
  writeln('   DOPORUČENÍ: DÁVNO NEVAŘENO // HISTORICKÝ CYKLUS RODINY       ');
  writeln('================================================================');
  writeln('Tento algoritmus prochází archiv datumu a vyhledává jídla,      ');
  writeln('která se na stole neobjevila nejdéle, aby se jídelníček netočil:');
  writeln('----------------------------------------------------------------');
  for k := 1 to 8 do
  begin
    writeln('  ', k, '. ', DatabazeJidel[k].Nazev);
    writeln('     Naposledy vařeno: ', DatabazeJidel[k].PosledneVareno, 
            ' | Původně navařeno celkem: ', DatabazeJidel[k].PocetVareni, 'x');
  end;
  writeln('----------------------------------------------------------------');
  write('Stiskněte ENTER pro návrat do menu...');
  readln;
end;

{ --- MODUL: OBLÍBENÁ JÍDLA (KUCHARKA.EXE Form1 DoporucO) --- }
procedure DoporucOblibenaJidla;
begin
  ClrScr;
  writeln('================================================================');
  writeln('   OBLÍBENÁ JÍDLA // ŽELEZNÁ STATISTIKA RODINNÉHO STOLU         ');
  writeln('================================================================');
  writeln('Nejčastěji zaznamenané a nejoblíbenější pokrmy v archivu:       ');
  writeln('----------------------------------------------------------------');
  writeln('  1. Smažený sýr, vařené brambory a tatarská omáčka (32 záznamů)');
  writeln('  2. Špagety milánské se strouhaným sýrem (29 záznamů)');
  writeln('  3. Domácí lečo s klobásou a čerstvým chlebem (27 záznamů)');
  writeln('  4. Rizoto se zeleninou, kuřecím masem a sýrem (25 záznamů)');
  writeln('  5. Smažený vepřový řízek s bramborovým salátem (24 záznamů)');
  writeln('  6. Královská drůbeží sekaná s bramborovou kaší (23 záznamů)');
  writeln('  7. Křupavý bramborák s česnekem a majoránkou (22 záznamů)');
  writeln('  8. Kuřecí stehýnka na smetaně a másle s rýží (21 záznamů)');
  writeln('----------------------------------------------------------------');
  write('Stiskněte ENTER pro návrat do menu...');
  readln;
end;

procedure VypisRecept(Idx: integer);
begin
  ClrScr;
  with KnihaReceptu[Idx] do
  begin
    writeln('================================================================');
    writeln(' RECEPT [', Idx, ']: ', Nazev);
    writeln(' Kategorie: ', Kategorie, ' | Čas přípravy: ', DobaPripravy, ' min');
    writeln('================================================================');
    writeln('SUROVINY:');
    for j := 1 to PocetSurovin do
      writeln('  - ', Suroviny[j]);
    writeln;
    writeln('POSTUP PŘÍPRAVY:');
    writeln('  ', Postup);
    writeln;
    writeln('TAJEMSTVÍ KAMILY:');
    writeln('  "', TajemstviKamily, '"');
    writeln('----------------------------------------------------------------');
  end;
  writeln;
  write('Stiskněte ENTER pro návrat do menu...');
  readln;
end;

procedure ZobrazMenu;
begin
  ClrScr;
  writeln('================================================================');
  writeln('   KUCHAŘKA HELENY HEROUTOVÉ A KAMILY PEŠKOVÉ // OBNOVENÝ PASCAL 2026   ');
  writeln('   Software-salon ALTÁN (Václavkova 2, Dejvice) & Konzdat       ');
  writeln('================================================================');
  writeln;
  writeln('  -- RUČNĚ PSANÝ SEŠIT RECEPTŮ KAMILY --');
  for i := 1 to MAX_RECEPTY do
    writeln('  [', i, '] ', KnihaReceptu[i].Nazev);
  writeln;
  writeln('  -- ALGORITMICKÉ DOPORUČENÍ & VAŘENÍ --');
  writeln('  [S] >> VAŘIT PODLE SUROVIN << (Hledat recepty dle špajzu)');
  writeln('  [D] Doporučit jídla dávno nevařená (DoporucD)');
  writeln('  [O] Nejoblíbenější jídla rodinného archivu (DoporucO)');
  writeln('  [V] Vypsat všechny kompletní recepty Kamily za sebou');
  writeln('  [K] Konec programu');
  writeln;
  write('Vaše volba: ');
end;

begin
  InicializujData;
  repeat
    ZobrazMenu;
    readln(Volba);
    case Volba of
      '1'..'8': VypisRecept(ord(Volba) - ord('0'));
      's', 'S': VaritPodleSurovin;
      'd', 'D': DoporucDavnoNevareno;
      'o', 'O': DoporucOblibenaJidla;
      'v', 'V':
        begin
          for i := 1 to MAX_RECEPTY do
            VypisRecept(i);
        end;
    end;
  until (Volba = 'k') or (Volba = 'K');
  writeln;
  writeln('Dobrou chuť a pokojné posezení u rodinného stolu přejí Heroutovi.');
end.

program KucharkaKamilyAHelenyHeroutove;
{$codepage UTF8}
{=============================================================================}
{  KUCHAŘKA KAMILY A HELENY HEROUTOVÉ                                         }
{  Rekonstrukce rodinného archivu Heroutových / Konzdat Samizdat 2026         }
{  Autentické recepty z ručně psaného sešitu Kamily Heroutové                 }
{=============================================================================}

uses crt;

type
  TKategorie = (Polevky, HlavniJidla, Cukrovi, Svatky);

  TRecept = record
    Nazev: string[60];
    Kategorie: string[20];
    DobaPripravy: integer;
    Suroviny: array[1..8] of string[65];
    PocetSurovin: integer;
    Postup: string[255];
    TajemstviKamily: string[140];
  end;

var
  KnihaReceptu: array[1..6] of TRecept;
  Volba: char;
  i, j: integer;

procedure InicializujRecepty;
begin
  { 1. Zavářená polévka pro dva }
  with KnihaReceptu[1] do
  begin
    Nazev := 'Zavarena kminova polevka pro dva';
    Kategorie := 'Polevky';
    DobaPripravy := 30;
    PocetSurovin := 6;
    Suroviny[1] := '1 mala cibule nahrubo nakrajena';
    Suroviny[2] := 'Kousek masla na zpeneni';
    Suroviny[3] := '2 brambory nakrajene na drobne kostky';
    Suroviny[4] := '1 lzicka sladke a trochu palive papriky';
    Suroviny[5] := 'Cely kmin, sul';
    Suroviny[6] := '1 litr mleka (ci kysela smetana) a lzice hrube mouky';
    Postup := 'Cibuli zpenit na masle, az zesklovati. Pridat brambory, papriku a kmin. Zalit vodou a varit domekka. Pak pridat mleko s rozkvedlanou moukou a nechat provarit k varu.';
    TajemstviKamily := 'Na taliri zjemnit lzici poctive kysane smetany a kmin pred vhozenim promnout v dlani.';
  end;

  { 2. Dělové koule }
  with KnihaReceptu[2] do
  begin
    Nazev := 'Delove koule (nepecene cukrovi)';
    Kategorie := 'Cukrovi';
    DobaPripravy := 40;
    PocetSurovin := 6;
    Suroviny[1] := '10 dkg zmekleho masla';
    Suroviny[2] := '10 lzic mouckoveho cukru';
    Suroviny[3] := '1 balicek vanilkoveho cukru';
    Suroviny[4] := '1 cerstvy zloutek';
    Suroviny[5] := '2 plne lzice tmaveho holandskeho kakaa';
    Suroviny[6] := 'Strouhany kokos nebo mlete orechy na obaleni';
    Postup := 'Vsechny prisady v mise rukama propracujeme v hustou vlacnou hmotu. Tvarujeme male kulicky a obalujeme v kokosu ci orechach. Nechame v chladu odlezet.';
    TajemstviKamily := 'Do hmoty pridat par kapek rumu pro lesk a hloubku chuti.';
  end;

  { 3. Vosí hnízda }
  with KnihaReceptu[3] do
  begin
    Nazev := 'Vosi hnizda s rumovym kremem';
    Kategorie := 'Cukrovi';
    DobaPripravy := 60;
    PocetSurovin := 7;
    Suroviny[1] := '16 dkg jemne rozemletych piskotu';
    Suroviny[2] := '16 dkg prosateho mouckoveho cukru';
    Suroviny[3] := '6 dkg masla, 2 lzice mleka, 2 lzice kakaa';
    Suroviny[4] := 'Dobra davka tuzemskeho rumu';
    Suroviny[5] := 'Krem: 5 dkg masla utreneho se zloutkem';
    Suroviny[6] := 'Vanilkovy cukr a lzice rumu do kremu';
    Suroviny[7] := 'Cele detske piskoty na priklopeni';
    Postup := 'Z testa vyvalime valecek. Kousky vtlacime do formicek vysypanych mouckovym cukrem, udelame dulek, naplnime kremem a zaklopime piskotem.';
    TajemstviKamily := 'Formicku pred kazdym kouskem vyklepnout cukrem, aby hnizdo vyklouzlo jednim klepnutim o prkenko.';
  end;

  { 4. Kočičí oči }
  with KnihaReceptu[4] do
  begin
    Nazev := 'Kocici oci s rybizovou marmeladou';
    Kategorie := 'Peceni';
    DobaPripravy := 45;
    PocetSurovin := 5;
    Suroviny[1] := '10 dkg hladke mouky';
    Suroviny[2] := '8 dkg cerstveho masla';
    Suroviny[3] := '3 dkg mouckoveho cukru';
    Suroviny[4] := '1 vajecny zloutek';
    Suroviny[5] := 'Husta domaci rybizova zavarenina';
    Postup := 'Vypracovat krehke testo, nechat v chladnu odpocinout. Vyvalet na tenko, vykrajovat plna kolecka a kolecka s dirkami. Po upeceni slepovat pikantni marmeladou.';
    TajemstviKamily := 'Pect jen do svetle ruzova a marmeladu davat mirne nahrato, aby se v vpila do testa.';
  end;

  { 5. Babiččino kuře na česneku a slanině }
  with KnihaReceptu[5] do
  begin
    Nazev := 'Kure na cesneku a domaci slanine';
    Kategorie := 'HlavniJidla';
    DobaPripravy := 90;
    PocetSurovin := 5;
    Suroviny[1] := '1 cele kure naporcovane na ctvrtky';
    Suroviny[2] := '15 dkg domaci uzene slaniny na kosticky';
    Suroviny[3] := '1 cela palice ceskeho palicaku (treny)';
    Suroviny[4] := 'Sul, cerstve drceny cerny pepr';
    Suroviny[5] := 'Kousek masla a deci horke vody na podliti';
    Postup := 'Porce kurete osolit, opeprit. Na dno litinoveho pekace nasypat slaninu a cesnek. Polozit maso kuze nahoru, poklast vlockami masla a pomalu pect pod poklopem.';
    TajemstviKamily := 'Poslednich 15 minut odklopit a zvyknout teplotu, aby kuze dokonale krupala.';
  end;

  { 6. Sváteční taštičky z listového těsta }
  with KnihaReceptu[6] do
  begin
    Nazev := 'Tasticky z listoveho testa s veprovym masem';
    Kategorie := 'Svatky';
    DobaPripravy := 50;
    PocetSurovin := 6;
    Suroviny[1] := '2 balicky listoveho testa';
    Suroviny[2] := '30 dkg mleteho veproveho plecka';
    Suroviny[3] := '1 velka cibule nakrajena nadrobno';
    Suroviny[4] := '3 dkg uzene slaniny a strouhana kura z citronu';
    Suroviny[5] := '1 vejce do naplne, 1 vejce na potreni';
    Suroviny[6] := 'Sul, pepr a lzice strouhanky';
    Postup := 'Z testa vyvalet ctverce, naplnit ochucenou masovou smesi, prehnout do trojuhelniku, okraje stisknout vidlickou, potrit vejcem a pect v horke troube.';
    TajemstviKamily := 'Citronova kura doda veprove naplni neuveritelnou svezest a lehkost.';
  end;
end;

procedure VypisRecept(Idx: integer);
begin
  ClrScr;
  with KnihaReceptu[Idx] do
  begin
    writeln('================================================================');
    writeln(' RECEPT [', Idx, ']: ', Nazev);
    writeln(' Kategorie: ', Kategorie, ' | Cas pripravy: ', DobaPripravy, ' min');
    writeln('================================================================');
    writeln('SUROVINY:');
    for j := 1 to PocetSurovin do
      writeln('  - ', Suroviny[j]);
    writeln;
    writeln('POSTUP PRIPRAVY:');
    writeln('  ', Postup);
    writeln;
    writeln('TAJEMSTVI KAMILY:');
    writeln('  "', TajemstviKamily, '"');
    writeln('----------------------------------------------------------------');
  end;
  writeln;
  write('Stisknete ENTER pro navrat do menu...');
  readln;
end;

procedure ZobrazMenu;
begin
  ClrScr;
  writeln('================================================================');
  writeln('   KUCHAŘKA KAMILY A HELENY HEROUTOVÉ // REKONSTRUKCE V PASCALU ');
  writeln('       Data z rodinného sešitu receptů – Konzdat Samizdat       ');
  writeln('================================================================');
  writeln;
  for i := 1 to 6 do
    writeln('  [', i, '] ', KnihaReceptu[i].Nazev);
  writeln;
  writeln('  [V] Vypsat vsechny recepty za sebou');
  writeln('  [K] Konec programu');
  writeln;
  write('Vase volba (1-6, V, K): ');
end;

begin
  InicializujRecepty;
  repeat
    ZobrazMenu;
    readln(Volba);
    case Volba of
      '1'..'6': VypisRecept(ord(Volba) - ord('0'));
      'v', 'V':
        begin
          for i := 1 to 6 do
            VypisRecept(i);
        end;
    end;
  until (Volba = 'k') or (Volba = 'K');
  writeln;
  writeln('Dobrou chut a pokojne posezeni u rodinneho stolu preju Heroutovi.');
end.

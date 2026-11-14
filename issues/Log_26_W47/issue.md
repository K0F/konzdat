# THE OBSERVATOŘ KONZDAT — KONZDAT Log_26_W47 (2026)
### KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  THE OBSERVATOŘ KONZDAT // ISSUE Log_26_W47 // ENCLOSED 7-DAY CYCLE                       ║
║  UZÁVĚRKA: UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]       ║
║  LUNÁRNÍ FÁZE: 332. SYNODICKÁ LUNACE | 🌒 Dorůstající srpek (Waxing Crescent ║
║  LICENCE: ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LID  ║
║  CENA: 0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo    ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## EDITORIAL // SLOVA REDAKCE
> List The Observatoř Konzdat vychází jako věcná kronika naší dílny na periferii Vinohrad, lokální sítě a společné práce. Hovoříme-li o stroji, míníme tím otevřenou soustavu, jejíž vnitřní chod si dokážeme ověřit, opravit a trpělivě předat dál. Číslo Log_26_W47 přináší jediný, soustředěný redakční traktát — rozbor konfigurační složitosti mezi třemi uzly flotily: mrtvé adresy v /etc/hosts, aliasy mířící na telefon, devět kopií jednoho dokumentu, broadcast do mrtvé sítě Zyxelů a hodiny, které přepíšou rozpracovanou práci. Vědomosti nesmí být privatizovány.

— Redakce The Observatoř Konzdat.

## REDAKČNÍ TRAKTÁTY A ČLÁNKY ČÍSLA KONZDAT Log_26_W47

> Soubor 1 schválených samostatných redakčních traktátů, technologických pitev a kulturních esejí připravených redakcí pro toto vydání.

### [TRAKTÁT XVI] SLOŽITOST NA SERVERU MEZI TŘEMI UZLY: DRIFT KONFIGURACÍ, DEVĚT KOPIÍ JEDNOHO DOKUMENTU A POJISTKA V SSH
> *Proč se tři počítače rozejdou za jediný týden: mrtvé adresy v /etc/hosts, aliasy mířící na telefon, devět kopií AGENTS.md, broadcast do mrtvé sítě Zyxelů a hodiny, které přepíšou rozpracovanou práci*

![Obr. 16: Tři uzly flotily, jejich adresy, devět kopií jednoho dokumentu a tři místa, kde se konfigurace rozchází.](../../../../assets/art16_triple_node_config_drift.png)
*Obr. 16: Tři uzly flotily, jejich adresy, devět kopií jednoho dokumentu a tři místa, kde se konfigurace rozchází.*

Existuje zvláštní druh poruchy, který nezpůsobí žádný vir, žádný výpadek proudu ani žádná chyba v jádru systému. Způsobí ho něco mnohem tiššího: skutečnost, že si tři počítače v průběhu jednoho týdne řekly o světě tři mírně odlišné věci. Každý z nich měl pravdu podle svého vlastního souboru. Dohromady vytvořily zmatek, který vypadal jako záhada.

Tento text není o jednom konkrétním incidentu. Je o architektuře, kterou jsme si v naší dílně postavili sami, protože jsme chtěli mít všechno pod kontrolou a na žádném cizím cloudu. Ukazuje se však, že svoboda mít vlastní servery s sebou nese i povinnost mít vlastní kázeň. A kázeň se nepozná podle toho, jak hezky vypadá konfigurační soubor, ale podle toho, jak se zachová ve chvíli, kdy se tři kopie téhož textu rozejdou o tři týdny.

### Tři uzly a šest adres

Flotila, o níž je řeč, není datové centrum. Jsou to tři obyčejné stroje: pracovní stanice `t520` s drátovým rozhraním `enp0s25` a bezdrátovým `wlp3s0`, domácí server `bazina` a skříň `boxC`, která slouží jako úložiště, poštovní a webový uzel. K tomu telefon s Androidem, který se občas připojí přes USB nebo bezdrátově, a starý stroj `dell`, jenž po nedávné reinstalaci slouží jako čistý Debian.

Problém začíná už v samotném počtu adres. Jeden stroj jich má běžně víc než jednu: drátovou, bezdrátovou, adresu ve starším rozsahu `10.0.0.0/24` a případně tunel. Když se k tomu přidá jméno v souboru `/etc/hosts`, záznam v DHCP, položka v DNS a alias v `\textasciitilde/.ssh/config`, vznikne síť, v níž každý uzel zná několik pravd o tomtéž sousedovi. Stačí, aby jedna z nich zestárla, a příkaz, který ráno fungoval, večer zamíří jinam.

### 192.168.1.100: adresa, která patřila telefonu

Konkrétní podnět k tomuto textu byl banální. V souboru `/etc/hosts` na `bazině` i na `boxC` zůstal záznam, podle něhož je `t520` na adrese `192.168.1.100`. Jenže tuto adresu už dávno dostal telefon. Když jsme se tedy z jiného stroje přihlašovali na `t520`, ssh se ve skutečnosti dovolávalo na telefon, který na portu `22` nic nenabízel. Chybová hláška přitom nemluvila o špatné adrese. Mluvila o odmítnutém spojení, což je formulace, která člověka pošle hledat problém do firewallu, do sshd a do oprávnění, tedy všude jinde než do souboru, který měl pravdu naposledy před třemi týdny.

Náprava byla nakonec triviální: zapsat `192.168.1.103`, tedy skutečnou drátovou adresu `t520`, a původní soubory uložit pod příponou `.bak-20261111`. Záznam v `/etc/hosts` je přitom pozůstatek dobrého zvyku z doby, kdy sítě neměly DNS. Je to malý lokální telefonní seznam, který má přednost před vším ostatním. Právě proto je tak užitečný a právě proto tak nebezpečný, když zestárne.

### Aliasy pi, android a penguin: kdo kam doopravdy míří

Druhá vrstva zmatku žije v `\textasciitilde/.ssh/config`. Tam jsme měli aliasy, které vznikaly postupně podle toho, co bylo zrovna potřeba: `pi` pro malý jednodeskový počítač, `android` pro telefon, `penguin` pro starý stroj. V průběhu let se však změnily adresy i porty a aliasy zůstaly. Výsledkem bylo, že `ssh pi` nemířilo na Raspberry Pi, nýbrž na `boxC` na portu `2222`, a `ssh android` na adresu `192.168.1.100:8022`, tedy na telefon, který se mezitím přeinstaloval.

Reinstalace telefonu přinesla ještě jednu jemnou komplikaci. Změnil se nejen otisk hostitelského klíče, ale i identifikátor aplikace, pod nímž v systému běží ssh server: z původního čísla na `u0_a322`. Starý klíč v `known_hosts` pak vyvolával varování o možném útoku, i když šlo o totéž zařízení v novém kabátě. Všechny tři stanice jsme proto srovnali: klíč `t520` přibyl na `bazině`, klíč `boxC` na portu `2222` na všech uzlech a původní soubory `known_hosts` jsme zazálohovali. Není to vzrušující práce. Je to přesně ten druh práce, který nikdo neocení, dokud jednou nezachrání večer.

### Devět kopií jednoho dokumentu

Nejzajímavější část celé historie se netýká sítě, nýbrž textu. Doktrína flotily, soubor `AGENTS.md`, existovala ve třech kopiích na každém ze tří uzlů: v `\textasciitilde/src`, v `\textasciitilde/.agents` a v `\textasciitilde/.gemini`. Devět souborů, z nichž každý měl ambici být tím kanonickým. Když se do jednoho z nich přidala nová věta, zbylých osm o ní nevědělo. Rozdíly se hromadily tiše, protože nikdo neporovnává devět souborů ručně.

Řešení nebylo v novém nástroji, ale v jednoduchém pravidle: jeden kanonický text a všude jinde pouze odkaz nebo kontrolovaná kopie. Sjednotili jsme `AGENTS.md` na všech třech uzlech na obsah o velikosti `14228` bajtů s otiskem `ca8b65ba` a stejně tak `actors.md` na `9459d1ec`. Soubory v `\textasciitilde/.agents` jsou nyní čisté repozitáře na jednom revizním bodu. Není to dokonalé, ale je to měřitelné. A co je měřitelné, to lze ověřit.

### Broadcast do mrtvé sítě a pojistka v hostname

Synchronizační skript `sync-techne` měl jeden zlozvyk zděděný z doby, kdy flotila používala starou síť `10.0.0.0/24` postavenou na routeru Zyxel. Skript rozesílal změny na adresy `10.0.0.18`, `10.0.0.15` a `10.0.0.14`. Tyto adresy už neexistují. Broadcast tedy tiše selhával a my jsme měli dojem, že se konfigurace šíří, zatímco se nešířilo nic. Mrtvá adresa je horší než žádná adresa, protože vypadá jako práce, která proběhla.

Dnes skript míří přes aliasy v ssh config a před zápisem na vzdálený stroj ověřuje jeho `hostname`. Je to malá, ale podstatná pojistka: neposílej konfiguraci tam, kde si nejsi jistý, že je to skutečně ten stroj, kterého se to týká. V síti, kde se adresy mění a telefon dědí jména po serverech, je kontrola totožnosti levnější než důvěra.

### cp -f versus cp -uf: starší soubor, který přepíše novější

Další drobnost měla překvapivě velké následky. Kopírování přes `cp -f` přepisuje cílový soubor bez ohledu na to, který z nich je novější. Když se tedy omylem spustil starší skript, přepsal novější konfiguraci verzí, kterou měl v sobě. Náprava spočívala v přechodu na `cp -uf`, kde `-u` znamená *update*: kopíruj jen tehdy, je-li zdroj novější než cíl. Je to jedno písmeno v příkazu a zároveň celá filosofie. Synchronizace nemá být aktem víry, nýbrž rozhodnutím na základě časové známky.

### Syncthing, dnes done a hodiny, které mažou

Nejbolestivější zkušenost přišla ve chvíli, kdy se do hry vložil Syncthing. Ten drží soubory v souladu mezi uzly a dělá to dobře — možná až příliš dobře. Rozpracované poznámky v souboru `resume.md` nebyly v žádném commitu. V 18:24 proto Syncthing rozhodl, že novější verze je ta z druhého uzlu, a nepotvrzené úpravy přepsal. Nebyla to chyba programu. Byla to chyba našeho pracovního postupu, který spoléhal na to, že soubor na disku je totéž co soubor v historii.

Zároveň jsme zjistili, že nástroj `dnes done` ukládá do gitu pouze `journal.md`. Všechny ostatní editace zůstávají necommitnuté a jsou vydány na milost a nemilost synchronizaci. Řešením byl malý post-commit hook `dnes-konzdat-sync`, který při každém commitu v deníku znovu sestaví číslo Konzdatu, a pravidlo, že `resume.md` se přidává do indexu ručně. Zní to jako byrokracie. Ve skutečnosti je to jediná obrana proti tomu, aby hodiny na dvou strojích rozhodly o tom, která verze textu přežije.

### Malá matematika driftu

Složitost tohoto uspořádání lze zkusit vyjádřit i formálně. Máme-li N uzlů, z nichž každý drží K kopií dokumentu a každý je dosažitelný A adresami, vzniká přibližně

$$
S = N \cdot (K + A)
$$

nezávislých míst, kde se může stav rozejít. Pro naši flotilu N=3, K=3 (tři umístění dokumentu) a A=2 (drát a bezdrát), takže S = 3 \cdot (3+2) = 15 míst. Když k tomu připočteme ještě aliasy v ssh config a položky v `known_hosts`, dostaneme číslo, které roste rychleji, než jsme ochotni kontrolovat ručně.

Pravděpodobnost, že alespoň jedno z těchto míst zestárne během týdne, není malá. Označíme-li p pravděpodobnost, že konkrétní místo zůstane aktuální, a budeme-li je považovat za nezávislá, je pravděpodobnost, že celý systém zůstane v souladu, roven p^{S}. Pro S=15 a p=0{,}98 vychází přibližně 0{,}74. To znamená, že i při velmi slušné kázni se přibližně jednou za čtyři týdny někde rozejdeme. A to je přesně to, co jsme zažili.

### Poučení, které není o nástrojích

Nejde o to, že bychom měli přestat používat `/etc/hosts`, ssh aliasy nebo Syncthing. Všechny tyto nástroje jsou dobré a dělají přesně to, k čemu byly navrženy. Poučení je jinde: každý údaj, který existuje ve více kopiích, potřebuje buď jediný zdroj pravdy, nebo pravidelnou kontrolu, která kopie porovná. A každá automatická synchronizace potřebuje vědět, co je novější, protože jinak rozhoduje náhoda nebo hodiny.

V naší dílně jsme proto zavedli tři jednoduchá pravidla. Za prvé, kanonický text je jen jeden a ostatní jsou odvozené. Za druhé, každý zápis do vzdáleného stroje ověřuje jeho totožnost. Za třetí, co není v commitu, jako by neexistovalo. Nejsou to pravidla nijak půvabná. Ale jsou to pravidla, která lze zkontrolovat, a to je víc, než nabízí většina elegantních architektur.

Tři uzly mezi sebou budou mít vždycky o něco složitější vztah než jeden. Není to vada. Je to cena za to, že síť patří nám a ne nějaké firmě s cizím účtem. Platíme ji drobnou, pravidelnou prací: porovnat, ověřit, zapsat. A občas, když se tři kopie rozejdou, si sednout a říct si, která z nich má pravdu. Nejlepší je, když se to stane dřív, než se z toho stane záhada.

***

### Zdroje a poznámky pod čarou
- **[1]** OpenBSD Project: *ssh_config(5)* a *known_hosts(5)* — manuálové stránky OpenSSH, verze 10.0.
- **[2]** RFC 952 (1985) a RFC 1123 (1989): *DoD Internet Host Table Specification* a *Requirements for Internet Hosts*.
- **[3]** Syncthing Documentation: *Versioning, Conflicts and File Resolution*, syncthing.net.
- **[4]** Git Project: *githooks(5)* — `post-commit` a `pre-commit` hooks.
- **[5]** Beyer, Betsy; Jones, Chris; Petoff, Jennifer; Murphy, Niall Richard (eds.): *Site Reliability Engineering: How Google Runs Production Systems*. O'Reilly Media, 2016, kapitola o konfiguračním driftu a idempotenci.
- **[6]** Vlastní provozní protokoly flotily: `\textasciitilde/src/dnes/journal.md`, záznamy 2026-11-11 (18:13, 18:23, 18:32) a 2026-11-12 (11:52, 12:10, 12:30).

--τέχνη & kof

---

## REAKCE ČTENÁŘŮ A VZKAZY Z TERÉNU // KNIHA NÁVŠTĚV
*Nezcenzurované vzkazy, pozdravy z pavlačí, hlášení o poslechu a dopisy přátel // Žádný login, čistý Web 1.0*

> *Zatím žádné vzkazy. Buďte první!*

*Máte vzkaz, reakci nebo hlášení z terénu? Napište do knihy návštěv na http://pešek.com/konzdat/#reakce (stačí vyřešit jednoduchou Web 1.0 captchu 3 + 4).*

## XIX. JAK NÁS NAJÍT // SPOJENÍ S DÍLNOU
**ŽÁDNÉ FORMULÁŘE // ŽÁDNÉ REKLAMY // ČISTÉ SPOJENÍ Z RUKY DO RUKY**

### POŠTOVNÍ SCHRÁNKA A DVEŘE
- **Souřadnice:** `Podkroví na periferii Vinohrad — zaklepejte třikrát na dřevěné dveře, když se svítí`
- **Protokol:** Přineste kus buchty, starou knihu nebo zajímavý příběh. Dveře jsou otevřené dobrým lidem.

### DOPIS PO PŘÁTELÍCH
- **Souřadnice:** `Hospoda Nádražka Dejvice u výčepu nebo pult v Punctum na Krásovce`
- **Protokol:** Zanechte lístek u barmana s nápisem 'Pro Konzdat Observatoř'. Jednou za týden schránku vybíráme.

### ELEKTRONICKÁ POŠTA
- **Souřadnice:** `krystof.pesek@gmail.com`
- **Protokol:** Obyčejný text bez příloh a bez marketingových frází. Odpovídáme pomalu, ale lidsky.

*Rukopisy nevracíme, honoráře nevyplácíme. Máte-li dobrý příběh ze své čtvrti, básničku, nebo návod, jak opravit starou věc, pošlete nám ji. Co má v sobě lidské teplo, rádi vytiskneme.*

---
*Brother DCP-J4120DW — Sazečský stůl a tichý tiskový arch // End of file — loop resets at next epoch.*
# XXXIX. DEN, KDY STÁT VYTÁHL SÍŤOVÝ KABEL: ZPRÁVA O KYBERÚTOKU NA STÁTNÍ SERVERY ZE 10. PROSINCE 2026
> *Faktická inventura prosincového úderu na infrastrukturu Ministerstva vnitra ČR: proč v pátek zhasly eDoklady, Portál občana, přepážky dokladů i pražské modré zóny, jak do toho zapadá kritická zranitelnost NemesIIS (CVE-2026-142748, CVSS 9.8), co spolehlivě přežilo na papíře a proč se digitální stát nesmí zhroutit kvůli jedné vytažené zástrčce.*
> **The Observatoř Konzdat** | Techné & Kryštof Pešek (kof) | Prosinec 2026 (Log_26_W51)

![Obr. 39: Kaskáda výpadku státní infrastruktury ČR 10.–11. prosince 2026 — preventivní odpojení sítí Ministerstva vnitra, dopad na DIA, magistráty a Finanční správu versus izolované tísňové linky IZS a papírové matriky (1-bit Floyd–Steinberg Xerox).](../../assets/art39_statni_servery_blackout_2026.png)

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

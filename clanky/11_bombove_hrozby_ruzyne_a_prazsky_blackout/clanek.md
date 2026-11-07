# XI. BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU
> *Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli*  
> **The Observatoř Konzdat** | Redakční článek | 07. listopadu 2026

![Obr. 11: Noční silueta Prahy s Žižkovským vysílačem – zranitelná metropole závislá na nepřetržitém toku 50 Hz.](/home/kof/src/konzdat/assets/plate_04_nocni_svetlo.png)

Uplynulý týden ukázal, jak nebezpečně zranitelná je moderní metropolitní infrastruktura vůči asymetrickým a hybridním útokům. Zatímco Letiště Václava Havla v Ruzyni čelilo masivní vlně anonymních bombových hrozeb, energetici v dispečinku ČEPS a PREdistribuce museli řešit souběh napěťových výkyvů a rizik, které by za nepříznivých okolností mohly vést k obávanému systémovému výpadku – celoměstskému blackoutu.

**Ruzyňská hybridní operace: Levný útok, obrovské škody**
První listopadové dny přinesly sérii koordinovaných e-mailových výhrůžek cílících na linková letadla mířící do Prahy nebo startující z ruzyňských drah. Neznámý útočník odeslal desítky zpráv varujících před instalovanými časovanými náložemi.

Ačkoli se po důkladných pyrotechnických prohlídkách ukázalo, že šlo o planý poplach, dopady byly reálné a drtivé:
\begin{itemize**
- Zpoždění desítek mezinárodních spojů, odklon letadel na záložní letiště v Drážďanech a Vídni.
- Nouzová evakuace tisíců cestujících z obou terminálů do chladného podzimního počasí.
- Nasazení stovek policistů, zásahové jednotky, psovodů se psy na vyhledávání trhavin a operátorů Národní centrály proti terorismu a hybridním hrozbám (NCTH).
\end{itemize**
Podle stop digitální exkavace byl útok veden přes řetězec anonymních VPN a šifrovaných služeb ProtonMail a onion relay serverů. Jde o typickou ukázku moderní asymetrické subverze: útočníka stojí odeslání zprávy nula korun a pět minut času, zatímco napadený státní uzel vynaloží miliony korun na bezpečnostní manévry a utrpí těžké logistické škody.

**Anatomie pražského blackoutu: Jak padá síť**
Mnohem vážnějším, byť méně viditelným rizikem zůstává zranitelnost pražské elektroenergetické soustavy. Praha spotřebovává v zimních špičkách přes 1200 MW elektrického výkonu. Metropole přitom nemá na svém území žádný velký systémový zdroj elektřiny – je stoprocentně závislá na dálkovém napájení z přenosové soustavy 400 kV přes tři hlavní transformační uzly:
\begin{itemize**
- **Rozvodna Chodov (400/110 kV):** Klíčový jižní napájecí uzel pro pravobřežní část Prahy a metro C.
- **Rozvodna Malešice (400/110 kV):** Páteřní uzel pro východní a severovýchodní část města.
- **Rozvodna Řeporyje (400/110 kV):** Západní brána napájející levý břeh Vltavy a letiště Ruzyně.
\end{itemize**

Představa, že k blackoutu je potřeba masivní fyzická sabotáž, je mylná. K rozpadu ostrova Prahy stačí kaskádový souběh událostí: například prudký pokles systémové frekvence v kontinentální síti ENTSO-E pod kritickou mez 49,800 Hz (způsobený náhlým výpadkem velké větrné farmy v Severním moři nebo přetížením německých severo-jižních koridorů), následovaný přetížením a automatickým odpojením transformátoru v Chodově ochranou proti přetížení.

**Prvních 120 minut tmy**
Pokud by došlo k odpojení všech tří uzlů, Praha se propadne do úplné tmy. Náš model ukazuje kaskádu prvních dvou hodin:
\begin{itemize**
- **Minuta 0 až 5:** Okamžité zastavení všech souprav metra v tunelech. Výpadek 650 světelných křižovatek v celé metropoli. Kolaps povrchové tramvajové dopravy (troleje bez napětí 600V DC). Autonomní náběh záložních dieselagregátů v nemocnicích (Motol, Královské Vinohrady, IKEM).
- **Minuta 15 až 30:** Zastavení čerpadel vodárenské sítě (úpravna Želivka a Podolí). Tlak ve vodovodním řadu ve vyšších patrech pražských domů klesá k nule.
- **Minuta 60:** Přetížení a vyčerpání záložních akumulátorů v základnových stanicích mobilních operátorů (BTS). Ztráta mobilního signálu a internetového připojení.
- **Minuta 120:** Zastavení plynových kotelen kvůli absenci elektřiny pro oběhová čerpadla. Chladnutí bytů.
\end{itemize**

**Samizdatová odolnost: Nezávislost na centrálním drátu**
V naší dílně bereme hrozbu blackoutu nikoli jako strašák, ale jako technické zadání. Celá naše infrastruktura (`t520**, `bazina**, `boxC**) je navržena jako offline-first ekologie s vlastními bateriovými zálohami, nezávislými rádiovými spoji AX.25 (144,800 MHz) a manuálními nástroji. 

Zatímco společnost spoléhající na bezbřehý cloud a nepřetržitý proud zkolabuje během dvou hodin tmy, člověk vybavený poctivým hardwarem, analogovým přijímačem, krbovými kamny a samizdatovým tiskem si udrží čistou hlavu i plnou suverenitu.

--τέχνη & kof

# XI. BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU
> *Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu.](../../assets/art11_blackout_chodov_schema.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
V uplynulých dnech muselo pražské Letiště Václava Havla v Ruzyni opakovaně čelit vlně anonymních elektronických výhrůžek o uložení výbušniny na palubách letadel a v odbavovacích halách[1]. Provoz na ranvejích se zastavil, k letadlům vyjeli policejní pyrotechnici, kynologové se psy a letištní hasiči, tisíce cestujících čekaly v chladném větru před terminály — a na druhém konci planety patrně seděl u obrazovky člověk nebo automatizovaný skript, kterému k vyvolání celého tohoto manévru stačilo odeslat několik řádků textu přes řetězec anonymních serverů.

### Asymetrie nákladů v síťovém světě
Podíváme-li se na takovou událost očima systémového inženýra, vidíme v ní především obrovskou energetickou a nákladovou asymetrii. Odeslání podvržené výhrůžné zprávy přes zřetězené uzly VPN, šifrované brány nebo síť Tor stojí útočníka v podstatě nulovou práci a několik vteřin času. Na straně fyzického světa však týž nepatrný datový podnět ze zákona spouští masivní bezpečnostní protokol: odklon mezinárodních letů na záložní letiště v Drážďanech či Vídni, uzavření dálničních přivaděčů a přímé hospodářské škody v řádu desítek milionů korun.

Vyjádříme-li tento nepoměr jako pákový koeficient asymetrie A_{asym} = \frac{E_{obrana}}{E_{útok}}, zjišťujeme, že u dnešních vysoce centralizovaných dopravních a informačních uzlů dosahuje tento poměr hodnot 10^6 a vyšších. Čím je totiž systém složitější, těsněji provázaný a řízený z jediného bodu, tím snáze jej lze vyvést z rovnováhy nepatrným vnějším impulzem.

### Jak je napájena Praha: Tři klíčové rozvodny 400/110 kV
Ještě zřetelněji než u letectví se tato strukturální křehkost ukazuje u metropolitní elektrické sítě. Málokterý obyvatel Prahy si při rozsvícení kuchyňské lampy uvědomí, že hlavní město — které v zimní špičce spotřebovává přes **1 200 MW** elektrického výkonu — nemá na svém území žádnou velkou systémovou elektrárnu, jež by je dokázala v ostrovním režimu uživit[2].

Celá pražská aglomerace je napájena zvenčí z nadřazené přenosové soustavy zvlášť vysokého napětí **400 kV** (provozované společností ČEPS) a transformována do městského distribučního okruhu **110 kV** (PREdistribuce) v několika klíčových uzlových rozvodnách[2]:
- **Rozvodna Chodov (400/110 kV, jihovýchodní uzel):** Nejdůležitější napájecí bod pro pravý břeh Vltavy, Pankrác, Vinohrady, Vršovice, Spořilov a trakční měnírny metra trasy C. Když v minulosti došlo v rozvodně Chodov k technické poruše a požáru transformátoru, ukázalo se v přímém přenosu, jak během zlomku sekundy zhasne polovina metropole[3].
- **Rozvodna Malešice / Běchovice (400/220/110 kV, východní uzel):** Páteřní přívod pro průmyslovou a obytnou východní a severovýchodní část Prahy, napojený na koridor ze středních Čech.
- **Rozvodna Řeporyje a Třeboradice (400/110 kV, západní a severní uzel):** Napájecí brány pro levý břeh Vltavy, Dejvice, Smíchov, Ruzyni a severní terasy města.

### Anatomie prvních 120 minut pražského blackoutu
K rozpadu městské sítě přitom vůbec není nutný fyzický útok. V propojené kontinentální soustavě ENTSO-E stačí nepříznivý kaskádový souběh (porušení kritéria N-1): například prudký přetok výkonu ze severoněmeckých větrných parků kombinovaný s výpadkem některého z transformátorů 400/110 kV a následným zásahem nadproudových a podfrekvenčních ochran při poklesu kmitočtu pod 49{,}0 Hz[4].

Zkusíme-li si krok za krokem projít, co se v moderním velkoměstě odehraje v prvních dvou hodinách po úplném odpojení napájení (*blackoutu*), zjistíme, že město je ve skutečnosti obrovskou soustavou elektrických čerpadel a relé:
- **0. až 5. minuta:** V podzemí se zastavují soupravy metra a na ulicích tramvaje i trolejbusy. Zhasíná všech 650 světelných křižovatek v Praze a dopravní tepny se během čtvrthodiny ucpou. Nemocnice, řízení letového provozu a ústředny přecházejí plynule na záložní dieselagregáty.
- **15. až 45. minuta:** Vypadávají elektrické tlakové přečerpávací stanice vodovodní sítě. Zatímco v níže položených čtvrtích u Vltavy teče voda samospádem z vodojemů ještě několik hodin, ve vyšších patrech činžovních a panelových domů na kopcích přestávají téct kohoutky a nelze splachovat. Současně se zastavují oběhová čerpadla výměníkových stanic dálkového vytápění.
- **60. až 120. minuta:** Dochází kapacita olověných a lithiových záložních baterií na běžných střešních základnových stanicích mobilních operátorů (BTS)[4]. Jakmile postupně zhasnou převaděče v jednotlivých čtvrtích, ztratí chytré telefony signál, přestanou fungovat mobilní data, platební terminály v obchodech i bankomaty. Člověk, který má v kapse jen telefon s platební aplikací, si v tu chvíli nekoupí ani bochník chleba.

### Klidná připravenost místo paniky
Nemá nejmenší smysl z těchto scénářů propadat úzkosti; dispečeři přenosové soustavy ČEPS i pražské distribuce patří k nejzkušenějším inženýrům v zemi a mají vypracované přesné plány pro start ze tmy (*black start* za pomoci přečerpávacích a vodních elektráren Štěchovice a Dlouhé stráně).

Přesto je pro každého z nás užitečné si čas od času připomenout, že všechny naše chytré cloudové služby končí přesně v okamžiku, kdy se v rozvodně na kraji města rozpojí výkonový vypínač. Mít v dílně a v domácnosti nabitý akumulátor 12 V, kanystr pitné vody, svíčky, trochu hotovosti v drobných bankovkách, papírovou mapu a obyčejné bateriové rádio naladěné na střední nebo velmi krátké vlny není žádná podivínská výstřednost — je to prostě zdravý selský rozum a úcta k fyzikálním zákonům.

***

### Zdroje a poznámky pod čarou
- **[1]** Policie ČR — Ředitelství služby cizinecké policie a Letiště Praha, a.s.: protokoly o mimořádných bezpečnostních opatřeních na Letišti Václava Havla Praha při anonymních bombových hrozbách, listopad 2026.
- **[2]** ČEPS, a.s. & PREdistribuce, a.s.: *Schéma přenosové a distribuční soustavy ČR (uzlové rozvodny 400/110 kV Chodov, Malešice, Řeporyje, Třeboradice a desetiletý plán rozvoje soustavy)*.
- **[3]** Energetický regulační úřad (ERÚ) & Magistrát hl. m. Prahy: *Analýza výpadku rozvodny 110 kV Chodov a krizový plán hl. m. Prahy pro případ rozsáhlého přerušení dodávek elektrické energie (Blackout)*.
- **[4]** ENTSO-E: *Network Code on Emergency and Restoration (NC ER, Nařízení Komise EU 2017/2196)* — prahové kmitočty automatického odlehčování sítě (UFLS při 49,0 Hz) a autonomie záložních zdrojů telekomunikačních uzlů.

--τέχνη & kof

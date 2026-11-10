# XI. BOMBOVÉ HROZBY NA RUZYNI A ANATOMIE PRAŽSKÉHO BLACKOUTU
> *Hybridní anonymní vydírání na Letišti Václava Havla a technická analýza rizik kolapsu přenosové soustavy v metropoli*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 11: Topologie tří klíčových rozvoden 400/110 kV (Chodov, Malešice, Řeporyje) a 120minutová kaskáda pražského blackoutu.](../../assets/art11_blackout_chodov_schema.png)

V uplynulých dnech muselo pražské Letiště Václava Havla na Ruzyni opakovaně čelit anonymním výhrůžkám o uložení výbušniny. Provoz se zastavil, na plochu vyjeli pyrotechnici a hasiči, cestující čekali v halách — a na druhém konci planety patrně seděl člověk, kterému k vyvolání celého tohoto manévru stačilo odeslat několik řádků textu přes anonymizovaný poštovní server.

### Nepoměr nákladů v síťovém světě
Podíváme-li se na takovou událost očima systémového inženýra, vidíme v ní především obrovskou asymetrii. Odeslání falešné zprávy přes zřetězené VPN uzly nebo brány sítě Tor nestojí útočníka téměř žádnou práci ani peníze. Na straně fyzického světa však týž podnět ze zákona spouští složitý bezpečnostní protokol: výjezd desítek složek, odklon letadel a škody v řádu milionů korun.

Je to obecnější vlastnost dnešních propojených systémů: čím je infrastruktura centralizovanější a složitější, tím snáze ji lze vyvést z rovnováhy nepatrným vnějším impulzem.

### Jak je napájena Praha: tři klíčové rozvodny
Ještě zřetelněji se tato křehkost ukazuje u elektrické sítě. Praha jako město v sobě nemá žádný velký zdroj elektrického výkonu, který by ji dokázal samostatně uživit. Celá metropole je napájena zvenčí prostřednictvím nadřazené přenosové soustavy 400 kV a transformována do městského okruhu 110 kV ve třech hlavních uzlech:
- **Rozvodna Chodov (400/110 kV):** Klíčový jižní uzel, jehož porucha v minulosti již několikrát ukázala, jak rychle může zhasnout pravý břeh Vltavy.
- **Rozvodna Malešice / Běchovice:** Východní napájecí větev pro průmyslové a obytné čtvrtě.
- **Rozvodna Řeporyje / Třeboradice:** Západní a severní přívod do metropole.

### Co se děje při výpadku v prvních dvou hodinách
Zkusíme-li si představit současný výpadek dvou z těchto uzlů, zjistíme, že moderní město je vlastně soustavou čerpadel a relé závislých na nepřetržitém přísunu proudu:
- **0. až 5. minuta:** Zastavují se soupravy metra a tramvají, zhasíná řízení křižovatek. Nemocnice a letiště přecházejí plynule na dieselagregáty.
- **15. až 45. minuta:** Vypadávají tlakové přečerpávací stanice vodovodní sítě ve vyšších patrech panelových a činžovních domů a oběhová čerpadla dálkového vytápění.
- **60. až 120. minuta:** Dochází kapacita záložních baterií na běžných základnových stanicích mobilních operátorů (BTS). Jakmile zhasnou převaděče na střechách, přestávají fungovat mobilní telefony i platební terminály v obchodech.

Nemá smysl z toho propadat panice; přenosová soustava ČEPS je řízena velmi zkušenými dispečery a má své kruhové zálohy. Přesto je dobré si čas od času připomenout, že všechny naše chytré aplikace končí přesně v okamžiku, kdy se v transformátoru na kraji města rozpojí jistič — a že mít v dílně nabitou baterii, kanystr vody, trochu hotovosti a funkční rádio na kličku není žádná výstřednost, ale prostá opatrnost.

--τέχνη & kof

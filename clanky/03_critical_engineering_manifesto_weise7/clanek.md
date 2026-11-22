# III. MANIFEST KRITICKÉHO INŽENÝRSTVÍ, STUDIO WEISE7 A INTERVENCE NA HRANĚ ZÁKONA
> *Kompletní autorizovaný překlad manifestu, mise Weise7 v Neuköllnu, policejní hrozby BKA pro PRISM a nejnovější intervence (2021–2026)*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 3: Vektorový znak The Critical Engineering Working Group (Julian Oliver, Gordan Savičić, Danja Vasiliev, Berlin).](../../assets/ce_logo_mono.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Aniž bychom si to v každodenním provozu plně uvědomovali, naše současná kultura, jazyk i způsob, jakým přemýšlíme o světě, jsou formovány technickými nástroji daleko více, než je na první pohled zřejmé[1]. Většinu programů, sítí a zařízení jsme si zvykli přijímat pouze pasivně jako uzavřené černé skříňky (*black boxes*), jejichž povrch je vyleštěný do přívětivého uživatelského rozhraní. Přijmeme-li však roli pouhého poslušného spotřebitele, přijímáme s ní nevědomky i zájmy, předsudky a omezení toho, kdo daný přístroj zkonstruoval.

Právě z této úvahy vzešla v říjnu roku 2011 v berlínské čtvrti Neukölln práce trojice inženýrů, umělců a hackerů — Juliana Olivera, Gordana Savičiće a Danji Vasilieva — nazvaná *The Critical Engineering Manifesto* (Manifest kritického inženýrství)[2]. Protože tento programový text tvoří už patnáct let jeden ze základních pilířů naší práce v Observatoři a v repozitáři `~/src`, uvádíme zde jeho úplný český překlad všech jedenácti bodů (číslovaných po programátorském způsobu od nuly):
- Kritický inženýr považuje Inženýrství za nejvlivnější jazyk naší doby, jenž utváří způsob, jakým se pohybujeme, komunikujeme a myslíme. Prací Kritického inženýra je tento jazyk studovat a využívat tak, aby odhaloval jeho vliv.
- Kritický inženýr považuje každou technologii, na které je člověk závislý, za výzvu a zároveň za hrozbu. Čím větší je závislost na určité technologii, tím větší je potřeba zkoumat a odhalovat její vnitřní fungování — bez ohledu na vlastnická práva či zákonná omezení.
- Kritický inženýr zvyšuje povědomí o tom, že s každým technologickým pokrokem je zpochybňována naše technicko-politická gramotnost.
- Kritický inženýr dekonstruuje a podněcuje podezření vůči bohatým uživatelským prožitkům (*rich user experiences*).
- Kritický inženýr vidí skrze „úžas z provedení“ (*awe of implementation*), aby určil metody vlivu a jejich konkrétní dopady.
- Kritický inženýr si uvědomuje, že každé inženýrské dílo přetváří svého uživatele úměrně tomu, jak moc je na něm uživatel závislý.
- Kritický inženýr rozšiřuje pojem „stroj“, aby obsáhl vzájemné vztahy zahrnující zařízení, těla, agenty, síly a sítě.
- Kritický inženýr sleduje prostor mezi výrobou a spotřebou technologie. Rychlým reagováním na změny v tomto prostoru odhaluje momenty nerovnováhy a klamu.
- Kritický inženýr čerpá z dějin umění, architektury, aktivismu, filozofie a vynálezectví, kde nachází příkladná díla Kritického inženýrství. Strategie a myšlenky z těchto oborů přejímá a nově nasazuje.
- Kritický inženýr si všímá, že psaný kód proniká do společenské a psychologické roviny, kde upravuje chování mezi lidmi a stroji. Snahou je rekonstruovat tato omezení skrze digitální vykopávky (*digital excavation*).
- Kritický inženýr považuje *exploit* — tedy využití nečekané zranitelnosti v systému — za nejžádoucnější formu odhalení pravdy.

### Ateliér Weise7 v Neuköllnu: Dílna místo bílé galerie
Fyzickou základnou této pracovní skupiny se stal ateliér **Studio Weise7** na adrese Weisestraße 7 v berlínském Neuköllnu[3]. Za povšimnutí zde stojí, jak zásadně se jejich přístup lišil od běžného „novomediálního umění“, které často jen nekriticky oslavuje nejnovější komerční hračky a projekční plochy.

Členové Weise7 pracovali jako skuteční systémoví inženýři: brali telekomunikační protokoly, směrovače, rádiové spektrum a síťové pakety jako sochařský materiál. Ve svých otevřených dílnách (*Networkshop*, *UNIX CLI*, *Othernet*) učili lidi číst surový síťový provoz v programu `tcpdump`, stavět nezávislé lokální sítě a rozumět tomu, co jejich přístroje dělají ve chvíli, kdy se nikdo nedívá.

### Když inženýrské dílo narazí na kriminální policii (PRISM a Newstweek)
Důsledné naplňování prvního a desátého bodu manifestu — tedy zkoumání technologií bez ohledu na vlastnická práva a využívání zranitelností jako nástroje poznání — přivedlo skupinu několikrát do přímého střetu se státní mocí:
- **Newstweek (2011, Zlatá Nica na Prix Ars Electronica):** Julian Oliver a Danja Vasiliev zkonstruovali nenápadnou krabičku vypadající jako obyčejná elektrická rozdvojka nebo nabíječka do zásuvky. Když ji zapojili ve veřejné kavárně, krabička začala na místní síti Wi-Fi provádět směrovací zásah (*ARP spoofing*) a lidem, kteří si v kavárně četli zpravodajské servery, v reálném čase přepisovala titulky a fotografie v prohlížeči[4]. Ukázali tak názorně, jak křehká je iluze důvěryhodnosti nešifrovaného webu.
- **The Transparency Grenade (2012):** Funkční miniaturní počítač se směrovým mikrofonem a síťovým skenerem uzavřený v průhledném odlitku sovětského ručního granátu F1. Po „odjištění“ pojistky začal přístroj zachytávat okolní zvuk i síťové pakety a vynášet je z uzavřených jednacích místností na veřejný server.
- **PRISM: The Beacon Frame (Transmediale 2014) a zásah BKA:** Největší rozruch vyvolala instalace na berlínském festivalu Transmediale v Domě kultur světa (HKW) v lednu 2014, krátce po odhaleních Edwarda Snowdena. Autoři v sále postavili funkční věž se softwarově definovaným rádiem (SDR) a základnovou stanicí GSM (*IMSI-catcher*), která v reálném čase demonstrovala, jak státní zpravodajské služby plošně zachytávají identifikátory mobilních telefonů a posílají na ně varovné SMS. Vedení budovy tehdy propadlo panice a pod pohrůžkou okamžitého zásahu německé Spolkové kriminální policie (**BKA**) a trestního stíhání za nelegální provoz vysílače donutilo autory přístroj odpojit[5].

### Pokračování myšlenky v roce 2026
I po uzavření původní desetileté etapy společného berlínského ateliéru (2011–2021) zůstává myšlenka kritického inženýrství živá — ať už v environmentálních a síťových pracích Juliana Olivera (např. obranné pasti proti korporátním AI crawlerům), ve výzkumu Gordana Savičiće v Salzburgu, nebo v pedagogické práci Danji Vasilieva na Merz Akademie ve Stuttgartu. Jejich manifest nám připomíná jednoduchou pravdu: svoboda v digitálním věku nezačíná prosbou o lepší podmínky služby, ale odvahou vzít do ruky šroubovák, otevřít kryt stroje a podívat se, kam skutečně vedou jeho dráty.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof: *Processing Beta*, kap. *Úvodem — Hovoříme-li o stroji* (o vztahu mezi tvůrcem algoritmu, nástrojem a myšlenkovým prostorem uživatele), Praha 2014/2026.
- **[2]** Oliver, Julian, Savičić, Gordan & Vasiliev, Danja: *The Critical Engineering Manifesto*. Berlín, říjen 2011, publikováno pod licencí Creative Commons Attribution-NoDerivs 3.0 Unported (`https://criticalengineering.org`).
- **[3]**Oliver, J., Savičić, G. & Vasiliev, D. (eds.): *The Critical Engineering Working Group: 2011–2021*. Monografie a dokumentace projektů ateliéru Studio Weise7 (Weisestraße 7, Berlin-Neukölln).
- **[4]** Archiv Prix Ars Electronica 2011, Linec: dokumentace vítězného projektu *Newstweek* v kategorii Interactive Art (manipulace paketů přes ARP spoofing na lokální bezdrátové síti).
- **[5]** Dokumentace festivalu *Transmediale 2014: Afterglow*, Haus der Kulturen der Welt (HKW), Berlín, leden 2014: záznam o odpojení instalace *PRISM: The Beacon Frame* pod hrozbou zásahu Spolkového kriminálního úřadu (Bundeskriminalamt, BKA) podle § 148 německého telekomunikačního zákona (TKG).

--τέχνη & kof

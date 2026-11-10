# XIV. 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.](../../assets/art14_tcf_consent_fanout.png)

### I. RANNÍ OPTICKÝ KLAM: ZELENÉ TLAČÍTKO

Stojíte v ranní sychravé mlze na tramvajové zastávce na Seifertově ulici. V jedné ruce držíte horký plecháček s kávou, druhou rukou v kapse vytáhnete telefon, abyste se podívali, kdy jede tramvaj, nebo si přečetli zprávu.

Než se vám však načte jediná věta, displej ztmavne a přes celou obrazovku se rozlije obrovské vyskakovací okno:

> „Vážíme si vašeho soukromí. My a naši partneři používáme cookies a další technologie k personalizaci obsahu a analýze provozu.“

V dolní části okna svítí velké, oblé, uklidňující a přátelsky **zelené tlačítko**: **„Rozumím a přijímám vše“**. Hned vedle něj — nebo ještě lépe schovaný kdesi v rohu jako nevýrazný šedý text — se krčí odkaz: *„Nastavení partnerů a oprávněný zájem“*.

Spěcháte. Tramvaj už drnčí na kolejích. Prst automaticky klepne na zelené tlačítko. Zabere to přesně dvě desetiny sekundy. Načte se článek. Máte pocit, že jste povolili webu uložit malé textové razítko.

Ve skutečnosti jste však během těch dvou desetin sekundy **právně podepsali mnohostrannou syndikovanou smlouvu o sdílení dat s 900 nezávislými korporacemi, datovými brokery a sledovacími agenturami po celém světě**.

### II. ANATOMIE NEVIDITELNÉHO TRHU: TC STRING

Jak je technicky možné uzavřít stovky smluv jedním kliknutím? Za tímto mechanismem nestojí jednotliví programátoři webu, ale největší mezinárodní kartel digitální reklamy: **IAB Europe** (Interactive Advertising Bureau).

Když v roce 2018 vstoupilo v platnost nařízení GDPR, reklamní průmysl propadl panice. Základní axiom GDPR totiž zní: *„Osobní údaje lze zpracovávat pouze na základě svobodného, konkrétního, informovaného a jednoznačného souhlasu.“* Kdyby se lidé museli u každého reklamního brokeru zvlášť rozhodnout, 99 % lidí by řeklo ne — a stomiliardový byznys sledovacího kapitalismu by zkolaboval.

Proto IAB Europe vymyslelo systém jménem **TCF (Transparency and Consent Framework)**:
- **CMP (Consent Management Platform):** Lišta na webu je software pronajatý od platforem jako Didomi, OneTrust či Cookiebot.
- **TC String (kryptografická digitální známka):** CMP vygeneruje binární, base64 kódovaný řetězec znaků (např. `CPz8...AAAEAA.YAAAAAAAA`). Tento řetězec obsahuje soupis toho, kterému z 900 partnerů dáváte bianco šek na čtení zařízení.
- **Real-Time Bidding (RTB):** TC String je v milisekundách odeslán do celosvětové aukční sítě RTB. Než prohlížeč vykreslí první titulek, proběhne blesková aukce: IP adresa, typ telefonu, rozlišení, GPS a historie jsou odvysílány stovkám firem přihazujícím haléře.

Mezi těmito 900 partnery jsou Criteo, LiveRamp, PubMatic, The Trade Desk, Outbrain, Google, Amazon a desítky neprůhledných datových brokerů.

### III. KOGNITIVNÍ PAST: ÚNAVA A DARK PATTERNS

Jak je možné, že lidé takové šílenství potvrzují? Odpovědí je vyvolaná psychologická patologie zvaná **Consent Fatigue (únava ze souhlasu)** a nasazení **Dark Patterns (klamavých rozhraní)**:
- **Barevná asymetrie:** Tlačítko pro schválení je velké, zářivě zelené pod palec. Tlačítko pro odmítnutí chybí nebo je maskováno jako šedý text.
- **Asymetrie námahy (Friction):** K souhlasu stačí **1 kliknutí** (0.2 s). K odmítnutí musíte otevřít Nastavení a 900× ručně kliknout na přepínač, nebo pátrat po skrytém odkazu.
- **Podvod jménem „Oprávněný zájem“:** Reklamní systémy tvrdí, že sledovat vás za účelem profilování je jejich „oprávněným zájmem“, který platí automaticky, pokud proti němu nevznesete aktivní námitku u každého zvlášť.

Člověk v dešti nemá čas studovat 80 stránek textu. Klikne na zelenou. Reklamní lobby pak před soudy mává statistikami: *„85 % uživatelů nám dává nadšený souhlas!“*

### IV. ZÁSAH SOUDNÍHO DVORA EU (BŘEZEN 2024)

Tento podvod však narazil na odpor nezávislých aktivistů (NOYB Maxe Schremse) a evropských regulátorů.

Dne **7. března 2024 vynesl Soudní dvůr EU (CJEU, věc C-604/22)** přelomový rozsudek:
- **TC String je osobní údaj:** Kódovaný řetězec zachycující preference je ve spojení s IP adresou plnohodnotným osobním údajem chráněným GDPR.
- **IAB Europe je společný správce (Joint Controller):** IAB léta tvrdila, že je jen tvůrcem standardu. Soud to smetl: IAB nese plnou právní odpovědnost za nezákonné zpracování dat společně se všemi 900 vendory.
- **Fikce souhlasu padá:** Souhlas vynucený nepřehlednou spletí stovek firem a temnými vzorci **není a nikdy nebyl platným souhlasem podle práva**.

Zákon o digitálních službách (**DSA, čl. 25**) od roku 2024 navíc přímo zakazuje klamavá rozhraní. Tlačítko pro odmítnutí musí mít stejnou velikost a barvu jako tlačítko pro přijetí.

### V. PROČ TO STÁLE STRAŠÍ A CO SE CHYSTÁ?

Důvodem je tzv. **Compliance Lag** a setrvačnost kapitálu:
- **Pomalost vymáhání:** Národní úřady (včetně ÚOOÚ) jsou personálně poddimenzované a velká média hrají o čas.
- **Vyděračská finta „Pay or Okay“:** Vydavatelé přešli k nátlaku: *„Buď zaplatíte 79 Kč měsíčně, nebo musíte souhlasit s předáním dat našim partnerům.“* EDPB však v dubnu 2024 vydal stanovisko, že u velkých platforem a médií je i tento model v rozporu s GDPR.

### Co se neúprosně chystá v letech 2026–2027?
- **Povinnost respektovat signály prohlížeče (GPC):** Připravuje se evropské ukotvení standardu *Global Privacy Control*. Pokud máte v prohlížeči nastaveno „Nesledovat“, web nesmí žádné okno vůbec zobrazit a musí vás automaticky považovat za odmítnuté.
- **Pád sledovacího RTB:** Reklamní trh bude donucen vrátit se ke **kontextové reklamě** (čtete o autech, vidíte reklamu na pneumatiky bez sledování identity).

### VI. LIDSKÁ SEBEOBRANA NA VLASTNÍM ŽELEZE

Zatímco se právníci v Bruselu přetahují o odstavce, my v naší dílně nečekáme:
- **Lokální DNS sinkhole (Pi-hole / AdGuard na uzlu `boxC`):** Žádný požadavek na sledovací domény z TCF seznamu se z našich počítačů nedostane ven. Domény končí v černé díře `0.0.0.0`.
- **uBlock Origin:** Žádný kód CMP platformy se v prohlížeči nespustí.
- **Návrat k malému webu (Small-Web):** Čisté statické HTML bez cizích skriptů.

Až příště uvidíte na displeji zářivě zelené tlačítko, vzpomeňte si: v té malé zelené ploše je zabalen digitální biřic, který vás chce prodat devíti stovkám překupníků. Neklikejte. Odmítněte, zablokujte — anebo ten komerční web prostě zavřete.

--τέχνη & kof

# XIV. 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o naše data se právě chystá.*  
> **The Observatoř Konzdat** | Kritická analýza dohledu & práva | 07. listopadu 2026

---

### I. Ranní optický klam: Zelené tlačítko na rohu ulice

Stojíte v ranní sychravé mlze na tramvajové zastávce na Seifertově ulici. V jedné ruce držíte horký plecháček s kávou, druhou rukou v kapse vytáhnete telefon, abyste se podívali, kdy jede devítka, nebo si přečetli stručnou ranní zprávu. 

Než se vám však načte jediná věta, displej ztmavne a přes celou obrazovku se rozlije obrovské vyskakovací okno:
*„Vážíme si vašeho soukromí. My a naši partneři používáme cookies a další technologie k personalizaci obsahu a analýze provozu.“*

V dolní části okna svítí velké, oblé, uklidňující a přátelsky **zelené tlačítko**: **„Rozumím a přijímám vše“** (případně *„Povolit vše“* či *„Souhlasím“*). Hned vedle něj — nebo ještě lépe schovaný kdesi v rohu jako nenápadný, šedý, podtržený odkaz s velikostí písma 8 bodů — se krčí text: *„Nastavení partnerů a oprávněný zájem“*.

Spěcháte. Tramvaj už drnčí na kolejích z kopce od Olšan. Prst automaticky klepne na zelené tlačítko. Zabere to přesně dvě desetiny sekundy. Načte se článek.

Máte pocit, že jste právě udělali banální věc: povolili jste webu uložit si malé textové razítko do mezipaměti, aby si pamatoval, že jste to vy.

Ve skutečnosti jste však během těch dvou desetin sekundy **právně podepsali a ratifikovali mnohostrannou syndikovanou smlouvu o sdílení dat s 900 nezávislými korporacemi, datovými brokery a sledovacími agenturami po celém světě**.

---

### II. Anatomie neviditelného trhu: Co je to TC String a TCF?

Jak je technicky možné uzavřít stovky smluv jedním kliknutím? Za tímto mechanismem nestojí jednotliví programátoři webových stránek, ale největší mezinárodní kartel digitální reklamy na světě: **IAB Europe** (Interactive Advertising Bureau).

Když v roce 2018 vstoupilo v platnost evropské nařízení GDPR, reklamní průmysl propadl panice. Základní axiom GDPR totiž zní: *„Osobní údaje lze zpracovávat pouze na základě svobodného, konkrétního, informovaného a jednoznačného souhlasu.“* Kdyby se lidé museli u každého reklamního brokeru zvlášť rozhodnout, zda chtějí být sledováni, 99 % lidí by řeklo ne — a stomiliardový byznys sledovacího kapitalismu (Surveillance Capitalism) by přes noc zkolaboval.

Proto IAB Europe vymyslelo systém jménem **TCF (Transparency and Consent Framework)**:

```text
       [UŽIVATEL: 1 KLIK NA "SOUHLASÍM"]
                       │
                       ▼
       [CMP: Consent Management Platform]
                       │ Generuje binární řetězec:
                       ▼
       [TC STRING: "CPz8...AAAEAA.YAAAAAAAA"]
                       │
         ┌─────────────┴─────────────┐
         ▼                           ▼
[Real-Time Bidding (RTB)]   [900+ "PARTNERŮ" / VENDORS]
 - Okamžitá aukce impresí    - Criteo, LiveRamp, PubMatic
 - IP adresa + GPS lokace    - The Trade Desk, Outbrain
 - Device Fingerprint        - Google, Amazon, Oracle Datacloud
```

1. **Consent Management Platform (CMP):** Ta zdánlivě nevinná lišta na webu není součástí redakčního systému. Je to software pronajatý od specializovaných platforem (Didomi, OneTrust, Cookiebot atd.).
2. **TC String (kryptografická digitální známka):** Jakmile klepnete na zelené tlačítko, CMP vygeneruje binární, base64 kódovaný řetězec znaků (např. `CPz8...AAAEAA.YAAAAAAAA`). Tento řetězec je váš digitální ortel. Obsahuje detailní soupis toho, kterému z 900 registrovaných „partnerů“ dáváte plný bianco šek na čtení vašeho zařízení.
3. **Vysílání do éteru (Real-Time Bidding):** Tento TC String je v milisekundách odeslán do celosvětové aukční sítě RTB. Než vám prohlížeč vykreslí první titulek, proběhne blesková aukce: vaše IP adresa, přesný typ vašeho telefonu, rozlišení displeje, poloha a nákupní historie jsou odvysílány stovkám firem, které v mikrosekundách přihazují haléře za právo zobrazit vám reklamu na půjčku nebo zlevněné máslo.

Mezi těmito 900 „partnery“ nejsou jen známé firmy jako Google či Meta. Jsou tam obskurní globální konglomeráty: Criteo, LiveRamp, PubMatic, The Trade Desk, Outbrain, Taboola a desítky neprůhledných datových brokerů, jejichž jediným smyslem existence je nakupovat fragmenty vašeho digitálního života a spojovat je do jednoho obřího behaviorálního profilu.

---

### III. Kognitivní past: Únava ze souhlasu a temné vzorce (Dark Patterns)

Jak je možné, že lidé takové šílenství dobrovolně potvrzují? Odpovědí je záměrně vyvolaná psychologická patologie zvaná **Consent Fatigue (únava ze souhlasu)** a systematické nasazení **Dark Patterns (klamavých uživatelských rozhraní)**:

- **Barevná asymetrie:** Tlačítko pro schválení je velké, zářivě zelené nebo modré, ergonomicky umístěné přímo pod palec. Tlačítko pro odmítnutí buď zcela chybí, nebo je maskováno jako nevýrazný text splývající s pozadím.
- **Asymetrie námahy (Friction Asymmetry):** K souhlasu se vším vám stačí **1 kliknutí** (0.2 sekundy). K odmítnutí musíte kliknout na *Nastavení*, otevře se seznam 900 přepínačů, a pokud chcete odejít bez sledování, musíte buď 900× ručně kliknout na přepínač, nebo složitě pátrat po skrytém odkazu *„Odmítnout vše“*.
- **Podvod jménem „Oprávněný zájem“ (Legitimate Interest):** Nejdrzejší trik reklamních korporací. I když jste v minulosti klikli na *Odmítnout marketingové cookies*, reklamní systémy zavedly druhou záložku. Tam tvrdí, že sledovat vás za účelem profilování je jejich *„oprávněným zájmem“*, který platí automaticky, pokud proti němu nevznesete aktivní námitku u každého jednotlivého brokera.

Člověk stojící na zastávce v dešti nemá čas studovat 80 stránek právního žargonu a 900 přepínačů. Klikne na zelenou. Reklamní lobby pak před soudy vítězoslavně mává statistikami: *„Podívejte se, 85 % uživatelů nám dává dobrovolný a nadšený souhlas!“*

---

### IV. Zásah Soudního dvora EU: TCF označeno za nezákonné (Březen 2024)

Tento gigantický podvod na půl miliardy Evropanů však narazil na tvrdý odpor nezávislých aktivistů (především organizace NOYB Maxe Schremse) a evropských regulátorů.

V únoru 2022 udělil Belgický úřad pro ochranu osobních údajů (APD) organizaci IAB Europe masivní pokutu a nařídil celou architekturu TCF přepracovat. Případ doputoval až k nejvyšší soudní instanci kontinentu.

Dne **7. března 2024 vynesl Soudní dvůr Evropské unie (CJEU, věc C-604/22)** přelomový rozsudek, který rozbil obranu reklamního průmyslu na prach:
1. **TC String je osobní údaj:** Soud rozhodl, že kódovaný řetězec zachycující preference uživatele je ve spojení s IP adresou plnohodnotným osobním údajem chráněným GDPR.
2. **IAB Europe je společný správce (Joint Controller):** IAB léta alibisticky tvrdila, že je jen „technickým tvůrcem standardu“ a s konkrétními daty nemá nic společného. Soud smetl tuto lež ze stolu: protože IAB nastavuje pravidla a architekturu celého systému, nese plnou právní odpovědnost za nezákonné zpracování dat společně se všemi 900 vendory.
3. **Fikce souhlasu padá:** Z rozsudku jednoznačně vyplývá, že souhlas vynucený nepřehlednou spletí stovek firem a temnými vzorci **není a nikdy nebyl platným souhlasem podle evropského práva**.

Navíc nový **Zákon o digitálních službách (Digital Services Act – DSA, čl. 25)** od roku 2024 přímo a výslovně zakazuje klamavá rozhraní (Dark Patterns). Tlačítko pro odmítnutí musí mít stejnou velikost, barvu a viditelnost jako tlačítko pro přijetí.

---

### V. Proč to na českém webu stále straší a co se chystá dál?

Pokud je to nezákonné, proč se vás téměř každý český zpravodajský portál stále ptá na 148 nebo 900 partnerů?

Důvodem je tzv. **Compliance Lag** a kolosální setrvačnost kapitálu:
- **Pomalost vymáhání:** Národní úřady (včetně českého ÚOOÚ) jsou personálně poddimenzované a velké mediální domy hrají o čas. Každý měsíc, kdy lišta funguje postaru, znamená miliony korun z programatické reklamy.
- **Nová vyděračská finta: „Pay or Okay“:** Když vydavatelé vidí, že lišty ztrácejí legální půdu pod nohama, přešli k vydírání: *„Buď nám zaplatíte 79 Kč měsíčně, nebo musíte kliknout na Souhlasím s předáním dat našim partnerům.“* Evropský sbor pro ochranu osobních údajů (EDPB) však v dubnu 2024 vydal stanovisko, že u dominantních platforem a velkých médií je i tento model v rozporu s GDPR, protože klade uživatele před nespravedlivé ultimátum.

#### Co se neúprosně chystá v letech 2026–2027?
1. **Zákonná povinnost respektovat signály prohlížeče (GPC / Automated Signals):** Konec klikání na lišty. Připravuje se evropské ukotvení standardu **Global Privacy Control**. Pokud máte v prohlížeči nebo operačním systému nastaveno *„Nesledovat“*, web nesmí žádné okno vůbec zobrazit a musí vás automaticky považovat za odmítnuté.
2. **Konec cookies třetích stran a pád RTB:** Architektura volného vysílání osobních údajů do aukčních systémů čelí likvidačním žalobám. Reklamní trh bude donucen vrátit se k tomu, co fungovalo desítky let před sledovacím morom: **ke kontextové reklamě** (když čtete o autech, zobrazí se reklama na pneumatiky, aniž by kdokoli musel vědět, kde jste spali a kolik máte na účtu).

---

### VI. Závěr: Obyčejná lidská sebeobrana na vlastním železe

Zatímco se právníci v Bruselu a Lucemburku přetahují o interpretaci odstavců, my v naší dílně nečekáme na to, až korporace dostanou rozum.

Proti 900 smlouvám jedním klikem existuje jediná spolehlivá obrana: **technická suverenita na vlastním hardwaru**:
- **Lokální DNS sinkhole (Pi-hole / AdGuard Home na uzlu `boxC`):** Žádný požadavek na sledovací domény z TCF seznamu se z našich počítačů ani telefonů nedostane ven na internet. Domény brokerů končí v černé díře na IP adrese `0.0.0.0`.
- **uBlock Origin a odmítnutí skriptů:** Žádný kód CMP platformy se v našich prohlížečích nespustí.
- **Návrat k malému webu (Small-Web) a textovým protokolům:** Skutečné informace nepotřebují sledovací aparát. Týdeník Samizdat, Gopher, Gemini, čisté statické HTML bez jediného cizího skriptu.

Až příště uvidíte na displeji zářivě zelené tlačítko lákající vás k bezstarostnému kliknutí, vzpomeňte si na to: v té malé zelené ploše není schována žádná ohleduplnost k vašemu soukromí. Je v ní zabalen digitální biřic, který vás chce prodat devíti stovkám překupníků. 

Neklikejte. Odmítněte, zablokujte — anebo ten komerční web prostě zavřete. Svět za oknem, ranní mlha nad městem a horká káva v plecháčku mají mnohem větší hodnotu než jejich aukční algoritmy.

--τέχνη & kof

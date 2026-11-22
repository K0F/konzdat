# XIV. 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.](../../assets/art14_tcf_consent_fanout.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Otevřete-li si dnes na telefonu nebo v počítačovém prohlížeči téměř jakoukoli běžnou zpravodajskou stránku, vyskočí na vás dříve než samotný článek rozměrná tabulka s otázkou na soukromí. Dole svítí velké, přátelsky zelené tlačítko *„Souhlasím a přijímám vše“*, zatímco možnost takový souhlas odmítnout bývá schovaná v nenápadném šedém odkazu vedoucím do spletité nabídky stovek zaškrtávacích políček.

Většina čtenářů nad tím v ranním spěchu mávne rukou a na zelené tlačítko klikne, aby už měla klid a mohla si přečíst pět vět o počasí nebo o dopravě. Zkusme se ale podívat s lupou v ruce na to, co se v tom zlomku sekundy pod povrchem webové stránky technicky a právně odehraje.

### Anatomie jednoho kliknutí: Standard IAB TCF a řetězec TC String
Rozkliknete-li si na takové liště drobný odkaz „Naši partneři“ (*Vendors*), nenajdete tam redakci daných novin, ale abecední seznam čítající obvykle **148 až 890 různých reklamních, analytických a datových korporací** rozesetých od Delaware a Londýna až po Singapur[1]. Celý tento mechanismus běží na průmyslovém standardu nazvaném **TCF (Transparency and Consent Framework, verze 2.2)**, který vyvinulo bruselské sdružení digitálního reklamního průmyslu *IAB Europe*.

Ve chvíli, kdy stisknete zelené tlačítko, sestaví JavaScriptová knihovna (*Consent Management Platform, CMP*) ve vašem prohlížeči binární bitové pole zakódované do znaků Base64, nazývané **TC String** (*Transparency and Consent String*)[1]:

```text
CPz8wAAPz8wAAEsACBENApCsAP_AAH_AAAqIDgF5gC7gG2g...
├── Bit 0..35:   Časová známka (Timestamp) a ID formuláře CMP
├── Bit 36..179: 24 účelů zpracování (sledování polohy, profilování...)
└── Bit 180..N:  Bitový vektor 1..890 schválených dodavatelů (Vendors)
```

Tento krátký textový řetězec se okamžitě uloží do vašeho prohlížeče a v následujících **50 až 120 milisekundách** — ještě dříve, než se na obrazovce vůbec vykreslí první odstavec článku — se rozletí do globální sítě okamžitých reklamních dražeb (*Real-Time Bidding, RTB*)[2].

V této bleskové aukci se stovkám přihlášených zprostředkovatelů (*data brokers*) předá nejen váš čerstvě „podepsaný“ řetězec souhlasu, ale spolu s ním i vaše IP adresa, rozlišení obrazovky, stav baterie, seznam nainstalovaných písem (*browser fingerprinting*) a přesná adresa článku, který se právě chystáte číst. Jediným pohybem ukazováčku jste tak de facto uzavřeli stovky souběžných smluv o zpracování osobních údajů se subjekty, jejichž jména jste v životě neslyšeli.

### Právní fikce a přelomový rozsudek Soudního dvora EU (C-604/22)
Ponecháme-li na chvíli stranou síťovou techniku a podíváme-li se na věc očima klasického občanského práva, narazíme na naprostý logický rozpor. Základním pilířem každého právního jednání i samotného evropského nařízení o ochraně osobních údajů (**GDPR**, čl. 4 odst. 11 a čl. 7)[3] je požadavek, aby byl souhlas *svobodný, konkrétní, informovaný a jednoznačný*.

Zkusme si položit jednoduchou kontrolní otázku: kdyby praxe vyžadovala přečíst si podmínky každého z 890 partnerů (každé o délce přibližně deset stran právního textu), musel by čtenář před otevřením jednoho novinového článku prostudovat přibližně **8 900 stran textu**, což při běžné rychlosti čtení zabere zhruba pětatřicet pracovních dnů. Тvrdit, že člověk klikající za půl vteřiny na zelené tlačítko udělil „informovaný a konkrétní souhlas“ osmi stům firmám, je čistá právní fikce vynucená únavou uživatele (*consent fatigue*) a manipulativním návrhem rozhraní (*dark patterns*).

Právě proti této praxi zasáhl v březnu 2024 přelomovým rozsudkem **Soudní dvůr Evropské unie ve věci C-604/22 (*IAB Europe v. Gegevensbeschermingsautoriteit*)**[4], na nějž v letech 2025 a 2026 navázala rozhodnutí belgického odvolacího soudu a Evropského sboru pro ochranu osobních údajů (EDPB)[5]. Soudní dvůr v Lucemburku postavil najisto dvě zásadní věci:
- **Samotný řetězec TC String je osobním údajem:** Protože lze tento kód ve spojení s IP adresou přiřadit ke konkrétnímu člověku a jeho preferencím, podléhá plné ochraně podle GDPR.
- **Sdružení IAB Europe nese odpovědnost jako společný správce:** Ten, kdo navrhne a vynucuje technický standard pro hromadný sběr souhlasů, se nemůže vymlouvat, že je jen neutrálním tvůrcem šablony. Současně sbor EDPB ve svém stanovisku ke schématu *„Pay or Okay“* potvrdil, že stavět občana před volbu „buď odevzdáš své soukromí stovkám reklamních firem, nebo zaplať“ narušuje samotnou podstatu svobodného souhlasu[5].

### Praktická sebeobrana v prohlížeči a na síti
Než se však tyto soudní rozsudky plně propíší do každodenní reality internetu, nemusíme čekat se založenýma rukama. V naší síti řešíme tento problém přímo u kořene ve třech vrstvách: na směrovači a uzlu `boxC` blokujeme domény reklamních dražeb na úrovni překladu jmen (DNS sinkhole), v prohlížečích používáme otevřený filtr **uBlock Origin** se zapnutými seznamy *EasyList Cookie* a rozšířením *Consent-O-Matic* (které lišty automaticky odmítá), a tam, kde to jde, odebíráme články přímo přes čistý protokol **RSS**. Svoboda čtení totiž nezačíná kliknutím na zelené tlačítko, ale čistou trubkou bez sledovacích přílepků.

***

### Zdroje a poznámky pod čarou
- **[1]** IAB Europe & IAB Tech Lab: *Transparency and Consent Framework (TCF v2.2) — Technical Specification for the Transparency and Consent String and Global Vendor List Format*, Brusel / New York 2023–2026.
- **[2]** Ryan, Johnny (Irish Council for Civil Liberties, ICCL): *The Biggest Data Breach: ICCL Report on Scale of Real-Time Bidding (RTB) Data Broadcasts in Europe and the US*, Dublin 2022–2025.
- **[3]** Nařízení Evropského parlamentu a Rady (EU) 2016/679 ze dne 27. dubna 2016 (Obecné nařízení o ochraně osobních údajů — GDPR), čl. 4 odst. 11, čl. 5, čl. 6 a čl. 7.
- **[4]** Rozsudek Soudního dvora Evropské unie (čtvrtého senátu) ze dne 7. března 2024 ve věci **C-604/22**, *IAB Europe proti Gegevensbeschermingsautoriteit (APD/GBA)*, ECLI:EU:C:2024:214.
- **[5]** European Data Protection Board (EDPB): *Opinion 08/2024 on Valid Consent in the Context of „Consent or Pay“ Models Implemented by Large Online Platforms*, přijato 17. dubna 2024, Brusel.

--τέχνη & kof

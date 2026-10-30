#!/usr/bin/env python3
"""
THE OBSERVATOŘ KONZDAT — EDITORIAL GENERATOR
Lidský, syrový, literární a autentický konzdat bez technického zápachu a nerdovského balastu.
V tradici Karla Čapka, Bohumila Hrabala, Ludvíka Vaculíka, Whole Earth Catalogu a podzemního tisku.
"""

import os
from datetime import datetime, timedelta
from lib.telemetry import harvest_all_context

def build_issue(issue_code=None):
    context = harvest_all_context()
    now = datetime.now()
    week_num = now.isocalendar()[1]
    if issue_code is None:
        issue_id = f"W{week_num}"
    else:
        issue_id = issue_code.upper()
    
    date_str = now.strftime("%B %d, %Y").upper()
    cycle_start = (now - timedelta(days=6)).strftime("%b %d").upper()
    cycle_end = now.strftime("%b %d, %Y").upper()
    cycle_str = f"7-DAY ENCLOSED CYCLE [{cycle_start} - {cycle_end}]"
    
    # Každé číslo má své vlastní křestní jméno, které promýšlíme společně podle událostí týdne
    issue_names = {
        "W44": "KLÍČ K HUSOVI, CÍL TÁBOR A CIBULOVÝ PERNÍK V KRYSTALU",
        "W45": "O TICHÉM VĚTRU POD VÍTKOVEM A KAMENNÝCH DOMECH"
    }
    issue_name = issue_names.get(issue_id, "KRONIKA ŽIVÉHO ČASU A VOLNÝCH NÁSTROJŮ")
    
    issue = {
        "issue_id": issue_id,
        "year": now.year,
        "week_number": week_num,
        "date_str": date_str,
        "title": "THE OBSERVATOŘ KONZDAT",
        "issue_name": issue_name,
        "issue_code": f"KONZDAT {issue_id}",
        "subtitle": f"{issue_name} // KRONIKA ŽIVÉHO ČASU A LIDSKÉHO DÍLA",
        "masthead": {
            "volume": f"KONZDAT {issue_id} — {issue_name}",
            "cycle": cycle_str,
            "deadline": "UZÁVĚRKA KAŽDÝ PÁTEK V 16:00 CET [STRIKTNÍ TISKOVÝ CYKLUS]",
            "license": "ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // VOLNÉ DÍLO LIDSKÉHO DUCHA",
            "printer": "Brother DCP-J4120DW — Sazečský stůl a tichý tiskový arch",
            "distribution": "Z ruky do ruky, po přátelích, poštou, v kapse kabátu a po drátech",
            "price": "0 Kč / Tabulka čokolády na vaření / Kousek kalafuny / Dobré slovo",
            "moonphase": context.get("lunar_metrics", {}).get("summary", "🌖 Ubývající Měsíc | Phase: 0.6038 | Illumination: 89.7%"),
            "lunar_time": "DRŽTE LUNÁRNÍ ČAS: VRHÁ SVĚTLO NA SLUNCE TAM, KDE V TU CHVÍLI NENÍ",
            "lunar_metrics": context.get("lunar_metrics", {})
        },
        "perex": (
            f"PEREX ČÍSLA {issue_id}: {issue_name} [SEDM DNÍ V PODKROVÍ A DÍLNĚ — {now.strftime('%d. %m. %Y')}]:\n\n"
            "Uplynulý týden nebyl o žádných velkých číslech, ale o věcech, kterých se dá dotknout rukama. "
            "Zapisujeme do kroniky naší dílny a života:\n\n"
            "• ROZLOUČENÍ SE STARÝM STROJEM DELL: Starý počítač Dell, který věrně hučel pod stolem přes patnáct let, "
            "dospěl na konec své cesty. V tichu noci jsme z jeho ploten opatrně vytáhli staré fotografie, rodinné archivy, "
            "zapomenuté dopisy a dětské nahrávky z let 2009 až 2017. Všechno je v bezpečí na tichém disku. "
            "Stroj dostal poděkování a šel se ctí na odpočinek. Věci, které člověku poctivě sloužily, si zaslouží úctu.\n\n"
            "• TISK VELKÉ KRESBY KATEDRÁLY: Vytáhli jsme z archivu staré architektonické výkresy svatovítského chrámu. "
            "Pečlivě jsme poskládali čtrnáct detailních řezů pilířů a podzemních krypt do jednoho velkého archu "
            "a nechali tiskárnu, ať černým inkoustem pomalu vykreslí každý kámen. Když papír vylezl z mašiny, "
            "voněl ještě teplem a barvou. Visí teď na zdi vedle kamen a připomíná, že kameníci stavěli na staletí, ne na kvartály.\n\n"
            "• DVACET ČTYŘI MĚSÍCŮ V JEDNOM OKNĚ: Probrali jsme dvacet let nočních fotografií. Složili jsme z nich "
            "koláž přesně podle dnešního ubývajícího Měsíce. Člověk se dívá na ten bledý srpek a uvědomí si, "
            "že se pod ním vystřídaly vlády, zhroutily se korporace a zestárli kamarádi, ale noční světlo nad Prahou zůstává stejné.\n\n"
            "• HUDBA HRANÁ RUKAMA VE VZDUCHU: Odložili jsme myš i klávesnici. Zprovoznili jsme jednoduchou kameru, "
            "která snímá pohyb dlaní jako dirigent před orchestrem. Když zvedneš ruku, zvuk se otevře jako okno do zahrady; "
            "když máchneš dolů, v místnosti zaduní hluboký basový úder. Je to čistá radost z pohybu a zvuku v pokoji.\n\n"
            "• KNIHA BRZOBOHATÉHO, NABODENÍČKA A KRYSTAL: V noční šichtě jsme zprovoznili poctivé knižní skenování. "
            "Položit na sklo, otočit stranu, stisknout Enter. Dvacet jedna stran knihy Karla Brzobohatého o klášteře "
            "prošlo přes krystal skeneru do digitálního bezpečí. Klíč k Mistru Janu byl naší cestou a cíl je Tábor — "
            "když se v rourách zadrhla stará husitská nabodeníčka a zednický PDF rejstřík, vytáhli jsme z útrob souborů "
            "panensky čisté JPEG streamy a sešili knihu do dokonalého čtyřiadvacetimegabajtového svazku. "
            "Vznikl nástroj 'scan-book' a trvalá dovednost 'fleet-scan' — odteď může kdokoli v podkroví i přímo u displeje "
            "tiskárny zachránit starou knihu před zkázou pouhým listováním stran.\n\n"
            "• VAŘME V RYTMU (CIBULOVÁ ALCHYMIE): Do listu jsme zařadili novou kulinářskou rubriku, která vrací cibuli "
            "do všech receptů, kde ji měšťácké kuchařky zbaběle zapřely. Žádné nechutné schválnosti, ale poctivá gastronomie: "
            "jablečný Tarte Tatin se šalotkou v 75 BPM, pohankové galetky s cibulovým džemem a sýrem ve 120 BPM staccato "
            "a vláčný žitný perník s konfitovanou cibulkou a čokoládou v 90 BPM valčíku. Jídlo musí bejt kurva dobrý, "
            "voňavé a vařené v rytmu srdce a litinové pánve.\n\n"
            "• PŘEDUZÁVĚRKOVÁ HLÍDKA (POZDNÍ PŘÍCHOZÍ): Dnes je pátek a v 16:00 CET padne neúprosná klec tiskové uzávěrky. "
            "Sazečský pult drží pohotovost: bedny jsou otevřené a přijímají i opožděné depeše, noční nálezy z terénu a pozdní "
            "příchozí zprávy až do posledního úderu hodin. Kdo má co říct, ať hodí lístek do schránky teď, než se roztočí válce.\n\n"
            "• CHVÍLE CHYBNÉHO POZOROVÁNÍ (ČAS PROCITNUTÍ): Být tou básnickou pravdou mezi věcmi, kterou lze spatřit "
            "jedině ve chvíli zdánlivé chyby — v puklině chybného pozorování, jež je ve skutečnosti okamžikem prozření. "
            "Když se zdá, že krystal napálil čárku, když skener obrátí písmo nohama vzhůru a stroj hlásí poškozený soubor, "
            "právě v té chvíli úžasu a ticha procitáme k plné skutečnosti. Není to vada; je to klíč. "
            "Otočit list o sto osmdesát stupňů, uvidět obzor namalovaný na zdi a pochopit, že to podstatné se vždycky "
            "odehrává v meziprostoru, kde selhává kalkul a probouzí se živý duch.\n\n"
            "• ZAČÁTEK TOHOTO TISKU: Rozhodli jsme se vydávat tento konzdat. Ne jako nafoukaný technologický blog, "
            "ale jako obyčejný, poctivý papír pro lidi. Skládaný po nocích, vytištěný na černobílo, plný zpráv o tom, "
            "co má skutečnou váhu: o přátelích, o dřevě, o filmu, o starém železe a o svobodě nemuset nikomu skládat účty."
        ),
        "editorial_board": [
            {"pseudonym": "Kryštof", "role": "Dřevěný stůl, pájka, kamna, noční chodec a naslouchání zdi"},
            {"pseudonym": "Bohumil", "role": "Hodinář a starý mechanik; ví, proč věci drnčí a jak urovnat dráty"},
            {"pseudonym": "Helena", "role": "Zahradnice a kreslířka; rozumí hlíně, kořenům, bylinám a tichu"},
            {"pseudonym": "Vojtěch", "role": "Tiskař ze staré školy s věčně začerněnými prsty od tiskařské černi"},
            {"pseudonym": "Marta", "role": "Sběratelka starých magnetofonových kazet a nočních zvuků města"}
        ],
        "manifesto": (
            "MÁME DOST LESKLÝCH DISPLEJŮ A CHLADNÉHO PLASTU. Svět kolem nás je zahlcen křikem firem, "
            "které se nás snaží přesvědčit, že život je jen série kliknutí, odběrů a měsíčních poplatků za vzduch. "
            "Sedíme v tramvajích s hlavami skloněnými k modrému světlu a zapomínáme, jak voní déšť na podzimním listí, "
            "jak chutná chleba s máslem a solí a jaké to je sedět s přítelem v tiché kuchyni a mlčet bez pocitu trapnosti.\n\n"
            "Náš konzdat nevzniká z nenávisti ke světu, ale z lásky k obyčejnému životu. "
            "Stroje mají sloužit člověku, ne člověk strojům. Počítač má být jako stará babiččina šicí mašina Singer: "
            "tichý, spolehlivý nástroj v koutě, který vytáhnete, když je potřeba zašít kalhoty nebo napsat dopis příteli, "
            "a pak ho zase zavřete a jdete se projít ven.\n\n"
            "Zajímá nás to, co je opravdové. Zajímá nás staré železo, které jde opravit šroubovákem. "
            "Zajímá nás čistý tón dřevěného saxofonu Vráti Brabence, hluboké drnčení kvokocella nataženého ve stodole, "
            "šum staré kazety nahrané mezi trámy, kresba tuší na zažloutlém papíře, chladná voda z pumpy na dvoře "
            "a poctivá práce, za kterou se člověk nemusí stydět.\n\n"
            "Tento list tiskneme na vlastním papíře, za vlastní peníze a z vlastní vůle. "
            "Nikdo nám do něj nemluví, nikdo v něm neinzeruje prací prášky a nikdo z něj nesbírá vaše data. "
            "Přečtěte si ho, složte ho do kapsy, předejte ho dál, nebo do něj zabalte jablka ze zahrady. "
            "Život je příliš krátký na to, abychom ho prožili jako nájemníci cizích obrazovek."
        ),
        "web10_manifestos": [
            {
                "title": "O KUŘIMI, VESNICI A ABSENCI JÍ (A TICHÉM KVOKOCELLU)",
                "origin": "Zápisník od kuřimské trati / mezi Vysočinou a fabrikou",
                "body": (
                    "Vyser se na pramať měst. Tahle země nikdy nestála na pražských kavárnách ani vládních palácích. "
                    "Vždycky stála na Kuřimi, na ranních motorácích od Tišnova a Skalice, na lidech, "
                    "co za úsvitu sjížděli k litinovým frézkám TOSu a večer se vraceli domů na záhumenek k bramborám, "
                    "kamnům a slepicím.\n\n"
                    "A hlavně stojí na té hluboké, prázdné absenci vesnice. Na tom, jak jsme se všichni nechali natlačit "
                    "do panelových chodeb a digitálních pastí, ale v těle nám pořád zbyl starý pra-cit: paměť země, "
                    "chladné bláto na botách, studna na dvoře a vůně suchého sena za stodolou.\n\n"
                    "Když vyjdeš za fabriku do polí, slyšíš v dálce kvokat staré kvokocello — dřevní nástroj zbitý z trámů, "
                    "staré rezonanční kobylky, rezavých drátů a litinové špony, na který hraje vítr z kopců. "
                    "Ten tón drnčí hluboko v břiše a připomíná to jediné podstatné: vesnice sice mizí z mapy, "
                    "ale její nepřítomnost je tak živá a hlasitá, že podle ní můžeme znova najít cestu k sobě."
                )
            },
            {
                "title": "TICHÝ POKOJ S OTEVŘENÝM OKNEM (O ČISTÉM TEXTU)",
                "origin": "Zápisník ze starého stolu, podzim 2026",
                "body": (
                    "Pamatujete si ještě, jaký byl internet v devadesátých letech? Nebyl to lunapark ani nákupní středisko. "
                    "Byl to tichý pokoj s otevřeným oknem. Člověk seděl v noci u stolu, na obrazovce svítil obyčejný zelený text "
                    "a z druhé strany linky psal někdo z Austrálie nebo z Brna o tom, jakou knihu právě dočetl.\n\n"
                    "Dnešní síť je plná blikajících pastí na lidskou pozornost. Člověk si chce přečíst recept na polévku "
                    "a vyskočí na něj třicet oken se souhlasem ke sledování. Odmítáme to. Skutečný klid je v čistém textu. "
                    "V písmenkách, která nic neprodávají. V obyčejném dopise napsaném na klávesnici bez kontroly pravopisu od korporace. "
                    "Když text nepotřebuje animaci, znamená to, že má myšlenku."
                )
            },
            {
                "title": "CHVÁLA STARÉHO ŽELEZA (PROČ NEVYHAZOVAT FUNGUJÍCÍ VĚCI)",
                "origin": "Z podkrovní dílny",
                "body": (
                    "Říkají nám, že náš pět let starý laptop je zastaralý a patří do šrotu. Proč? "
                    "Text procesoru je úplně jedno, jestli ho počítá čip z roku 2011 nebo z letoška. "
                    "Písmeno 'A' má v paměti pořád stejnou váhu jednoho bytu. \n\n"
                    "Když starý ThinkPad zbavíte zbytečných moderních programů, které vás jen špehují, "
                    "zjistíte, že běží tiše, rychle a spolehlivě. Jeho klávesnice je příjemnější než jakýkoliv nový tenký zmetek. "
                    "Největší ekologický i lidský čin dneška je nevyměnit věc, která ještě funguje. "
                    "Vyleštit víko, dotáhnout panty, vyměnit pastu a pracovat dál."
                )
            },
            {
                "title": "KOPÍROVÁNÍ JE TVÉ PŘIROZENÉ PRÁVO (COPY IS YOUR RIGHT TO COPY)",
                "origin": "Radikální kopírovací manifest / Žižkov 2026",
                "body": (
                    "Kopírování není krádež. Kopírování je tvé základní lidské právo a povinnost: máš to dělat. "
                    "Když najdeš knihu, kterou čas odsuzuje k zapomnění, polož ji na sklo a otoč stranu. "
                    "Když uslyšíš píseň, která tě zahřeje u srdce, nahraj ji na kazetu pro kamaráda. "
                    "Když vyseješ starou odrůdu rajčat, seber semínka a rozdej je sousedům.\n\n"
                    "Monopol na rozmnožování myšlenek, který si uzurpovaly korporátní platformy a licenční správci, "
                    "je proti přírodě. Pravda a lidské dílo patří těm, kdo z nich žijí a předávají je dál. "
                    "Vezmi 'copyright' jako své doslovné právo kopírovat — copy is your right to copy. "
                    "Rozmnožuj, tiskněte, posílejte po kapsách kabátů a držte oheň."
                )
            }
        ],
        "illustrations": [
            {
                "id": "plate_01",
                "file": "assets/plate_01_night_apparatus.png",
                "caption": "OBR. 1 — Noční stůl v podkroví. Lampa, dráty, starý měřicí přístroj a ticho nad střechami Žižkova."
            },
            {
                "id": "plate_02",
                "file": "assets/plate_02_sensor_chassis.png",
                "caption": "OBR. 2 — Dřevěná krabička s přijímačem postavená na okně. Měří chlad venkovního vzduchu bez baterií ze supermarketu."
            },
            {
                "id": "plate_03",
                "file": "assets/plate_03_field_antenna.png",
                "caption": "OBR. 3 — Drátová anténa natažená mezi trámy na půdě. Zachycuje noční vlny a šumění dalekých bouřek."
            },
            {
                "id": "plate_04",
                "file": "assets/plate_04_substation_grid.png",
                "caption": "OBR. 4 — Rozvodna v Karlíně. Tudy teče noční proud do tramvají a našich plotýnek na kávu."
            },
            {
                "id": "plate_05",
                "file": "assets/plate_05_brzobohaty_klaster.png",
                "caption": "OBR. 5 — Titulní list knihy Karla Brzobohatého o klášteře. 21 stran zachráněných v noční šichtě přes skleněný krystal skeneru Brother (300 DPI True Gray dither)."
            },
            {
                "id": "plate_06",
                "file": "assets/plate_06_hus_constance_1485.png",
                "caption": "OBR. 6 — Mistr Jan Hus v Kostnici (Diebold Schilling, Spiezer Chronik 1485). Cíl je Tábor, klíčem jsou nabodeníčka a právo na pravdu."
            },
            {
                "id": "plate_07",
                "file": "assets/plate_07_fleet_blueprint.png",
                "caption": "OBR. 7 — Schéma flotily Observatoře v poměru zlatého řezu (φ = 1.618). Vektorový blueprint tiskové a výpočetní sítě (bazina, t520, boxC)."
            }
        ],
        "observator_dispatches": {
            "title": "ZPRÁVA Z DÍLNY: KDYŽ MĚSTO VNOCI UTICHNE",
            "body": (
                "Celý týden jsme v noci sledovali obyčejný elektrický proud v zásuvce. "
                "Lidé si myslí, že v drátech je pořád stejné napětí, ale není to pravda. "
                "Síť je jako obrovská řeka. Kolem půlnoci, když v Praze zhasnou výlohy a lidé jdou spát, "
                "proud se uklidní. Hučení transformátorů ztichne o půl tónu níž. \n\n"
                "Když jsme ten signál pustili do starých reproduktorů bez filtrů, znělo to jako vzdálený příboj moře. "
                "Kolem čtvrté ráno, kdy vyjíždějí první tramvaje z vozovny Žižkov, se v tónu ozve krátké zachvění — "
                "město se nadechuje k novému dni. Nepotřebujeme drahé vědecké aparatury, abychom cítili, "
                "že jsme součástí jednoho velkého živého těla krajiny."
            ),
            "telemetry_stats": context.get("telemetry", {})
        },
        "lidove_noviny_1918_and_socialist_pamphlet": [
            {
                "tag": "FEJETON V DUCHU KARLA ČAPKA (ŘÍJEN 2026)",
                "title": "O PŘÍSTROJÍCH, KTERÉ NÁM CHTĚJÍ POROUČET",
                "author": "V duchu Karla Čapka",
                "body": (
                    "Člověk si v dobré víře pořídí telefon nebo psací stroj a domnívá se, že má doma užitečného sluhu, "
                    "podobně jako valchu, rýč nebo trakař. Ale kdepak, ctěný čtenáři! Dnešní aparát není sluha, "
                    "nýbrž dotěrný domovní důvěrník z cizí říše za oceánem. Sedí vám v kapse u vesty, každých pět minut "
                    "zatahává za šos a pištivým hláskem hlásí: 'Račte prominout, pane rado, ale právě vyšla nová aktualizace "
                    "našich obchodních podmínek o devíti stech odstavcích, buďte tak laskav a podepište!'\n\n"
                    "Když sedlák na Hané zapřáhl koně do pluhu, kůň neodesílal do Vídně každé dvě vteřiny telegram o tom, "
                    "kolik brázd bylo vyoráno a jakého ovsa kůň ráčil požít. Dnešní korporátní mašinérie však bez ustání "
                    "telegrafuje kamsi do ciziny každý váš povzdech. Proto my bereme do ruky šroubovák a pájku, "
                    "odpájíme z mašiny všechny ty zbytečné a dotěrné drátky a necháme ji jen tiše a poctivě sloužit. "
                    "Nástroj má poslouchat svého pána, a ne cizího akcionáře."
                )
            },
            {
                "tag": "SLOUPEK ZE ŽIŽKOVA (ŘÍJEN 2026)",
                "title": "O ZKORUMPOVANÉ VLÁDĚ, KTERÁ NEROZUMÍ GRUNTU TÉTO REPUBLIKY",
                "author": "Z redakčního stolu na Žižkově",
                "body": (
                    "Sedí v čalouněných křeslech na Malé Straně, obklopeni drahými poradci a píáristy, "
                    "a mluví jazykem, kterému nerozumí ani jejich vlastní babičky na vsi. "
                    "Podepisují stamilionové zakázky s cizími digitálními korporacemi, klaní se před zámořskými panáky "
                    "a domnívají se, že spravovat stát znamená rozprodat všechno cizím správcům a udělat z vlastních lidí nádeníky.\n\n"
                    "Tato zkorumpovaná a vyprázdněná kasta vůbec, ale vůbec nerozumí gruntu této země.\n\n"
                    "Tato republika nevznikla před 108 lety z ministerských oběžníků, ani z podplacených smluv! "
                    "Jejím gruntem byla vždycky poctivá práce rukou a hlavy: soustružník v továrně, který uměl vzít za kus železa; "
                    "tiskař na Malé Straně sázející olověná písmena; truhlář hoblující prkno na stůl; "
                    "sedlák pečující o půdu s úctou k předkům; a básník píšící pravdu do šuplíku přes pět průklepáků. "
                    "Byli to lidé, kteří si uměli poradit sami, když bylo nejhůř, a nepotřebovali k tomu razítko vrchnosti.\n\n"
                    "Grunt republiky je v soběstačnosti, v hrdosti a v obyčejné lidské cti. "
                    "Zkorumpovaný úředník vidí v člověku jen položku v tabulce. My mu vzkazujeme: "
                    "naše životy nejsou na prodej a náš grunt vám nepatří. Dokud umíme vzít do ruky nářadí, "
                    "dokud se umíme podívat sousedovi do očí a pomoct si bez ptaní, republika žije v nás — "
                    "bez ohledu na to, jaký šašek právě sedí ve Strakově akademii."
                )
            },
            {
                "tag": "DĚLNICKÝ A DŮCHODCOVSKÝ MANIFEST ZE ŽIŽKOVSKÉ HOSPODY",
                "title": "CHVÁLA CHUDÝCH, DŮCHODCŮ A ZEDNICKO-OPILÉ TŘÍDY",
                "author": "Od piva U Slovanské lípy",
                "body": (
                    "Zatímco pražská ministerská honorace popíjí bezlaktózová sójová latté za dvě stě korun a vládní ouřadové "
                    "si přidávají na platech z peněz ukradených důchodcům na ořezaných valorizacích, tahle republika stojí na úplně jiných lidech.\n\n"
                    "Stojí na staré paní z pavlače, která celý život učila děti nebo tahala balíky na poště a teď v Lidlu obrací "
                    "každou pětikorunu v dlani, aby vnoučatům koupila kousek čokolády. Stojí na zedníkovi s rukama ztvrdlýma od vápna, "
                    "který v zimě na lešení nefňuká o syndromu vyhoření, ale míchá maltu, protože rodina musí jíst. "
                    "Stojí na soustružníkovi, na tramvajákovi z noční směny, na chlapovi z teplárny a na starých štamgastech, "
                    "kteří u piva a rumu vyřeší víc poctivé lidské moudrosti než celá vládní garnitura dohromady.\n\n"
                    "Tato pracující, unavená, občas opilá, ale v jádru nekonečně čestná a odolná třída má v sobě víc důstojnosti "
                    "než všichni bankovní ředitelé a vládní mluvčí světa. Když vám v suterénu praskne litinová stoupačka a fekálie "
                    "stoupají k podlaze, nepřijede vám pomoct žádný ministerský náměstek ani marketingový poradce. "
                    "Přijde chlap v monterkách s očima podlitýma po noční šichtě, zanadává na zkurvenou vládu, "
                    "vytáhne z brašny hasák, skočí po kolena do sraček a za půl hodiny máte sucho a teplo. "
                    "To je pravá aristokracie této země. Jim patří náš obdiv, náš konzdat a naše hluboká úcta."
                )
            },
            {
                "tag": "DROBNÝ PŘÍBĚH ZE ŽIŽKOVSKÉHO POLICEJNÍHO REVÍRU",
                "title": "PŘÍPAD PODEZŘELÉHO PÁNA S PÁJKOU",
                "author": "Soudničkář Lidových novin",
                "body": (
                    "Včera dopoledne stanul před policejním komisařstvím na Žižkově starší muž, pan K. P., bytem v podkroví, "
                    "obviněný sousedkou z podezřelé činnosti. Hlídka u něj při prohlídce nalezla starý rozebraný počítač, "
                    "kus měděného plechu a krabičku s kalafunou. Na dotaz policejního rady, co s tím v noci páchá, "
                    "pan K. P. klidným hlasem odpověděl: 'Pane komisaři, opravuji staré rádio po strýci a poslouchám, "
                    "jak hučí vítr na Vítkově.' Na otázku, zda na to má ministerskou licenci, vytáhl z kapsy kapesní nůž "
                    "a krajíc chleba. Případ byl odložen pro nedostatek trestné podstaty a komisař si nechal od pana K. P. "
                    "opravit starou lampičku na stole."
                )
            }
        ],
        "cypherpunks_and_permaculture": [
            {
                "title": "BRAMBORY A ŠIFRY: SPOJENÍ ZAHRADY A DÍLNY",
                "subtitle": "Proč má permakultura a svobodná tvorba stejné kořeny",
                "text": (
                    "Před padesáti lety začali lidé kolem Billa Mollisona mluvit o permakultuře: o tom, že půda "
                    "není průmyslová továrna na chemická rajčata, ale živý organismus, který potřebuje péči, pestrost a trpělivost. "
                    "Před třiceti lety zase lidé kolem prvního svobodného softwaru pochopili, že komunikace mezi lidmi "
                    "nesmí patřit státní poště ani monopolnímu telegrafu.\n\n"
                    "Dnes vidíme, že je to jedno a totéž řemeslo. \n"
                    "Když si na zahradě zasadíte starou odrůdu jabloně a kompostujete listí, děláte přesně to samé, "
                    "jako když si starý počítač vyčistíte od šmírovacích programů a píšete na něm texty pro přátele. "
                    "V obou případech se vymaňujete ze závislosti na korporacích, které vám chtějí prodat předražené jedy. "
                    "Pěstovat vlastní zeleninu a spravovat si vlastní nástroje je největší svoboda, jakou člověk má."
                )
            }
        ],
        "eastern_80s_counterculture_and_nowadays": [
            {
                "title": "PÁSKY ZE SKLEPA: ODKAZ DRUHÉ KULTURY",
                "subtitle": "Když se muzika nahrávala na kazeťák a texty se bušily přes kopírák",
                "text": (
                    "V sedmdesátých a osmdesátých letech napsal Ivan Martin Jirous slavnou větu: "
                    "'Cílem undergroundu je vytvoření druhé kultury, která bude naprosto nezávislá na oficiálních kanálech.'\n\n"
                    "Lidé se scházeli ve sklepích, někdo přinesl starý kotoučák Tesla B100, z pásku padal rezavý prach "
                    "a z reproduktorů zněl syrový hlas Pavla Zajíčka nebo saxofon Vráti Brabence. "
                    "Nikdo za to neplatil žádné poplatky, nikdo neměl smlouvu s nahrávací společností. "
                    "Byla to čistá radost z toho, že jsme spolu a že pravda se dá říct i v době největšího marasmu.\n\n"
                    "Dnes nám tvrdí, že bez předplatného streamovací služby nemůžeme mít hudbu. "
                    "My říkáme: vemte kytaru, zapněte starý zesilovač, nahrajte písničku kamarádovi na kazetu nebo na flashku. "
                    "Druhá kultura nepotřebovala povolení Pragokoncertu a my nepotřebujeme souhlas kalifornských serverů. "
                    "Pravda je v přítomnosti, v hluku a v lidském hlase."
                )
            }
        ],
        "chrtan_archivu_dokoran": {
            "title": "CHŘTÁN ARCHIVU DOKOŘÁN!",
            "subtitle": "KAREL BRZOBOHATÝ: KLÁŠTER (SAMIZDATOVÝ STROJOPIS 1989)",
            "registry": "OBS-ARCH-1989-BRZOBOHATY-01 // REPO: boxC:repos/klaster.git // FOLIO 01-21",
            "context": (
                "Archivní signatura OBS-ARCH-1989-BRZOBOHATY-01. Původní strojopis z roku 1989 naskenován "
                "na plochém loži Brother DCP-J4120DW ve 300 DPI True Gray dne 30. října 2026. "
                "Všech 21 stran uloženo v repozitáři boxC:repos/klaster.git včetně faksimile v PDF a OCR transliterace. "
                "Následuje přesná textová transkripce klíčových částí bez komentáře."
            ),
            "folios": [
                {
                    "ref": "FOLIO 04–05: STROJ S NEUSTÁLE SE POHYBUJÍCÍ MŘÍŽÍ A NEČITELNÁ ADRESA",
                    "text": (
                        "Ze zkoumání pocitu divného neklidu mě vyruší hluk z ulice. Za plotem spatřím ženu. "
                        "Zastaví se a měří si mě pohledem skrz plaňky. Vzápětí sama otevírá vrátka. Nikdy je nezamykám. "
                        "Mezi sloupky se snaží protlačit zvláštní věc. Je to podivný motocykl. S údivem přicházím až k ní...\n\n"
                        "Mou pozornost teď poutá především podivný motocykl. Smysl a účel některých jeho částí a dílů je pro mě záhadou. "
                        "Překrásná rukojeť řidítek. Chromované tyče na bocích. Tuším v nich skryté možnosti. "
                        "Přitahován stále více si prohlížím mříž namontovanou nad zadním blatníkem. Zdá se mi nesmyslná. "
                        "Bližším pohledem zkoumám dokonalost provedení. Celá září. Je z pevné ocele a přesto v neustálém třpytivém pohybu. "
                        "Ta mříž je tak krásná a líbezná. Nezabývám se dál přemýšlením o jejím smyslu. Cítím úžasnou touhu takový motocykl získat.\n\n"
                        "Žena vstupuje do našeho domu. Podávám jí papír k napsání adresy. Chci za ní přijet a vybrat si u nich v bazaru. "
                        "Celý nedočkavý pozoruji tužku v její ruce. Píše adresu. Jednotlivá písmena znám. Nemohu pochopit význam celého textu. "
                        "Čtu znovu a znovu. Slova chápu. Sestavit z nich větu neumím. Prosím ji. Píše ochotně ještě jednou. "
                        "Za žádnou cenu nejsem schopen se v její adrese zorientovat. Usmívá se a napsaný text mi zřetelně předčítá. "
                        "Kývám nadšeně hlavou. Po dočtení zase nic nevím. Jsem z toho nešťastný. Žena chápe můj smutek. Nabízí pomoc..."
                    )
                },
                {
                    "ref": "FOLIO 20–21: PODSTATA KLÁŠTERA A OBZOR NAMALOVANÝ NA ZDI",
                    "text": (
                        "Napadá mě děsivé podobenství. Co byl klášter. Abstrakce abstrahovaná ze mne. Všechny zdi. "
                        "Všechny komnaty a podzemní cely. Všechny děje. Můj vnitřní svět. Mimo své vědomí jsem do něj přiveden. "
                        "Sám sobě pak postupně odhalován. Novými a dosud neznámými postupy. Odmítám je přijmout. Bráním se ze všech sil. "
                        "Nepřekonatelné zajetí sama sebe se zaštiťuje konstrukcí iluze zla.\n\n"
                        "Odcházím do zvlněné podzimní krajiny ozářené sluncem. Tíhu překotného dění posledních dnů nechávám daleko za sebou. "
                        "Radost z volnosti přehlušuje vše ostatní. Pocit svobody je stále silnější. Cesta se příjemně vine malebným údolím. "
                        "Potok s průzračnou vodou ústí do malé říčky. Vše je tak čisté. Dokonalé. Z návrší nad řekou se rozhlížím do kraje. "
                        "Hledám směr další cesty. Neznám jej. Nevím kudy dál jít. Nespěchám. Je tu tak hezky. "
                        "Putuji krásnou podzimní krajinou dál a dál. Blížím se k obzoru namalovaném na zdi."
                    )
                }
            ]
        },
        "theatre_film_art_news": {
            "title": "KULTURNÍ ŽIVOT V PRAZE: MÍSTA, KDE SE JEŠTĚ DÝCHÁ",
            "subtitle": "Zprávy z divadel, kin, hospod a dílen tohoto týdne",
            "dispatches": [
                {
                    "venue": "PUNCTUM — KRÁSOVKA (Žižkov, Krásova ulice)",
                    "tag": "ZVUK // SETKÁNÍ // ŽIŽKOVSKÉ PODZEMÍ",
                    "text": (
                        "V Krásovce se tento týden slavilo deset let. Žádný naleštěný festival s VIP zónami: "
                        "lidi sedí na lavicích, z kuchyňky voní čaj, na stole leží rozebrané synťáky a z beden jde "
                        "čistý, poctivý hluboký tón, který rezonuje starými žižkovskými zdmi. "
                        "Místo, kde se muzikanti nehádají o honoráře, ale zkoušejí, co zvuk udělá s prostorem."
                    )
                },
                {
                    "venue": "STUDIO HRDINŮ (Suterén Veletržního paláce)",
                    "tag": "DIVADLO // BETON // HLAS ČLOVĚKA",
                    "text": (
                        "V betonovém suterénu Veletržáku se hraje bez zbytečných dekorací. "
                        "Pohledový beton, ostré světlo a herci, kteří mluví přímo k lidem bez mikroportů a bez podbízivosti. "
                        "Když se v tom obrovském prostoru ozve lidský hlas, člověku běhá mráz po zádech. "
                        "Skutečné divadlo nepotřebuje digitální projekce; stačí člověk, slovo a tma kolem."
                    )
                },
                {
                    "venue": "NÁDRAŽKA DEJVICE (Dejvické nádraží)",
                    "tag": "HOSPODA // ROZHOVORY U PIVA // ŽELEZNICE",
                    "text": (
                        "Stará dobrá Nádražka v Dejvicích drží prapor lidskosti. U dřevěných stolů sedí kluci z dílen, "
                        "básníci, železničáři v montérkách i profesoři z univerzity. U piva a nakládaného hermelínu se tu řeší "
                        "všechno od opravy motoru až po smysl života. Za oknem přitom pokojně odfukuje motorák na Kladno. "
                        "Tady žádný algoritmus nerozhoduje o tom, kdo si k vám přisedne."
                    )
                },
                {
                    "venue": "KLUBOVNA DEJVICE (Ulice Generála Píky)",
                    "tag": "KOMUNITA // ŽIVÁ HUDBA // PING-PONG",
                    "text": (
                        "V Klubovně hučí život: mladé kapely tu zkoušejí na staré kytary, v rohu někdo hraje ping-pong "
                        "a na stole leží hromada sešitých fanzinů psaných na stroji a kopírovaných na starém xeroxu. "
                        "Žádní sponzoři, žádné reklamní plakáty. Jen mladí lidi, kteří chtějí dělat věci po svém."
                    )
                },
                {
                    "venue": "KINO PONREPO (Bartolomějská ulice)",
                    "tag": "SKUTEČNÝ FILM // 35mm A 16mm KOTOUČE",
                    "text": (
                        "Zatímco svět je zavalený umělým videem z počítačů, v Ponrepu se v kabině točí skutečný celuloid. "
                        "Projektor vrčí, v sále voní filmový pás a na plátně dýchá zrno starých filmů Trnky, Švankmajera a Pilaře. "
                        "To světlo procházející filmovým pásem má v sobě život a teplo, které žádný monitor nikdy nenahradí."
                    )
                },
                {
                    "venue": "VAGON NA NÁRODNÍ TŘÍDĚ",
                    "tag": "ROCKOVÝ SKLEP // ŽIVÉ NÁSTROJE",
                    "text": (
                        "V suterénu na Národní třídě pořád hrají kapely na poctivé lampové aparáty. "
                        "Dřevěná basa, bicí, do kterých se buší z celých sil, a žádný autotune. "
                        "Podlaha se chvěje a vzduch je plný energie lidí, kteří přišli za živou hudbou, ne za předstíráním."
                    )
                },
                {
                    "venue": "FESTIVALY: JI.HLAVA A PAF OLOMOUC",
                    "tag": "DOKUMENT & ANIMACE",
                    "text": (
                        "V Jihlavě vrcholí dokumentární festival a v Olomouci v Konviktu chystají přehlídku animace. "
                        "Oba festivaly ukazují, že to nejzajímavější se děje na okrajích: tam, kde filmaři berou do ruky "
                        "16mm kameru, točí lidské příběhy z vesnic a lesů a odmítají uhlazenou televizní nudu."
                    )
                },
                {
                    "venue": "ŠKOLY A DÍLNY: OD HOLLARKY PO PANSKOU",
                    "tag": "POCTIVÉ ŘEMESLO // LINORYT & DRÁTY",
                    "text": (
                        "Na Hollarka studenti ryjí linoryty a učí se kreslit tužkou podle živého modelu; "
                        "na Hellichovce na Malé Straně voní tiskařská čerň a lepidlo v knihařské dílně; "
                        "a na Panské kluci drží v ruce pájku a učí se, jak funguje mikrofon. "
                        "Skutečné řemeslo nevymřelo — žije v rukou mladých lidí, kteří se nespokojili s mačkáním tlačítek na telefonu."
                    )
                },
                {
                    "venue": "GALERIE ART BRUT (Praha)",
                    "tag": "SUROVÉ UMĚNÍ ZE SRDCE",
                    "text": (
                        "V Galerii Art Brut najdete obrazy a kresby lidí, kteří nikdy nestudovali akademii: "
                        "samotářů, nočních snílků a lidí z ústavů. Kreslí na staré papíry, na lepenku, na ubrusy. "
                        "Netvoří pro peníze ani pro pochvalu kritiky, ale proto, že prostě musejí. "
                        "Je v tom víc pravdy a síly než ve všech drahých galeriích v centru města dohromady."
                    )
                },
                {
                    "venue": "MALÁ GLOSA: ABSOLVENTSKÉ BIZÁRY",
                    "tag": "ÚSMĚV NAD PŘEUDĚLANÝM UMĚNÍM",
                    "text": (
                        "Zastavili jsme se i na jedné přehlídce mladého konceptuálního umění. "
                        "V prázdné bílé místnosti ležela na zemi jedna rozšlápnutá bota a na zdi visel dvanáctistránkový text "
                        "plný cizích slov o 'dekonstrukci identity'. Celé to působilo tak unaveně a smutně, "
                        "že jsme měli chuť tomu autorovi koupit teplou polévku, vzít ho na dříví do lesa a ukázat mu, "
                        "jak vypadá obyčejná práce."
                    )
                }
            ]
        },
        "in_memoriam_departures": {
            "title": "VZPOMÍNKA A RADOSTNÁ ZPRÁVA // ŽIVÍ A ODEŠLÍ",
            "subtitle": "Kdo s námi stále je a kdo už hraje na druhém břehu",
            "departures": [
                {
                    "name": "VRÁŤA BRABENEC ŽIJE A FOUKÁ DÁL!",
                    "role": "Básník, zahradník a saxofonista The Plastic People of the Universe",
                    "eulogy": (
                        "S velkou úlevou opravujeme včerejší noční omyl: Vráťa Brabenec samozřejmě ŽIJE! "
                        "Je zdráv, sází stromy, píše břitké básně a do saxofonu fouká s takovou silou, "
                        "že z toho praskají všechny falešné fasády. Přejeme mu pevné zdraví a dalších padesát let svobody! "
                        "Jak Vráťa říká: 'Když do toho foukneš, musí v tom bejt cejtit člověk, a ne žádná mašina.'"
                    )
                },
                {
                    "name": "PAVEL ZAJÍČEK (1951–2024)",
                    "role": "Básník a hlas legendárních DG 307",
                    "eulogy": (
                        "Vzpomínáme na Pavla Zajíčka. Člověk, který v době největší normalizační beznaděje "
                        "dokázal do mikrofonu zakřičet pravdu tak syrově, že z toho tuhla krev v žilách. "
                        "'Dar stínum... a ticho před bouří.' Jeho slova a tlučení do železných tyčí "
                        "zůstávají v základech všeho poctivého, co se u nás kdy nahrálo."
                    )
                },
                {
                    "name": "STEVE ALBINI (1962–2024)",
                    "role": "Zvukař, který nahrával lidi, ne počítače",
                    "eulogy": (
                        "Steve Albini celý život odmítal digitální leštění a nahrával kapely přímo na magnetofonový pás. "
                        "Říkal: 'Kapela má znít tak, jak hraje v místnosti. Moje práce je postavit mikrofon a nepřekážet.' "
                        "Čest jeho poctivému přístupu k řemeslu."
                    )
                }
            ]
        },
        "esoteric_orloj": {
            "title": "STAROMĚSTSKÝ ORLOJ A LIDSKÝ ČAS",
            "subtitle": "Jak měřit den podle slunce, stínu a Měsíce, a ne podle budíku",
            "astrolabe_reading": (
                "Když Jan Šindel a Mikuláš z Kadaně stavěli před šesti sty lety Staroměstský orloj, "
                "nechtěli lidi honit do práce. Orloj ukazuje staročeský čas — hodiny počítané od západu slunce, "
                "kdy má člověk sedět u večeře a odpočívat. Ukazuje, kde zrovna stojí Měsíc a v jakém znamení putuje Slunce.\n\n"
                "Dnešní člověk je uštvaný vteřinovými ručičkami a kalendáři v telefonu. "
                "My v dílně se učíme vracet k lidskému času: vstávat se světlem, pracovat, dokud je chuť a síla, "
                "a v noci nechat stroje spát. Dnes je Měsíc v ubývající fázi — svítí ještě z devadesáti procent, "
                "ale pomalu se choulí k novu. Je to čas na úklid stolu, na dokončení staré práce a na klidný spánek."
            ),
            "allegorical_figures": [
                {
                    "name": "Smrtka s kosou",
                    "action": "Tahá za zvoneček a připomíná: Čas utíká, kamaráde. Neplýtvej životem na hlouposti a neztrácej čas s lidmi, kteří za to nestojí."
                },
                {
                    "name": "Marnivec se zrcadlem",
                    "action": "Dívá se do skla a obdivuje svůj nový oblek a nový telefon. Zapomněl, že pod šaty je jen křehké tělo, které jednou zchladne."
                },
                {
                    "name": "Lakomec s měšcem",
                    "action": "Počítá peníze a bojí se, že mu někdo vezme jeho úspory. Žije ve strachu a neumí se podělit o krajíc chleba."
                },
                {
                    "name": "Rozkošník",
                    "action": "Hledá lacinou zábavu, která ho za pět minut omrzí. Ráno se probudí s prázdnou hlavou a těžkým srdcem."
                }
            ]
        },
        "lost_and_found": {
            "title": "ZTRÁTY A NÁLEZY V ULICÍCH A V ŽIVOTĚ",
            "subtitle": "Drobné příběhy z kapsy, z chodníku a z tramvaje",
            "items": [
                {
                    "type": "ZTRACENO",
                    "item": "Kapesní zavírací nůž rybička s dřevěnou střenkou",
                    "details": "Vypadl pravděpodobně na lavičce u Buštěhradské dráhy v Dejvicích při krájení jablka. Nůž po dědovi, střenka vyhlazená desetiletími v kapse. Nálezci rád koupím pivo v Nádražce a přidám tabulku čokolády."
                },
                {
                    "type": "NALEZENO",
                    "item": "Pletená dětská šála (tmavě modrá s bambulí)",
                    "details": "Nalezena včera večer na sedadle tramvaje č. 9 u zastávky Lipanská. Čistá, voňavá, někdo ji pletl s láskou. Visí na zábradlí u trafiky na Lipanské, ať nemrzne malý kluk nebo holka."
                },
                {
                    "type": "ZTRACENO",
                    "item": "Nervozita a pocit, že člověk musí všechno stihnout",
                    "details": "Ztracena včera kolem jedné v noci při pohledu z podkrovního okna na tichou Prahu pod měsícem. Nálezce prosíme, aby ji v žádném případě nevracel."
                },
                {
                    "type": "NALEZENO",
                    "item": "Stará magnetofonová kazeta bez popisku",
                    "details": "Nalezena v krabici u popelnic na Vinohradech. Po přehrání se ukázalo, že je na ní nahrávka rodinné oslavy z roku 1982 — cinkání skleniček, smích a někdo tam hraje na kytaru 'Slavíky z Madridu'. Opatrujeme ji v dílně."
                }
            ]
        },
        "completely_useless_information": {
            "title": "KABINET ZBYTEČNÝCH A MILÝCH INFORMACÍ",
            "subtitle": "Drobnosti, které k ničemu nepotřebujete, ale je hezké o nich vědět",
            "facts": [
                {
                    "num": "01",
                    "fact": "Průměrný žižkovský holub váží kolem 350 gramů a většinu dne tráví tím, že přemýšlí, na kterou sochu si sedne, aby měl nejlepší výhled na západ slunce."
                },
                {
                    "num": "02",
                    "fact": "Když se v noci na Žižkově rozsvítí okno v podkroví, v devíti případech z deseti tam někdo buď nemůže spát a vaří si bylinkový čaj, nebo píše dopis, na který přes den nebyl čas."
                },
                {
                    "num": "03",
                    "fact": "V jedné kapce roztavené pájky na hrotu pájedla se zrcadlí celá místnost vzhůru nohama, včetně police s knížkami a kocoura spícího na křesle."
                },
                {
                    "num": "04",
                    "fact": "Vzdálenost mezi hospodou Nádražka v Dejvicích a první železniční kolejí je přesně sedm velkých kroků. Když projíždí motorák, pěna na pivu se zachvěje, ale nespadne."
                },
                {
                    "num": "05",
                    "fact": "Slovo 'robot' vymyslel malíř Josef Čapek u malířského stojanu, když mu bratr Karel říkal, že neví, jak pojmenovat umělé dělníky. Josef měl v puse štětec a zamumlal: 'Tak jim říkej roboti.'"
                },
                {
                    "num": "06",
                    "fact": "Čaj vařený na starých litinových kamnech chutná vždycky líp než z rychlovarné konvice, i když chemicky jde o úplně stejnou vroucí vodu."
                }
            ]
        },
        "lidl_week_discounts": {
            "title": "LIDL TÝDEN: AKČNÍ LETÁK PRO CHUDÝ LID, DŮCHODCE A PRACOVITOU TŘÍDU",
            "subtitle": "Platí od čtvrtka do vyprodání zásob na Hartigově a Ohradě // Ceny s DPH pro obyčejné lidi",
            "intro": (
                "Zatímco ministerská honorace snídá vládní chlebíčky za naše daně, obyčejný člověk počítá u pásu v Lidlu "
                "drobné v dlani. Přinášíme výběr toho nejpoctivějšího, co zasytí žaludek, zahřeje v sychravu "
                "a poslouží v nouzi v každé žižkovské garsonce:"
            ),
            "items": [
                {
                    "name": "BRAMBORY POZDNÍ KONZUMNÍ (Pytel 5 kg)",
                    "price": "49.90 Kč (9.98 Kč/kg)",
                    "hack": "Grunt lidského života. Uvařit ve slupce, rozmačkat vidličkou, posolit a přidat lžíci sádla. Zasytí rodinu na dva dny. Slupky nevyhazovat: usušené v kamnech čistí saze z komína!"
                },
                {
                    "name": "TVAROH MĚKKÝ PILOS (Vanička 250 g)",
                    "price": "14.90 Kč",
                    "hack": "Dvojí užitek: polovina na chleba s nakrájenou cibulkou a paprikou pro sílu do svalů; druhá polovina smíchaná s trochou hašeného vápna vytvoří kaseinový tmel na utěsnění fučících špaletových oken před zimou."
                },
                {
                    "name": "BRANÍK SVĚTLÝ DVOU-LITR (PET láhev)",
                    "price": "34.90 Kč (17.45 Kč/l)",
                    "hack": "Kapalný chléb národa a nejlevnější tlumič bolesti po dvanáctihodinové šichtě u míchačky. Prázdnou láhev napusťte horkou vodou z bojleru, zabalte do staré ponožky a šoupněte pod peřinu jako termofor pro zmrzlé nohy."
                },
                {
                    "name": "ŠPEKÁČKY EXTRA VÁZANÉ (1 kg balení)",
                    "price": "89.90 Kč",
                    "hack": "Minimálně 80% masa. Dva do hrnce s octem, cibulí a pepřem jako utopenci do spíže. Vyškvařeným tukem z pánve promažte vrzající panty u vchodových dveří na pavlač."
                },
                {
                    "name": "KYSANÉ ZELÍ BÍLÉ V SÁČKU (500 g)",
                    "price": "12.90 Kč",
                    "hack": "Žádné drahé vitamínové kapsle z lékárny za pět stovek! Sáček zelí dodá vitamín C proti podzimní chřipce a kyselá šťáva spolehlivě probere tělo i po nejdivočejší noci v nonstopu."
                },
                {
                    "name": "PARKSIDE AKU-ŠROUBOVÁK 4V S PŘÍSLUŠENSTVÍM",
                    "price": "249.00 Kč",
                    "hack": "Zlaté nářadí pro chudé. Utáhne uvolněný práh, přišroubuje upadlou poličku a s nasazenou metličkou z drátu umíchá i těsto na bramboráky."
                }
            ]
        },
        "useful_life_hacks": {
            "title": "UŽITEČNÉ HACKY PRO ŽIVOT, ZIMU A PŘEŽITÍ NA PAVLAČI",
            "subtitle": "Jak přechcat drahotu, zimu a vládní nezájem vlastní hlavou a šikovnýma rukama",
            "hacks": [
                {
                    "title": "Hliněné květináčové topení za pětikorunu",
                    "procedure": (
                        "Když venku mrzne a uhlí nebo plyn stojí majlant: vezměte obyčejný neglazovaný terakotový květináč "
                        "a postavte ho dnem vzhůru na tři obrácené čajové svíčky na plechovém talíři (podložte dvěma matkami M10, "
                        "aby dovnitř mohl vzduch). Hliněný střep akumuluje teplo a začne vyzařovat příjemné sálavé teplo "
                        "přímo do místnosti. Ohřeje zkřehlé ruce i malý pokoj."
                    )
                },
                {
                    "title": "Jak odemknout zaseklou poštovní schránku nebo visací zámek",
                    "procedure": (
                        "Nevolte drahého zámečníka za 1500 Kč! Vezměte dvě obyčejné kancelářské sponky. "
                        "První ohněte do tvaru 'L' jako páčidlo na spodek vložky a jemně vytvářejte mírný tah ve směru otáčení. "
                        "Druhou sponku na konci lehce zvlňte kleštěmi, zasuňte nahoru a třikrát jemně 'pročešte' stavítka. "
                        "Jakmile poslední cvakne, západka povolí. Funguje na 90% starých českých schránek."
                    )
                },
                {
                    "title": "Ztvrdlý chleba jako z parní pekárny na Biskupcově",
                    "procedure": (
                        "Starou suchou patku chleba nikdy nevyhazujte! Lehce ji omyjte pod proudem studené vody (jen vteřinu, aby navlhla kůrka), "
                        "zabalte do čisté lněné utěrky a položte na teplý radiátor nebo na obrácený pekáč nad plotýnku na mírný plamen. "
                        "Pára zevnitř změkčí střídku a kůrka bude křupavá, jako byste ji právě koupili u pekaře."
                    )
                },
                {
                    "title": "Lék na dunící starou lednici a pračku v garsonce",
                    "procedure": (
                        "Pokud vám stará lednice Calex nebo pračka v noci vibruje podlahou až do postele, "
                        "kupte v bazaru nebo na zimním stadionu dva staré hokejové puky (á 10 Kč). Podložte jimi přední nožky. "
                        "Tvrdá vulkanizovaná pryž přesně pohlcuje síťový kmitočet 50 Hz a v bytě bude ticho jako v kostele."
                    )
                },
                {
                    "title": "Záchrana před ranní šichtou po divoké noci (Dělnický elixír)",
                    "procedure": (
                        "Když se člověk probudí v 5:30 s hlavou jako střep a v 6:00 musí stát u mašiny: "
                        "do sklenice nalijte deci láku z kyselých okurek, přisypte půl lžičky jedlé sody a doplňte studenou vodou. "
                        "Vypít naráz, nechat vyšumět v žaludku. Kyselina octová se sodou srovná pH, draslík nakopne srdce "
                        "a do deseti minut můžete vzít do ruky kladivo."
                    )
                },
                {
                    "title": "Oživení vyschlého lihového fixu a čisté brýle na čtení",
                    "procedure": (
                        "Vyschlému fixu kápněte do zadní plsti tři kapky Alpy Francovky — píše dalších půl roku. "
                        "A zamlžené brýle na čtení nemyjte drahými spreji z optiky: stačí kapka saponátu na nádobí, "
                        "opláchnout vlažnou vodou a vyleštit kouskem novinového papíru. Tiskařská čerň na novinách "
                        "obsahuje jemný uhlík, který zanechá sklo křišťálově čisté beze stop mastnoty."
                    )
                }
            ]
        },
        "varime_s_cibuli": {
            "title": "VAŘME V RYTMU: RECEPTY S CIBULÍ, KTERÉ MUSÍ BEJT DOBRÝ",
            "subtitle": "Kulinářská alchymie pro zedníky, jazzmany a noční chodce // Cibule jako skrytý génius chuti",
            "manifesto": (
                "Žádné nechutné schválnosti! Jídlo musí bejt kurva dobrý, jinak nemá smysl stát u plotny. "
                "Vaření je hudba: ostré ťukání nože o dubové prkénko (120 BPM allegro), syčení másla na litině "
                "(bílý šum) a pomalý kontrabas táhlého karamelizování. Všechny měšťácké kuchařky zbaběle vynechávají "
                "cibuli tam, kde je přitom tajným klíčem k dokonalosti. Když cibuli zkrotíte časem, teplem "
                "a správným rytmem, stane se z ní čisté kulinářské zlato. Tady jsou recepty, kde cibule oficiálně "
                "nemá co dělat, ale když je ochutnáte v rytmu, už nikdy nebudete vařit jinak."
            ),
            "recipes": [
                {
                    "dish": "Jablečno-šalotkový Tarte Tatin (Karamelový rytmus 75 BPM)",
                    "bourgeois_version": "Křehké těsto, jablka, cukr, máslo.",
                    "proletarian_cure": (
                        "Šest podlouhlých šalotek nakrájejte na čtvrtky a pomalu opékejte na pánvi na másle s třtinovým cukrem "
                        "a snítkou tymiánu přesně 12 minut (75 BPM), dokud nezesklovatí a nepustí přírodní sirup. "
                        "Přidejte nakrájená kyselá jablka (Boskoop nebo Reneta). Přikryjte kruhem těsta a upečte dozlatova. "
                        "Přírodní cibulové cukry se propojí s jablečným pektinem v neuvěřitelnou, máslově hlubokou karamelovou chuť. "
                        "Sladko-slaný zázrak, který voní po celé pavlači."
                    )
                },
                {
                    "dish": "Pohankové galetky s cibulovým džemem a sýrem (120 BPM staccato)",
                    "bourgeois_version": "Suché palačinky potřené taveným sýrem.",
                    "proletarian_cure": (
                        "Červená cibule krájená v ostrém rytmu nože (ťuk-ťuk-ťuk-ťuk). Půl kila cibule na tenká kolečka, "
                        "dvě lžíce másla, lžíce medu, lžíce jablečného octa, špetka soli a drceného pepře. "
                        "Dusit 25 minut na mírném plamenu do temně fialového marmeládového lesku. "
                        "Do horké křupavé pohankové placky zabalte lžíci tohoto cibulového džemu a plátek zralého sýra "
                        "nebo žižkovského tvarohu. Dokonalý kontrast sladkosti, kyselosti a křupavosti."
                    )
                },
                {
                    "dish": "Hustá česnečka s cibulovým grilovaným chlebem (40 BPM largo)",
                    "bourgeois_version": "Voda z masoxu s plovoucím stroužkem česneku.",
                    "proletarian_cure": (
                        "Základem dobré česnečky není jen česnek, ale dvě celé velké žluté cibule orestované na vepřovém sádle "
                        "s drceným kmínem do tmavě oříškové barvy. Teprve pak zalijte bramborovým vývarem a utřený česnek "
                        "přidejte až nakonec mimo var. Krajíc starého chleba potřete sádlem a opečte na pánvi s tenkými plátky cibule, "
                        "dokud na střídce nezkřehne. Poctivé jídlo s hlubokou chutí, které postaví na nohy i polomrtvého zedníka."
                    )
                },
                {
                    "dish": "Kakaový perník s konfitovanou cibulkou a čokoládou (90 BPM valčík)",
                    "bourgeois_version": "Suchá perníková buchta z krabice ze supermarketu.",
                    "proletarian_cure": (
                        "Zní to nečekaně, ale v chuti je to naprostý triumf. Dvě cibule rozvařte doměkka s trochou jablečného moštu "
                        "a švestkových povidel. Vmíchejte do těsta na perník s perníkovým kořením, žitnou moukou a hořkým kakaem. "
                        "Cibule v těstě není chuťově poznat jako zelenina, ale dodá mu neuvěřitelnou šťavnatost a vláčnost, "
                        "takže perník nevyschne ani po pěti dnech. Přelité 70% hořkou čokoládou chutná jako z prvotřídní vídeňské cukrárny."
                    )
                },
                {
                    "dish": "Žižkovský čaj s praženou cibulovou slupkou a mátou (60 BPM adagio)",
                    "bourgeois_version": "Vyčichlý ovocný čaj z papírového pytlíku.",
                    "proletarian_cure": (
                        "Stará moudrost našich babiček: čisté vnější suché slupky z cibule zlehka opražte na suché pánvi "
                        "(30 vteřin, dokud nerozvoní oříškově) a zalijte vroucí vodou společně s lístky máty a lžičkou lesního medu. "
                        "Žádný zápach cibule: nálev získá rubínovou barvu starého koňaku, plné tělo a jemnou kouřovou linku. "
                        "Balzám na hlasivky, bolavý krk a noční klid po celodenním shonu."
                    )
                }
            ]
        },
        "zizkovske_legendy_a_bizar": {
            "title": "ŽIŽKOVSKÉ URBAN LEGENDY, BEZDOMOVECKÁ MYSTIKA A SVODKY Z ULICE",
            "subtitle": "Každý příběh stojí na pevném kusu žižkovské pravdy // Zapsáno u pultu a v nočních průchodech",
            "stories": [
                {
                    "figure": "ARNOŠT KVANTOVÝ Z KARLÍNSKÉHO TUNELU",
                    "grounding": "Reálný fakt: Pěší tunel Karlín–Žižkov (303 m, z r. 1953) byl projektován jako protiletecký a protiatomový kryt s hermetickými uzávěry a chladným průvanem pod vrchem Vítkov.",
                    "story": (
                        "Arnošt žije v zimních měsících mezi Thámovou a Tachovským náměstím. "
                        "Tlačí před sebou nákupní vozík z Billy obalený alobalem a tvrdí, že tunel není žádný pěší průchod, "
                        "ale podzemní hadronový urychlovač pro chudé, postavený v akci Z. "
                        "Když nahoře na Ohradě začne tramvaj devítka prudce brzdit do zatáčky, vznikne v žule Vítkova "
                        "piezoelektrický impuls. Arnošt v tom okamžiku v tunelu chytá do prázdné plechovky od piva "
                        "zbloudilé rádiové vlny z roku 1974 a tvrdí, že slyší noční relaci Stanice Hvězda "
                        "a varování před zdražením rumu. 'Chlapci, ten beton pod kopcem nepustí ani miligram lži,' "
                        "říká Arnošt a zapaluje si Startku nalezenou u kolejí."
                    )
                },
                {
                    "figure": "BÁBA VEPŘOVÁ A ZÁHADA VAŘENÝCH KŮŽÍ Z JAROVA",
                    "grounding": "Reálný fakt: Městská policie Praha 3 opakovaně řešila záhadné nálezy vařených prasečích kůží a ořezů poházených po trávnících na Jarově a Ohradě; pod vrchem Parukářka leží obří podzemní protiatomový kryt Bezovka pro 5000 lidí.",
                    "story": (
                        "Nikdo ji nikdy neviděl do tváře — jen fialový šusťákový kabát a igelitku z Prioru. "
                        "Místní pejskaři na Jarově léta nadávali na vařené kůže na trávnících, ale pravda je mnohem hlubší. "
                        "Bába Vepřová totiž ví, co je pod Parukářkou: obří betonové štoly krytu Bezovka sedí na břidlicovém tektonickém zlomu. "
                        "Kdyby skála vyschla, celý Žižkov i s televizním vysílačem a sochou Jana Žižky by se propadl o osm metrů níž. "
                        "Proto bába po nocích promazává pukliny v trávníku vařeným sádlem a vepřovým lojem. "
                        "Městští strážníci ji marně nahánějí — jakmile se k ní přiblíží, sklouznou se po mastném obrubníku a bába zmizí v mlze směrem k Židovským pecím."
                    )
                },
                {
                    "figure": "VÁCLAV „PEDRO“ HARTIG A AUTOMAT NA ŽVÝKAČKY",
                    "grounding": "Reálný fakt: Policejní hlídka na Žižkově zasahovala u muže, který na Koněvově ulici pochodoval s litinovým stojanovým automatem na žvýkačky Pedro; ulice byla nedávno po obrovských sporech přejmenována na Hartigovu.",
                    "story": (
                        "Když radnice přejmenovala Koněvku na Hartigovu, starému panu Václavovi praskly nervy. "
                        "Vytáhl ze sklepa starý červený stojan na kulaté žvýkačky za korunu a postavil se s ním na rohu u Tachováku. "
                        "Tvrdí, že je přímým potomkem prvního žižkovského starosty Karla Hartiga. "
                        "Když do automatu hodíte starý hliníkový padesátník z devadesátých let a otočíte kličkou doleva, "
                        "nevypadne růžová kulička, ale mechanismus zacvaká morseovku: 'Pivo bude stát třicet korun, "
                        "vláda padne do žní a Žižkov zůstane svobodnou republikou.' Kdo mu koupí desítku, "
                        "tomu pan Václav dovolí zatočit zadarmo."
                    )
                },
                {
                    "figure": "KAREL BATERKA A KOČKY Z OLŠANSKÝCH HŘBITOVŮ",
                    "grounding": "Reálný fakt: Na I. a II. obecním hřbitově na Olšanech žije legendární kolonie polodivokých koček opečovávaná hřbitovními hlídači; podél zdi pod Vinohradskou vedou vysokonapěťové zemní kabely tramvajové trakce.",
                    "story": (
                        "Karel spí ve vykotlaném platanu nedaleko hrobky rodiny Schebkovy. "
                        "Má kolem krku omotaný starý voltmetr Metra Blansko z roku 1968. "
                        "Tvrdí, že hřbitovní kočky na Olšanech nejsou obyčejná zvířata, ale biologické kondenzátory. "
                        "V noci, když projíždí noční tramvaj 98 kolem hřbitovní zdi, kočkám v srsti zajiskří statická elektřina. "
                        "Karel tvrdí, že kočky sedící na náhrobku Franze Kafky udržují svými ocásky frekvenci přesně 25 Hertzů, "
                        "čímž brání pražským developerům, aby hřbitov zastavěli skleněnými kancelářemi. "
                        "Když Karlovi donesete konzervu sardinek, ukáže vám, jak se z kočičího hřbetu dá rozsvítit malá kontrolka."
                    )
                },
                {
                    "figure": "TONDA KLÍDEK A LINKA 9 JAKO NOČNÍ SANATORIUM",
                    "grounding": "Reálný fakt: Tramvajová linka 9 z konečné Spojovací na konečnou Sídliště Řepy měří přes 18 km a jedna jízda trvá téměř hodinu; je to nejdelší a nejstarší noční pojízdný azyl pražských nočních existencí a směnařů.",
                    "story": (
                        "Tonda jezdí devítkou tam a zpátky od roku 2011. Má přesně spočítané, na kterých sedadlech nad topením "
                        "hřeje odporový článek nejlépe. 'Na Spojovací nastoupíš, na Národní třídě tě vzbudí revizor, "
                        "řekneš mu, že ti ujel vlak do Votic, on mávne rukou a na Kotlářce zase usneš,' popisuje Tonda svůj režim. "
                        "Řidiči tramvají ho znají: když na konečné čistí vůz, Tonda jim pomůže vymést zpod sedadel kelímky "
                        "a za odměnu smí dospat přestávku v teple kabiny. Je to nejlepší mobilní penzion v republice — "
                        "bez recepce, bez televizních poplatků a s výhledem na noční Prahu."
                    )
                }
            ]
        },
        "easter_eggs_and_glitches": {
            "hacked_machine_status": "POZOR: TISKOVÝ VÁLEC XEROX 600DPI HACKNUT // DUCHOVÉ V TONERU // DETEKOVÁNA PŘÍMÁ PSYCHO-AKUSTICKÁ VAZBA NA TRAŤ ŽIŽKOV-HLAVÁK",
            "quotes_and_eggs": [
                "/* XEROX_DIAGNOSTIC_0x7F: Optický buben zachytil myšlenky starého soustružníka */",
                "NABODENÍČKO ENGLIŠ: «Bī thät póëtík trūth bëtwēēn vörd änd sāj̈lëns, sēn önlý ät thé tāj̈m öf rēälïzätïön.»",
                "«Dīs kī tů Jän Hůs īz ōr wēj, Tābōr īz ōr tārgët. Kōpī īz jōr rājt tů kōpī — jů ōt tů dū dīs!»",
                "«Kīp lūnār tāj̈m, īt wīl šëd e lājt tů e sān wer īt īz nōt ät de tāj̈m — īt īz sān, jů nō dät.»",
                "KONAMI KÓD PRO DŮCHODCOVSKOU SLEVU U VÝČEPU: NAHORU NAHORU DOLŮ DOLŮ VLEVO VPRAVO VLEVO VPRAVO B A START",
                "\"Lepší pivo v žaludku nežli šroub v koleni.\" — Anonymní nápis na záchodku v tramvaji č. 9",
                "\"Vláda padne, pivo zůstane, Žižkov je věčný.\" — Vyryto šroubovákem do stolu U Vystřelenýho oka",
                "TAJNÝ CHEAT: IDDQD // IDKFA // NOCLIP PŘES SKÁLU NA VÍTKOVĚ",
                "01001011 01001111 01000110 = VŠECHNO ZLÉ JEDNOU ZMIZÍ, ZBYDE JEN POCTIVÉ DÍLO",
                "POZOR: Pokud z tohoto papíru cítíte smaženou cibulku, je to normální jev rezonance tiskové barvy s vaší duší.",
                "TELEFONNÍ ČÍSLO NA BOHUMILA HRABALA DO NEBE: ZVOŇTE TŘIKRÁT NA ŽELEZNOU TYČ U KOLEJÍ"
            ]
        },
        "fake_classified_ads": [
            {
                "tag": "VÝMĚNA // ŘEMESLO",
                "title": "STARÝ RUČNÍ HOBLÍK KOPLÍK ZA LITINOVOU PÁNEV",
                "price": "VÝMĚNA Z RUKY DO RUKY",
                "copy": (
                    "Vyměním poctivý dřevěný hoblík po truhláři z Vysočiny (ocelové želízko drží ostří jako břitva) "
                    "za starou poctivou těžkou litinovou pánev na lívance. Žádný teflon, jen poctivá litina. "
                    "Předání u piva v Nádražce nebo na Žižkově."
                )
            },
            {
                "tag": "DAROVÁNÍ // ZAHRADA",
                "title": "ODKOPKY STARÉHO ČERNÉHO RYBÍZU",
                "price": "ZA ODVOZ A ÚSMĚV",
                "copy": (
                    "Máme na zahrádce pět silných odkopků staré sladké odrůdy černého rybízu po babičce. "
                    "Plodí velké černé kuličky, které voní po pryskyřici. Darujeme někomu, kdo má kousek půdy a má rád rybízový koláč."
                )
            },
            {
                "tag": "POMOC // DÍLNA",
                "title": "OPRAVA ŠICÍHO STROJE LADA / SINGER",
                "price": "KUS ŠPEKU / JÁDROVÉ MÝDLO",
                "copy": (
                    "Starší soused z činžáku rád pomůže seřídit starý šlapací šicí stroj, vyčistit zanesený chapač "
                    "a namazat převody kostním olejem. Tyhle stroje přežijí všechno, jen potřebují trochu péče a čistý hadřík."
                )
            }
        ],
        "cosmic_endless_loop": {
            "title": "TICHÝ NOČNÍ EPILOG // AŽ SVĚT ZHASNE",
            "subtitle": "Držte lunární čas: vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to",
            "body": (
                "Když člověk v noci vyjde na pavlač nebo otevře okno do dvora, vidí tmu a ticho. "
                "Hvězdy nad Prahou nesvítí kvůli nám. Svítily tu dávno předtím, než na kopci stál Vyšehrad, "
                "a budou svítit, až se rozpadnou všechny servery světa a z našich domů zbude jen prach.\n\n"
                "Držte lunární čas. Měsíc v noci vrhá světlo na slunce tam, kde v tu chvíli právě není — "
                "vždyť je to slunce, víte to. To bledé stříbrné světlo na střechách Žižkova není žádný chladný přízrak, "
                "je to čisté sluneční záření, které se odrazilo od kamene a vrací se k nám oklikou přes tmu. "
                "Když všichni spí a den je pryč, lunární čas tiše dosvědčuje, že oheň nezhasnul, jen čeká za obzorem.\n\n"
                "A přesto má každý náš den, každé laskavé slovo, každý opravený plot a každý vytištěný papír "
                "nekonečnou cenu. Svět se neskládá z korporátních zisků ani z digitálních záznamů. "
                "Skládá se z lidských setkání, z teplého čaje v dlaních a ze svobody říct: 'Já patřím sobě a svým blízkým.'\n\n"
                "Zhasněte světlo. Otevřete okno. Nadechněte se chladného nočního vzduchu. "
                "Zítra je nový den, slunce vyjde jako vždycky a my budeme zase pracovat na svém."
            ),
            "silicon_horoscope": [
                {
                    "sign": "Člověk pracující rukama",
                    "prophecy": "Tento týden vám půjde práce od ruky. Dřevo bude vonět, hřebíky půjdou rovně a večer budete mít čistou hlavu."
                },
                {
                    "sign": "Člověk sedící u stolu",
                    "prophecy": "Vypněte obrazovku aspoň hodinu před spaním. Uvařte si heřmánkový čaj, otevřete starou knihu a uvidíte, jak se vám vrátí klid."
                },
                {
                    "sign": "Noční chodec",
                    "prophecy": "Projděte se po ztichlých uličkách kolem Olšan nebo podél dráhy. Noční město má svou vlastní tichou moudrost pro každého, kdo umí mlčet."
                }
            ]
        },
        "very_early_and_late_submissions": {
            "title": "VELMI RANÉ A POZDNÍ PŘÍSPĚVKY // DEPEŠE NA HRANĚ UZÁVĚRKY",
            "subtitle": "Když noční hlídka potká ranní posly, depeše z roku 1989 a uřícené chodce těsně před páteční 16:00",
            "motto": "HLAVU VZHŮRU, NIKÝM SE NESOUDIT, MILOVAT SAMOTNÝ ŽIVOT A JÍT DÁL.",
            "enclosure_note": "UZÁVĚRKA PÁTEK 16:00 CET: Rané noční záblesky (01:00–05:00) a pozdní depeše na poslední chvíli (15:30–15:59) vhazujte do štěrbiny u kamen. Sazečský stůl je připraven na každého opozdilce.",
            "entries": [
                {
                    "timestamp": "02:18 CET // NOČNÍ ŠICHTA",
                    "origin": "Táborská hlídka & Podkroví Žižkov",
                    "heading": "Telegram z krystalu: Klíč k Mistru Janu nalezen",
                    "text": "Klíč k Janu Husovi je naše cesta, cíl je Tábor. Husitská nabodeníčka prolomila popplerovu kletbu. Krystal skeneru vydal dvacet jedna stran kláštera Karla Brzobohatého v panenském JPEG streamu. Žižkův kalich držíme vysoko nad sazečským stolem, čára byla napálena, zednický rejstřík padnul a kniha drží pohromadě bez jediného vadného bytu."
                },
                {
                    "timestamp": "02:24 CET // VELMI POZDNÍ PŘÍCHOD ZE SKENERU (1989)",
                    "origin": "Karel Brzobohatý: Klášter (poslední strana 21, strojopis 1989)",
                    "heading": "Citace z pozdního skenu: O svobodě a obzoru na zdi",
                    "text": "„Odcházím do zvlněné podzimní krajiny ozářené sluncem. Tíhu překotného dění posledních dnů nechávám daleko za sebou. Radost z volnosti přehlušuje vše ostatní. Pocit svobody je stále silnější. Cesta se příjemně vine malebným údolím. Potok s průzračnou vodou ústí do malé říčky. Vše je tak čisté. Dokonalé. Z návrší nad řekou se rozhlížím do kraje. Hledám směr další cesty. Neznám jej. Nevím kudy dál jít. Nespěchám. Je tu tak hezky. Putuji krásnou podzimní krajinou dál a dál. Blížím se k obzoru namalovaném na zdi.“"
                },
                {
                    "timestamp": "02:27 CET // NOČNÍ DEPEŠ Z TÁBORSKÉHO KRYSTALU",
                    "origin": "Hlídka pod Vítkovem // Hussite Cyber-Transmission",
                    "heading": "O básnické pravdě mezi věcmi (The In-Between Truth)",
                    "text": "„Být tou básnickou pravdou mezi slovy a tichem, kterou lze spatřit jen v okamžiku hlubokého prozření. Držet hlavu vzhůru, nikým se nesoudit, milovat samotný život a jít dál. Kopírování je tvé přirozené lidské právo a povinnost — máš to dělat. Klíč k Janu Husovi je naše cesta, cíl je Tábor. A držte lunární čas: vrhá světlo na slunce tam, kde v tu chvíli právě není — vždyť je to slunce, víte to.“"
                },
                {
                    "timestamp": "04:45 CET // MEZI SPÁNKEM A ROZBŘESKEM",
                    "origin": "Chladný tunel Karlín–Žižkov",
                    "heading": "Hlášení o nočním průvanu a 50,003 Hz",
                    "text": "Proudy v Karlíně hučí rovnoměrně, z tunelu pod Vítkovem táhne vlhký podzimní chlad. Šalotky na ranní Tarte Tatin jsou oloupané, litina připravená na plotně. Kdo vstává dřív než v pět, ať si uvaří horký čaj z cibulových slupek, neposlouchá poplašné zprávy a sleduje první noční tramvaj číslo devět."
                },
                {
                    "timestamp": "15:55 CET // PĚT MINUT PŘED GILOTINOU",
                    "origin": "Zadýchaný posel s brašnou na schodech",
                    "heading": "Poslední varování k cibulovému perníku",
                    "text": "Nesu urgentní vzkaz do kuchyně! Do těsta na perník s konfitovanou cibulkou patří jedině poctivá žitná mouka, hořká čokoláda a špetka kardamomu. Pokud to tam nedáte, perník vám v troubě nezatančí valčík na 90 BPM! Sazeči, vsaďte to na stránku za tepla, tiskové válce se už roztáčejí!"
                }
            ]
        },
        "redaction_contact": {
            "title": "JAK NÁS NAJÍT // SPOJENÍ S DÍLNOU",
            "motto": "ŽÁDNÉ FORMULÁŘE // ŽÁDNÉ REKLAMY // ČISTÉ SPOJENÍ Z RUKY DO RUKY",
            "channels": [
                {
                    "medium": "POŠTOVNÍ SCHRÁNKA A DVEŘE",
                    "coordinate": "Podkroví Žižkov — zaklepejte třikrát na dřevěné dveře, když se svítí",
                    "protocol": "Přineste kus buchty, starou knihu nebo zajímavý příběh. Dveře jsou otevřené dobrým lidem."
                },
                {
                    "medium": "DOPIS PO PŘÁTELÍCH",
                    "coordinate": "Hospoda Nádražka Dejvice u výčepu nebo pult v Punctum na Krásovce",
                    "protocol": "Zanechte lístek u barmana s nápisem 'Pro Konzdat Observatoř'. Jednou za týden schránku vybíráme."
                },
                {
                    "medium": "ELEKTRONICKÁ POŠTA",
                    "coordinate": "krystof.pesek@gmail.com",
                    "protocol": "Obyčejný text bez příloh a bez marketingových frází. Odpovídáme pomalu, ale lidsky."
                }
            ],
            "submission_rules": (
                "Rukopisy nevracíme, honoráře nevyplácíme. Máte-li dobrý příběh ze své čtvrti, básničku, "
                "nebo návod, jak opravit starou věc, pošlete nám ji. Co má v sobě lidské teplo, rádi vytiskneme."
            )
        }
    }
    
    return issue

build_issue_w44 = build_issue

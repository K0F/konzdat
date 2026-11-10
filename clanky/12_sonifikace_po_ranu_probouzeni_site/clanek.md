# XII. SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.](../../assets/art12_grid50_rano_waveform.png)

Hlavní doménou programovacích prostředí, jako je *Processing* nebo *SuperCollider*, je schopnost vytvářet „živé“ programy — tedy programy běžící v reálném čase, které přímo reagují na své okolí. Stejně jako jsem v knize o *Processingu* používal výraz *syntetický obraz* pro obraz složený z logických prvků v čase, pracujeme v naší dílně na periferii Vinohrad se *syntetickým zvukem*, který v reálném čase převádí do slyšitelné podoby chvění elektrické sítě.

### Cívka u zdi místo ranního budíku
Spustíte-li brzy ráno kolem páté hodiny na starém ThinkPadu `t520` zvukový server `scsynth`, nepotřebujete k němu připojovat mikrofon. Jako čidlo nám slouží obyčejná induktivní cívka z vyřazeného telefonního relé, položená u zdi poblíž rozvodu 230 V. Program v reálném čase měří průchody nulou a s vysokou přesností sleduje, jak se síťová frekvence odchyluje od jmenovité hodnoty 50,000 Hz.

Samotnou frekvenci 50 Hz lidské ucho vnímá jen jako hluboké, jednotvárné bručení, na kterém nepoznáte změnu o několik setin hertzu. Vtip sonifikace spočívá v tom, že tuto nepatrnou odchylku Δ f = f - 50 Hz v programu zesílíme a navážeme na ni parametry zvukové syntézy.

### 1. Noční klid (03:30–04:45)
Mezi třetí a pátou hodinou ranní celé město spí. Těžké parní a vodní turbíny elektráren se otáčejí v klidné rovnováze a frekvence v celoevropské síti plave jen v úzkém rozmezí ± 10 mHz kolem padesáti hertzů. Ve sluchátkách je v tuto dobu slyšet klidný, čistý souzvuk s velmi pomalými zázněji, které připomínají pravidelný dech spícího člověka.

### 2. Ranní záběr města (05:15–06:00)
Kolem čtvrt na šest se však obraz začne proměňovat. V pekárnách se zapínají pece, v měnírnách Dopravního podniku naskakují napaječe pro první ranní tramvaje a v tisících kuchyní se současně rozsvěcují světla a varné konvice.

Tento náhlý odběr si bere energii přímo z setrvačnosti rotujících turbín v elektrárnách. Otáčky generátorů nepatrně klesnou a frekvence sítě se během několika minut propadne z 50,010 Hz k hodnotě 49,940 Hz. V našem programu se tato změna projeví ve třech krocích:
- **Zrychlení záznějů (heterodyn):** Rozdíl mezi pevným vnitřním kmitočtem 50,000 Hz a klesající frekvencí sítě zrychlí tepání zvuku na 6 až 8 pulzů za sekundu.
- **Otevření FM spektra:** Modulační index v *SuperCollideru* je navázán na druhou mocninu odchylky. Jak frekvence klesá, z čistého tónu začnou vystupovat vyšší harmonické složky a zvuk získá kovový, napjatý témbr.
- **Spodní rezonance:** Protože je odchylka záporná (Δ f < 0), otevře program dolní propust se saturací (`tanh`), takže v sluchátkách doslova cítíte, jak soustava zabrala do kopce.

O několik minut později naskočí do regulace přečerpávací elektrárny a frekvence se pomalu vrací zpět k 50,000 Hz. Zvuk se znovu uklidní. Poslouchat po ránu tento přímý přenos z elektrické zásuvky má zvláštní kouzlo: dříve než člověk otevře noviny nebo vyjde na ulici, slyší na vlastní uši, jak se celé město kolem něj probudilo do práce.

--τέχνη & kof

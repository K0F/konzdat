# XII. SONIFIKACE PO RÁNU: AKUSTICKÁ TELEMETRIE PROBOUZENÍ KONTINENTÁLNÍ SÍTĚ A MĚSTA
> *Termodynamický tep 50 Hz, ranní zátěžový ráz mezi pátou a šestou hodinou a nelineární syntéza v SuperCollideru jako ranní rituál*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 12: Ranní zátěžový propad sítě 50 Hz (05:15 CET k 49,940 Hz) a nelineární FM/heterodynní odezva v SuperCollideru.](../../assets/art12_grid50_rano_waveform.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Je pět hodin ráno, káva ještě nevychladla a ze sluchátek se ozývá něco, co zní jako dech spícího obra. Tím obrem je kontinentální elektrická síť. Prostředí jako *Processing* nebo *SuperCollider* umějí vytvářet „živé“ programy — programy běžící v reálném čase, které přímo komunikují se svým okolím[1]. My jim dáváme poslouchat zeď.

V knize o *Processingu* jsem používal výraz *syntetický obraz*. Myslel jsem tím obraz, který není statickou kresbou, ale rodí se v čase ze soustavy logických pravidel a vstupních dat. V naší dílně na periferii Vinohrad dnes pracujeme se *syntetickým zvukem*. Ten v reálném čase převádí do slyšitelné podoby jemné chvění kontinentální sítě. Je to rozhlas, jehož jediným moderátorem je fyzika.

### Fyzika kmitočtu 50 Hz: Evropa jako jeden velký setrvačník
Abychom rozuměli tomu, co po ránu ve sluchátkách posloucháme, musíme si připomenout jednu věc z elektrotechniky. Napětí v zásuvce nekmitá na frekvenci 50{,}000 Hz proto, že by ji někde řídil krystalový oscilátor jako v hodinkách. Žádný centrální metronom v Bruselu není.

Kmitočet v evropské propojené soustavě ENTSO-E (od Portugalska až po Polsko a Turecko) je přímým mechanickým odrazem otáček synchronních generátorů. Točí se v parních, jaderných a vodních elektrárnách, které jsou zrovna k síti připojeny. Všechny dohromady tvoří jediný obří setrvačník rozložený přes půl kontinentu. Platí pro něj pohybová rovnice rotujících hmot (*swing equation*)[2]:

$$
\frac{df(t)}{dt} = \frac{f_0}{2 H S_{\text{celk}}} \left( P_{\text{výroba}}(t) - P_{\text{spotřeba}}(t) \right)
$$

kde f_0 = 50 Hz je jmenovitý kmitočet, H je celková konstanta mechanické setrvačnosti turbín a S_{celk} je celkový instalovaný výkon soustavy.

Lidsky řečeno: když domácnosti a továrny chtějí víc, než elektrárny právě dodávají (P_{spotřeba} > P_{výroba}), chybějící energie se vezme z kinetické energie rotujících ocelových válců turbín. Všechny generátory v Evropě nepatrně zpomalí. Kmitočet v zásuvce klesne třeba na 49{,}965 Hz. Je-li proudu naopak přebytek, turbíny se o zlomek otáčky rozběhnou a frekvence stoupne nad 50{,}000 Hz. Síť tedy nemá žádnou skrytou rezervu v šuplíku. Půjčuje si přímo ze své vlastní hybnosti.

### Cívka u zdi a sdílená paměť místo budíku
Spustíte-li kolem páté ranní na našem ThinkPadu `t520` zvukový server `scsynth` a měřicí démon `grid50-reflector`[3], mikrofon nepotřebujete. Jako čidlo slouží obyčejná induktivní cívka z vyřazeného telefonního relé. Leží u zdi poblíž rozvodu 230 V a po letech v ústředně si konečně užívá klidnou penzi u radiátoru.

Program s vysokou přesností měří časové intervaly mezi průchody napětí nulou (*zero-crossing detection*). Naměřenou odchylku Δ f(t) = f(t) - 50 Hz zapisuje přes bezuzávěrový (*lock-free*) kruhový buffer přímo do sdílené paměti `/dev/shm`[4]. Data tak nikdy nesáhnou na disk. Ten si může dál spát, i když my už nespíme.

### Jak zesílit tisícinu hertzu
Samotných 50 Hz slyší lidské ucho jen jako hluboké, jednotvárné bručení transformátoru. Změnu o několik tisícin hertzu v něm pouhým sluchem nepoznáte. Proto tuto nepatrnou odchylku Δ f v programu mnohonásobně zesílíme. Pak na ni navážeme parametry syntézy v prostředí *SuperCollider*[5]:

```text
// SuperCollider: Nelineární ranní sonifikace odchylky 50 Hz
SynthDef(\grid50_morning, { |freq_grid = 50.000, amp = 0.25|
    var df = freq_grid - 50.0;
    var beat_freq = df.abs * 120.0; // Zesílení záznějů 120x
    var mod_idx = (df * 100.0).squared.clip(0.0, 18.0);
    var carrier = SinOsc.ar(100.0 + [0, beat_freq],
                            SinOsc.ar(50.0) * mod_idx);
    var sub = (SinOsc.ar(50.0 + (df * 40.0)) * (1.0 + (df.neg.max(0) * 30.0))).tanh;
    var sig = LPF.ar(carrier + (sub * 0.6), 400.0 + (mod_idx * 180.0));
    Out.ar(0, sig * amp);
}).add;
```

Odchylka tedy řídí tři věci najednou: rychlost záznějů, jas modulace a hrubost spodního vrčení. Čím víc síť trpí, tím víc to slyšíte.

### Dvě dějství: od spánku k první tramvaji
Posloucháte-li tento živý zvukový obraz před svítáním se šálkem horké kávy v ruce, zažijete dvě odlišná dějství:
- **Noční rovnováha (03:30–04:45 CET):** Mezi třetí a pátou hodinou ranní město spí. Těžké turbíny se otáčejí v klidné rovnováze. Frekvence sítě plave jen v úzkém pásmu ± 8 mHz kolem padesáti hertzů. Ve sluchátkách zní čistý souzvuk dvou blízkých tónů s velmi pomalými zázněji. Připomínají pravidelný dech spícího člověka, který ještě neví, že mu za chvíli zazvoní budík.
- **Ranní záběr města (05:15–06:00 CET):** Kolem čtvrt na šest se obraz prudce mění. V pekárnách se zapínají elektrické pece. V měnírnách Dopravního podniku naskakují trakční napaječe pro první ranní tramvaje. V továrnách se rozbíhají kompresory a v desítkách tisíc kuchyní se současně rozsvěcují světla a varné konvice. Tento náhlý odběr srazí frekvenci sítě během několika minut na **49,940 Hz**. V syntezátoru se heterodynní tepání zrychlí na 7 pulzů za sekundu. Kvadratický modulační index otevře vyšší harmonické. Hyperbolický tangens (`tanh`) ve spodním pásmu rozezní stůl hlubokým, kovovým vrčením. Doslova slyšíte, jak celá soustava zabrala do kopce.

### Konvice proti turbínám, stav 1:0
O deset minut později naskočí do sekundární regulace vodní a přečerpávací elektrárny. Vyrovnají výkonový schodek a zvuk se znovu ztiší do klidného souzvuku. Kontinent si oddechne, varná konvice vyhrála jen první poločas.

Poslouchat po ránu tento přímý přenos ze zdi má zvláštní poezii. Dřív než člověk otevře okno nebo vyjde na ulici, slyší na vlastní uši, že město kolem něj žije a pustilo se do práce. Je to nejpoctivější zpravodajství, jaké znám. Neobsahuje reklamu, nemá názor a moderátorovi nikdy nepřeskočí hlas — jen mu občas o šedesát tisícin hertzu klesne.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof (*Kof*): *Processing Beta*, kap. *Syntetický obraz a práce v reálném čase*, Praha (`https://github.com/K0F/processing_1`).
- **[2]** Kundur, Prabha: *Power System Stability and Control*. McGraw-Hill, New York 1994 (odvození pohybové rovnice synchronního stroje — *Swing Equation* a primární/sekundární frekvenční regulace v soustavě ENTSO-E).
- **[3]** Projekt `observator` (`/home/kof/src/observator`): démon `grid50-reflector` a telemetrický osciloskop `otop` v čistém jazyce C.
- **[4]** Pešek, Kryštof: `XYScope` — bezuzávěrový POSIX IPC kruhový buffer v `/dev/shm` pro přenos audio-rate signálů ze serveru `scsynth`.
- **[5]** McCartney, James: *Rethinking the Computer Music Language: SuperCollider*. Computer Music Journal, roč. 26, č. 4, s. 61–68, MIT Press 2002.

--τέχνη & kof

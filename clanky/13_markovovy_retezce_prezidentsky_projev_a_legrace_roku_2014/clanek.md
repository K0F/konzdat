# ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z nevinného dadaistického gagu stalo stomiliardové korporátní náboženství.*  
> **The Observatoř Konzdat** | Kritická esej / Dějiny kódu | 07. listopadu 2026

---

### I. Nález v archivu: Jeden stisk klávesy v Processingu

V hlubinách archivu našich neuronových experimentů ([`MarkovSpeech.pde`](file:///home/kof/src/2026/10-rijen/kofsNeuralWorks/MarkovSpeech.pde), přímý potomek skic `markovChainGenerator.pde` a `markovsTTS.pde` z let 2014–2016) leží zakonzervovaný drobný program. Nese lakonický záhlavní nápis:

```text
ONE-BUTTON PRESIDENTIAL SPEECH [NEURAL-DRIVEN LLM PRECURSOR]
```

Černá plocha plátna, monochromatické žluté písmo a jediné interakční pravidlo: stiskni mezerník. Nebo klikni myší. S každým stiskem tlačítka se z terminálu začne linout proud státnické řeči:

> *„Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a práce. Pravda a láska musí zvítězit nad lží a nenávistí v této chvíli, kdy hospodářská síla a technologická tvořivost tvoří budoucnost...“*

Čtete to a v hlavě se vám okamžitě rozeznívá známý tón. Slyšíte slavnostní fanfáry z Libuše, vidíte červený koberec ve Španělském sále Pražského hradu, zasněžené Hradčany za oknem a vážnou tvář prezidenta republiky pronášejícího novoroční poselství národu. Má to neotřesitelnou vážnost, má to bezchybnou českou gramatiku, správné pády i dokonalou rétorickou kadenci syntézy Masaryka, Havla, Klause a Zemana.

Má to všechno — kromě jediné věci: nemá to ani stopový atom skutečného myšlenkového obsahu.

---

### II. Anatomie naprosto stupidního algoritmu (1906 vs. 2014)

Když ruský matematik Andrej Andrejevič Markov v roce 1906 počítal na papíře střídání samohlásek a souhlásek v Puškinově *Evženu Oněginovi*, nehledal umělou inteligenci. Zkoumal řetězce náhodných proměnných, které mají jednu zásadní, osvobozující vlastnost: **naprostou absenci paměti** (Markov property):

$$P(X_{t+1} = x \mid X_t = x_t, X_{t-1} = x_{t-1}, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t)$$

Markovův řetězec 1. řádu je výpočetně téměř urážlivě primitivní. Nemá žádné skryté stavy, žádnou sémantickou mapu světa, žádné povědomí o tom, co je stát, co je občan, co je inflace a co je láska. Je to pouhá dvourozměrná tabulka — vážená matice přechodů mezi sousedními slovy:

```text
               ┌──────────────┐
               │    stojíme   │
               └──────┬───────┘
                      │ (p = 0.95)
                      ▼
               ┌──────────────┐
               │      na      │
               └──────┬───────┘
                      │ (p = 0.88)
                      ▼
               ┌──────────────┐
               │  historické  │
               └──────┬───────┘
                      │ (p = 0.70)
                      ▼
               ┌──────────────┐ (p = 0.30)   ┌──────────────┐
               │  křižovatce  │ ───────────► │  společenský │ ──► smír.
               └──────────────┘              └──────────────┘
```

Pokud se generátor nachází ve stavu `historické`, s pravděpodobností 70 % skočí na slovo `křižovatce`. Když dorazí na `křižovatce`, hodí kostkou a vybere buď tečku, nebo spojku `kde`, anebo skočí na vedlejší rétorickou větev o `společenském smíru`.

Je to kulička kutálející se po nakloněné desce s hřebíky. Algoritmus je slepý, hluchý a v nejhlubším smyslu slova **stupidní**. Je to statistická mapa lokálního sousedství, která produkuje syntaktickou plausibilitu: text, který na povrchu „dává smysl“, ale uvnitř nenese žádné sdělení.

---

### III. Vnímání legrace v roce 2014: Smích nad dutostí moci

Proč jsme z toho měli před deseti lety takovou neskonalou legraci? Proč se nad těmito Processingovými skicami v dílnách, v ateliérech akademií a po žižkovských hospodách řvali smíchy lidé od výtvarného umění po teoretickou fyziku?

Ten smích pramenil z okamžitého a nemilosrdného **odhalení (the exploit as exposure)**:

1. **Smáli jsme se politikům, nikoli počítači:**  
   Vtip nespočíval v tom, jak je ten kód chytrý. Vtip byl v tom, **jak primitivní je jazyk politické moci**. Náš stostránkový korpus prezidentských projevů odhalil, že státníci na tribunách nemyslí o nic hlouběji než náš čtyřicetiřádkový skript v Javě. Celý ten majestátní aparát státu — prapory, fanfáry, ceremoniáři, vážné pohledy do kamer — operoval v nízkoentropickém kruhu třiceti vyprázdněných frází. Politik nepromýšlí ontologii národa; provádí náhodnou procházku grafem bezpečných spojení. Jakmile řekne „stojíme na...“, pud sebezáchovy mu nedovolí říct nic jiného než „křižovatce“.

2. **Dadaistická tradice a patafyzický automat:**  
   V roce 2014 jsme vnímali Markovovy generátory v přímé linii Tristana Tzary (stříhání novinových článků z klobouku), Raymonda Queneaua a skupiny Oulipo (*Sto tisíc miliard básní*). Byl to mechanický vtip. Patafyzický aparát, který zhmotnil absurditu byrokracie do jednoho kliknutí tlačítka. Každý věděl, že jde o trik, zrcadlo nastavené společenskému divadlu.

Nikoho by tenkrát ani v nejdivočejším deliriu nenapadlo tvrdit, že ten Processingový sketch „přemýšlí“, že má „halucinace“, nebo že v něm dřímá zárodek obecné inteligence, která za pět let nahradí lidskou kulturu. Byla to veselá, osvobozující a drzá technická satira.

---

### IV. Trpká kocovina roku 2026: Z grotesky se stalo náboženství

A pak se stalo něco nepochopitelného. Uplynula dekáda — a globální technosféra ztratila smysl pro humor.

Vezměte tentýž naprosto stupidní princip pravděpodobnostního přechodu mezi slovy:

$$w_{t+1} \sim \mathcal{P}(W \mid w_1, w_2, \dots, w_t)$$

Místo matice o rozměru $50 \times 50$ slov ji nafoukněte do matice o stovkách miliard parametrů. Místo jednoho novoročního projevu do ní nasypte celý digitalizovaný internet bez autorských práv. Místo jednoho ThinkPadu zapojte tisíce vodou chlazených grafických procesorů napájených z vlastních plynových a jaderných elektráren. A na výstupu dostanete... **přesně totéž**.

Dnešní Large Language Models (LLM) nejsou ontologicky ničím jiným než monumentálně předimenzovanými, vysokorozměrnými Markovovými aproximátory. Jsou to gigantické stochastické papoušky, které generují text, jenž má dokonalou gramatickou strukturu, uhlazenou korporátní dikci a působí dojmem hlubokého smyslu — ale uvnitř stále neobsahuje ani zrnko tělesné zkušenosti, morální odpovědnosti nebo skutečného poznání.

Jenže zatímco v roce 2014 byl „One-Button Presidential Speech“ otevřeným vtipem, v roce 2026 před tímto principem klečí generální ředitelé nadnárodních korporací, vládní zmocněnci a zástupy fascinovaných uživatelů, kteří v prázdné pravděpodobnostní mapě hledají orákulum. 

Z dadaistického gagu se stala nová teologie. A to je skutečná tragikomedie naší doby: **když zapomenete, jak funguje triviální algoritmus přechodu stavů, začnete kukačkové hodiny považovat za živého boha.**

---

### V. Záchrana kritického rozumu na ThinkPadu T520

Proto se v naší dílně ke skriptu `MarkovSpeech.pde` stále vracíme. Ne jako k muzeálnímu kousku, ale jako k očistné lázni kritického inženýrství:

1. **Průhlednost proti mýtu:** Kód, který má 180 řádků a běží offline na starém notebooku bez kapky cloudu, nelze obestřít korporátní mystikou. Vidíte každou váhu, každý přechod, každé cinknutí kuličky mezi uzly sítě.
2. **Hranice mezi formou a obsahem:** Připomíná nám základní lidskou pravdu — to, že něco zní vznešeně, gramaticky správně a plynule, ještě neznamená, že je v tom přítomna pravda. Jazyk zbavený lidského těla, potu, chyb a politické odvahy je pouhým šumem v Markovově korytě.

Až budete příště poslouchat slavnostní projev politika — ať už z televizní obrazovky, nebo vygenerovaný nejnovějším komerčním cloudovým modelem za miliardy dolarů — vzpomeňte si na žluté okno Processingu z roku 2014. 

Stačí stisknout jedno tlačítko. Kulička se rozběhne po hřebících. Spoluobčané stojí na křižovatce. A za tím vším je jen tiché, prázdné a nekonečně směšné cvakání mechanických relé.

--τέχνη & kof

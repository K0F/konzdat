# XIII. ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z dadaistického gagu stalo stomiliardové korporátní náboženství*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.](../../assets/art13_markov_chain_matrix.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])

### I. NÁLEZ V ARCHIVU: PREZIDENT NA MEZERNÍK

Ve starších adresářích našeho *sketchbooku* z let 2014 až 2016 leží mezi pokusy v prostředí *Processing* drobný, sotva padesátiřádkový program. Jmenuje se `MarkovSpeech.pde` a patří do rodiny skic `markovChainGenerator.pde` a `markovsTTS.pde`[1]. Po spuštění ukáže malé černé okno o rozměru 640 × 480 bodů, žluté neproporcionální písmo a krátký nadpis v záhlaví:

`ONE-BUTTON PRESIDENTIAL SPEECH [STATISTICAL AUTOMATON]`

Ovládání celého stroje je zredukováno na jedinou klávesu. Stisknete mezerník a program vypíše do okna i do hlasového syntezátoru nový odstavec slavnostního státnického projevu:

> „Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a poctivé práce. Pravda a láska musí zvítězit nad lží a nenávistí v této nelehké chvíli, kdy hospodářská síla a technologická tvořivost tvoří naši společnou budoucnost...“

Přečtěte si to nahlas s náležitou pomlkou za každou tečkou. Okamžitě uslyšíte důvěrně známou kadenci novoročních projevů z Pražského hradu. Je to statistická slitina obratů T. G. Masaryka, Václava Havla, Václava Klause i Miloše Zemana. Věty mají bezchybnou českou stavbu, plynou a tváří se nesmírně závažně. Není v nich přitom žádná myšlenka, žádný záměr a žádný prožitý osud. Jen kravata bez krku.

### II. MATEMATICKÁ KOSTRA: KOSTKA, KTERÁ ČETLA PUŠKINA

Co na nepřipraveného posluchače působí jako hluboká státnická úvaha, řídí jeden z nejprostších pravděpodobnostních mechanismů vůbec. Ruský matematik Andrej Andrejevič Markov v roce 1906 ručně počítal střídání dvaceti tisíc samohlásek a souhlásek v Puškinově veršovaném románu *Evžen Oněgin*[2]. Kalkulačku neměl, trpělivost ano. Popsal stochastický proces s diskrétním časem. Podmíněná pravděpodobnost následujícího stavu X_{t+1} v něm závisí výhradně na přítomném stavu X_t (či konečné n-tici předchozích slov), nikoli na celé předchozí historii systému:

$$
P(X_{t+1} = x \mid X_t = x_t, X_{t-1} = x_{t-1}, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t) = p_{x_t, x}
$$

o přechodové matici \mathbf{P} = (p_{ij}), kde součet pravděpodobností v každém řádku je roven jedné (\sum_j p_{ij} = 1).

Stroj tedy nemá paměť delší než jedno slovo. U politického projevu to, jak uvidíme, kupodivu nevadí.

### III. HASHMAPA JAKO TISKOVÝ MLUVČÍ

Náš program v *Processingu* dělá při startu v proceduře `setup()` jen tohle. Funkcí `loadStrings("projevy.txt")` načte textový soubor se starými projevy. Rozseká jej podle mezer na jednotlivá slova. Do asociativní tabulky (`HashMap<String, ArrayList<String>>`) si ke každému slovu uloží seznam všech slov, která po něm kdy v původním textu následovala:

```text
// Jádro generátoru MarkovSpeech.pde (Processing, 2014)
HashMap<String, ArrayList<String>> chain = new HashMap<String, ArrayList<String>>();

void trainMarkov(String[] words) {
  for (int i = 0; i < words.length - 1; i++) {
    String w = words[i];
    if (!chain.containsKey(w)) chain.put(w, new ArrayList<String>());
    chain.get(w).add(words[i + 1]);
  }
}

String nextWord(String current) {
  ArrayList<String> opts = chain.get(current);
  if (opts == null || opts.size() == 0) return "občané";
  return opts.get(int(random(opts.size())));
}
```

Všimněte si nouzového východu: když stroj neví kudy kam, řekne „občané“. Tuto strategii nevynalezl on.

Dejme tomu, že po slově `historické` následovalo v projevech sedmkrát slovo `křižovatce` a třikrát `zkoušce`. Seznam pak má deset položek. Funkce `random()` hodí pomyslnou kostkou a vytáhne z klobouku další slovo. Jak jsem psal už v úvodu knihy *Processing Beta*[1]: *stroj neví, co počítá, ale dokáže spočítat i to, co sami nevíte.*

### IV. ČEMU JSME SE SMÁLI V ROCE 2014

Před dvanácti lety jsme program pouštěli na dílnách, na FAMU i večer s přáteli u stolu. Pokaždé vyvolal upřímný, osvobozující smích. Stojí za to říct, čemu jsme se vlastně smáli:
- **Prázdnotě politických frází, ne chytrosti stroje:** Náš třicetiřádkový kód v Javě nenabyl vědomí a nezačal státnicky uvažovat. Byl to empirický důkaz, jak vyprázdněný, strnulý a mechanický je jazyk oficiální moci. Slavnostní projevy mají tak nízkou informační entropii (ve smyslu Claudea Shannona[3]), že je k nerozeznání napodobí i hloupá tabulka pravděpodobnostních přechodů prvního řádu. Řečníka nahradil hrnec se slovy.
- **Tradici dadaismu a dílny Oulipo:** Brali jsme experiment jako pokračování dadaistického návodu Tristana Tzary z roku 1920 (*Jak udělat dadaistickou báseň* taháním vystřižených novinových slov z klobouku). Dále prvního počítačového generátoru milostných dopisů Christophera Stracheyho na sálovém počítači Manchester Mark 1 z roku 1952[4]. A kombinatorických her francouzské skupiny *Oulipo* (Raymond Queneau, Italo Calvino). Nikoho by tehdy nenapadlo pokleknout před obrazovkou a tvrdit, že se v tabulce `HashMap` zrodila myslící bytost.

### V. TÝŽ PRINCIP O DVANÁCT LET POZDĚJI: OD HŘÍČKY K NÁBOŽENSTVÍ

Z této střízlivé perspektivy se podívejme na dnešní velké jazykové modely (LLM) roku 2026. Transformátorové sítě s mechanismem pozornosti (*self-attention*)[5] jsou architektonicky nesrovnatelně složitější. Základní úloha stroje však zůstala překvapivě totožná: autoregresivní odhad rozdělení pravděpodobnosti následujícího tokenu w_{t+1} vzhledem k předchozí posloupnosti:

$$
w_{t+1} \sim \mathcal{P}_{\Theta}(W \mid w_1, w_2, \dots, w_t) = \text{softmax}\!\left(\frac{\mathbf{h}_t \mathbf{W}_e^\top}{\tau}\right)
$$

Rozdíl mezi lety 2014 a 2026 je hlavně v měřítku a ve společenské psychologii. Místo tabulky o několika kilobajtech dnes sítě násobí matice s desítkami miliard parametrů \Theta. Spotřebovávají přitom elektrický výkon celých měst. Kostka zůstala, jen se z ní stal kasinový stůl.

Jako inženýrský nástroj pro třídění textu, hledání v dokumentaci nebo psaní pomocného kódu je to užitečný vynález. Sami ho v dílně denně používáme. Přesto je zdravé mít v paměti malý žlutý sketch `MarkovSpeech.pde`. Připomíná, co lingvista Noam Chomsky a filozofové jazyka zdůrazňují po desetiletí. Hladce plynoucí, statisticky pravděpodobná věta ještě neznamená pravdu ani prožitou lidskou zkušenost. A nejlepší obranou proti uctívání „umělé inteligence“ je sednout si k terminálu a takový pravděpodobnostní mlýnek na slova si naprogramovat vlastníma rukama. Po padesáti řádcích se zbožnost obvykle rozplyne.

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof (*Kof*): *Processing Beta — Syntetický obraz, algoritmus a interakce*, Praha 2014, repozitář `https://github.com/K0F/processing_1` a archiv skic `MarkovSpeech.pde` / `markovsTTS.pde`.
- **[2]** Markov, Andrej Andrejevič: *Příklad statistického zkoumání textu Evžena Oněgina ilustrující propojení pokusů v řetěz (Пример статистического исследования над текстом «Евгения Онегина»)*. Izvestija Imperatorskoj Akademii Nauk, série VI, sv. 7, č. 3, s. 153–162, Petrohrad 1913 (předneseno 1906).
- **[3]** Shannon, Claude Elwood: *A Mathematical Theory of Communication*. Bell System Technical Journal, roč. 27, č. 3, s. 379–423, červenec 1948 (kapitola o aproximaci přirozeného jazyka Markovovými procesy n-tého řádu).
- **[4]** Strachey, Christopher: *The „Thinking“ Machine (Love Letter Generator on the Ferranti Mark I)*. Encounter, říjen 1954; srov. Bender, Emily M., Gebru, Timnit et al.: *On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?*, FAccT 2021.
- **[5]** Vaswani, Ashish et al.: *Attention Is All You Need*. Advances in Neural Information Processing Systems (NeurIPS 30), 2017.

--τέχνη & kof

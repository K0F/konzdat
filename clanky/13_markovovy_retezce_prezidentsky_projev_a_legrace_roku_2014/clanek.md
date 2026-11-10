# XIII. ONE-BUTTON PRESIDENTIAL SPEECH: MARKOVOVY ŘETĚZCE, ILUZE VÝZNAMU A JAK JSME SE SMÁLI V ROCE 2014
> *O naprosto stupidním algoritmu pravděpodobnostních přechodů, který dokonale napodobil státnickou rétoriku — a jak se z dadaistického gagu stalo stomiliardové korporátní náboženství*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 13: Pravděpodobnostní automat Markovova řetězce 1. řádu v Processingu (MarkovSpeech.pde, 2014) pro generování státnických frází.](../../assets/art13_markov_chain_matrix.png)

### I. NÁLEZ V ARCHIVU: JEDEN STISK KLÁVESY

Procházíme-li starší adresáře v našem *sketchbooku* z let 2014 až 2016, narazíme mezi tehdejšími experimenty v *Processingu* na drobný program nazvaný `MarkovSpeech.pde` (příbuzný skic `markovChainGenerator.pde` a `markovsTTS.pde`). Program má po spuštění jen černé okno, žluté neproporcionální písmo a krátký nadpis:

`ONE-BUTTON PRESIDENTIAL SPEECH [NEURAL LLM PRECURSOR]`

Ovládání je zredukováno na jedinou klávesu. Kdykoli stisknete mezerník, vypíše program do okna nový odstavec slavnostního projevu:

> „Vážení spoluobčané, stojíme na historické křižovatce. Naše země potřebuje odvahu, rozvahu a společenský smír. Důvěra v instituce pramení z čistého svědomí a práce. Pravda a láska musí zvítězit nad lží a nenávistí v této chvíli, kdy hospodářská síla a technologická tvořivost tvoří budoucnost...“

Čtete-li tyto věty nahlas, okamžitě v nich uslyšíte známou kadenci novoročních projevů z Pražského hradu — zvláštní směsici obratů T. G. Masaryka, Václava Havla, Václava Klause i Miloše Zemana. Věty mají správnou českou stavbu, přirozeně plynou a tváří se nesmírně závažně. Přitom v nich není vůbec žádná myšlenka.

### II. JAK FUNGUJE MARKOVŮV ŘETĚZEC

To, co na obrazovce působí jako státnická úvaha, řídí ve skutečnosti jeden z nejjednodušších statistických postupů vůbec. Když ruský matematik Andrej Andrejevič Markov v roce 1906 ručně počítal střídání samohlásek a souhlásek v Puškinově *Evženu Oněginovi*, popsal proces, v němž pravděpodobnost následujícího stavu závisí pouze na stavu právě probíhajícím, nikoli na celé předchozí historii:

$$
P(X_{t+1} = x \mid X_t = x_t, \dots, X_0 = x_0) = P(X_{t+1} = x \mid X_t = x_t)
$$

Jednoduše řečeno, program si nejprve pomocí funkce `loadStrings()` načte textový soubor se starými projevy a rozebere jej na dvojice sousedních slov. Zjistí například, že po slově `historické` následuje v sedmdesáti procentech případů slovo `křižovatce` a ve třiceti procentech slovo `chvíli`.

Při generování pak stroj nedělá nic jiného, než že si u každého slova hodí pomyslnou kostkou a vybere jedno ze slov, která po něm v původních projevech nejčastěji následovala. Jak jsem psal už v úvodu příručky k *Processingu*: *stroj neví, co počítá, ale dokáže spočítat i to, co sami nevíte.*

### III. ČEMU JSME SE SMÁLI V ROCE 2014

Když jsme tento malý program před dvanácti lety pouštěli na dílnách na FAMU nebo večer s přáteli, pokaždé vyvolal upřímný smích. Za povšimnutí stojí, čemu jsme se tehdy vlastně smáli:
- **Ne chytrosti stroje, ale prázdnotě frází:** Vtip nespočíval v tom, že by náš čtyřicetiřádkový kód v *Processingu* začal myslet. Vtip spočíval v odhalení, jak strnulý a předvídatelný je jazyk oficiální politiky. Ukázalo se, že slavnostní projevy se točí v tak úzkém kruhu ustálených obratů, že je dokáže věrně napodobit i obyčejná tabulka pravděpodobností.
- **Dadaistická hříčka v kapse:** Vnímali jsme to jako přímé pokračování dadaistických básní Tristana Tzary tahajících výstřižky z klobouku nebo literárních dílen skupiny Oulipo. Nikoho v místnosti by tehdy nenapadlo hledat v takovém programu rozum nebo vědomí; byla to prostě názorná technická karikatura.

### IV. TÝŽ PRINCIP O DEKÁDU POZDĚJI

Podíváme-li se z této perspektivy na dnešní velké jazykové modely (LLM), zjistíme, že základní matematická kostra zůstala překvapivě podobná:

$$
w_{t+1} \sim \mathcal{P}(W \mid w_1, w_2, \dots, w_t)
$$

Rozdíl je v měřítku. Místo tabulky o rozměru 50 × 50 slov operují dnešní sítě s miliardami vah, místo jednoho souboru projevů zpracovaly většinu dostupných textů na internetu a místo jediného předchozího slova berou v úvahu dlouhé okno kontextu.

Jako pracovní nástroj pro hledání souvislostí nebo psaní kódu je to nepochybně užitečná věc. Přesto je dobré mít v paměti náš malý žlutý sketch z roku 2014. Připomíná nám totiž, že plynulá a gramaticky bezchybná věta ještě sama o sobě neznamená prožitou zkušenost — a že zaměňovat statistický odhad dalšího slova za lidské myšlení je omyl, před kterým nás nejlépe ochrání, když si takový malý generátor sami naprogramujeme.

--τέχνη & kof

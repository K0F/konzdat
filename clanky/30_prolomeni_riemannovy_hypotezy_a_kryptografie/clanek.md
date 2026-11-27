# XXX. KDYŽ SE POHNE PŘÍMKA 1/2: CO BY ZNAMENALO „PROLOMENÍ“ RIEMANNOVY HYPOTÉZY PRO KRYPTOGRAFII
> *Rozbor jednoho z největších matematických mýtů internetu ve stínu listopadové zprávy o strojovém důkazu Leventa Alpögeho a Claude: proč důkaz Riemannovy hypotézy z roku 1859 neprolomí RSA ani banky, v čem se liší globální hustota prvočísel od lokální jednosměrnosti součinu p·q a proč je pro veřejné klíče skutečnou hrozbou spíš Shorův algoritmus na kvantovém počítači.*  
> **The Observatoř Konzdat** | Matematika & Kryptografie | Listopad 2026 (Log_26_W48)

![Obr. 30: Komplexní rovina s kritickou přímkou Re(s) = 1/2 a prvními netriviálními nulami dzeta funkce oproti rozdělení prvočísel a kryptografickým modelům.](../../assets/art30_riemann_zeta.png)

Kdyby se dnes ráno objevila zpráva, že někdo *prolomil Riemannovu hypotézu*, polovina technologických portálů by okamžitě vyhlásila konec internetu, bankéři by začali přepočítávat trezory v papírových pytlích a kryptobroni by hledali nejbližší sklep bez Wi-Fi.

Jenže ono se to stalo. Dvacátého listopadu 2026 — symbolicky v roce dvoustého výročí narození Bernharda Riemanna — oznámil matematik Levent Alpöge ve spolupráci s pokročilým modelem Claude ucelený formální důkaz Riemannovy hypotézy i zobecněné GRH v jazyce Lean. Nešlo o sto stran rukopisu v PDF, ale o gigantickou knihovnu o 17 milionech řádků kódu a 175 tisících souborů, kterou komunita Mathlibu a Andrew Sutherland z MIT obratem prohnali automatickými kontrolami: kód kompiluje, axiomy drží. A světové finanční trhy? Ani necukly. Servery běží dál, bankomaty vydávají bankovky a šifrovaná spojení přes TLS 1.3 neztratila ani bit integrity.

Jak je to možné? Mezi tím, co dělá **Riemannova hypotéza (RH)**, a tím, co drží pohromadě zámek na vašem internetovém bankovnictví, je totiž propastný rozdíl. Pojďme si ho rozebrat bez mediální hysterie — čistě a na dřeň.

### 1. O co v Riemannově hypotéze vlastně jde?

Bernhard Riemann v roce 1859 zkoumal analytické vlastnosti funkce, která se jmenuje **dzeta funkce** ($\zeta(s)$). Je to jakýsi matematický spektrograf prvočísel. Když do ní dosadíte komplexní čísla, má v jistých diskrétních bodech nulové hodnoty (tzv. *netriviální nuly*).

Riemann vyslovil slavnou hypotézu: **všechny tyto netriviální nuly leží přesně na jedné svislé přímce komplexní roviny, kde reálná část čísla je $\mathrm{Re}(s) = 1/2$**.

Proč na tom teoretickým fyzikům i matematikům tolik záleží? Protože poloha těchto nul přímo řídí fluktuace, jak moc se skutečný počet prvočísel ($2, 3, 5, 7, 11, 13\dots$) odchyluje od hladkého integrálního logaritmu $\mathrm{Li}(x)$:

- **Když RH platí:** prvočísla se v nekonečnu chovají jako poctivě promíchaný deterministický šum kolem jasné růstové křivky. Odchylka od předpokládaného počtu prvočísel do meze $x$ nikdy nepřekročí mez řádu $\mathcal{O}(\sqrt{x}\cdot\ln(x))$. Žádné zákeřné anomální shluky, žádné gigantické nečekané pustiny. Svět čísel je maximálně vyvážený a uspořádaný.
- **Kdyby RH neplatila** (a našla se jediná nula mimo přímku $1/2$): znamenalo by to, že v distribuci prvočísel existují divoké interference, skryté harmonické vlny a lokální anomálie, které by v určitých řádech způsobovaly masivní nepředvídatelné výpadky či shlukování.

### 2. Dopad na kryptografii — jednoduše a bez pohádek

Tady je nutné striktně oddělit tři pojmy: **důkaz platnosti**, **vyvrácení (protipříklad)** a **výpočetní faktorizaci**.

#### A) Důkaz RH kryptografii NEPROLOMÍ — naopak ji zpevňuje

Pokud se formální důkaz z listopadu 2026 plně etabluje a projde dlouhou lidskou oponenturou Clayova matematického ústavu, **RSA, SSH, Bitcoin ani banky nespadnou**. Naopak. Řada algoritmů v teorii čísel — například deterministický Millerův test prvočíselnosti, který v polynomiálním čase $\mathcal{O}((\ln n)^4)$ ověřuje, zda zkoumané číslo je prvočíslem — s platností Riemannovy hypotézy výslovně počítá už od 70. let. Důkaz hypotézy neodhaluje slabinu, nýbrž odstraňuje podmíněnost desítek bezpečnostních vět: dává nám jistotu, že prvočísla nemají žádné skryté geometrické defekty.

#### B) Proč asymetrické šifry nestojí na hypotéze, ale na jednosměrnosti

Šifra **RSA** funguje na elementárním mechanickém principu: vygenerujete dvě obří náhodná prvočísla $p$ a $q$ (např. každé o délce 2048 bitů) a vynásobíte je do kompozitního modulu $N = p \cdot q$. Tento výpočet trvá na běžném procesoru pouhý zlomek mikrosekundy.

Veřejný klíč vystaví číslo $N$. Každý ho zná. Ale dešifrovat zprávu vyžaduje najít zpět původní faktory $p$ a $q$. Bezpečnost RSA tedy **vůbec nestojí na tom, kolik prvočísel v celém vesmíru existuje nebo kde mají nuly v komplexní rovině**. Stojí na čisté **výpočetní asymetrii operace násobení**:
- Násobit dvě čísla je triviální úloha třídy $\mathbf{P}$.
- Rozložit obří složené číslo zpět bez nápovědy je pro klasický Turingův stroj exponenciálně drahé; nejlepší známé algoritmy (obecné síto číselného tělesa — GNFS) vyžadují subexponenciální čas $L_N[1/3, c]$.

Riemannova hypotéza mapuje *statistické rozložení celého hejna prvočísel*. Faktorizace RSA naproti tomu hledá *dvě konkrétní zrnka písku*, která byla kdysi smíchána dohromady. Znalost přesné globální hustoty vám nijak neusnadní vyhrabat zrovna tato dvě specifická čísla ze součinu $N$.

#### C) Kde leží hypotetické riziko a co je reálná hrozba?

Kdyby mělo dojít k otřesu moderní kryptografie v souvislosti s Riemannovou hypotézou, nebylo by to samotným faktem, že hypotéza platí, ale v těchto specifických rovinách:

1. **Konstruktivní vedlejší produkty důkazu:** Pokud gigantický aparát formálního důkazu obsahuje radikálně nové algebraické identity spojující spektrum L-funkcí s rychlým rozkladem celých čísel, mohl by takový teoretický aparát inspirovat revizi faktorizačních sít. Nic takového však v oznámeném důkazu není — Lean verifikoval strukturální vlastnosti analytického prodloužení a geometrické analogie Weilových vět, nikoliv faktorizační orákulum.
2. **Kvantový Shorův algoritmus — skutečný dravce:** Skutečnou noční můrou pro RSA a eliptické křivky (ECDSA, Ed25519) není Bernhard Riemann, ale Peter Shor. Shorův kvantový algoritmus dokáže díky Fourierově transformaci najít periodu funkce $f(x) = a^x \pmod N$ v polynomiálním čase $\mathcal{O}((\ln N)^3)$. Proti tomu žádná Riemannova hypotéza nepomůže ani neublíží.
3. **Kryptografické pilíře imunní vůči teorii prvočísel:**
   - **Symetrické šifry (`AES-256`, `ChaCha20`):** S prvočísly vůbec nepracují; jejich bezpečnost spočívá v nelineárních substitučních boxech (S-box), bitových permutacích a entropii klíče.
   - **Kryptografické haše (`SHA-256`, `BLAKE3`):** Deterministický chaos a lavinový efekt v bitových operacích.
   - **Post-kvantové standardy NIST (`ML-KEM` / Kyber, `ML-DSA` / Dilithium):** Založené na problému učení s chybami (LWE) v algebraických mřížkách, kde hledání nejkratšího vektoru zůstává těžké i pro kvantové procesory.

### 3. Shrnutí na periferii Vinohrad

Kdo tvrdí, že „důkaz Riemannovy hypotézy zbořil šifrování na internetu“, plete si **statistiku celého národa** s **vyšetřováním konkrétního člověka**.

Riemannova hypotéza je kosmickým řádem prvočíselné krajiny. Říká nám, že v nekonečnu nevládne chaos, ale symetrie podél jediné přímky $1/2$. Rozlousknout bankovní klíč znamená provést reverzní inženýrství jednoho jediného součinu dvou obřích čísel. To jsou dvě zcela nesouvisející disciplíny. Můžeme v klidu spát: ani sedmnáct milionů řádků kódu v Leanu nesebere vašemu SSH klíči jeho matematickou nedobytnost.

***

### Zdroje a poznámky pod čarou

- **[1]** Bernhard Riemann: *Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse*, Monatsberichte der Berliner Akademie, 1859.
- **[2]** Oznámení formálního důkazu RH a GRH v systému Lean: Levent Alpöge & Anthropic (Claude), listopad 2026; nezávislé axiomatické verifikace týmu Mathlib (Andrew Sutherland, MIT).
- **[3]** Gary L. Miller: *Riemann's Hypothesis and Tests for Primality*, Journal of Computer and System Sciences, 1976.
- **[4]** Peter W. Shor: *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*, SIAM J. Comput., 1997.
- **[5]** NIST FIPS 203 & 204: Post-Quantum Cryptography Standards (ML-KEM, ML-DSA), srpen 2024.

--τέχνη & kof

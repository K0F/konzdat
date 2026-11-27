# XXX. KDYŽ SE POHNE PŘÍMKA 1/2: CO BY ZNAMENALO „PROLOMENÍ“ RIEMANNOVY HYPOTÉZY PRO KRYPTOGRAFII
> *Rozbor jednoho z největších matematických mýtů internetu: proč důkaz Riemannovy hypotézy z roku 1859 neprolomí RSA ani banky, v čem se liší globální hustota prvočísel od lokální jednosměrnosti součinu p·q a proč je pro veřejné klíče skutečnou hrozbou spíš Shorův algoritmus na kvantovém počítači.*  
> **The Observatoř Konzdat** | Matematika & Kryptografie | Listopad 2026 (Log_26_W48)

![Obr. 30: Komplexní rovina s kritickou přímkou Re(s) = 1/2 a prvními netriviálními nulami dzeta funkce oproti rozdělení prvočísel a kryptografickým modelům.](../../assets/art30_riemann_zeta.png)

Kdyby se dnes ráno objevila zpráva, že někdo *prolomil Riemannovu hypotézu*, polovina technologických portálů by okamžitě vyhlásila konec internetu, bankéři by začali přepočítávat trezory v papírových pytlích a kryptobroni by hledali nejbližší sklep bez Wi-Fi.

Jenže mezi tím, co dělá **Riemannova hypotéza (RH)**, a tím, co drží pohromadě zámek na vašem internetovém bankovnictví, je jeden zásadní rozdíl. Pojďme si ho rozebrat bez mlhy — čistě a na dřeň.

### 1. O co v Riemannově hypotéze vlastně jde?

Bernhard Riemann v roce 1859 zkoumal funkci, která se jmenuje **dzeta funkce** ($\zeta(s)$). Je to jakýsi matematický spektrograf prvočísel. Když do ní dosadíte komplexní čísla, má v jistých bodech nulové hodnoty (tzv. *netriviální nuly*).

Riemann vyslovil slavnou hypotézu: **všechny tyhle nuly leží přesně na jedné svislé přímce, kde reálná část čísla je $\mathrm{Re}(s) = 1/2$**.

Proč na tom záleží? Protože poloha těchto nul přímo řídí, jak moc se prvočísla ($2, 3, 5, 7, 11, 13\dots$) odchylují od hladkého průměru:

- **Když RH platí:** prvočísla se v nekonečnu chovají jako poctivě promíchaný šum kolem jasné křivky. Odchylka od předpokládaného počtu prvočísel do čísla $x$ nikdy nepřeleze zhruba $\sqrt{x}\cdot\ln(x)$. Žádné zákeřné shluky, žádné nekonečné pustiny.
- **Kdyby neplatila** (a našla by se nula mimo přímku $1/2$): znamenalo by to, že v rozložení prvočísel existují skryté rezonance, vlny nebo nečekané díry.

### 2. Dopad na kryptografii — jednoduše a bez pohádek

Tady je nutné oddělit **důkaz**, **vyvrácení** a samotnou **faktorizaci**.

**A) Důkaz RH kryptografii NEPROLOMÍ**

Pokud zítra někdo Riemannovu hypotézu *dokáže*, **RSA, SSH ani banky nespadnou**. Naopak: řada algoritmů v teorii čísel (například deterministický Millerův test prvočíselnosti) s platností RH v tichosti počítá už desítky let. Důkaz jen potvrdí, že svět prvočísel je tak „uklizený“, jak si matematici od roku 1859 mysleli.

**B) Proč RSA nestojí přímo na RH**

Šifra **RSA** funguje jednoduše: vyberete dvě obří prvočísla $p$ a $q$ a vynásobíte je $N = p \cdot q$, což trvá zlomek milisekundy. Veřejný klíč zná $N$, ale bez znalosti $p$ a $q$ zprávu nerozšifrujete.

Bezpečnost RSA tedy **nestojí na tom, kolik prvočísel existuje**, ale na tom, že **neumíme rychle rozložit součin $N$ zpátky na $p$ a $q$** (problém faktorizace). Riemannova hypotéza hlídá *globální mapu* prvočísel (hustotu a statistiku), zatímco RSA stojí na *lokální jednosměrnosti násobení*.

**C) Kdy by nastal skutečný otřes?**

Otřes pro kryptografii by nenastal samotným zjištěním, že nějaká nula leží na $0{,}500001$ místo $0{,}5$, ale ve třech konkrétních scénářích:

1. **Vedlejší produkt — nová metoda:** Největší riziko není výsledek věty sám o sobě, ale *nástroj*, kterým by ji někdo dokázal nebo vyvrátil. Pokud by k tomu musel objevit úplně nový způsob, jak ze struktury $\zeta(s)$ rychle číst aritmetické vlastnosti celých čísel, mohl by se ten samý trik časem přelít do rychlejších faktorizačních algoritmů (obdoba sita číselného tělesa GNFS).
2. **Anomálie v generování klíčů:** Kdyby vyvrácení RH ukázalo, že v určitých obřích intervalech jsou prvočísla podivně seskupená nebo řídká, mohly by se ukázat slabší některé generátory klíčů spoléhající na rovnoměrné hledání náhodných prvočísel.
3. **Co zůstane v bezpečí za všech okolností:**
   - **Symetrické šifry (`AES-256`, `ChaCha20`):** s prvočísly vůbec nepracují, míchají bity v tabulkách a rotacích.
   - **Hashovací funkce (`SHA-256`, `BLAKE3`):** čistá bitová kombinatorika a entropie.
   - **Post-kvantová kryptografie (`ML-KEM`, `ML-DSA`):** stojí na hledání nejkratších vektorů v mnohorozměrných mřížkách.

### 3. Shrnutí na závěr

Kdo vám tvrdí, že „důkaz Riemannovy hypotézy okamžitě zničí šifrování internetu“, plete si **statistiku davu** s **rozpoznáním konkrétního obličeje v davu**.

Riemannova hypotéza popisuje, jak hustý je dav prvočísel. Rozlousknout RSA znamená vzít konkrétní výsledek srážky dvou lidí ($p \cdot q$) a zpětně určit přesně ta dvě jména. To jsou dvě odlišné disciplíny. Skutečnou hrozbou pro dnešní veřejné klíče (RSA, ECC) není ani tak Riemannova přímka $1/2$, jako spíš **kvantový počítač** se Shorovým algoritmem — a proti němu už dnes máme mřížkovou a symetrickou kryptografii, která si na prvočísla ani nevzpomene.

--τέχνη & kof

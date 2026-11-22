# V. PÁD BURZY V NEW YORKU: ŽIVÝ PŘENOS WALL STREET A FILOZOFIE „SPEKULANTI BUDOU SPEKULOVAT“
> *Krvavá čísla na NYSE po prohře Donalda Trumpa, kaskádový výprodej komodit a nezlomná realita lidské práce*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 5: Kaskádový pád indexů S&P 500 a NASDAQ na Wall Street oproti stabilnímu 50,000 Hz tepu fyzické sítě a pekařské pece.](../../assets/art05_nyse_crash_chart.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Sledujeme-li v těchto listopadových dnech přímé přenosy a grafy z newyorské burzy cenných papírů (NYSE) a technologického trhu NASDAQ, vidíme obraz, který finanční komentátoři s oblibou popisují téměř apokalyptickými slovy. Po zprávách o volebním obratu ve Spojených státech, politické prohře Donalda Trumpa a náhlé nejistotě kolem budoucích celních, daňových a emisních sazeb zamířily křivky hlavních akciových indexů střemhlav dolů[1]. Během několika málo obchodních hodin se z burzovních tabulek vypařily stovky miliard dolarů účetní hodnoty.

### Pravidlo „Spekulanti budou spekulovat“ a kladná zpětná vazba
Pokusíme-li se na tento jev podívat s chladným odstupem člověka, který pracuje se signály, regulací a zpětnou vazbou, zjistíme, že burzovní panika vlastně není žádnou ekonomickou záhadou. Dnešní finanční trhy již z drtivé většiny (přes 70 % denního objemu příkazů na amerických trzích) neobsluhují lidé z masa a kostí, nýbrž plně automatizované vysokofrekvenční obchodní algoritmy (*High-Frequency Trading, HFT*)[2].

Tyto programy, umístěné na serverech přímo v těsném sousedství burzovních ústředen v New Jersey, aby ušetřily několik mikrosekund zpoždění v optickém kabelu, nečtou knihy, nechodí do továren a nepřemýšlejí o skutečné užitné hodnotě lidské práce. Sledují pouze okamžitou odchylku kurzu, sklon derivace ceny v čase a proud klíčových slov ve zpravodajských agenturách.

Jakmile se v takto napjaté soustavě objeví nečekaný politický podnět, spustí se učebnicová **kladná zpětná vazba**:

$$
\frac{dP(t)}{dt} = -\alpha \cdot V_{\text{algo}}(t) \cdot \max\!\left(0,\, P_{\text{stop}} - P(t)\right)
$$

První řada automatů vyhodnotí zvýšenou nejistotu a v milisekundě prodá balík kontraktů, čímž srazí cenu P(t) pod nastavené prahové zarážky (*stop-loss* hladiny P_{stop}) druhé řady automatů. Ty na pokles okamžitě zareagují dalším automatickým výprodejem. V akustice a elektrotechnice tomuto jevu říkáme pískání mikrofonu přiloženého k reproduktoru; na Wall Street se tomu říká „tržní korekce“. V naší dílně to shrnujeme prostou větou: *spekulanti budou spekulovat*. Stroj zde opět neví, co počítá — pouze s rychlostí světla v křemíku násobí nervozitu a chamtivost svých tvůrců.

### Dvě nesouměřitelné veličiny: Burzovní index a 50,000 Hz
Pro názornost si můžeme na pracovním stole položit vedle sebe dva grafy z téhož listopadového odpoledne. Na prvním grafu z Manhattanu padají indexy S&P 500 a Dow Jones o celá procenta během několika minut, zatímco v televizních studiích analytici s vážnou tváří vysvětlují, proč kvůli tomu musí na druhém konci světa podražit dřevo, pšenice i bydlení.

Na druhém grafu, který v týž okamžik v reálném čase vykresluje náš program `otop` v podkrovní dílně na periferii Vinohrad, běží frekvence kontinentální evropské elektrické sítě na hodnotě **50,004 Hz**[3].

Rozdíl mezi těmito dvěma křivkami je hluboce poučný. Burzovní index je čistě dohodnutá účetní abstrakce (*fiktivní kapitál*), v níž se obchodují očekávání budoucích očekávání a která se může změnit o desetinu hodnoty jediným výrokem na tiskové konferenci[4]. Frekvence 50 Hz v elektrické zásuvce naproti tomu odráží neoklamatelnou fyzikální a termodynamickou skutečnost: otáčky stoosmdesátitunových ocelových rotorů parních a vodních turbín, skutečný příkon soustruhů v továrnách, záběr trakčních motorů tramvají stoupajících do kopce a vyhřáté pece v pekárnách.

### Co zůstává, když se vypne monitor
Zkusme si připomenout, co se ve skutečném, hmatatelném světě změní ve chvíli, kdy v New Yorku zčervená burzovní tabule:
- Hlína na polích v Polabí a na Hané má pořád stejnou vlhkost a ozimá pšenice v ní klíčí naprosto stejným tempem bez ohledu na to, jakou cenu jí zrovna přiřadil derivátový automat v Chicagu.
- Pekař v pekárně na Vinohradech musí ve čtyři hodiny ráno úplně stejně vstát, zkontrolovat teplotu kvasu, vymísit těsto a nasázet rohlíky do pece.
- Studený pájený spoj na desce zesilovače nebo přerušený kabel v síti se sám od sebe neopraví žádnou finanční spekulací — musíte vzít do ruky měřák, kalafunu a páječku a poctivě jej propájet.

V době, kdy se nás finanční zpravodajství snaží udržovat v neustálém napětí z virtuálních grafů, je pamatovat na tento elementární rozdíl mezi účetní iluzí a skutečnou hmotnou prací docela dobrý způsob, jak si zachovat klidnou mysl a pevné ruce.

***

### Zdroje a poznámky pod čarou
- **[1]** New York Stock Exchange (NYSE) & NASDAQ Market Data: záznamy intradenní volatility indexů S&P 500 a NASDAQ Composite po amerických volbách, listopad 2026.
- **[2]** Aldridge, Irene: *High-Frequency Trading: A Practical Guide to Algorithmic Strategies and Trading Systems* (2nd ed., Wiley, 2013); srov. zprávy komise SEC o kaskádových algoritmických výprodejích (*Flash Crash mechanics*).
- **[3]** Telemetrický archiv Observatoře (`~/src/observator/otop`): kontinuální měření fázového driftu a frekvence 50Hz soustavy ČEPS / ENTSO-E v Praze na periferii Vinohrad, listopad 2026.
- **[4]** Polanyi, Karl: *Velká transformace (The Great Transformation)*, 1944 (analýza tzv. fiktivních komodit a odtržení finančních trhů od hmotné reprodukce společnosti).

--τέχνη & kof

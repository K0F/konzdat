# Redakční styl článků Konzdat (čitelnost + humor)

Zdroje článků: `lib/clanky_src/<slug>.tex` (fragmenty LaTeXu, vkládané do 2sloupcového A4 `clanek.tex`
skriptem `lib/rewrite_in_kof_style.py`, pak `lib/rebuild_all_clanky.py` generuje md/html/txt/pdf).

## Čitelnost
- Krátké věty: průměr do ~18 slov, žádná věta přes ~35 slov. Rozbíjej souvětí s třemi a více vedlejšími větami.
- Krátké odstavce: 2–5 vět, jedna myšlenka na odstavec.
- Mezititulek (`\textbf{...}` nebo `\subsubsection*{...}`, zachovej typ použitý v článku) zhruba každých 150–220 slov; titulky mají být konkrétní a vtipné, ne generické.
- Škrtej vatu a opakované vycpávky: „Vtip ... spočívá v tom“, „Podíváme-li se“, „Za povšimnutí stojí“, „na první pohled“, „ve skutečnosti“, „zcela“, „naprosto“, „pochopitelně“. Každá z nich max. 1× v článku.
- Konkrétní slovesa místo podstatných jmen („opravili jsme“ ne „provedli jsme opravu“).
- První odstavec = háček: konkrétní scéna, číslo nebo paradox, žádné obecné „V dnešní době…“.
- Poslední odstavec = pointa, ideálně s humorným nebo lakonickým dovětkem.

## Humor
- Suchý, feuilletonní, čapkovsko-hrabalovský; ironie a sebeironie dílny („naše flotila pěti počítačů, z nichž jeden je technicky vzato telefon na stojánku“).
- Zdroj humoru: absurdní konkrétní detaily, polidštění strojů, nečekaná srovnání, lakonický dovětek za vážnou větou.
- Cca 1 vtipný moment na 2–3 odstavce. Žádný slapstick, žádné emoji, žádné vysvětlování vtipu.
- Nezesměšňuj konkrétní soukromé osoby ani rodinu (Helena Heroutová, Kamila Pešková = s laskavostí). Politici a korporace mohou dostat jemnou satiru.
- NEVYMÝŠLEJ nová fakta, data, citáty, jména, čísla ani události o skutečných lidech či institucích. Humor smí být jen v podání, ne ve faktech. Smyšlené jsou povoleny pouze zjevně hypotetické/obrazné situace („představte si…“).

## Co MUSÍ zůstat
- Všechna fakta, čísla, technické detaily, `verbatim` bloky, rovnice, seznamy zdrojů.
- Všechny značky `\textsuperscript{[n]}` (každá číslovaná poznámka musí být v textu použita aspoň jednou) a celá závěrečná sekce
  od `\par\vspace{6pt}\noindent\rule{\linewidth}{0.6pt}...` + `\subsubsection*{Zdroje a poznámky pod čarou}` + itemize beze změny obsahu.
- Délka 850–1150 slov (`wc -w`), aby PDF vyšlo přesně na 2 strany. Pod 850 doplň (rozvinutím existujících faktů/vtipných scén, ne novými fakty).
- Platný XeLaTeX: nezlomitelná `~` po jednopísmenných předložkách/spojkách (v~, k~, s~, z~, a~, i~, o~, u~), escapuj `& % _ # $`, žádné markdownové `**tučné**` (použij `\textbf{}`), uvozovky „…“.
- Kamila Pešková (ne Pešek). Redakce sídlí „na periferii Vinohrad“ (nikdy Žižkov). Žádný podpis na konci (přidá ho skript).
- Čeština.

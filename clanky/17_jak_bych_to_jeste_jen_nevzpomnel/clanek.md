# XVII. JAK BYCH TO JEŠTĚ JEN NEVZPOMNĚL: PALINDROMATICKÝ LINUX, REVERZIBILNÍ PROCESY A BABYLONSKÁ KNIHOVNA V RYTMU 1/36 DNE
> *Co se stane s živým unixovým systémem při skoku o hodinu zpět nebo při plynulém chodu pozpátku: kauzální inverze v make, dekanová vlna 1.00.00 dh36, akustická předtucha v Račím kánonu a bijektivní procesy s nulovou entropií*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 17: Palindromatická dekanová vlna 1/36 dne (1.00.00 dh36 = 2400 s), bijektivní průchod šestibokou Babylonskou knihovnou a akustická inverze dozvuku (pre-echo) v bodě zrcadla.](../../assets/art17_jak_bych_to_jeste_jen_nevzpomnel.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Kolem čtvrté hodiny ranní, kdy venku za oknem na Žižkově svítí jen mlha a v terminálu na `t520` tiše tepe padesátihertzová odchylka rozvodné sítě v `/dev/shm/grid50.json`, napadne člověka zdánlivě nevinná technická otázka: *Co by se vlastně v živém linuxovém systému pokazilo, kdybychom ho teď vrátili o hodinu dozadu? A co kdybychom udělali fork systému, který se od této vteřiny rozběhne pozpátku?*

V běžném světě je paměť to, co sahá do minulosti. V operačním systému, jehož hodiny se otočí proti směru příčin a následků, se však minulost a budoucnost prohodí: soubory, které jsme před deseti minutami uložili na disk, leží náhle před námi jako ještě nenarozené události. Člověk se na ně dívá ve výpisu `ls -l` a říká si s tím podivným pocitem déj\`a vu naruby: *jak bych to ještě jen nevzpomněl, vždyť se to přece stane až za čtyřicet minut.*

### Anatomie jedné hodiny v protisměru

Moderní linuxové jádro má pro přežití časových otřesů chytrou pojistku: rozlišuje dvě nezávislé časové osy. První z nich, `CLOCK_MONOTONIC`, tiká v nanosekundách od okamžiku startu počítače a nikdy nesmí couvnout — drží při životě plánovač procesů, TCP/IP retransmise, `epoll()` smyčky i `nanosleep()`. Druhá osa, `CLOCK_REALTIME`, je občanský čas světa, který se zapisuje do metadat souborů (`mtime`, `ctime`), do hlaviček e-mailů, databázových žurnálů a kryptografických razítek.

Jakmile na živém stroji posuneme `CLOCK_REALTIME` o pouhou jednu hodinu zpět (Δ t = -3600 s) — nebo jej necháme plynule couvat podle rovnice

$$
T(\tau) = T_0 - \alpha \cdot (\tau - \tau_0),
$$

začne se klasický unixový userland drolit na šesti přesně měřitelných místech, která jsme v dnešním nočním auditu zmapovali nástrojem `~/bin/timewarp-audit`:

Za prvé, **kryptografické tunely a autentizace**: jaderný WireGuard vkládá do každého iniciačního paketu dvanáctibajtové časové razítko `TAI64N` jako obranu proti replay útokům. Protější uzel (`boxC`) si pamatuje nejvyšší přijatý čas. Jakmile hodiny na `t520` couvnou o hodinu zpět, `boxC` vyhodnotí každý další handshake jako podvržený paket ze starého světa a spojení na šedesát minut tiše oněmí.

Za druhé, **systémové žurnály a časovače**: démon `systemd-journald` kontroluje při každém zápisu do `/var/log/journal/*/system.journal`, zda je časová značka nové zprávy větší nebo rovna předchozí. Při skoku do minulosti okamžitě prohlásí aktivní žurnál za nekonzistentní, odřízne jej příponou `.journal~` a založí nový soubor. Podobně soubory `/var/lib/systemd/timers/stamp-*.timer` a poštovní fronta Postfixu (`/var/spool/postfix/deferred`), která počítá další pokus o doručení z `mtime` souboru ve frontě, zamrznou, dokud reálný čas nedožene jejich „budoucí`` razítko.

Za třetí, **kauzální inverze v `make` a překladačích**: to nejzvláštnější divadlo nastane v okamžiku, kdy v experimentálním Alpine Linux sandboxu (`/tmp/alpine-timewarp`) pomocí naší předsunuté C knihovny `libtimewarp.so` obrátíme tok času za běhu (\mathrm{d}T/\mathrm{d}\tau < 0). V čase T_0 přeložíme program `main.c` na binárku `hello`. O chvíli později — kdy už ale hodiny systému couvly o tři minuty do minulosti — otevřeme `main.c`, upravíme v něm řetězec, uložíme jej a spustíme `make`. Výsledek? `make: 'hello' is up to date.` Protože systém běží pozpátku, nese čerstvě upravený zdrojový kód časovou značku *starší* než dříve zkompilovaná binárka! V retrográdním vesmíru se každá naše oprava odehrála dříve než překlad, který měla opravit, a změnu tak nelze přeložit, dokud se neobrátí samotná logika relace `mtime(target) < mtime(source)`.

### Palindromatický dech 1/36 dne: 1.00.00 dh36

Proč by ale měl systém couvat do nekonečné minulosti, když příroda ani astronomie žádnou přímku neznají? V našem chronometrickém enginu `src/metricTime/dh36` a v projektu *Jihlavská DH* dělíme otočku Země (360^\circ = 86 400 SI s) podle staroegyptského vzoru na **36 dekanů**:

$$
1{,}00{,}00\text{ dh}_{36} = \frac{1}{36}\text{ dne} = 2\,400\text{ SI s} = 40\text{ občanských minut} = 10^\circ\text{ azimutu.}
$$

Nejmenším metrickým tepem je pak **1 DS_{36} = 0{,}24 s = 240 ms** (4{,}1667 Hz), přičemž při Jihlavské časové dilataci 1/360 se celý 24hodinový den promítne do čtyř minut (240 s) a jeden dekan `1.0 dh36` do přesných 6{,}67 sekundy.

Místo lineární unixové epochy, v níž čas od roku 1970 jen tupě přibývá, jsme v knihovně `libtimewarp.c` zavedli **palindromatickou trojúhelníkovou vlnu** s krokem `1.0 dh36`. Jednu třicetšestinu dne systém dýchá dopředu (`PROGRADE`, \mathrm{d}T/\mathrm{d}\tau = +1): procesy se rodí, zapisují stavy a rozvíjejí výpočet od počátku T_0 k vrcholu dekanu. Přesně na hranici 10^\circ planetárního pootočení však hodiny narazí na zrcadlo (\mathrm{d}T/\mathrm{d}\tau = 0) a celou následující třicetšestinu dne se odvíjejí pozpátku (`RETROGRADE`, \mathrm{d}T/\mathrm{d}\tau = -1) zpět do bodu T_0.

### Zvuk na pozadí: Račí kánon a dozvuky, které přicházejí před úderem

Představme si nyní, že v takovém palindromatickém Linuxu běží na pozadí zvukový syntezátor (`palindrom-dsp`). V běžném počítači má audio engine vlastní slepé počítadlo vzorků `sample++`, které běží bez ohledu na to, kolik je hodin. V našem systému je však čtecí i zapisovací hlava kruhového zvukového pásu ve sdílené paměti (`/dev/shm/palindrome_tape.f32`) pevně uzamčena přímo na virtuální hodiny `clock_gettime(CLOCK_REALTIME)` T(\tau) a na šestatřicetinnou harmonickou řadu (108 Hz, 216 Hz, 324 Hz, 432 Hz).

Když systém kráčí dopředu (\mathrm{d}T/\mathrm{d}\tau = +1), zanechá každá systémová událost — kompilace souboru, zápis do databáze, tik metrické sekundy po 240 ms — na pásce v čase T_i ostrý perkusivní náběh (*attack*) následovaný exponenciálním dozvukem:

$$
A(T) = \mathrm{e}^{-(T - T_i)/\tau_{\text{decay}}} \cdot \sin\bigl(2\pi f_i (T - T_i)\bigr), \quad T \ge T_i.
$$

Jakmile se však na vrcholu dekanu (`1.00.00 dh36`) čas odrazí od zrcadla a začne couvat (\mathrm{d}T/\mathrm{d}\tau = -1), čtecí hlava se rozjede po pásce zprava doleva a prohodí levý a pravý kanál azimutu. Co v tu chvíli slyšíme ve sluchátkách? Dříve než se couvající hodiny přiblíží k okamžiku T_i, kdy v minulosti vznikl soubor, začne se z úplného ticha vynořovat tichý přízračný tón. Exponenciálně sílí (\mathrm{e}^{+(T - T_i)/\tau_{decay}}) jako **akustická předtucha (pre-echo)** a přesně v mikrosekundě, kdy systém docouvá k časové značce T_i, tento narůstající dozvuk imploduje do ostrého úderu a utichne. Dozvuk zde předchází svou vlastní příčinu — přesně jako v Bachově *Račím kánonu* (*Canon Cancrizans* z *Hudební obětiny*, BWV 1079), kde druhý hlas hraje tutéž melodii od posledního taktu k prvnímu.

### Všechny procesy reverzibilní: Borgesova Babylonská knihovna

Aby však systém při návratu do paty palindromu (T_0) skutečně nezanechal žádný nepořádek, nestačí otočit jen hodiny a zvukovou pásku. Musíme obrátit samotnou povahu procesů.

Rolf Landauer už v roce 1961 ukázal, že výpočet sám o sobě není termodynamicky nevratný: entropie (Δ S = k_{\mathrm{B}} \ln 2 na bit) vzniká teprve tehdy, když proces *vymaže informaci* a ztratí stopu, odkud přišel. Charles Bennett a Edward Fredkin na to navázali konstrukcí reverzibilních Turingových strojů a logických hradel, v nichž je každý krok bijekcí S_{k+1} = \Pi(S_k), k níž existuje jednoznačná inverze S_k = \Pi^{-1}(S_{k+1}).

Jak vypadá operační systém, v němž jsou všechny procesy bijektivní? Přesně jako **Babylonská knihovna** (*La biblioteca de Babel*, 1941) Jorgeho Luise Borgese. V Borgesově Knihovně se žádná kniha nikdy nepíše od nuly a žádná se nepálí: veškeré myslitelné kombinace 25 ortografických znaků na 410 stranách v nekonečné síti šestibokých galerií už dávno existují.

V našem démonu `borges-proc` (`~/src/timewarp-alpine/borges_proc.c`) jsme proto procesy zbavili destruktivního přepisování: stav systému v kroku k je 128bitová souřadnice v šestiboké galerii (`Hexagon : Stěna : Police : Svazek : Strana`), transformovaná čtyřkolovou kryptografickou Feistelovou sítí:

$$
(L_{r+1}, R_{r+1}) = \bigl(R_r,\; L_r \oplus f(R_r, K_{k,r})\bigr) \quad \Longleftrightarrow \quad (L_r, R_r) = \bigl(R_{r+1} \oplus f(L_{r+1}, K_{k,r}),\; L_{r+1}\bigr).
$$

V dopředné polovině dekanu (\mathrm{d}T/\mathrm{d}\tau = +1) prochází čtecí hlava šestibokými sály Knihovny vpřed a v `/tmp/lab/borges/` materializuje z hexadecimálních souřadnic jednotlivé svazky a stavy:

```text
[T0 ORIGIN] step=00 | L=cafebabe19410036 R=0b5e27a70cd03600
  [PROGRADE   +1] step=01 -> Hex[8474c62f]:W2:S1:V14:P185 | "xpnklytrvccfdqza"
  [PROGRADE   +1] step=06 -> Hex[6d08f05a]:W1:S5:V21:P225 | "fsvt,p,qdrt.mzxw"
— Mirror Point (APEX of 1/36 Day Decan): Reversing Arrow of Time —
  [RETROGRADE -1] step=00 <- Hex[cafebabe]:W3:S1:V01:P158 | "awbwhmebzpefykjc"
[OK] RETURN TO ORIGIN: EXACT BIJECTIVE RESTORATION (dS = 0.0000 bits)
```

V okamžiku obratu na vrcholu třicetšestiny dne se Feistelova bijekce přepne na \Pi^{-1}. Procesy začnou kráčet sály Knihovny pozpátku, soubory v `/tmp/lab/borges/` se v přesném rytmu couvajících dozvuků odhmotňují v opačném pořadí svého vzniku a na konci dekanu se celý systém ocitne na bit přesně ve výchozím stavu S_0 s nulovou čistou entropií (Δ S = 0{,}0000 bitů).

Možná právě proto máme občas nad ránem u stroje pocit, že si na něco nemůžeme vzpomenout: ne proto, že by se nám to vykouřilo z hlavy, ale proto, že zrovna procházíme sestupnou větví dekanu a ta věc, kterou se snažíme vybavit, ještě o pár šestibokých galerií zpátky čeká, až k ní docouváme. *Jak bych to ještě jen nevzpomněl.*

***

### Zdroje a poznámky pod čarou
- **[1]** Borges, Jorge Luis: *La biblioteca de Babel* (*Babylonská knihovna*), in: *El jardín de senderos que se bifurcan*, Sur, Buenos Aires, 1941.
- **[2]** Landauer, Rolf: *Irreversibility and Heat Generation in the Computing Process*. IBM Journal of Research and Development, roč. 5, č. 3, 1961, s. 183–191.
- **[3]** Bennett, Charles H.: *Logical Reversibility of Computation*. IBM Journal of Research and Development, roč. 17, č. 6, 1973, s. 183–191.
- **[4]** Bach, Johann Sebastian: *Musikalisches Opfer* (BWV 1079), *Canon 1 a 2 Cancrizans* (Račí kánon), Lipsko, 1747.
- **[5]** Linux Kernel Documentation: *Time Namespaces (`CLONE_NEWTIME`, `/proc/PID/timens_offsets`)*, Linux 5.6+ – 6.18.
- **[6]** Experimentální implementace a zvukový záznam Observatoře: `~/src/timewarp-alpine/` (`libtimewarp.c`, `borges_proc.c`, `palindrom_dsp.c`, `palindrome_borges.wav`) a `~/bin/timewarp-audit`, 2026-11-15.

--τέχνη & kof

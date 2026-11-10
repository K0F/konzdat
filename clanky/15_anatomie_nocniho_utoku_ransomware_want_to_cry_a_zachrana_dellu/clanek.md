# XV. ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU
> *Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live.](../../assets/art15_wanttocry_dmz_forensics.png)

Při práci se stroji platí, že nejcennější zkušenosti člověk obvykle nezíská, když všechno hladce funguje, ale ve chvíli, kdy se něco pokazí. Přesně takovou lekci nám v tomto týdnu připravil čtvrtý uzel naší sítě — starší pracovní stanice `dell`, na níž dosud běžel systém Windows s připojenými externími disky.

### Otevřená vrátka v DMZ a port 445
Příčina celé události byla prostá a stojí za to ji zde popsat jako varování. Při dřívějších síťových pokusech zůstal v nastavení domácího směrovače zapnutý režim **DMZ (Demilitarized Zone)** směřující na IP adresu stroje `dell`. Jednoduše řečeno, počítač se tím ocitl přímo vystavený do veřejného internetu bez ochrany brány firewallu.

Veřejný adresní prostor IPv4 přitom neustále prohledávají automatické skripty. Netrvalo dlouho a jeden z nich narazil na otevřený port `445/TCP`, na němž naslouchal zastaralý protokol sdílení souborů **SMBv1**. Pomocí známé zranitelnosti *EternalBlue* pronikl do stroje v noci šifrovací červ z rodiny **WannaCry / Want To Cry**. Ráno nás na obrazovce přivítala výzva k zaplacení výkupného v bitcoinech a soubory na systémovém disku získaly příponu zašifrovaných dat.

### Klidná rozvaha a spuštění Debianu 13
V takové chvíli je nejdůležitější nepodlehnout zmatku a stroj okamžitě odpojit od sítě. Místo marných pokusů o opravu napadeného systému Windows jsme do počítače vložili instalační médium svobodného systému **Debian GNU/Linux 13 (Trixie)** a spustili čisté prostředí, v němž škodlivý kód pro Windows nemůže běžet.

Když jsme pak v terminálu prozkoumali připojené terabajtové externí disky (`Seagate` a `WD My Passport`) i samotný způsob, jakým červ soubory poškodil, ukázaly se dvě podstatné věci:
- **Šifrování pouze prvních 4 KB (hlavičky souboru):** Aby útočný program dokázal na disku uzamknout tisíce souborů co nejrychleji, nezdržuje se šifrováním celých gigabajtových videí nebo archivů. Zašifruje pouze prvních `4096` bajtů (4 KB) na začátku souboru, kde sídlí formátová hlavička (například značka `%PDF-` u dokumentů nebo tabulka `moov` u videa), zatímco zbytek dat na disku zůstává v původní, nezměněné podobě.
- **Záchrana dat a čistá instalace:** Převážná část historických projektů, fotografií a kódů na externích discích přežila buď zcela nedotčená, nebo šla u poškozených hlaviček zrekonstruovat pomocí nástrojů `dd`, `photorec` a doplněním neporušených hlaviček stejného typu.

### Ponaučení pro celou flotilu
Po bezpečném zkopírování zachráněných archivů na úložiště `boxC:/mnt/kof17` jsme původní oddíl s Windows smazali a na stroj `dell` nainstalovali čistý Debian 13. Směrovač jsme uzavřeli, port 445 je zvenčí neprostupný a zálohy běží v režimu pouze pro čtení. Byla to sice drahá noční směna, ale výsledek za to stál: v naší síti už neběží jediný uzavřený operační systém, kterému bychom neviděli pod ruce.

--τέχνη & kof

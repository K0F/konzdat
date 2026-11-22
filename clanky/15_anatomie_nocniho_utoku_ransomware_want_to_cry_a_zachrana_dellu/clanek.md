# XV. ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU
> *Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 15: Anatomie útoku EternalBlue (port 445/SMBv1), částečné šifrování 4096B hlavičky a forenzní záchrana dat přes Debian 13 Live.](../../assets/art15_wanttocry_dmz_forensics.png)

<<<<<<< HEAD

=======
>>>>>>> f7d41fa (sazba: automatická večerní sazba článků a čísla [2026-11-21 23:55:02])
Při práci se stroji platí stará zkušenost, že nejcennější poznatky člověk obvykle nezíská tehdy, když všechno na stole hladce vrní, ale ve chvíli, kdy se něco vážně pokazí. Přesně takovou nečekanou noční zkoušku nám připravil čtvrtý uzel naší sítě — starší stolní počítač **Dell OptiPlex 790** (procesor Intel Core i5-2400, 4 GB paměti DDR3), na němž dosud z historických důvodů běžel 32bitový systém Windows 7 Professional s připojenými externími disky.

### 1. Otevřená vrátka v DMZ a zapomenutý port 445/TCP (SMBv1)
Příčina celé události byla prostá a zapisujeme ji sem bez příkras jako inženýrské varování. Při dřívějších síťových pokusech na starém směrovači zůstal v konfigurační tabulce nepozorovaně zapnutý režim **DMZ (*Demilitarized Zone*)** směřující přímo na vnitřní IP adresu počítače `dell`. Jednoduše řečeno, router přestal pro tento stroj filtrovat příchozí pakety a vystavil všechny jeho síťové porty přímo do veřejného internetu IPv4.

Veřejný adresní prostor internetu přitom nemá jedinou vteřinu klidu; nepřetržitě jej křižují automatické skenery a botnetoví červi. Netrvalo dlouho a jeden z nich v noci narazil na otevřený port `445/TCP` (`Microsoft-DS`), na němž v jádře systému Windows naslouchal ovladač `srv.sys` se zapnutým zastaralým protokolem sdílení souborů **SMBv1**[1]. Pomocí známého přetečení vyrovnávací paměti v obsluze transakčních rámců `SMB_COM_TRANSACTION2` (zranitelnost **MS17-010 / EternalBlue**, CVE-2017-0144)[1] pronikl do stroje bez jediné interakce uživatele šifrovací červ z rodiny **WannaCry / Want To Cry**:

```text
[INTERNETOVÝ SKENER] ──(SYN 445/TCP)──> [SMĚROVAČ: Aktivní DMZ]
                                                 │
     [Šifrovací vlákno: Prvních 4096 B] <── [srv.sys: SMBv1 MS17-010]
```

Ráno nás na monitoru přivítalo červené okno s odpočtem času, výzvou k zaplacení výkupného v bitcoinech a tisíce souborů na systémovém disku získaly příponu zašifrovaných dat.

### 2. Klidná rozvaha: Odpojení kabelu a zavedení Debianu 13 (Trixie)
V takové chvíli platí v dílně jediné pravidlo: nepodlehnout zmatku, nespouštět v napadeném systému žádné čisticí programy a okamžitě vytáhnout síťový i napájecí kabel, aby se přerušilo případné šifrování na pozadí.

Místo marných pokusů o léčení kompromitovaného systému Windows jsme do počítače vložili instalační USB médium svobodného operačního systému **Debian GNU/Linux 13 (Trixie)**[2] a zavedli čisté linuxové jádro. V prostředí Linuxu je škodlivý binární kód pro Windows (`.exe` a `.dll`) zcela mrtvým shlukem bajtů, který se nemůže spustit ani bránit prozkoumání. Připojené terabajtové externí disky (`Seagate Expansion 1TB` a `WD My Passport 1TB`) jsme okamžitě připojili v přísném režimu **pouze pro čtení** (`mount -o ro,noexec`).

### 3. Forenzní nález v hexadecimálním výpisu: Šifrování prvních 4 KB
Když jsme pak v terminálu pomocí nástrojů `hexdump -C`, `file` a výpočtu bajtové entropie prozkoumali strukturu zasažených souborů a porovnali je se zdravými zálohami, ukázala se nesmírně zajímavá technická věc[3].

Aby totiž vyděračský program dokázal na pomalém plotnovém disku uzamknout desítky tisíc fotografií, dokumentů, zvukových nahrávek a videí během několika málo minut dříve, než si uživatel útoku všimne, nezdržuje se u mnoha variant kompletním šifrováním celých stomegabajtových souborů. Místo toho uplatňuje takzvané **parciální šifrování hlavičky (*intermittent / header-only encryption*)**[3]:

$$
F_{\text{zasažený}}[0 \dots L-1] = \underbrace{E_{\text{AES/RSA}}\!\left(F[0 \dots 4095]\right)}_{\text{Zašifrovaná 4KB hlavička}} \;\Vert\; \underbrace{F[4096 \dots L-1]}_{\text{Neporušená surová data}}
$$

Program přepíše šifrou pouze prvních **4 096 bajtů (4 KB)** na začátku souboru, kde sídlí formátová signatura (*magic bytes*, např. `%PDF-1.5` u dokumentů, `RIFF....WAVE` u zvuku nebo kontejnerová hlavička u videa), a na konec souboru přilepí vlastní patičku. Běžný prohlížeč ve Windows pak při pokusu o otevření souboru ohlásí, že je soubor poškozený a nečitelný — ačkoli 99 % skutečných obrazových či zvukových dat od offsetu `0x1000` dále leží na plotně disku v původní, nezašifrované podobě!

### 4. Záchrana dat pomocí `dd` a kompletní přechod na Linux
Jakmile jsme tento mechanismus prokoukli, změnila se zdánlivá katastrofa v trpělivou inženýrskou rekonstrukci:
- **Přežití externích archivů:** Ukázalo se, že velká část historických rodinných archivů, skic z let 2006–2017 a instalačních sad na externích discích přežila útok buď zcela nedotčená, nebo s neporušeným datovým tělem.
- **Chirurgická náhrada 4KB hlaviček a `photorec`:** U souborů se známou pevnou strukturou (např. nekomprimované zvukové záznamy `WAV/PCM` se vzorkovací frekvencí 44{,}1 kHz nebo sekvenční snímky) stačilo pomocí unixového nástroje `dd` odříznout zničených prvních 4 096 bajtů a dosadit na jejich místo čistou standardní hlavičku:

```text
dd if=zdrava_hlavicka.bin of=obnoveny.wav bs=4096 count=1
dd if=zasazeny_soubor.wncry of=obnoveny.wav bs=4096 skip=1 seek=1
```

Soubory s vnitřními bloky jsme pak vyzdvihli přímo ze surových sektorů disku pomocí svobodného forenzního nástroje `PhotoRec / TestDisk`[4].

Po bezpečném zkopírování všech zachráněných dat po lokální gigabitové síti na úložiště `boxC:/mnt/kof17` a `bazina:/mnt/seagate` jsme ze stroje `dell` natrvalo vymazali oddíl s Windows a nainstalovali na něj čistý **Debian GNU/Linux 13**. Na směrovači jsme zakázali DMZ, uzavřeli veškeré příchozí porty v `nftables` a nasadili zálohování přes snímky pouze pro čtení. Byla to sice dlouhá noční směna, ale její výsledek je trvalý: v celé naší flotile už dnes neběží jediný uzavřený operační systém, kterému bychom neviděli do zdrojového kódu.

***

### Zdroje a poznámky pod čarou
- **[1]** Microsoft Security Bulletin MS17-010 (březen 2017) & CVE-2017-0144: *Windows SMBv1 Remote Code Execution Vulnerability (EternalBlue — přetečení bufferu v jaderném ovladači `srv.sys` při zpracování paketů `SMB_COM_TRANSACTION2`)*.
- **[2]** The Debian Project: *Debian GNU/Linux 13 (Trixie) Installation and System Administration Manual*, 2025–2026 (`https://www.debian.org/doc/`).
- **[3]** Kharraz, Amin et al.: *Cutting the Gordian Knot: A Look Under the Hood of Ransomware Attacks*. Detection of Intrusions and Malware, and Vulnerability Assessment (DIMVA), LNCS sv. 9148, Springer 2015 (analýza parciálního šifrování počátečních bloků souborů pro maximalizaci I/O rychlosti).
- **[4]** Grenier, Christophe: *TestDisk & PhotoRec — Open-Source File Carving and Data Recovery Utilities* (CGSecurity, GPLv2+, `https://www.cgsecurity.org`).

--τέχνη & kof

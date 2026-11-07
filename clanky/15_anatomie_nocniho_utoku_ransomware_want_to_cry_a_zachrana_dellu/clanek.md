# XV. ANATOMIE NOČNÍHO ÚTOKU: RANSOMWARE WANT TO CRY, OTEVŘENÝ PORT 445 V DMZ A ZÁCHRANA ARCHIVŮ DELLU
> *Dekompozice útoku na starý SMBv1 port, šifrování prvních 4 KB hlaviček, přežití 1TB externích disků Seagate/Passport a offline-first doktrína záchrany dat na Debianu 13.*  
> **The Observatoř Konzdat** | Bezpečnostní pitva & Doktrína záchrany | 07. listopadu 2026

---

### I. Noční sken a zranitelnost EternalBlue / SMBv1 (Port 445 v DMZ)

Noc v digitální síti nikdy nespí. Zatímco za okny žižkovského ateliéru leží tiché ulice v podzimní mlze a z dálky doléhá jen tlumené dunění nočních tramvají, po kabelech a optických vláknech se neustále valí příboj automatizovaného násilí. Tisíce autonomních skenerů, botnetových červů a skriptů křižují celý veřejný IPv4 prostor. Neúnavně, paket po paketu, buší na zavřené dveře každé adresy.

Stačí jediná nepozornost. Jediný zapomenutý experiment v administraci domácího směrovače — neopatrně aktivovaný příznak **DMZ (Demilitarized Zone)** nebo zapomenutý překlad portů (Port Forwarding) z minulých síťových testů — a dovnitř privátní sítě se otevře přímá trhlina z globálního internetu.

V této trhlině stála stará, spolehlivá pracovní stanice: **Dell OptiPlex 790** (procesor Intel Core i5-2400, 4 GB operační paměti DDR3, 250 GB systémový pevný disk). Na stroji běžel zastaralý, neaktualizovaný systém **Windows 7 Professional SP1 (32-bit)**. Na portu **445/tcp** naslouchala systémová služba sdílení souborů a tiskáren `LanmanServer`, obsluhovaná jádrem `srv.sys`. A co bylo nejhorší: v systému byl stále aktivní archaický protokol **SMBv1 (Server Message Block verze 1)**, jehož kořeny sahají až do osmdesátých let k systémům DOS a OS/2.

```text
[INTERNETOVÝ SKENER / EXPLOIT BOT]
               │
               ▼  SYN na port 445/tcp (Microsoft-DS)
      [SMĚROVAČ: DMZ / Forwarding]
               │
               ▼  Přímý průchod bez filtrování
   [Dell OptiPlex 790: Windows 7 32-bit]
               │
               ▼  Jádro: srv.sys (SMBv1 Protocol Handler)
 ┌─────────────────────────────────────────────────────────────┐
 │ SMB_COM_TRANSACTION2 (0x32)                                 │
 │  - SrvOS2FeaListSize Integer Wrap / Overflow                │
 │  - Non-Paged Kernel Pool Memory Corruption (Ring 0)        │
 │  - Přímé spuštění neschváleného shellcodu bez přihlášení    │
 └─────────────────────────────────────────────────────────────┘
```

Zranitelnost známá jako **MS17-010** (ve špionážním arzenálu NSA kódovaná pod názvem **EternalBlue**) je jedním z nejničivějších bezpečnostních selhání v dějinách softwarového inženýrství:
1. **Pitva paketu SMB_COM_TRANSACTION2 (kód `0x32`):** Protokol SMBv1 obsahuje možnost odesílat rozšířené atributy souborů OS/2 (Full Extended Attributes, `FEA`). Obslužná rutina v ovladači `srv.sys` nesprávně počítala matematickou velikost vyrovnávací paměti.
2. **Celočíselné podtečení a přetečení (Integer Overflow):** Při zpracování pole `SrvOS2FeaListSize` došlo k matematické chybě v ověření mezí. Klient poslal strukturovaný požadavek s deklarovanou délkou, která se při vnitřním výpočtu ořízla, což způsobilo, že systém v nestránkovaném fondu paměti jádra (Non-Paged Pool) alokoval příliš malý buffer.
3. **Přepsání struktur v jádře (Ring 0 Execution):** Následující sekundární pakety (`SMB_COM_TRANSACTION2_SECONDARY`) pak bez zábran přepsaly sousední struktury v paměti jádra. Útočník tím získal plnou kontrolu nad procesorem v nejvyšším privilegiu (Ring 0) — bez nutnosti znát jakékoli uživatelské jméno či heslo (tzv. *Pre-Authentication Remote Code Execution*).

Během několika milisekund byl Dell kompromitován. Skener vstříkl do paměti zavaděč, který do systémového procesu `lsass.exe` zavedl payload nechvalně známého krypto-červa ze široké rodiny **WantToCry / WannaCry**.

---

### II. Mechanismus destrukce: Ransomware WantToCry a selektivní šifrování 4096 bajtů

Okamžikem aktivace payloadu začíná závod s časem. Autoři moderních ransomwarových kmenů velmi dobře chápou fyzikální limity hardwaru. Kdyby měl škodlivý kód procházet mechanický pevný disk a symetrickou šifrou AES-256 přepisovat celé gigabajty dat od začátku do konce, čtecí a zápisové hlavičky plotnového disku by začaly zběsile kmitat, disk by byl vytížen na 100 % a proces by trval dlouhé hodiny. Uživatel nebo bezpečnostní monitorovací nástroj by si anomálie všiml a proces zabil.

Proto rodina WannaCry a její deriváty (WantToCry) nasazuje extrémně efektivní a chladnokrevný trik: **selektivní částečné šifrování hlaviček (Partial / Head-Only Encryption)**.

```text
               PŮVODNÍ STRUKTURA SOUBORU (CAD DWG, ZIP, JPG, PDF)
 ┌──────────────────────┬─────────────────────────────────────────────────┐
 │ 0 .. 4095 bajtů      │ 4096 .. N bajtů                                 │
 │ MAGIC HEADER & INDEX │ TĚLO DAT (vektory, pixely, komprimovaný proud) │
 └──────────────────────┴─────────────────────────────────────────────────┘
                                   │
                                   ▼  [ZÁSAH MALWARE: WANTTOCRY]
 ┌──────────────────────┬─────────────────────────────────────────────────┐
 │ ŠIFROVÁNO (AES/RSA)  │ PŮVODNÍ SUROVÁ DATA (ZŮSTÁVAJÍ NETKNUTA)        │
 │ [Kryptografický šum] │ [Neporušený zbytek souboru bez platné hlavičky] │
 └──────────────────────┴─────────────────────────────────────────────────┘
  Přejmenováno: soubor.dwg -> soubor.dwg.wantcry
```

#### Jak probíhá exekuce na úrovni souborového systému:
1. **Průchod stromem adresářů:** Malware prochází jednotky a hledá soubory se specifickými příponami (`.doc`, `.pdf`, `.dwg`, `.jpg`, `.zip`, `.xls`).
2. **Otevření a čtení prvního bloku:** Soubor je otevřen přes standardní Win32 API volání `CreateFileW` s právy pro čtení i zápis (`GENERIC_READ | GENERIC_WRITE`).
3. **Zašifrování přesně 4096 bajtů:** Ransomware načte do mezipaměti prvních 4 KB (velikost přesně odpovídající jednomu standardnímu clusteru NTFS). Tento blok zašifruje symetrickým klíčem AES, který je následně zašifrován asymetrickým veřejným klíčem RSA vloženým v těle útočného programu.
4. **Zápis a přejmenování:** Zašifrovaný blok je zapsán zpět na začátek souboru a k názvu je připojena přípona (např. `.wantcry` či `.WNCRY`).

Tento postup je pro běžného uživatele zdrcující. V prvních 4 kilobajtech každého souboru se totiž nachází jeho samotná podstata:
- U PDF dokumentů magický řetězec `%PDF-` a křížová tabulka odkazů (xref table).
- U archivů ZIP a dokumentů Office (DOCX, XLSX) centrální signatury `PK\x03\x04`.
- U archivních CAD výkresů AutoCADu hlavička `AC10...` a tabulky vrstev.
- U obrázků JPEG a PNG hlavičky `\xFF\xD8\xFF` a chunk `IHDR`.

Bez těchto prvních 4 KB se soubor jeví operačnímu systému jako absolutní šum. Dvojkliknutí vyvolá chybové hlášení o neznámém formátu, aplikace soubor odmítnou otevřít a na ploše se objeví výhružný text s požadavkem na výkupné v Bitcoinech.

#### Záchranná brzda: Havárie procesu v 32bitovém jádře
Zde však zasáhl nečekaný spojenec: **nestabilita samotného exploitu**. Zranitelnost EternalBlue v prostředí 32bitových Windows 7 je notoricky náchylná k poškození paměťového fondu (Kernel Pool Instability). Škodlivý kód po sobě zanechal zkorumpované ukazatele v paměti jádra `srv.sys`. 

Zároveň došlo k rychlému zásahu operátora a odpojení napájení. Zběsilý šifrovací proces nestihl proniknout do hlubokých podadresářů a především — vůbec nezasáhl externě připojené paměťové jednotky.

---

### III. Třídění zraněných a záchrana: Debian Live USB na t520

Ráno po útoku představoval pohled na obrazovku Dellu klasický obraz zkázy proprietárního systému. Pokus o restart skončil v nekonečné smyčce: zhroucená konfigurační databáze spouštění (**BCD – Boot Configuration Data**), pokusy o probuzení z neexistující hibernace (*stale hibernation resume*), poškozené zástupce v registru a zoufalé pády do nefunkčního prostředí Windows Recovery Environment (`winre.wim`).

Zde nastupuje železné pravidlo záchrany dat: **Pokud je systém kompromitován, je zakázáno jej znovu spouštět z jeho vlastního disku.** Žádné další pokusy o nabootování do Windows, žádné spouštění grafických utilit pod kontrolou zranitelného jádra.

```text
 ┌────────────────────────────────────────────────────────┐
 │ HLAVNÍ STANICE: ThinkPad t520 (Arch Linux / Debian)    │
 │  - Stažení čistého obrazu Debian 13 (Trixie) XFCE      │
 │  - Příprava záchranného USB flashdisku přes dd          │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼  Fyzické zasunutí a boot v RAM
 ┌────────────────────────────────────────────────────────┐
 │ PACIENT: Dell OptiPlex 790                             │
 │  - Odpojení síťového kabelu (Karanténa)                │
 │  - Fyzické odpojení externích USB disků                │
 │  - Boot do Debian 13 Live (Read-Only přístup k NTFS)   │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼  Přenos přes izolovanou LAN
 ┌────────────────────────────────────────────────────────┐
 │ PŘÍSTAV BEZPEČÍ: Workstation bazina (Debian 13)        │
 │  - Příjem 4.2 GB uživatelských dat (2912 souborů)      │
 │  - Uložení na rychlé SSD (/mnt/ssd/dell_backup/)       │
 │  - Následné trvalé připojení externích disků Seagate   │
 └────────────────────────────────────────────────────────┘
```

#### Operace na otevřeném srdci:
1. **Příprava záchranného média na stanici `t520`:** Na hlavním notebooku `t520` byl během deseti minut připraven bootovací flashdisk s **Debian 13 (Trixie) XFCE Live**.
2. **Karanténa a fyzické odpojení:** Síťový kabel z Dellu byl nekompromisně vytržen. Dva připojené externí disky — **WD My Passport (466 GB)** a **Seagate Expansion (1 TB)** — byly okamžitě fyzicky odpojeny.
3. **Forenzní čtení přes Linuxový kernel:** Dell byl nabootován do čistého systému Debian v operační paměti RAM. Původní plotnový disk byl připojen pouze pro čtení (`ro`) pomocí ovladače `ntfs3`.
4. **Bilance škod a záchrana 4.2 GB profilu:**
   - Systémové adresáře Windows a část povrchových souborů byly zasaženy.
   - Uživatelská data v hloubce profilu (Plocha, Dokumenty, Obrázky – celkem **4.2 GB a 2912 souborů**) však zůstala z drtivé většiny netknuta!
   - Celý adresář byl po bezpečné lokální síti zazálohován na centrální uzel `bazina` do adresáře `/mnt/ssd/dell_backup/`.
5. **Přežití klíčových archivů:**
   - Externí disk **WD My Passport (466 GB)**: kompletní, bez jediného zašifrovaného bajtu.
   - Externí disk **Seagate Expansion (1 TB)**: kompletní, partitions i souborové tabulky 100% intaktní.

#### Záchrana kulturní a technické paměti
V těchto archivech neležely běžné kancelářské tabulky. Ležely tam výsledky dekád poctivé tvůrčí a výzkumné práce:
- **CAD výkresy a modely katedrály sv. Víta:** Kompletní soubor historických vektorových výkresů rekonstrukce chrámu (`SV-VIT-KATEDRALA.dwg`, `SLOUP-ARRAS.dwg`, `SLOUP-mocker.dwg`, `hrad.dwg`, historické řezy v souborech BMP a PDF). Ztráta těchto souborů by znamenala nevratné smazání let architektonické práce.
- **Archivy rodinných kalendářů a výročí (2006):** Proprietární databáze vytvořená kdysi v prostředí Borland Delphi (`.imp` stream). Díky tomu, že surová data přežila, bylo možné tento formát později reverzně zanalyzovat a napsat vlastní jednoúčelový nástroj v jazyce C/Python ([`imp2ics`](file:///home/kof/bin/imp2ics)), který binární proud převedl do otevřeného standardu iCalendar (`.ics`).

---

### IV. Doktrína nulové důvěry a dekomise: Konec Windows v naší síti

Případ Dellu nebyl jen technickým incidentem. Byla to zásadní ideová katarze. Počítač Dell OptiPlex 790 byl po úspěšném vytěžení dat definitivně vypnut, rozebrán a jeho základní deska odeslána do křemíkové Valhally.

Žádný proprietární, uzavřený operační systém z rodiny Windows již nesmí mít v naší síti přístup k trvalým datovým úložištím.

```text
       NOVÁ FLOTILOVÁ ARCHITEKTURA (DEBIAN 13 / LINUX KERNEL 6.12+)
 ┌────────────────────────────────────────────────────────────────────────┐
 │ WORKSTATION BAZINA (Debian 13 Trixie, AMD Ryzen, RX 5700 XT)           │
 │  ├─ /mnt/ssd       (Interní NVMe pro živé projekty)                    │
 │  ├─ /mnt/seagate   (1 TB Seagate Expansion – trvalý archiv)            │
 │  └─ /mnt/passport  (466 GB WD My Passport – záložní trezor)            │
 └───────────────────────────────────┬────────────────────────────────────┘
                                     │
         Export přes bezpečné protokoly (NFSv4 / Hardened Samba)
                                     │
       ┌─────────────────────────────┴─────────────────────────────┐
       ▼                                                           ▼
 [t520: Arch Linux]                                       [boxC: Headless RPi]
 (KVM Synergy Server, Openbox)                            (Storage & DNS Sinkhole)
```

#### Principy nového uspořádání:
1. **Trvalé fyzické zakotvení v Linuxu:** Oba zachráněné disky (Seagate 1 TB i Passport 466 GB) byly trvale připojeny přímo k pracovní stanici `bazina` (Debian 13 Trixie). Jsou připojovány při startu systému přes `/etc/fstab` s přesně definovanými parametry připojení, striktními právy `kof:kof` (UID 1000) a bez práva spouštět binárky (`noexec`).
2. **Transparentní síťové exporty:** Úložiště jsou sdílena napříč flotilou výhradně přes moderní, auditovatelné protokoly:
   - **NFSv4:** Nativní unixové sdílení s ověřováním IP adres a nulovou režií pro stanice `t520` a `boxC`.
   - **Hardened Samba:** Nastavena s explicitním zákazem archaických dialektů. Parametr `server min protocol = SMB2_10` (případně `SMB3`) navždy vymazal nebezpečí SMBv1. Žádné anonymní sdílení, žádné broadcasty NetBIOS do cizích sítí.
3. **Pevnostní perimetr (nftables & DNS Sinkhole):**
   - Na úrovni směrovače i jednotlivých strojů běží přísný firewall `nftables`.
   - Pravidlo je neúprosné: **Žádné otevřené porty z venkovního internetu do lokální sítě.** Žádné zóny DMZ. Vzdálený přístup existuje výhradně přes šifrované tunely WireGuard a SSH na nestandardních portech s autentizací klíči Ed25519.
   - Nechtěný odchozí provoz na podezřelé IP rozsahy je blokován přímo na uzlu `boxC` (lokální DNS sinkhole).

---

### V. Závěr: Obyčejná úleva po noční bouři

Když sedíte nad ránem v dílně, venku se probouzí město a v konvici klokotá voda na čerstvý čaj, vnímáte ticho docela jinak. 

Na stole leží černá krabička disku Seagate Expansion. Malá modrá dioda pravidelně pulzuje v rytmu klidných diskových I/O operací pod dohledem linuxového jádra. Všechny výkresy, všechny staré kalendáře, každý z 2912 zachráněných souborů je bezpečně na svém místě, zazálohován na dvou nezávislých médiích a přístupný z kteréhokoli terminálu naší malé sítě.

Byl to noční útok strojů proti lidské paměti. Pokus anonymních skriptů proměnit roky lidské práce v bezcenný zašifrovaný šum za pár stovek dolarů výkupného. Tento útok však selhal. Narazil na disciplínu offline záloh, chladnou rozvahu při záchraně přes Debian Live USB a definitivní odmítnutí zranitelného korporátního softwaru.

Počítače mají sloužit člověku k tvorbě a uchování poznání, nikoli jako rukojmí v rukou neviditelných vyděračů. Svobodný software, transparentní protokoly a vlastní železo v pevných rukou jsou jedinou skutečnou zárukou, že naše digitální paměť přečká i ty nejtemnější noční bouře.

--τέχνη & kof

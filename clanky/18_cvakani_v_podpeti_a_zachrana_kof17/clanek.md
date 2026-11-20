# XVIII. ANATOMIE PODPĚTÍ: KDYŽ DISK ZTRATÍ PŮDU POD NOHAMA A HLAVY UVÍZNOU V TIKU
> *O mechanickém strachu plotnového disku, třech desetinách voltu na tenkém USB kabelu, registru throttled=0x50000 v Raspberry Pi a tiché záchraně 916 gigabajtů paměti*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 18: Oscilogram napěťového propadu větve 5V při startovním proudu vřetene disku, detekce komparátoru hwmon1 a nouzové zaparkování magnetické hlavy.](../../assets/plate_07_fleet_blueprint.png)

Existuje zvuk, který v unixovém administrátorovi vyvolává okamžitou fyziologickou reakci — náhlé sevření v hrdle a absolutní ztišení dechu. Není to hukot ventilátoru vytočeného na maximum ani pípnutí BIOSu. Je to tlumené, rytmické mechanické cvaknutí následované tichým zavytím motoru, který se znovu a znovu pokouší roztočit těžkou hliníkovou plotnu: *cvak... bzzzzz... cvak... bzzzzz...*

Ve čtvrtek 19. listopadu dopoledne se tento zvuk ozval z rohu stolu, kde na serveru `boxC` tiše slouží externí pevný disk `kof17`[1].

### Zákon padajícího napětí na tenkém drátu

První instinkt každého člověka je podezírat mechanickou smrt ložiska nebo degradaci magnetického povrchu. Skutečnost však byla mnohem všednější a o to zrádnější. Server `boxC` (Raspberry Pi s architekturou ARM) byl v rámci laboratorního testování autonomního provozu napájen z bateriové powerbanky. Dokud byl systém v klidu a zátěž rovnoměrná, držel měnič napětí zdánlivě spořádaných 5,02 V.

Ve chvíli, kdy byla z vedlejšího portu odpojena periferie a došlo k nepatrnému mechanickému pnutí na USB konektoru, se však projevil neúprosný Ohmův zákon[2]:

\[ U_{\text{disk}} = U_{\text{zdroj}} - I_{\text{load}} \cdot (R_{\text{kabel}} + R_{\text{přechod}}). \]

Běžný 2,5" plotnový disk spotřebovává při čtení kolem 500 až 700 mA. V okamžiku, kdy řadič vydá povel k roztočení motoru vřetene (*spin-up*) nebo k rychlému přesunu vystavovacího mechanismu hlavic (*seek*), vyletí však špičkový proud na **1,8 až 2,2 A**. Na tenkých měděných vodičích běžného USB kabelu s přechodovým odporem konektoru pouhých 0,25 Ω to znamená okamžitý propad napětí o více než půl voltu:

\[ \Delta U = 2{,}0\text{ A} \times 0{,}25 \Omega = 0{,}50\text{ V}. \]

Místo bezpečných 5 V tak na svorky elektroniky disku dorazilo pouhých **4,52 V**.

### Registr 0x50000: Jak jádro volá o pomoc

Jádro Linuxu na platformě Raspberry Pi má pro tyto stavy vestavěný hardwarový komparátor na čipu PMIC, propojený se subsystémem `hwmon`. Jakmile napájecí větev klesne pod kritickou mez **4,63 V**, firmware okamžitě zapíše výstrahu do žurnálu jádra a nastaví bity v diagnostickém registru[3]:

```text
[11:32:04] hwmon hwmon1: Undervoltag
  e detected! (0x00050000)
```

Hodnota `0x50000` má v bitové masce Broadcomu přesný význam:

-  Bit 16 (`0x10000`): *Under-voltage has occurred since last boot* (podpětí v historii).\
-  Bit 18 (`0x40000`): *Currently under-voltage* (podpětí právě trvá).\
Při tomto poklesu se v mikroprocesoru diskového řadiče aktivuje nouzová ochrana: hlasová cívka (*voice coil motor*) ztratí dostatečný proud k překonání aerodynamického vztlaku nad rotující plotnou. Aby se safírově vyleštěná hlavička neprořízla do magnetické vrstvy ve výšce několika nanometrů, aktivuje pružina bleskové zaparkování do rampy mimo disk. Jakmile se napětí nepatrně zvedne, řadič se pokusí plotnu znovu roztočit a hlavy vysunout — a celý cyklus se opakuje. To je onen pověstný *death-click*, který ve skutečnosti nebyl smrtí mechaniky, ale zoufalým voláním po čistém proudu.

### Tichý ústup a čistý žurnál

Nejhorší reakcí v takové chvíli je nechat systém běžet dál nebo jej zběsile trápit čtením dalších sektorů. Žurnálovací souborový systém `ext4` sice chrání metadata proti nekonzistenci, ale pokud řadič vypadne uprostřed zápisu metadatového bloku stromu `htree`, může dojít k poškození struktur, které žádný automatický `fsck` nespraví bez ztráty souborů.

Záchranný protokol byl chladnokrevný a okamžitý:

-  **1.** Okamžité zastavení všech zápisových služeb (`syncthing`, `samba`, `nfs-kernel-server`).\
-  **2.** Vyprázdnění diskových vyrovnávacích pamětí příkazem `sync`.\
-  **3.** Koordinované vypnutí uzlu `boxC` (`shutdown -h now`).\
Teprve po úplném zhasnutí LED diod byl disk odpojen, napájení převedeno z pochybného měniče na laboratorní stabilizovaný zdroj s tlustými vodiči o průřezu 1,5 mm² a uzel znovu nastartován.

Výsledek diagnostiky po probuzení byl nejkrásnější zprávou týdne:

```text
vcgencmd get_throttled -> throttled=
  0x0

vcgencmd measure_volts core -> volt=
  0.9260V

dumpe2fs -h /dev/sdb1 | grep "Filesy
  stem state" -> clean
```

Všech **916 gigabajtů** archivních dat, fotografií, nahrávek a rodinných letopisů zůstalo netknuto. Žádný sektor nebyl přepsán chybným bitem, žádná hlavička se neodřela. 

Poučení pro celou naši flotilu je neúprosné: v digitálním světě můžeme psát doktríny o nezávislosti a reverzibilitě procesů, ale na samém dně všeho rozhoduje to, zda měděný drát udrží svých pět voltů, když se roztočí motor[4].

***

### Zdroje a poznámky pod čarou
- **[1]** Pešek, Kryštof: *Deník incidentů flotily: Noční stabilizace napájení uzlu boxC a ochrana 916 GB archivu kof17*, záznam v `~/src/dnes/journal.md`, 19. listopadu 2026.
- **[2]** Seagate Technology: *Mobile HDD 2.5-Inch Product Manual (Voice Coil Actuator Ramp Load/Unload & Under-Voltage Head Retraction Thresholds)*, Rev. G, Scotts Valley, CA.
- **[3]** Raspberry Pi Foundation: *Power Supply & Undervoltage Throttling Specifications (`vcgencmd get_throttled` bitmask register flags)*, Cambridge, 2024.
- **[4]** Ts'o, Theodore & Tweedie, Stephen: *Planned Extensions to the Linux EXT2/EXT3 Filesystem (The ext4 Journaling & htree Index Architecture)*, Ottawa Linux Symposium, 2002.

--τέχνη & kof

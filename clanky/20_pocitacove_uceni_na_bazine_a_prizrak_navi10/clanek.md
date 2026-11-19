# XX. POČÍTAČOVÉ UČENÍ NA BAZINĚ: TRL, LORA A PŘÍZRAK ARCHITEKTURY NAVI 10
> *O tom, jak jsme chtěli na vlastní grafické kartě trénovat jazykové modely, proč oficiální ROCm mlčí na čipu gfx1010, jak funguje SFTTrainer s desetinou paměti a kde končí hranice komerčního křemíku*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 20: Výpočetní graf Transformer Reinforcement Learning (TRL), matice nízkoúrovňové adaptace LoRA a architektura výpočetních jednotek AMD Navi 10 vs RDNA 2.](../../assets/plate_07_fleet_blueprint.png)

Když člověk čte propagační materiály o současné umělé inteligenci, zdá se, že trénování neuronových sítí je výhradní doménou obřích korporací, které vlastní tisíce akcelerátorů Nvidia H100 napojených na soukromé jaderné elektrárny. V naší dílně však vyznáváme opačný princip: skutečná nezávislost začíná tam, kde dokážeme model nejen provozovat, ale i dotrénovat na vlastních datech, na vlastním stole a z vlastní zásuvky.

K tomu máme na stanici __CODE_0__ vyhrazenu grafickou kartu **AMD Radeon RX 5600 XT** s šesti gigabajty rychlé paměti GDDR6. Ve čtvrtek odpoledne jsme se rozhodli na ní zprovoznit nejmodernější trénovací knihovnu ze stáje Hugging Face: **TRL** (*Transformer Reinforcement Learning*).

### Co je TRL a proč nestačí běžný PyTorch?

Když chcete naučit jazykový model novým dovednostem nebo jej sladit s konkrétní doktrínou, existují v zásadě tři cesty:

**1.**\ **Předtrénování od nuly (Pre-training):** Vyžaduje miliardy tokenů a týdny výpočtů — to přenecháváme akademickým institucím.

**2.**\ **Učení s učitelem na instrukcích (Supervised Fine-Tuning — SFT):** Model dostane vzorové dialogy ve formátu otázka–odpověď a učí se napodobovat styl, terminologii a přesnost úvah.

**3.**\ **Zpětnovazební ladění preferencí (DPO / PPO / GRPO):** Model dostane dvě odpovědi a učí se preferovat tu, která nehalucinuje a dodržuje pravidla.

Knihovna **TRL** je průmyslovým standardem pro fázi dvě a tři. Její hlavní třída __CODE_0__ se stará o celou tu špinavou práci, kterou dříve musel člověk psát ručně: dynamické doplňování do délky kontextu, maskování systémových promptů při výpočtu ztrátové funkce (*loss masking*), automatické balení tokenů do paměti a přímé napojení na adaptéry **PEFT (LoRA)**.

Díky technice **LoRA (Low-Rank Adaptation)** nemusíme v paměti GPU počítat gradienty pro všech 1,5 miliardy parametrů modelu. Zmrazíme původní váhy __MATH_0__ a k lineárním projekcím přidáme dvojici miniaturních matic nízké hodnosti __MATH_1__ a __MATH_2__:

\[

W = W_0 + \Delta W = W_0 + \frac{\alpha}{r} \cdot (B \cdot A), \quad B \in \mathbb{R}^{d \times r}, \ A \in \mathbb{R}^{r \times k}, \ r \ll d.

\]

Při hodnosti __MATH_0__ se počet trénovaných parametrů smrskne z 1 500 000 000 na pouhých 12 milionů. Místo 24 GB grafické paměti stačí pro model jako __CODE_0__ pouhé **3,8 gigabajtu VRAM**. Naše karta se šesti gigabajty by měla teoreticky zářit.

### Přízrak zvaný gfx1010

Instalaci jsme na uzlu __CODE_0__ provedli nejčistším možným způsobem: pomocí bleskového nástroje __CODE_1__ jsme vytvořili izolované prostředí v Pythonu 3.12 (__CODE_2__), stáhli PyTorch sestavený pro rozhraní **AMD ROCm 6.2** a doinstalovali __CODE_3__, __CODE_4__ a __CODE_5__.

A pak přišel okamžik pravdy. Spustili jsme testovací alokaci na GPU:

```text
import torch

x = torch.ones(10, 10, device="cuda")

print(x + 1.0)
```

Na terminálu se objevila strohá, ledová zpráva:

```text
RuntimeError: HIP error: invalid device function
```

Co se stalo? Karta **AMD Radeon RX 5600 XT** je postavena na čipu **Navi 10** s architekturou **RDNA 1**, kterou nízkoúrovňový překladač LLVM označuje kódem __CODE_0__. Společnost AMD však ve své oficiální binární distribuci ROCm podporu pro RDNA 1 v tichosti zařízla: předkompilované knihovny __CODE_1__ a __CODE_2__ obsahují strojový kód výhradně pro architektury __CODE_3__ (Vega), __CODE_4__ (RDNA 2 / RX 6000) a __CODE_5__ (RDNA 3 / RX 7000).

Můžete sice ovladači namluvit pomocí proměnné __CODE_0__, aby kartu přijal jako novější RDNA 2. Jakmile však PyTorch odešle do grafického jádra první shader zkompilovaný s instrukcemi, které Navi 10 fyzicky nemá v křemíku, řadič instrukci nerozpozná a vyhodí chybu neplatné funkce.

### Dvě cesty pro flotilu

Toto zjištění není prohrou, ale přesným vymezením technických možností:

Za prvé, **lokální trénování na CPU:** Knihovna TRL na uzlu __CODE_0__ běží naprosto bezchybně na vícejádrovém procesoru Intel. Pro menší modely s rankem LoRA __MATH_0__ (např. __CODE_1__ nebo specializované klasifikátory) je rychlost CPU překvapivě snesitelná a paměť RAM nás s 16 GB nijak neomezuje.

Za druhé, **rozdělení rolí:** Grafická karta na __CODE_0__ mezitím exceluje v jiné disciplíně — v **inferenci přes Vulkan**. Nástroj __CODE_1__ a náš běžící server __CODE_2__ na portu 8080 totiž nespoléhají na proprietární binárky ROCm, ale překládají výpočetní jádra přímo přes standardizované shadery Vulkan a OpenCL, které na Navi 10 fungují bez zaváhání a s plným využitím všech 6 GB VRAM.

Vlastní síť tak můžeme natrénovat pomocí TRL buď na CPU, nebo v dočasném bezplatném cloudovém prostředí s kartou Nvidia T4, vyexportovat hotový LoRA adaptér, převést jej skriptem do úsporného formátu __CODE_0__ a nasadit zpět na __CODE_1__. 

Křemík má své vrtochy a korporace rády odepisují starší čipy, aby vás donutily koupit novou kartu. My ale své stroje nevyhazujeme. Jen se učíme znát jejich přesné hranice.

--τέχνη & kof

# XX. POČÍTAČOVÉ UČENÍ NA BAZINĚ: TRL, LORA A PŘÍZRAK ARCHITEKTURY NAVI 10
> *O tom, jak jsme chtěli na vlastní grafické kartě trénovat jazykové modely, proč oficiální ROCm mlčí na čipu gfx1010, jak funguje SFTTrainer s desetinou paměti a kde končí hranice komerčního křemíku*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 20: Výpočetní graf Transformer Reinforcement Learning (TRL), matice nízkoúrovňové adaptace LoRA a architektura výpočetních jednotek AMD Navi 10 vs RDNA 2.](../../assets/plate_07_fleet_blueprint.png)

Když člověk čte propagační materiály o současné umělé inteligenci, zdá se, že trénování neuronových sítí je výhradní doménou obřích korporací, které vlastní tisíce akcelerátorů Nvidia H100 napojených na soukromé jaderné elektrárny. V naší dílně však vyznáváme opačný princip: skutečná nezávislost začíná tam, kde dokážeme model nejen provozovat, ale i dotrénovat na vlastních datech, na vlastním stole a z vlastní zásuvky.

K tomu máme na stanici `bazina` vyhrazenu grafickou kartu **AMD Radeon RX 5600 XT** s šesti gigabajty rychlé paměti GDDR6. Ve čtvrtek odpoledne jsme se rozhodli na ní zprovoznit nejmodernější trénovací knihovnu ze stáje Hugging Face: **TRL** (*Transformer Reinforcement Learning*).

### Co je TRL a proč nestačí běžný PyTorch?

Když chcete naučit jazykový model novým dovednostem nebo jej sladit s konkrétní doktrínou, existují v zásadě tři cesty:

-  **1.** **Předtrénování od nuly (Pre-training):** Vyžaduje miliardy tokenů a týdny výpočtů — to přenecháváme akademickým institucím.\
-  **2.** **Učení s učitelem na instrukcích (Supervised Fine-Tuning — SFT):** Model dostane vzorové dialogy ve formátu otázka–odpověď a učí se napodobovat styl, terminologii a přesnost úvah.\
-  **3.** **Zpětnovazební ladění preferencí (DPO / PPO / GRPO):** Model dostane dvě odpovědi a učí se preferovat tu, která nehalucinuje a dodržuje pravidla.\
Knihovna **TRL** je průmyslovým standardem pro fázi dvě a tři. Její hlavní třída `SFTTrainer` se stará o celou tu špinavou práci, kterou dříve musel člověk psát ručně: dynamické doplňování do délky kontextu, maskování systémových promptů při výpočtu ztrátové funkce (*loss masking*), automatické balení tokenů do paměti a přímé napojení na adaptéry **PEFT (LoRA)**.

Díky technice **LoRA (Low-Rank Adaptation)** nemusíme v paměti GPU počítat gradienty pro všech 1,5 miliardy parametrů modelu. Zmrazíme původní váhy W_0 a k lineárním projekcím přidáme dvojici miniaturních matic nízké hodnosti B a A:

\[ W = W_0 + \Delta W = W_0 + \frac{\alpha}{r} \cdot (B \cdot A), \quad B \in \mathbb{R}^{d \times r},  A \in \mathbb{R}^{r \times k},  r \ll d. \]

Při hodnosti r = 8 se počet trénovaných parametrů smrskne z 1 500 000 000 na pouhých 12 milionů. Místo 24 GB grafické paměti stačí pro model jako `Qwen2.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}5-\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}1.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}5B` pouhé **3,8 gigabajtu VRAM**. Naše karta se šesti gigabajty by měla teoreticky zářit.

### Přízrak zvaný gfx1010

Instalaci jsme na uzlu `bazina` provedli nejčistším možným způsobem: pomocí bleskového nástroje `uv` jsme vytvořili izolované prostředí v Pythonu 3.12 (`.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}venv`), stáhli PyTorch sestavený pro rozhraní **AMD ROCm 6.2** a doinstalovali `trl`, `peft` a `bitsandbytes`.

A pak přišel okamžik pravdy. Spustili jsme testovací alokaci na GPU:

{„`text

import torch

x = torch.ones(10, 10, device="cuda")

print(x + 1.0)

„`

}

Na terminálu se objevila strohá, ledová zpráva:

{„`text

RuntimeError: HIP error: invalid dev

  ice function

„`

}

Co se stalo? Karta **AMD Radeon RX 5600 XT** je postavena na čipu **Navi 10** s architekturou **RDNA 1**, kterou nízkoúrovňový překladač LLVM označuje kódem `gfx1010`. Společnost AMD však ve své oficiální binární distribuci ROCm podporu pro RDNA 1 v tichosti zařízla: předkompilované knihovny `librocblas.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}so` a `libhipblas.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}so` obsahují strojový kód výhradně pro architektury `gfx900` (Vega), `gfx1030` (RDNA 2 / RX 6000) a `gfx1100` (RDNA 3 / RX 7000).

Můžete sice ovladači namluvit pomocí proměnné `HSA_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}OVERRIDE_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}GFX_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}VERSION=\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}10.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}3.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}0`, aby kartu přijal jako novější RDNA 2. Jakmile však PyTorch odešle do grafického jádra první shader zkompilovaný s instrukcemi, které Navi 10 fyzicky nemá v křemíku, řadič instrukci nerozpozná a vyhodí chybu neplatné funkce.

### Dvě cesty pro flotilu

Toto zjištění není prohrou, ale přesným vymezením technických možností:

Za prvé, **lokální trénování na CPU:** Knihovna TRL na uzlu `bazina` běží naprosto bezchybně na vícejádrovém procesoru Intel. Pro menší modely s rankem LoRA r = 8 (např. `Qwen2.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}5-\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}0.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}5B` nebo specializované klasifikátory) je rychlost CPU překvapivě snesitelná a paměť RAM nás s 16 GB nijak neomezuje.

Za druhé, **rozdělení rolí:** Grafická karta na `bazina` mezitím exceluje v jiné disciplíně — v **inferenci přes Vulkan**. Nástroj `llama.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}cpp` a náš běžící server `llama-\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}server` na portu 8080 totiž nespoléhají na proprietární binárky ROCm, ale překládají výpočetní jádra přímo přes standardizované shadery Vulkan a OpenCL, které na Navi 10 fungují bez zaváhání a s plným využitím všech 6 GB VRAM.

Vlastní síť tak můžeme natrénovat pomocí TRL buď na CPU, nebo v dočasném bezplatném cloudovém prostředí s kartou Nvidia T4, vyexportovat hotový LoRA adaptér, převést jej skriptem do úsporného formátu `GGUF` a nasadit zpět na `bazina`. 

Křemík má své vrtochy a korporace rády odepisují starší čipy, aby vás donutily koupit novou kartu. My ale své stroje nevyhazujeme. Jen se učíme znát jejich přesné hranice.

--τέχνη & kof

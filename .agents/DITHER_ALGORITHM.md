# SAMIZDAT XEROX 1-BIT DITHER ALGORITHM

Kanonická specifikace ditherovacího algoritmu použitého pro 1-bitové Xerox tiskové desky (*plates*) v týdeníku **The Observatoř / Konzdat** (včetně přelomové desky k článku XXXVI `assets/milan_knizak_pajzl_dither.png`).

---

## 1. Přesná pipeline (Pillow / Python 3)

Zdrojová implementace: `/home/kof/src/konzdat/lib/dither.py` (`dither_xerox`) a flotilový CLI wrapper `~/bin/xerox-dither`.

Pořadí kroků je striktně dané (změna pořadí mezi `Brightness`, `Contrast`, `UnsharpMask` a `FLOYDSTEINBERG` mění rozpad polotónů a ztrátu detailu ve stínech):

1. **EXIF orientace:** `ImageOps.exif_transpose(img)`
2. **Převod do 8-bit šedé (Luminance):** `img.convert('L')` (ITU-R 601-2: `L = 0.299 R + 0.587 G + 0.114 B`)
3. **Downscale (zachování poměru stran):** `img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)`
4. **Jas (Brightness):** `ImageEnhance.Brightness(img).enhance(brightness)`
5. **Kontrast (Contrast):** `ImageEnhance.Contrast(img).enhance(contrast)`
6. **Hrany a xeroxové zrno (Unsharp Mask):**
   `img.filter(ImageFilter.UnsharpMask(radius=2, percent=180, threshold=3))`
7. **1-bitová kvantizace s Floyd-Steinberg error diffusion:**
   `img.convert('1', dither=Image.Dither.FLOYDSTEINBERG)`
8. **Výstup:** 1-bit bezztrátový PNG (`format='PNG'`).

---

## 2. Ověřené presety

| Preset | `max_dim` | `brightness` | `contrast` | `UnsharpMask` | Použití |
|:---|---:|---:|---:|:---|:---|
| **`pajzl`** *(článek XXXVI — Milan Knížák v pajzlu)* | `900` | `1.42` | `1.75` | `r=2, p=180, t=3` | Tmavé interiéry, noční fotky, portréty — drží kresbu v obličejích a stínech bez slití do černé |
| **`xerox`** *(klasický Samizdat default)* | `800` | `1.10` | `2.40` | `r=2, p=180, t=3` | Denní světlo, dokumenty, technické desky, agresivní kopírkový „burn“ |

### Konkrétní volání pro `milan_knizak_pajzl_dither.png` (2026-12-09)
```python
from dither import dither_xerox

dither_xerox(
    "/home/kof/Downloads/939674120_122234344784516599_8497246995864967070_n.jpg",
    "/home/kof/src/konzdat/assets/milan_knizak_pajzl_dither.png",
    max_dim=900,
    contrast=1.75,
    brightness=1.42,
    method="floyd",
)
```

---

## 3. Matematické jádro (Floyd-Steinberg Error Diffusion)

Pro každý pixel `(x, y)` v rastrovém pořadí (zleva doprava, shora dolů) s hodnotou šedé $p \in [0, 255]$:

$$q = \begin{cases} 255 & \text{pokud } p \ge 128 \\ 0 & \text{pokud } p < 128 \end{cases}, \qquad e = p - q$$

Chyba kvantizace $e$ se distribuuje k ještě nezpracovaným sousedům:

```text
          [ * ]   7/16
   3/16   5/16    1/16
```

- `(x + 1, y    ) += e * 7 / 16`
- `(x - 1, y + 1) += e * 3 / 16`
- `(x,     y + 1) += e * 5 / 16`
- `(x + 1, y + 1) += e * 1 / 16`

Proč funguje s `UnsharpMask(radius=2, percent=180, threshold=3)` před ditheringem:
lokální zvýraznění kontrastu kolem hran v poloměru 2 px (při prahu `threshold=3`, který nerozesere rovnoměrný šum pozadí) způsobí, že difuze chyby „přicvakne“ černé a bílé body přesně na kontury obličejů, sklenic a textur, takže i při 1 bitu/pixel působí obraz ostře a fotorealisticky při tisku na 600 DPI i na webu.

---

## 4. Rychlé použití z terminálu (`~/bin/xerox-dither`)

```sh
# Preset 'pajzl' (tmavé / portrétní scény: 900px, brightness 1.42, contrast 1.75)
xerox-dither input.jpg output.png --preset pajzl

# Preset 'xerox' (klasický tvrdý Xerox: 800px, brightness 1.10, contrast 2.40)
xerox-dither input.jpg output.png --preset xerox

# Ruční parametry
xerox-dither input.jpg output.png --dim 900 --brightness 1.42 --contrast 1.75
```

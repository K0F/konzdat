# SAMIZDAT AGENTS REPOSITORY COMPASS

This directory contains the foundational specifications, editorial doctrine, weekly workflow instructions, and operational tool guides for any autonomous AI agent or human editor maintaining and publishing **The Observatoř Samizdat** chronicle.

---

## 1. Project Identity & Lineage
- **Repository**: `/home/kof/src/samizdat` (symlinked as `/home/kof/src/samizat`)
- **Remote Origin**: `boxC:/home/kof/repos/samizdat.git`
- **Publication Title**: **THE OBSERVATOŘ** (e.g. *The Observatoř W44*)
- **Lineage**:
  - Stewart Brand's *Whole Earth Catalog* (1968, "Access to Tools")
  - Raindance Corporation's *Radical Software* (1970, alternate video and information ecology)
  - Czechoslovak Dissident Samizdat (*Edice Petlice*, *Vokno*, *Revolver Revue*, 1970s–1980s)
  - 1918 *Lidové noviny* (Čapek-style feuilleton, Czechoslovak independence October 28)
  - 1970s Permaculture (Bill Mollison) & 1990s Cypherpunks (Eric Hughes)
  - Small-Web, Gopher, Gemini, AX.25 Packet Radio, FidoNet 2:420, Neviditelný pes (1998 Telecom Boycott)
- **License**: **ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // ANTI-COPYRIGHT**

---

## 2. Hard Weekly Cycle & Rules of Engagement
- **Enclosed Period**: Every 7 consecutive days.
- **Strict Publication Deadline**: **Every Friday at 16:00 CET [Uzávěrka každý pátek v 16:00]**.
- **Lunar Synchronization**: Each release is stamped with the exact lunar phase calculated via `~/bin/moonphase` / `moonphase.py` (synodic lunation number, illumination percentage, position, and ASCII moon glyph).
- **Perex Rule & Continuous Sync**: The **Perex** MUST reflect all technical, environmental, and fleet milestones recorded in `~/src/dnes/journal.md` over the preceding 7 days. Every update to `~/src/dnes` must trigger an immediate update of the current issue's perex.
- **Hardware Telemetry Rule**: Active sonification stats and 50 Hz European electrical grid micro-deviations from `/home/kof/src/observator` MUST be woven into the dispatch.
- **Photo Plate Rule**: Field photos from `/home/kof/phone-DCIM/Camera` MUST be converted into 1-bit Floyd-Steinberg dithered Xerox plates via `lib/dither.py`.

---

## 3. Multi-Format Output Suite
Every issue is built simultaneously across 5 distinct formats:
1. `issues/WXX/issue.md`: Markdown catalog broadsheet.
2. `issues/WXX/issue.html`: 2-column brutalist high-contrast Xerox web edition with print CSS.
3. `issues/WXX/issue.txt`: Pure 78-column ASCII terminal broadsheet (readable via `samizdat view`).
4. `issues/WXX/issue.tex`: Authentic XeLaTeX typesetting source with IBM Plex Mono font, framed boxes, and 2-column layout.
5. `issues/WXX/issue.pdf`: 600 DPI monochrome vector/halftone print-ready PDF generated via `xelatex`.

---

## 4. CLI Tool Reference (`~/bin/samizdat`)
- `samizdat status`: Reports publication cutoff countdown (Friday 16:00 CET), current lunar phase, and git remotes.
- `samizdat build [WXX]`: Harvests context, synthesizes copy, and renders all 5 formats.
- `samizdat view [WXX]`: Displays the ASCII terminal broadsheet.
- `samizdat print [WXX]`: Dispatches the broadsheet to Brother DCP-J4120DW 600 DPI monochrome CUPS queue.
- `samizdat mail [email]`: Attaches the compiled XeLaTeX PDF and dispatches via `msmtp`.

---

## 5. Directory Topology
```
~/src/samizdat/
├── .agents/                    # Agent doctrine, rubric specifications & workflows
├── assets/                     # 1-bit Floyd-Steinberg dithered Xerox plates (.png)
├── bin/
│   └── samizdat                # Primary CLI publisher & compiler
├── issues/
│   └── W44/                    # Issue releases (issue.md, .html, .txt, .tex, .pdf)
├── lib/
│   ├── dither.py               # 1-bit halftone image processor (Pillow)
│   ├── generator.py            # Editorial synthesizer & rubric assembler
│   ├── renderer.py             # Multi-format renderer (MD, HTML, ASCII, XeLaTeX)
│   └── telemetry.py            # Git commit, dnes milestone, and grid harvester
└── README.md
```

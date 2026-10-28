# THE OBSERVATOŘ SAMIZDAT & WHOLE EARTH CHRONICLE

> *"Moc se již neměří půdou, prací ani kapitálem, nýbrž přístupem k informacím a prostředky, které určují, jak jsou tyto informace distribuovány."*  
> — **Radical Software** (Raindance Corporation, 1970)

An autonomous, offline-first cybernetic samizdat zine catalog. Weaving together low-level POSIX and bare-metal telemetry, acoustic European electrical grid frequency micro-deviations (50 Hz), revolutionary techno-optimism, small-web subterranean texts, the legacy of 1918 *Lidové noviny* and socialist strike pamphlets, 1970s permaculture, 1980s Eastern dissident second culture, and modern AI hacking on CPU silicon.

---

## Masthead & Operational Constraints
- **Release Title**: `THE OBSERVATOŘ WXX`
- **Cycle**: Enclosed 7-day publication window.
- **Strict Cutoff**: **Every Friday at 16:00 CET [Uzávěrka každý pátek v 16:00]**.
- **Lunar Sync**: Synchronized with the synodic lunar cycle (`~/bin/moonphase`).
- **Perex Doctrine**: Synthesizes all milestones recorded in `~/src/dnes/journal.md`.
- **License**: **ALL PUBLIC DOMAIN COPYLEFT (CC0 1.0 UNIVERSAL) // ANTI-COPYRIGHT**.
- **Remote Origin**: `boxC:/home/kof/repos/samizdat.git`.
- **Printer Queue**: Brother DCP-J4120DW (shared via CUPS across `10.0.0.0/24`).

---

## Formats Generated Every Week
1. `issue.md` — Markdown catalog edition.
2. `issue.html` — Authentic 2-column Xerox newspaper layout with print styles.
3. `issue.txt` — 78-column ASCII terminal broadsheet (`samizdat view`).
4. `issue.tex` — Brutalist trash-zine XeLaTeX typesetting with IBM Plex Mono font.
5. `issue.pdf` — 600 DPI monochrome vector/halftone print-ready PDF.

---

## Quickstart & CLI Commands
The CLI tool is located at `bin/samizdat` (symlinked into `~/bin/samizdat`):

```bash
# Check publication countdown and current lunar phase
samizdat status

# Build the latest weekly issue in all 5 formats
samizdat build W44

# View ASCII terminal broadsheet directly in the console
samizdat view W44

# Dispatch print job to Brother DCP-J4120DW CUPS queue
samizdat print W44

# Send issue PDF as an email attachment
samizdat mail krystof.pesek@gmail.com
```

---

## Editorial Apparatus & Redaction Contacts
- **P2P Git Repository**: `boxC:/home/kof/repos/samizdat.git` (`git format-patch` accepted)
- **Krypto-Depeše (PGP)**: `50HZ-DEAD-BEEF-C00L-K0F1-7CMA-SWI0-TLB1-28MB`
- **Fleet Mail & Packet Radio**: `samizdat@boxC.local` // AX.25 144.800 MHz (OK1-KOF)
- **Dead Drop (Fyzická schránka)**: Plechová krabička od tabáku za trafem tramvajové měnírny Žižkov-Ohrada nebo jižní parapet t520.
- **Acoustic Channel**: Litinový radiátor v podkroví — klepněte třikrát mosazným klíčem při poklesu sítě pod 49.980 Hz.

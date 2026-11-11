#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rewrites and expands all 16 Konzdat W46 articles (00..15) to ~2 A4 pages each in the
authentic literary and technical voice of Kryštof Pešek's book 'Processing Beta'
(https://github.com/K0F/processing_1), complete with inline footnote references [1]..[6]
and a horizontal rule ('pod čarou') with full bibliographic and technical citations.
"""

import os
import re

KONZDAT_ROOT = "/home/kof/src/konzdat"
CLANKY_ROOT = os.path.join(KONZDAT_ROOT, "clanky")

SRC_DIR = os.path.join(KONZDAT_ROOT, "lib", "clanky_src")

def load_bodies():
    """Article bodies live as plain LaTeX fragments in lib/clanky_src/<slug>.tex."""
    bodies = {}
    for fn in sorted(os.listdir(SRC_DIR)):
        if fn.endswith(".tex"):
            with open(os.path.join(SRC_DIR, fn), encoding="utf-8") as f:
                bodies[fn[:-4]] = f.read()
    return bodies

BODIES_LATEX = load_bodies()

def main():
    for slug, new_body in sorted(BODIES_LATEX.items()):
        tex_path = os.path.join(CLANKY_ROOT, slug, "clanek.tex")
        if not os.path.exists(tex_path):
            print(f"[WARN] Missing {tex_path}")
            continue
        with open(tex_path, "r", encoding="utf-8") as f:
            c = f.read()

        # Find the multicols block and preserve the opening \begin{multicols}{2} + illustration block
        m = re.search(
            r"(\\begin\{multicols\}\{2\}\s*\\begin\{center\}\s*\\includegraphics.*?\\end\{center\}\\vspace\{4pt\})(.*?)(\\end\{multicols\})",
            c,
            flags=re.DOTALL
        )
        if not m:
            print(f"[WARN] Could not match multicols+image in {tex_path}")
            continue

        header_part = m.group(1)
        footer_part = (
            "\n\n\\par\\vspace{4pt}\\hfill{\\footnotesize\\textbf{--τέχνη \\& kof}}\n"
            "\\end{multicols}"
        )
        new_tex = c[:m.start()] + header_part + "\n\n" + new_body.strip() + footer_part + c[m.end():]
        new_tex = new_tex.replace("BRUTALIST ARCHIVE | PRAHA-ŽIŽKOV 2026", "BRUTALIST ARCHIVE | PRAHA — PERIFERIE VINOHRAD 2026")
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(new_tex)
        print(f"[OK] Expanded {slug} to 2 pages with footnotes in Kof's processing_1 style")

if __name__ == "__main__":
    main()

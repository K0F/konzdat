#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
Konzdat Math Formula Renderer:
- Renders mathematical formulas (display math) to crisp 300 DPI transparent PNG images.
- Caches generated images in assets/math/math_<hash>.png.
- Provides HTML embed format with rendered PNG and alongside LaTeX source.
- Provides robust LaTeX \safeformula macro that scales long formulas to fit 3-column width without overflow.
"""

import os
import re
import hashlib
import shutil
import tempfile
import subprocess
import html as html_mod
from PIL import Image

KONZDAT_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
ASSETS_MATH_DIR = os.path.join(KONZDAT_ROOT, "assets", "math")

os.makedirs(ASSETS_MATH_DIR, exist_ok=True)

def get_formula_hash(formula_text):
    clean = " ".join(formula_text.strip().split())
    return hashlib.md5(clean.encode("utf-8")).hexdigest()[:12]

def clean_formula_string(formula_text):
    s = formula_text.strip()
    if s.startswith("$$") and s.endswith("$$") and len(s) >= 4:
        s = s[2:-2].strip()
    elif s.startswith(r"\[") and s.endswith(r"\]") and len(s) >= 4:
        s = s[2:-2].strip()
    return s

def render_math_to_png(formula_text):
    """
    Renders LaTeX formula to a 300 DPI transparent PNG.
    Returns (abs_path, filename).
    """
    clean_formula = clean_formula_string(formula_text)
    h = get_formula_hash(clean_formula)
    fname = f"math_{h}.png"
    out_path = os.path.join(ASSETS_MATH_DIR, fname)

    # Return cached if exists and non-empty
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        return out_path, fname

    # Render via latex + dvipng
    tex_doc = r"""\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb}
\pagestyle{empty}
\begin{document}
$\displaystyle """ + clean_formula + r"""$
\end{document}
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        tex_path = os.path.join(tmpdir, "eq.tex")
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(tex_doc)
        
        p1 = None
        if shutil.which("latex") and shutil.which("dvipng"):
            try:
                p1 = subprocess.run(["latex", "-interaction=nonstopmode", "eq.tex"], cwd=tmpdir, capture_output=True)
            except OSError:
                p1 = None
        if p1 is not None and p1.returncode == 0:
            try:
                p2 = subprocess.run(["dvipng", "-D", "300", "-T", "tight", "-bg", "Transparent", "-o", "eq.png", "eq.dvi"], cwd=tmpdir, capture_output=True)
            except OSError:
                p2 = None
            src_png = os.path.join(tmpdir, "eq.png")
            if os.path.exists(src_png) and os.path.getsize(src_png) > 0:
                im = Image.open(src_png)
                im.save(out_path)
                return out_path, fname

        # Fallback to xelatex
        tex_doc_xe = r"""\documentclass[preview,border=3pt]{standalone}
\usepackage{amsmath,amssymb}
\usepackage{fontspec}
\begin{document}
$\displaystyle """ + clean_formula + r"""$
\end{document}
"""
        with open(os.path.join(tmpdir, "eq_xe.tex"), "w", encoding="utf-8") as f:
            f.write(tex_doc_xe)
        p1_xe = None
        if shutil.which("xelatex") and shutil.which("pdftoppm"):
            try:
                p1_xe = subprocess.run(["xelatex", "-interaction=nonstopmode", "eq_xe.tex"], cwd=tmpdir, capture_output=True)
            except OSError:
                p1_xe = None
        if p1_xe is not None and p1_xe.returncode == 0:
            try:
                subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile", "eq_xe.pdf", "eq_out"], cwd=tmpdir, capture_output=True)
            except OSError:
                pass
            src_png = os.path.join(tmpdir, "eq_out.png")
            if os.path.exists(src_png) and os.path.getsize(src_png) > 0:
                im = Image.open(src_png).convert("RGBA")
                datas = [(255, 255, 255, 0) if (p[0] > 240 and p[1] > 240 and p[2] > 240) else p for p in im.getdata()]
                im.putdata(datas)
                im.save(out_path)
                return out_path, fname

    return None, None

def format_math_html(formula_text, rel_root="../../"):
    """
    Returns HTML markup for a math formula with rendered PNG image and alongside LaTeX source.
    """
    clean_formula = clean_formula_string(formula_text)
    _, fname = render_math_to_png(clean_formula)
    esc_formula = html_mod.escape(clean_formula)

    if fname:
        img_src = f"{rel_root}assets/math/{fname}"
        return (
            f'<div class="math-block" style="text-align:center; background:#dadada; padding:8px 12px; margin:10px 0; border-left:3px solid #222; border-top:1px solid #777; border-right:1px solid #777; border-bottom:1px solid #777; break-inside:avoid;">'
            f'<img src="{img_src}" alt="{esc_formula}" class="math-img" style="max-width:100%; height:auto; display:inline-block; vertical-align:middle;" />'
            f'<div class="math-tex" style="display:none;">{esc_formula}</div>'
            f'</div>'
        )
    else:
        return (
            f'<div class="math-block" style="text-align:center; font-family:\'Linux Libertine O\', Georgia, serif; font-size:10.5pt; line-height:1.45; background:#dadada; padding:7px 12px; margin:8px 0; border-left:3px solid #222; border-top:1px solid #777; border-right:1px solid #777; border-bottom:1px solid #777; break-inside:avoid;">'
            f'<code>{esc_formula}</code>'
            f'</div>'
        )

def format_math_tex(formula_text):
    r"""
    Wraps math formula in LaTeX \safeformula so it never causes Overfull hbox in 3-column layout.
    """
    clean_formula = clean_formula_string(formula_text)
    return f"\\safeformula{{{clean_formula}}}"

SAFEFORMULA_LATEX_DEF = r"""\providecommand{\safeformula}[1]{%
  \begin{center}%
  \settowidth{\dimen0}{$\displaystyle #1$}%
  \ifdim\dimen0>\linewidth%
    \resizebox{\linewidth}{!}{$\displaystyle #1$}%
  \else%
    $\displaystyle #1$%
  \fi%
  \end{center}%
}"""

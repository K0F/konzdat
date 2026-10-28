#!/usr/bin/env python3
"""
SAMIZDAT XEROX DITHER ENGINE
Converts color/greyscale imagery into high-contrast 1-bit Floyd-Steinberg
and Bayer halftone dithered plates with authentic photocopier degradation.
"""

import sys
import os
from PIL import Image, ImageEnhance, ImageOps, ImageFilter

def dither_xerox(image_path, output_path, max_dim=800, contrast=2.4, brightness=1.1, method='floyd'):
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Source image not found: {image_path}")

    img = Image.open(image_path)
    
    # Correct orientation if EXIF present
    try:
        img = ImageOps.exif_transpose(img)
    except Exception:
        pass

    # Convert to grayscale
    img = img.convert('L')

    # Resize keeping aspect ratio
    img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)

    # Boost contrast for high-contrast Xerox burn
    img = ImageEnhance.Brightness(img).enhance(brightness)
    img = ImageEnhance.Contrast(img).enhance(contrast)

    # Optional slight unsharp mask to accentuate edge grain
    img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=180, threshold=3))

    # Apply 1-bit Floyd-Steinberg dither
    if method == 'floyd':
        dithered = img.convert('1', dither=Image.Dither.FLOYDSTEINBERG)
    else:
        dithered = img.convert('1', dither=Image.Dither.NONE)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    dithered.save(output_path, format='PNG')
    return output_path

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: dither.py <input_img> <output_png> [max_dim] [contrast]")
        sys.exit(1)
    
    inp = sys.argv[1]
    out = sys.argv[2]
    dim = int(sys.argv[3]) if len(sys.argv) > 3 else 800
    cnt = float(sys.argv[4]) if len(sys.argv) > 4 else 2.4
    dither_xerox(inp, out, max_dim=dim, contrast=cnt)
    print(f"Xerox plate generated: {out}")

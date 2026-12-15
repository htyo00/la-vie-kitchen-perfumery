#!/usr/bin/env python3
"""Write the perfume recipe entry to /output/entry.txt.

Fixed string, standard library only, no network, deterministic.
The recipe is 781 characters, inside the 800-character gate.
"""

import os

TEXT = """La Vie, Bottled in My Kitchen — 30 g inspired-by blend (20% fragrance)

Weigh fragrance oils named by note on a 0.01 g scale:
Top: blackcurrant 0.50 g, pear 0.80 g.
Heart: iris 0.80 g, jasmine 0.80 g, orange blossom 0.50 g.
Base: praline 1.00 g, vanilla 0.80 g, patchouli 0.20 g, tonka bean 0.60 g.
Perfumer's alcohol: 24.00 g. Total: 30.00 g.

Mix: 1) Base oils into a clean glass bottle; swirl. 2) Add heart, then top, swirling after each. 3) Add alcohol, cap, shake gently 30 seconds. 4) Macerate 14 days in a dark cupboard, shaking daily the first week, then leave it. 5) Sniff on paper: pear-blackcurrant first, iris-jasmine middle, praline-vanilla last. Still sharp? Rest another week.

Patch test first: dab a little inside your elbow, wait 24 hours, skip it if skin reacts."""


def main():
    if not TEXT.strip() or len(TEXT) > 800:
        raise ValueError("entry must be 1-800 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

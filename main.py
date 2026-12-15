#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt. Fixed string, stdlib only."""
import os
TEXT = "La Vie, From My Kitchen — 30 g inspired-by blend (20% fragrance)\n\nWeigh on a 0.01 g scale, fragrance oils named by note:\nTop: blackcurrant 0.50 g, pear 0.80 g.\nHeart: iris 0.80 g, jasmine 0.80 g, orange blossom 0.50 g.\nBase: praline 1.00 g, vanilla 0.80 g, patchouli 0.20 g, tonka bean 0.60 g.\nPerfumer's alcohol: 24.00 g. Total: 30.00 g.\n\nMix: 1) Base oils into a clean glass bottle, swirl. 2) Add heart, then top, swirling after each. 3) Add alcohol, cap, shake gently 30 seconds. 4) Macerate 14 days in a dark cupboard; shake daily the first week, then leave it. 5) Sniff on paper: pear-blackcurrant first, iris-jasmine middle, praline-vanilla last. Too sharp? Rest another week.\n\nPatch test first: dab a little on your inner elbow, wait 24 hours, skip it if skin reacts."
def main():
    assert TEXT.strip() and len(TEXT) <= 800
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()

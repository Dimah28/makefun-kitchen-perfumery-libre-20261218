"""Write the Libre-inspired kitchen perfume recipe to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a short simple original DIY perfume recipe
# inspired by Libre's public notes -- lavender, mandarin,
# blackcurrant, petitgrain, orange blossom, jasmine, musk, vanilla,
# cedar, ambergris; every amount in grams for one small bottle a
# beginner can measure; an original inspired-by blend, not the
# proprietary formula, with top, heart and base from those notes;
# short mixing and maceration steps for a kitchen table; one clear
# patch-test safety note. Totals exactly 30.0 g, every amount a
# multiple of 0.1 g for a kitchen scale, lavender in top and heart.
# 697 characters, inside the 800-character gate.
ENTRY = """Libre-inspired kitchen perfume, 30 g (original blend, not the proprietary formula; use fragrance oils)
Top: lavender 0.8 g, mandarin 0.7 g, blackcurrant 0.3 g, petitgrain 0.4 g. Heart: lavender 0.6 g, orange blossom 0.9 g, jasmine 0.6 g. Base: musk 0.7 g, vanilla 0.5 g, cedar 0.4 g, ambergris 0.1 g. Perfumer's alcohol 24.0 g.
1) On a 0.1 g kitchen scale, weigh base, then heart, then top into a clean glass bottle; swirl 30 seconds.
2) Add alcohol, cap, shake gently 1 minute.
3) Macerate 14 days in a dark cupboard, shaking daily the first week; rest 2 days, then pour into a spray bottle.
Patch test: dab one drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches."""


def main():
    # Gate: UTF-8 text of 1 to 800 characters, not only white space.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

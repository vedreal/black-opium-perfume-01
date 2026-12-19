#!/usr/bin/env python3
"""Kitchen Perfumery: beginner DIY perfume inspired by Black Opium notes.

Pure stdlib, deterministic. Validates the recipe arithmetic (gram totals,
fragrance percentage, kitchen-scale weighability, character gate) and
writes the final entry text to /output/entry.txt, falling back to
./entry.txt when /output is not writable.
"""

import os
import sys

# (grams, label) — carrier first, then fragrance materials.
# Public notes only: coffee, vanilla, jasmine, orange blossom, pear,
# pink pepper, patchouli, cedar.
CARRIER = (33.0, "perfumer's alcohol (or 190-proof ethanol)")
FRAGRANCE = [
    (1.8, "vanilla absolute/accord"),
    (1.4, "coffee absolute/CO2 extract"),
    (0.9, "jasmine sambac absolute"),
    (0.7, "orange blossom absolute (or neroli oil)"),
    (0.7, "pear accord"),
    (0.4, "pink pepper essential oil"),
    (0.6, "patchouli essential oil"),
    (0.5, "cedarwood essential oil"),
]

ENTRY = """Kitchen Perfumery: Inspired-by Black Opium (beginner, ~50 ml)
You need a 0.1 g kitchen scale, glass bottle, pipettes. Weigh into bottle:
33.0 g perfumer's alcohol (or 190-proof ethanol)
1.8 g vanilla absolute/accord
1.4 g coffee absolute/CO2 extract
0.9 g jasmine sambac absolute
0.7 g orange blossom absolute (or neroli oil)
0.7 g pear accord
0.4 g pink pepper essential oil
0.6 g patchouli essential oil
0.5 g cedarwood essential oil
Total 40.0 g; fragrance 7.0 g (17.5%). Coffee and vanilla lead, jasmine/orange blossom form the heart, pear/pink pepper sparkle on top, patchouli/cedar ground it.
Cap and shake gently 1 minute. Rest dark and cool 2 weeks, shaking daily first week; cure 2 more weeks for rounder scent. Decant/filter if cloudy.
Safety: flammable, keep from flame/heat. Patch-test inner elbow, wait 24 h; stop if irritation. Do not ingest; avoid eyes and broken skin. Check supplier/IFRA guidance for each material before use."""


def validate():
    fragrance_g = round(sum(g for g, _ in FRAGRANCE), 10)
    total_g = round(CARRIER[0] + fragrance_g, 10)
    pct = fragrance_g / total_g * 100
    assert fragrance_g == 7.0, fragrance_g
    assert total_g == 40.0, total_g
    assert abs(pct - 17.5) < 1e-9, pct
    # Every amount weighable on a 0.1 g kitchen scale, none micro.
    for grams, label in [CARRIER] + FRAGRANCE:
        assert grams >= 0.4, (label, grams)
        assert abs(grams * 10 - round(grams * 10)) < 1e-9, (label, grams)
        assert f"{grams:.1f} g {label}" in ENTRY, label
    # Character gate: 1..1000.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    return fragrance_g, total_g, pct


def scaled(factor):
    """Return the recipe scaled by factor (grams rounded to 0.1 g).

    A double batch (factor=2) is exact at 0.1 g resolution and keeps the
    same 17.5% fragrance load; a half batch would push pink pepper to
    0.2 g, which is why the 40.0 g base batch was chosen.
    """
    rows = [(round(g * factor, 1), label) for g, label in [CARRIER] + FRAGRANCE]
    if factor == 2:
        assert round(sum(g for g, _ in rows), 10) == 80.0
        assert round(sum(g for g, _ in rows[1:]), 10) == 14.0
    return rows


def main():
    fragrance_g, total_g, pct = validate()
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"\n[check] chars={len(ENTRY)} (gate 1-1000) "
          f"fragrance={fragrance_g:.1f}g total={total_g:.1f}g pct={pct:.1f}%")
    print(f"[check] wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

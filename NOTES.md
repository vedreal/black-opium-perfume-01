# Notes — Kitchen Perfumery: Inspired-by Black Opium

Gate: one text, 1–1000 chars. Target 900–980 for headroom.
Public notes only: black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli, cedar. No invented notes.

## Variants drafted

### A — 40.0 g batch, 17.5% fragrance (CHOSEN)
33.0 g perfumer's alcohol + 7.0 g fragrance:
vanilla 1.8, coffee 1.4, jasmine sambac 0.9, orange blossom 0.7,
pear accord 0.7, pink pepper 0.4, patchouli 0.6, cedarwood 0.5 (all g).
Every amount ≥0.4 g in 0.1 g steps: weighable on a kitchen scale.
≈50 ml finished (alcohol/oil densities), fits a standard 50 ml bottle.
Coffee+vanilla = 3.2/7.0 g (46% of concentrate) lead; white florals
1.6 g heart; pear+pink pepper 1.1 g top; patchouli+cedar 1.1 g base.

### B — 20.0 g batch, 20% fragrance
16.0 g alcohol + 4.0 g fragrance (vanilla 1.0, coffee 0.8, jasmine 0.5,
orange blossom 0.4, pear 0.4, pink pepper 0.2, patchouli 0.4, cedar 0.3).
Smaller/cheaper, but 0.2–0.3 g amounts are error-prone on a 0.1 g scale
(±50% relative error), and 20% is strong for a first try.

### C — kitchen tinctures (vanilla extract + coffee tincture + oils)
Cheap and kitchen-y, but grocery vanilla extract / coffee tincture are
mostly alcohol/water at unknown strength, so grams don't equal fragrance
load; scent would be weak and inconsistent, and it drifts from real
perfumery materials the criteria ask for.

## Scoring (5 = best, against judge criteria in order)

| Criterion | A | B | C |
|---|---|---|---|
| 1 Genuine beginner inspired-by recipe on the notes | 5 | 5 | 3 |
| 2 Grams/materials match public notes, real materials, no invented notes | 5 | 5 | 2 |
| 3 Sensible small batch, kitchen-scale weighable, plausible volume | 5 | 3 | 3 |
| 4 Safe steps, suitable alcohol, realistic maceration, patch test | 5 | 4 | 3 |
| 5 Plain clear wording, follow once without guessing | 5 | 4 | 3 |
| **Total** | **25** | **21** | **14** |

## Arithmetic check (verified in main.py)
- Fragrance: 1.8+1.4+0.9+0.7+0.7+0.4+0.6+0.5 = 7.0 g
- Total: 33.0 + 7.0 = 40.0 g; 7.0/40.0 = 17.5% fragrance concentrate
- All amounts are multiples of 0.1 g; minimum 0.4 g.
- Final text length checked by main.py (must be 1–1000 chars).

## Safety wording decisions
Perfumer's alcohol / 190-proof ethanol named; flammable warning;
patch test inner elbow, wait 24 h, stop if irritation; do not ingest;
avoid eyes/broken skin; check supplier/IFRA guidance per material —
no specific IFRA limits invented. Maceration: 2 weeks rest (shake daily
first week) + 2 weeks cure, dark and cool — realistic for absolutes.

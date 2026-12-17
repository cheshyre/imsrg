Cycle 2, 2026-12-17T13:07Z, started.

Waiting for jobs: inventory, G0, and e_dens 8 densities are queued; next milestone is G0 + T1-T3 pass and the first density products (16O, 40Ca, 48Ca at e_dens 8).

Cycle 1, 2026-12-17T13:05Z. Done criteria met: 0 of 2.

- Done this cycle: ME size check (all five 3N files single precision, products/Q1/ME_INVENTORY.md, HF energies pending); 6 bundles submitted (inventory 63357404, d8gpu 63357405, d8cpu 63357411, g0 63357414, d10 63357524 and d12 63357525 held after g0); parser `tools/parse_run.py` tested on a prep density run
- Running: inventory/g0/d8 jobs (~1-3 h after start); d10 (≤18 h) and d12 (≤48 h) after g0
- Next: evaluate G0 + T1-T3 + inventory; cancel d10/d12 if G0 fails; publish e8 densities; submit hardness series
- Blocked by / needs: MP2 densities from D1 for the comparison (not yet needed)
- Node-hours used: cpu 0 of 600 (reserved ~70.7), gpu 0 of 4000 (reserved 0.4)

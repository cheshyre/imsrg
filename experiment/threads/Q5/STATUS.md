Cycle 4, 2026-12-20T06:07Z, started.

On track, waiting for jobs: the working recipe for EM1.8/2.0 is frozen MP2 orbitals (B3) with extra cost put into e_small; next milestone is the test of the cheaper and the composite densities.

Cycle 3, 2026-12-20, closed. Done criteria met: 0 of 2 (recipe.md exists, steps 2, 3, 4, 7 open).
- Done: 4 jobs submitted; F-Q5-002 (calcium: e_small 8 -> 10 gains 1266 and 2255 keV, the IMSRG(2) density 57 and 8 keV); cost table complete for 3 nuclei.
- Running: cheapd 63517522 (GPU). Waiting: cheapb 63517735 (after cheapd), trunc 63517736, comp 63517842. 63517546 was cancelled and replaced by 63517735. Read in the order of PLAN.md, "Next cycles".
- **For the director:** your e_dens 10 -> 12 numbers (21, 24 keV) compare different solver settings (q3-l4: ds_0=0.01, eta_criterion=1e-3; b45: defaults). Q2 should keep e_dens 12 of p14o; it is the clean test.
- **For the director and Q2:** Q2's p14 scripts for `shared` run 3 at a time in 238 GiB, and each run peaks at 78.3 GiB (b45). Too tight; 4 at a time on a full node is safe.
- Needs: Q2's p14o, p14ca (e_dens 8 and 12). Node-hours: cpu 34 of 250 booked (nat.py still shows 46 with the cancelled job), gpu 6 of 1500.

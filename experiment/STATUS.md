# Status

Running: hour 37 of 240, 3 agent cycles active.

Written by the driver at 2026-12-19T02:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | idle | 13 | 2026-12-19T01:07Z ok | jobs | 9 / 0 / 28 | 55 of 600 | 77 of 4000 | MP2 natural orbitals capture nearly the same occupation as IMSRG(2) ones for EM1.8/2.0 and are much worse for NNLOsat: at e_small 6 and emax 10 the MP2 subspace |
| Q4 | idle | 12 | 2026-12-19T01:07Z ok | jobs | 38 / 2 / 47 | 238 of 500 | 0 of 1500 | Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5 for EM1.8/2.0, where frozen natural orbitals (B3) d |
| Q3 | running | 13 | 2026-12-19T01:07Z ok | at 2026-12-19t02:00z | 11 / 1 / 64 | 269 of 1300 | 0 of 500 | Open: whether IMSRG(2)-density orbitals (B4/B5) make the IMSRG(3)-N7 correction converge faster than MP2 orbitals is not decided, because no three-body truncati |
| D1 | running | 14 | 2026-12-19T02:07Z ok | jobs | 2 / 0 / 46 | 9 of 50 | 0 of 100 | Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 an |
| D2 | idle | 17 | 2026-12-19T01:07Z ok | jobs | 4 / 1 / 98 | 3 of 100 | 0 of 100 | Yes, for 16O: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts the three-body storage itself, and it gives the same IMSRG(3)-N7 energy |
| Q2 | running | 10 | 2026-12-19T01:07Z ok | asap | 20 / 0 / 28 | 60 of 400 | 12 of 2500 | Likely not in general: IMSRG(2)-density orbitals (B4, B5) bring the energy closer to the large-space result than B1 by 23 to 36% in 16O at e_small 8 and 10 (at  |
| Q5 | idle | 1 | 2026-12-19T02:07Z ok | at 2026-12-19t03:00z | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: for IMSRG(2) the cheapest recipe is so far B2 (MP2 density, HF reference, e_big 14) with a larger e_small, because the step from e_small 8 to 10 gains as  |
| director | idle | 3 | 2026-12-19T01:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Not in general so far: in 16O (EM1.8/2.0, e_big 12) the hybrid basis from the IMSRG(2) density has 34 to 36% less energy error than MP2 natural orbitals at e_sm |

Node-hours, all threads: CPU 634 of 3200, GPU 89 of 15000.
Agent cost estimate: 30 USD-equivalent today, 243 in total (client-side estimate, not a bill).

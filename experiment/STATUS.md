# Status

Agents are paused until 2026-12-20T03:07Z (usage limit); compute jobs continue.

Written by the driver at 2026-12-19T22:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | idle | 14 | 2026-12-19T07:07Z failed | jobs | 0 / 0 / 37 | 55 of 600 | 5 of 4000 | MP2 natural orbitals capture nearly the same occupation as IMSRG(2) ones for EM1.8/2.0 and are much worse for NNLOsat: at e_small 6 and emax 10 the MP2 subspace |
| Q4 | idle | 13 | 2026-12-19T10:07Z failed | jobs | 0 / 0 / 87 | 126 of 500 | 0 of 1500 | Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5 for EM1.8/2.0, where frozen natural orbitals (B3) d |
| Q3 | idle | 14 | 2026-12-19T22:07Z failed | jobs | 0 / 6 / 74 | 414 of 1300 | 0 of 500 | Open: whether IMSRG(2)-density orbitals (B4/B5) make the IMSRG(3)-N7 correction converge faster than MP2 orbitals is not decided, because no three-body truncati |
| D1 | idle | 14 | 2026-12-19T03:07Z ok | jobs | 0 / 0 / 48 | 8 of 50 | 0 of 100 | Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 an |
| D2 | idle | 19 | 2026-12-19T05:07Z ok | done | 0 / 0 / 103 | 3 of 100 | 0 of 100 | Yes: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts the three-body storage itself, and it gives the same IMSRG(3)-N7 energy (1e-9 Me |
| Q2 | idle | 11 | 2026-12-19T05:07Z failed | jobs | 15 / 0 / 34 | 64 of 400 | 7 of 2500 | Likely not for soft interactions, open for NNLOsat: for 16O EM1.8/2.0 the lower energy error of the IMSRG(2)-density bases (B5 against B1: 34 to 36% at e_big 12 |
| Q5 | idle | 2 | 2026-12-19T04:07Z ok | at 2026-12-19t06:15z | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: for IMSRG(2) the cheapest recipe is so far B2 (MP2 density, HF reference, e_big 14) with a larger e_small, because the step from e_small 8 to 10 gains as  |
| director | idle | 4 | 2026-12-19T15:07Z failed | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Not in general so far: in 16O (EM1.8/2.0, e_big 12) the hybrid basis from the IMSRG(2) density has 34 to 36% less energy error than MP2 natural orbitals at e_sm |

Node-hours, all threads: CPU 668 of 3200, GPU 12 of 15000.
Agent cost estimate: 41 USD-equivalent today, 253 in total (client-side estimate, not a bill).

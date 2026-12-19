# Status

Running: hour 35 of 240, 6 agent cycles active.

Written by the driver at 2026-12-19T00:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | running | 13 | 2026-12-18T09:07Z ok | jobs | 3 / 0 / 28 | 54 of 600 | 32 of 4000 | MP2 natural orbitals capture nearly the same occupation as IMSRG(2) ones for EM1.8/2.0 and are much worse for NNLOsat: at e_small 6 and emax 10 the MP2 subspace |
| Q4 | running | 12 | 2026-12-18T18:07Z ok | jobs | 28 / 0 / 47 | 208 of 500 | 0 of 1500 | Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5 for EM1.8/2.0, where frozen natural orbitals (B3) d |
| Q3 | running | 12 | 2026-12-18T10:07Z ok | jobs | 11 / 1 / 64 | 269 of 1300 | 0 of 500 | Open: whether IMSRG(2)-density orbitals (B4/B5) make the IMSRG(3)-N7 correction converge faster than MP2 orbitals is not decided, because no three-body truncati |
| D1 | idle | 12 | 2026-12-19T00:07Z ok | jobs | 4 / 0 / 44 | 9 of 50 | 0 of 100 | Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 an |
| D2 | running | 17 | 2026-12-18T20:07Z ok | jobs | 5 / 0 / 98 | 3 of 100 | 0 of 100 | Yes, for 16O: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts the three-body storage itself, and it gives the same IMSRG(3)-N7 energy |
| Q2 | running | 9 | 2026-12-18T10:07Z ok | jobs | 5 / 0 / 27 | 13 of 400 | 12 of 2500 | Likely not for EM1.8/2.0 in calcium at e_big 10: B4 and B5 change the energy error by less than 10% against B1, and reduce the charge-radius error by 22 to 40%  |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | running | 3 | 2026-12-18T11:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | So far orbitals from the IMSRG(2) density do not improve truncated energies by more than 10% over MP2 natural orbitals in the checked cases (40Ca and 48Ca, EM1. |

Node-hours, all threads: CPU 556 of 3200, GPU 44 of 15000.
Agent cost estimate: 3 USD-equivalent today, 216 in total (client-side estimate, not a bill).

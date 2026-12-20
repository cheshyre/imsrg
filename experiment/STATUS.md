# Status

Running: hour 76 of 240, 2 agent cycles active.

Written by the driver at 2026-12-20T17:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | idle | 16 | 2026-12-20T15:07Z ok | at 2026-12-21t03:30z | 0 / 5 / 37 | 279 of 600 | 5 of 4000 | MP2 natural orbitals capture nearly the same occupation as IMSRG(2) ones for EM1.8/2.0 and are much worse for NNLOsat: at e_small 6 and emax 10 the MP2 subspace |
| Q4 | idle | 15 | 2026-12-20T08:07Z ok | done | 0 / 0 / 88 | 127 of 500 | 0 of 1500 | Likely: with MP2 densities, carry frozen natural orbitals (B3, occupation ordering, e_big 14, or 16 for neutron skins, density in the full e_big space) into Q3  |
| Q3 | running | 20 | 2026-12-20T14:07Z ok | jobs | 0 / 10 / 79 | 593 of 1300 | 0 of 500 | Likely no, for 16O with EM1.8/2.0: with orbitals from the IMSRG(2) density (B4/B5) the IMSRG(3)-N7 correction does not converge faster in e_small than with MP2  |
| D1 | idle | 15 | 2026-12-20T05:07Z ok | done | 0 / 0 / 48 | 8 of 50 | 0 of 100 | Yes for (a), (b), (c), (d), established: the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly a |
| D2 | idle | 20 | 2026-12-20T06:07Z ok | done | 0 / 0 / 103 | 3 of 100 | 0 of 100 | Yes: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts the three-body storage itself, and it gives the same IMSRG(3)-N7 energy (1e-9 Me |
| Q2 | idle | 17 | 2026-12-20T15:07Z ok | jobs | 2 / 2 / 64 | 56 of 400 | 7 of 2500 | For EM1.8/2.0 no useful gain; for NNLOsat a gain in energy and none in radius, so the charter's 30% cut in both energy and charge radius is not met in any usefu |
| Q5 | running | 8 | 2026-12-20T17:07Z ok | jobs | 0 / 4 / 6 | 60 of 250 | 3 of 1500 | Likely, for EM1.8/2.0: one pass with frozen natural orbitals from the MP2 density (B3) at e_big 14, and extra cost goes into e_small, at 0.24 / 0.29 / 0.30 CPU  |
| director | idle | 5 | 2026-12-20T06:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | For EM1.8/2.0 the IMSRG(2) density does not give a better truncated basis than the MP2 density: in equal spaces the truncation error 8 -> 6 changes by at most 2 |

Node-hours, all threads: CPU 1125 of 3200, GPU 15 of 15000.
Agent cost estimate: 78 USD-equivalent today, 332 in total (client-side estimate, not a bill).

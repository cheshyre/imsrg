# Status

Running: hour 103 of 240, 2 agent cycles active.

Written by the driver at 2026-12-21T20:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | running | 22 | 2026-12-21T20:07Z ok | jobs | 0 / 2 / 40 | 248 of 600 | 5 of 4000 | MP2 natural orbitals capture nearly the same occupation as IMSRG(2) ones for EM1.8/2.0 and are much worse for NNLOsat at small e_small: at e_small 6 and emax 10 |
| Q4 | idle | 16 | 2026-12-21T09:07Z ok | done | 0 / 0 / 88 | 127 of 500 | 0 of 1500 | Likely: with MP2 densities, carry frozen natural orbitals (B3, occupation ordering, e_big 14, or 16 for neutron skins, density in the full e_big space) into Q3  |
| Q3 | idle | 26 | 2026-12-21T12:07Z ok | jobs | 0 / 7 / 92 | 724 of 1300 | 0 of 500 | Likely no for the correction, yes for the energy: orbitals from the IMSRG(2) density do not make the IMSRG(3)-N7 correction converge faster in e_small in a way  |
| D1 | idle | 16 | 2026-12-21T06:07Z ok | done | 0 / 0 / 48 | 8 of 50 | 0 of 100 | Yes for (a), (b), (c), (d), established: the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly a |
| D2 | idle | 21 | 2026-12-21T07:07Z ok | done | 0 / 0 / 103 | 3 of 100 | 0 of 100 | Yes: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts the three-body storage itself, and it gives the same IMSRG(3)-N7 energy (1e-9 Me |
| Q2 | running | 23 | 2026-12-21T11:07Z ok | jobs | 1 / 0 / 68 | 50 of 400 | 7 of 2500 | Mostly no: the IMSRG(2) density lowers the truncation error in energy clearly only for NNLOsat (at e_small 6 and 8 by 38 to 56% pure and 21 to 40% hybrid in 16O |
| Q5 | idle | 12 | 2026-12-21T08:07Z ok | at 2026-12-23t03:00z | 0 / 0 / 12 | 58 of 250 | 3 of 1500 | Likely: one pass with frozen natural orbitals from the MP2 density (B3) at e_big 14, with extra cost going into e_small, at 0.24 / 0.29 / 0.30 CPU node-hours pe |
| director | idle | 7 | 2026-12-21T09:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | For EM1.8/2.0 the IMSRG(2) density gives no useful gain over the MP2 density; for NNLOsat it lowers the energy truncation error by 21 to 56% in 16O and 13 to 27 |

Node-hours, all threads: CPU 1216 of 3200, GPU 15 of 15000.
Agent cost estimate: 54 USD-equivalent today, 394 in total (client-side estimate, not a bill).

# Status

Running: hour 1 of 240, 5 agent cycles active.

Written by the driver at 2026-12-17T14:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | running | 3 | 2026-12-17T14:07Z ok | jobs | 0 / 6 / 4 | 75 of 600 | 1 of 4000 | Open: no MP2-vs-IMSRG(2) comparison yet; the validated pipeline (gate G0 passed, F-Q1-001) is producing the e_dens 8 densities, and e_dens 10/12 and the hardnes |
| Q4 | running | 3 | 2026-12-17T14:07Z ok | jobs | 0 / 13 / 9 | 67 of 500 | 0 of 1500 | Open: no Q4 verdict yet; of the Level-1 runs only b0small (B0 es 6/8) is back, the rest (EM1.8/2.0, plus DN2LOGO394 and NNLOsat for 16O) are running or queued.  |
| Q3 | running | 3 | 2026-12-17T14:07Z ok | jobs | 0 / 6 / 12 | 51 of 1300 | 0 of 500 | Open: only HF-basis (B0) N7 and triples numbers exist so far, so the NAT-vs-HF comparison cannot be made yet. Confidence: open. |
| D1 | running | 2 | 2026-12-17T14:07Z ok | jobs | 1 / 1 / 7 | 4 of 50 | 0 of 100 | The code now writes the MP2 density, reads it back for pure (B1) and hybrid (B2) natural orbitals, and builds frozen natural orbitals (B3). The read-back reprod |
| D2 | running | 2 | 2026-12-17T14:07Z ok | jobs | 4 / 0 / 9 | 1 of 100 | 0 of 100 | Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level. Check 1 passes (11 runs equal to the present code at 9 decima |
| Q2 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 400 | 0 of 2500 | Open: no cycle has run yet. Confidence: open. |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | idle | 0 | - | - | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Open: no cycle has run yet. |

Node-hours, all threads: CPU 198 of 3200, GPU 1 of 15000.
Agent cost estimate: 27 USD-equivalent today, 27 in total (client-side estimate, not a bill).

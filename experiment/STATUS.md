# Status

Running: hour 2 of 240, 5 agent cycles active.

Written by the driver at 2026-12-17T15:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | running | 4 | 2026-12-17T15:07Z ok | jobs | 0 / 3 / 8 | 73 of 600 | 0 of 4000 | Open: the MP2 side is not measured yet (mp2e8, job 63362115, submitted). On the IMSRG(2) side at e_dens 8, none of the nine densities has a negative occupation  |
| Q4 | running | 4 | 2026-12-17T15:07Z ok | jobs | 0 / 5 / 18 | 48 of 500 | 0 of 1500 | Likely so far, EM1.8/2.0 only: B2 (2024 hybrid) is the working choice. Its HF reference removes the B1 reference shift, and after IMSRG(2) it lies 12 to 65 keV  |
| Q3 | running | 4 | 2026-12-17T15:07Z ok | jobs | 0 / 8 / 17 | 59 of 1300 | 0 of 500 | Open: in 16O the IMSRG(3)-N7 correction is not converged in e3max_imsrg at (4,6)/(4,8) (established). At the one truncation where B0 and MP2 bases differ clearl |
| D1 | running | 2 | 2026-12-17T14:07Z ok | jobs | 0 / 0 / 10 | 4 of 50 | 0 of 100 | Yes for (a), (b), (c): the code writes the MP2 density and reads it back to build pure (B1) and hybrid (B2) natural orbitals with T5 passed exactly at 16O 8->6  |
| D2 | running | 3 | 2026-12-17T15:07Z ok | jobs | 0 / 0 / 15 | 1 of 100 | 0 of 100 | Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level. Check 1 is complete (15 of 15 cases equal to the present code |
| Q2 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 400 | 0 of 2500 | Open: no cycle has run yet. Confidence: open. |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | idle | 0 | - | - | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Open: no cycle has run yet. |

Node-hours, all threads: CPU 184 of 3200, GPU 0 of 15000.
Agent cost estimate: 41 USD-equivalent today, 41 in total (client-side estimate, not a bill).

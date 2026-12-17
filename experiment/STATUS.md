# Status

Agents are paused until 2026-12-17T17:07Z (usage limit); compute jobs continue.

Written by the driver at 2026-12-17T16:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | idle | 4 | 2026-12-17T16:07Z failed | jobs | 0 / 2 / 10 | 72 of 600 | 0 of 4000 | Open: the MP2 side is not measured yet (mp2e8, job 63362115, submitted). On the IMSRG(2) side at e_dens 8, none of the nine densities has a negative occupation  |
| Q4 | idle | 4 | 2026-12-17T16:07Z ok | jobs | 0 / 2 / 25 | 42 of 500 | 0 of 1500 | Likely, EM1.8/2.0 only: carry B2 (2024 hybrid HF+NAT, occupation ordering) into Q3 and Q5. It converges like B1 (within 65 keV, the same 16O hw spread), keeps t |
| Q3 | idle | 4 | 2026-12-17T16:07Z ok | jobs | 0 / 12 / 27 | 151 of 1300 | 0 of 500 | Open: in 16O the IMSRG(3)-N7 correction is still not converged in e3max_imsrg (B0 e4 E6..E12: +0.84/+0.51/-0.02/-0.12 MeV; established), so B0 and MP2 bases can |
| D1 | idle | 2 | 2026-12-17T16:07Z ok | jobs | 0 / 0 / 12 | 4 of 50 | 0 of 100 | Yes for (a), (b), (c): the code writes the MP2 density and reads it back to build pure (B1) and hybrid (B2) natural orbitals with T5 passed exactly at 16O 8->6  |
| D2 | idle | 3 | 2026-12-17T16:07Z ok | jobs | 0 / 0 / 18 | 1 of 100 | 0 of 100 | Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level. Check 1 is complete (15 of 15 cases equal to the present code |
| Q2 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 400 | 0 of 2500 | Open: no cycle has run yet. Confidence: open. |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | idle | 0 | - | - | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Open: no cycle has run yet. |

Node-hours, all threads: CPU 270 of 3200, GPU 0 of 15000.
Agent cost estimate: 55 USD-equivalent today, 55 in total (client-side estimate, not a bill).

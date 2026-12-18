# Status

Running: hour 13 of 240, 3 agent cycles active.

Written by the driver at 2026-12-18T02:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | running | 9 | 2026-12-18T02:07Z ok | jobs | 3 / 4 / 21 | 72 of 600 | 6 of 4000 | MP2 natural orbitals select nearly the same subspace as IMSRG(2) ones for EM1.8/2.0 and fail for NNLOsat: at e_small 6 the MP2 subspace misses 1.1e-4 (16O) and  |
| Q4 | idle | 5 | 2026-12-17T22:07Z ok | jobs | 5 / 0 / 27 | 46 of 500 | 0 of 1500 | Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5. For EM1.8/2.0 it converges like B1 and keeps the H |
| Q3 | idle | 6 | 2026-12-18T01:07Z ok | jobs | 7 / 8 / 38 | 248 of 1300 | 0 of 500 | Open: in 16O at the full emax_3body_imsrg=4 three-body space (4,12) the IMSRG(3)-N7 correction changes by at most 0.016 MeV per +2 in e_small in B2 (MP2 orbital |
| D1 | idle | 5 | 2026-12-18T00:07Z ok | jobs | 5 / 0 / 14 | 6 of 50 | 0 of 100 | Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 an |
| D2 | running | 9 | 2026-12-18T02:07Z ok | jobs | 6 / 0 / 30 | 7 of 100 | 0 of 100 | Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level and memory follows the kept states; check 1 is complete, check |
| Q2 | running | 3 | 2026-12-18T00:07Z ok | jobs | 7 / 0 / 2 | 13 of 400 | 0 of 2500 | Open: no B4/B5 energy or radius has been measured by Q2 yet; pilot sets at e_big 8 (6 systems) and e_big 10 (16O, 40Ca, 48Ca) are queued, and T4 waits for a reb |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | idle | 1 | 2026-12-17T21:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Open: no cycle has run yet. |

Node-hours, all threads: CPU 391 of 3200, GPU 6 of 15000.
Agent cost estimate: 21 USD-equivalent today, 109 in total (client-side estimate, not a bill).

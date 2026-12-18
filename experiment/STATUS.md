# Status

Running: hour 14 of 240, 4 agent cycles active.

Written by the driver at 2026-12-18T03:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | running | 10 | 2026-12-18T03:07Z ok | jobs | 5 / 4 / 22 | 69 of 600 | 33 of 4000 | MP2 natural orbitals select nearly the same subspace as IMSRG(2) ones for EM1.8/2.0 and fail for NNLOsat: at e_small 6 the MP2 subspace misses 1.1e-4 (16O) and  |
| Q4 | idle | 5 | 2026-12-17T22:07Z ok | jobs | 1 / 4 / 27 | 46 of 500 | 0 of 1500 | Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5. For EM1.8/2.0 it converges like B1 and keeps the H |
| Q3 | running | 7 | 2026-12-18T01:07Z ok | jobs | 7 / 7 / 39 | 241 of 1300 | 0 of 500 | Open: in 16O at the full emax_3body_imsrg=4 three-body space (4,12) the IMSRG(3)-N7 correction changes by at most 0.016 MeV per +2 in e_small in B2 (MP2 orbital |
| D1 | idle | 5 | 2026-12-18T00:07Z ok | jobs | 5 / 0 / 14 | 6 of 50 | 0 of 100 | Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 an |
| D2 | running | 10 | 2026-12-18T03:07Z ok | jobs | 8 / 0 / 32 | 8 of 100 | 0 of 100 | Partly: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts three-body storage itself, and memory follows the kept states. Checks 1 (no c |
| Q2 | running | 4 | 2026-12-18T03:07Z ok | jobs | 11 / 0 / 7 | 18 of 400 | 0 of 2500 | Open: no B4/B5 energy or radius has been measured by Q2 yet; sets at e_big 8 and 10 are queued, and the perturbative-limit test T4 waits for a rebuild (a2e0edd) |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | idle | 1 | 2026-12-17T21:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Open: no cycle has run yet. |

Node-hours, all threads: CPU 388 of 3200, GPU 33 of 15000.
Agent cost estimate: 33 USD-equivalent today, 122 in total (client-side estimate, not a bill).

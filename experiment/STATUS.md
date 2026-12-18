# Status

Agents are paused until 2026-12-18T07:07Z (usage limit); compute jobs continue.

Written by the driver at 2026-12-18T06:07Z. No model wrote this file.

| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |
|---|---|---|---|---|---|---|---|---|
| Q1 | idle | 11 | 2026-12-18T06:07Z failed | jobs | 5 / 1 / 25 | 69 of 600 | 32 of 4000 | MP2 natural orbitals select nearly the same subspace as IMSRG(2) ones for EM1.8/2.0 and fail for NNLOsat: at e_small 6 the MP2 subspace misses 1.1e-4 (16O) and  |
| Q4 | idle | 7 | 2026-12-18T06:07Z failed | jobs | 10 / 0 / 32 | 60 of 500 | 0 of 1500 | Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5 for EM1.8/2.0, where frozen natural orbitals (B3) a |
| Q3 | idle | 9 | 2026-12-18T06:07Z failed | jobs | 16 / 3 / 45 | 316 of 1300 | 0 of 500 | Open: no comparison at a converged three-body truncation exists yet (in B2 at e_small 6 the 16O IMSRG(3)-N7 correction still moves by -0.54 MeV from (6,9) to (6 |
| D1 | idle | 5 | 2026-12-18T00:07Z ok | jobs | 1 / 1 / 17 | 5 of 50 | 0 of 100 | Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 an |
| D2 | idle | 11 | 2026-12-18T06:07Z failed | jobs | 25 / 2 / 62 | 4 of 100 | 0 of 100 | Yes for the cases read so far: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts three-body storage itself, memory follows the kept sta |
| Q2 | idle | 6 | 2026-12-18T06:07Z failed | jobs | 14 / 0 / 9 | 22 of 400 | 12 of 2500 | Open: no B4/B5 energy or radius has been measured by Q2 yet; sets at e_big 8 and 10 (and B1/B2 at e_big 12) are still queued in cycle 5. The perturbative-limit  |
| Q5 | waiting for inputs | 0 | - | - | 0 / 0 / 0 | 0 of 250 | 0 of 1500 | Open: no cycle has run yet. Confidence: open. |
| director | idle | 1 | 2026-12-17T21:07Z ok | asap | 0 / 0 / 0 | 0 of 0 | 0 of 0 | Open: no cycle has run yet. |

Node-hours, all threads: CPU 476 of 3200, GPU 44 of 15000.
Agent cost estimate: 64 USD-equivalent today, 152 in total (client-side estimate, not a bill).

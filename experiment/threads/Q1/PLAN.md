# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 16: EM1.8/2.0 is complete for 16O and 40Ca up to emax 12 and e_small 10 (F-Q1-010, F-Q1-011), the angles exist in the code's order (F-Q1-012), and the MP2 side at other hw is in (F-Q1-009). Open: e_small 10 for the hard interactions, which needs the CPU reruns hard12cpu, hard12cpuO, and hard12cpuCa (the GPU runs were killed for memory). All eight run since 2026-12-20T05:17-05:34Z, their flows have converged, and they are in the density step; expected ends (derived): 16O 12-21T01Z to 03Z, 40Ca 12-21T17Z to 22Z. Their MP2 partners (mp2e12, mp2e12h) are done and checked.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, HF basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | holds at e8 and e10 (F-Q1-004, F-Q1-006) |
| H2 | The difference grows with interaction hardness | 16O and 40Ca, five interactions, e8 and e10 | subspace loss rises along the series | integrated depletion: opposite (F-Q1-004); subspace loss: rises EM1820 -> EM2020 -> EM2220 -> NNLOsat in 16O and 40Ca at e8 and e10 at e_small 6; in 40Ca at e_small 4 it falls inside the EM family (F-Q1-007, F-Q1-008) |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | none or below 1e-3 | holds at e8 and e10 (none at all); open at e12 |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ little at large e_small, more at small | occupation loss and principal angles | loss falls as e_small grows | holds at e10 from e_small 6 to 8 in 9 of 11 cases; NNLOsat 1.0e-2 -> 1.0e-3 (16O), 4.8e-2 -> 9.6e-3 (40Ca) (F-Q1-008) |

## Next cycles

1. As soon as a run (not the whole job) of hard12cpu, hard12cpuO, or hard12cpuCa has rc 0, 16O NNLOsat first: card Q1-14-A (check and publish), then Q1-14-B (loss and angles at e_small 4 to 10). Both cards take every finished run that has no row yet.
2. Expected: the NNLOsat loss keeps falling, below 1e-3 (16O) and 1e-2 (40Ca) at e_small 10, and the order of the interactions at e_small 6 stays as at emax 10. One finding for all emax 12 pairs (F-Q1-013), checked once.
3. Then the final ANSWER.md, checked as a whole, and `done`. The charter needs e_small 10 for the series EM1820, EM2020, EM2220, NNLOsat in 16O. If the CPU runs are not finished by hour 120 (2026-12-22T13Z), close without them and say so (director, cycle 5; decision 95).

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| inventory | 16O HF E with/without 3N, 5 interactions | ≤10 | cpu-16x8 | ≤0.7 cpu | done |
| g0 | gate G0 + T1-T3 at e6 | 4 | cpu-4x32 | ≤1.25 cpu | done, G0 pass |
| d8gpu | B0 densities e8, 3 nuclei + GPU check e6 | 4 | gpu-shared-4x4 | ≤0.4 gpu | done, published |
| d8cpu | B2 densities 14->8, 3 nuclei + B1 16O | 4 | cpu-4x32 | ≤2.75 cpu | done, published |
| d10 | e_dens 10, 16O/40Ca/48Ca, B0/B2 | 6 | cpu-8x16 | 18 cpu | done, all rc 0, published |
| d12 | e_dens 12, 16O + 40Ca, B0 | 2 | cpu-2x64 | 48 cpu | done, both rc 0, published (Q1-12-C, Q1-13-A) |
| hard8 | hardness series 16O and 40Ca e8, B0 (GPU) / B2 (CPU), 4 interactions | 16 | 2x gpu-shared-4x4 + 2x cpu-4x32 | 0.75 gpu + 5.5 cpu | done; 16O published, 40Ca in Q1-6-A |
| mp2e8 | MP2 density, HF basis emax 8 (D1 build e0f6d48), 3 nuclei EM1820 + 16O/40Ca x 4 interactions | 11 | cpu-16x8 | 1.5 cpu | done, checked (Q1-4-C) |
| mp2e10 | MP2 density e10 (3 nuclei) + 16O e12, emax_imsrg 6 | 4 | cpu-4x32 | 3 cpu | done (63365516), check Q1-6-C |
| b0e8sb | B0 e8 again with build e0f6d48 (same as MP2) | 11 | cpu-16x8 | ≤4 cpu | done; all 11 equal to gpu2 (Q1-9-B, Q1-10-A) |
| hard10gpu | B0 e10, 16O x 5 interactions + 40Ca DN2LOGO394 | 6 | gpu-shared-1x16 | ≤18 gpu | 16O x5 done, published (EM1820 = check only); Ca40 done, published |
| mp2e10h | MP2 e10, 16O/40Ca x 4 hard interactions | 8 | cpu-8x16 | 1.5 cpu | done, rc 0 (Q1-8-D) |
| hw8gpu | B0 e8, 16O, 5 interactions at hw 12, 20 (NNLOsat 12, 14) | 10 | gpu-shared-4x4 | 1.1 gpu | done, published (Q1-9-A) |
| mp2hw8 | MP2 partners of hw8gpu | 10 | cpu-16x8 | 1.5 cpu | done (Q1-10-B) |
| hard10gpuCa | B0 e10, 40Ca EM2020, EM2220, NNLOsat | 3 | gpu-shared-1x16 | 3 gpu | done, published (Q1-11-A, Q1-12-A) |
| mp2e12 | MP2 e12: 40Ca EM1820 (partner of d12), 16O EM2220, 16O and 40Ca NNLOsat (occupations only) | 4 | cpu-4x32 | 1 cpu | done (Q1-11-C) |
| hard12gpu | B0 e12: 16O EM2220, 16O NNLOsat, 40Ca NNLOsat | 3 | gpu-shared-1x16 | 27 gpu booked | FAILED: killed for memory, replaced by hard12cpu* |
| hard12gpu2 | B0 e12: 16O EM2020, DN2LOGO394; 40Ca EM2020, EM2220, DN2LOGO394 | 5 | gpu-shared-1x16 | 45 gpu booked | FAILED: killed for memory, replaced by hard12cpu* |
| mp2e12h | MP2 e12 partners of hard12gpu2 | 5 | cpu-6x21 | 1.25 cpu booked | done, checked (Q1-15-A) |
| hard12cpu | B0 e12: 16O EM2220 + 40Ca EM2020; 16O NNLOsat + 40Ca EM2220; 16O + 40Ca DN2LOGO394 | 6 | cpu-2x64, 48 h | 144 cpu booked | running, flows converged (63517544, 547, 548) |
| hard12cpuO | B0 e12: 16O EM2020 | 1 | cpu-1x128, 32 h | 32 cpu booked | running, flows converged (63517550) |
| hard12cpuCa | B0 e12: 40Ca NNLOsat | 1 | cpu-1x128, 48 h | 48 cpu booked | running, flows converged (63517552) |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

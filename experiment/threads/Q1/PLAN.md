# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 10: 44 IMSRG(2) products (33 e8, of which ten 16O at other hw; 11 e10). The same-build repeat of all 11 emax 8 densities agrees with the published ones (Q1-10-A), so the sign and build question is closed. Open: the MP2 side at other hw (mp2hw8), the 40Ca hardness series at e10 (hard10gpuCa), e_small 10 (d12, hard12gpu, mp2e12).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, HF basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | holds at e8 and e10 (F-Q1-004, F-Q1-006) |
| H2 | The difference grows with interaction hardness | 16O and 40Ca, five interactions, e8 and e10 | subspace loss rises along the series | integrated depletion: opposite (F-Q1-004); subspace loss: rises EM1820 -> EM2020 -> EM2220 -> NNLOsat in 16O at e8 and e10 at e_small 6 (F-Q1-007, F-Q1-008) |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | none or below 1e-3 | holds at e8 and e10 (none at all); open at e12 |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ little at large e_small, more at small | occupation loss and principal angles | loss falls as e_small grows | holds for EM1820 in 40Ca and 48Ca; not for 16O NNLOsat at e10 with the signed order, where the loss stays at 2.0e-2 to 2.5e-2; with the absolute order it falls to 1.0e-3 (F-Q1-008) |

## Next cycles

Each task card below is written; dispatch it when its job set has ended.

1. hard10gpuCa: Q1-11-A (check, publish) and Q1-11-B (occupations, loss in both orders). Expected: the 40Ca NNLOsat loss at e_small 6 stays the largest of the 40Ca series, and the ordering matters more than at emax 8, because the lowest MP2 occupation grows from -2.8e-3 to -1.1e-2. Then update F-Q1-008 and have it checked.
2. mp2hw8: Q1-10-B (loss at hw 12, 20; NNLOsat 12, 14). Then update F-Q1-009.
3. mp2e12: Q1-11-C (negative MP2 occupations at emax 8, 10, 12).
4. d12 (limit at about 2026-12-19T13:14Z) and hard12gpu: products; loss at e_small 4 to 10 for 16O (EM1820, EM2220, NNLOsat) and 40Ca (EM1820, NNLOsat). This completes the charter's e_small list.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| inventory | 16O HF E with/without 3N, 5 interactions | ≤10 | cpu-16x8 | ≤0.7 cpu | done |
| g0 | gate G0 + T1-T3 at e6 | 4 | cpu-4x32 | ≤1.25 cpu | done, G0 pass |
| d8gpu | B0 densities e8, 3 nuclei + GPU check e6 | 4 | gpu-shared-4x4 | ≤0.4 gpu | done, published |
| d8cpu | B2 densities 14->8, 3 nuclei + B1 16O | 4 | cpu-4x32 | ≤2.75 cpu | done, published |
| d10 | e_dens 10, 16O/40Ca/48Ca, B0/B2 | 6 | cpu-8x16 | 18 cpu | done, all rc 0, published |
| d12 | e_dens 12, 16O + 40Ca, B0 | 2 | cpu-2x64 | 48 cpu | running |
| hard8 | hardness series 16O and 40Ca e8, B0 (GPU) / B2 (CPU), 4 interactions | 16 | 2x gpu-shared-4x4 + 2x cpu-4x32 | 0.75 gpu + 5.5 cpu | done; 16O published, 40Ca in Q1-6-A |
| mp2e8 | MP2 density, HF basis emax 8 (D1 build e0f6d48), 3 nuclei EM1820 + 16O/40Ca x 4 interactions | 11 | cpu-16x8 | 1.5 cpu | done, checked (Q1-4-C) |
| mp2e10 | MP2 density e10 (3 nuclei) + 16O e12, emax_imsrg 6 | 4 | cpu-4x32 | 3 cpu | done (63365516), check Q1-6-C |
| b0e8sb | B0 e8 again with build e0f6d48 (same as MP2) | 11 | cpu-16x8 | ≤4 cpu | done; all 11 equal to gpu2 (Q1-9-B, Q1-10-A) |
| hard10gpu | B0 e10, 16O x 5 interactions + 40Ca DN2LOGO394 | 6 | gpu-shared-1x16 | ≤18 gpu | 16O x5 done, published (EM1820 = check only); Ca40 done, published |
| mp2e10h | MP2 e10, 16O/40Ca x 4 hard interactions | 8 | cpu-8x16 | 1.5 cpu | done, rc 0 (Q1-8-D) |
| hw8gpu | B0 e8, 16O, 5 interactions at hw 12, 20 (NNLOsat 12, 14) | 10 | gpu-shared-4x4 | 1.1 gpu | done, published (Q1-9-A) |
| mp2hw8 | MP2 partners of hw8gpu | 10 | cpu-16x8 | 1.5 cpu | submitted cycle 8 |
| hard10gpuCa | B0 e10, 40Ca EM2020, EM2220, NNLOsat | 3 | gpu-shared-1x16 | 3 gpu | running |
| mp2e12 | MP2 e12: 40Ca EM1820 (partner of d12), 16O EM2220, 16O and 40Ca NNLOsat (occupations only) | 4 | cpu-4x32 | 1 cpu | submitted cycle 8 (63392030) |
| hard12gpu | B0 e12: 16O EM2220, 16O NNLOsat, 40Ca NNLOsat | 3 | gpu-shared-1x16 | 27 gpu booked | submitted cycle 9 |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

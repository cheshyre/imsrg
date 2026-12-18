# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 8: 34 IMSRG(2) products (23 e8, 11 e10). Subspace loss and angles measured at e8 (e_small 4, 6; 11 pairs) and e10 (e_small 4, 6, 8; 8 pairs): F-Q1-007, F-Q1-008. Open: the direct sign test (b0e8sb), 40Ca hardness at e10 (hard10gpuCa), hw dependence (hw8gpu, mp2hw8), e_small 10 (needs d12).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, HF basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | holds at e8 and e10 (F-Q1-004, F-Q1-006) |
| H2 | The difference grows with interaction hardness | 16O and 40Ca, five interactions, e8 and e10 | subspace loss rises along the series | integrated depletion: opposite (F-Q1-004); subspace loss: rises EM1820 -> EM2020 -> EM2220 -> NNLOsat in 16O at e8 and e10 at e_small 6 (F-Q1-007, F-Q1-008) |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | none or below 1e-3 | holds at e8 and e10 (none at all); open at e12 |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ little at large e_small, more at small | occupation loss and principal angles | loss falls as e_small grows | holds for EM1820 in 40Ca and 48Ca; not for 16O NNLOsat at e10 with the signed order, where the loss stays at 2.0e-2 to 2.5e-2; with the absolute order it falls to 1.0e-3 (F-Q1-008) |

## Next cycles

1. b0e8sb ends: task card Q1-8-E (written, not dispatched in cycle 8 unless STATUS says so). Equal elements settle the signs.
2. hw8gpu + mp2hw8 end: HF energy check for ME_INVENTORY, T1-T3, products, then occupations and loss at hw 12, 20 (NNLOsat 12, 14) against hw 16.
3. hard10gpuCa ends: products, then the 40Ca hardness series at e10.
4. d12 ends (~hour 50): 16O and 40Ca products; loss at e_small 4 to 10 for 16O EM1820 (MP2 e12 exists). The 40Ca MP2 partner is in mp2e12.
5. Every new pair gets both orderings (`tools/loss_by_order.py`). b0e8sb equal to the old densities -> F-Q1-007 and F-Q1-008 become established.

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
| b0e8sb | B0 e8 again with build e0f6d48 (same as MP2) | 11 | cpu-16x8 | ≤4 cpu | running (started 2026-12-18T01:02Z) |
| hard10gpu | B0 e10, 16O x 5 interactions + 40Ca DN2LOGO394 | 6 | gpu-shared-1x16 | ≤18 gpu | 16O x5 done, published (EM1820 = check only); Ca40 done, published |
| mp2e10h | MP2 e10, 16O/40Ca x 4 hard interactions | 8 | cpu-8x16 | 1.5 cpu | done, rc 0 (Q1-8-D) |
| hw8gpu | B0 e8, 16O, 5 interactions at hw 12, 20 (NNLOsat 12, 14) | 10 | gpu-shared-4x4 | 1.1 gpu | submitted cycle 8 |
| mp2hw8 | MP2 partners of hw8gpu | 10 | cpu-16x8 | 1.5 cpu | submitted cycle 8 |
| hard10gpuCa | B0 e10, 40Ca EM2020, EM2220, NNLOsat | 3 | gpu-shared-1x16 | 3 gpu | submitted cycle 8 |
| mp2e12 | MP2 e12: 40Ca EM1820 (partner of d12), 16O EM2220, 16O and 40Ca NNLOsat (occupations only) | 4 | cpu-4x32 | 1 cpu | submitted cycle 8 (63392030) |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

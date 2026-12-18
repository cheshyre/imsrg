# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 7: done criterion 1 met (B2 e8 and e10 for 16O, 40Ca, 48Ca published, T1-T3 pass). 33 IMSRG(2) products (23 e8, 10 e10). MP2/IMSRG(2) occupation ratio emax-stable e8 -> e10 for EM1820 in 3 nuclei (F-Q1-006); hardness trend at e8 (F-Q1-004). Open: subspace angles (H4, waits for b0e8sb), MP2 hardness at e10 (mp2e10h), 16O/40Ca e12 (d12), Ca40 DN2LOGO394 e10 (GPU, running).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, HF basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | holds at e8 and e10 (F-Q1-004, F-Q1-006) |
| H2 | The difference grows with interaction hardness | 16O e_dens 8 for EM1.8/2.0, 2.0/2.0, 2.2/2.0, NNLOsat | monotonic rise of block distance | integrated depletion: opposite (MP2 deficit shrinks with hardness, F-Q1-004); negatives grow with hardness; block distance/angles wait for b0e8sb |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | |n_neg| < 1e-3 | holds at e8 (none at all, F-Q1-002); open at e10/12 |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ by small principal angles at e_small 8, larger at 6 | principal angles (Level 2, needs D1 tooling) | max angle grows as e_small shrinks | open |

## Next cycles

1. Cycles 1-4 (done): inventory, G0, 15 e8 IMSRG(2) products, mp2e8, F-Q1-001..003; cycle 5 never ran.
2. Cycle 6 (done): F-Q1-004 checked; 40Ca hardness + 16O e10 products; MP2 e10/e12 checks; submit b0e8sb, hard10gpu, mp2e10h.
3. Next (b0e8sb back, ~3 h): same-build subspace angles and block distances at e_small 4, 6 (H4, H2) with compare_obdm.py, no sign alignment; finding if clean.
4. Cycle 7 (done): d10 40Ca/48Ca and hard10gpu 16O published; e10 comparison for 3 nuclei (F-Q1-006); GPU = CPU at e10. Next: mp2e10h back -> MP2/IMSRG(2) hardness ratio at e10; Ca40 DN2LOGO394 e10 when it ends.
5. d12 back (~hour 50): 16O e12 comparison; e_small 10 angles (needs a same-build B0 e10 pair: decide then).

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
| b0e8sb | B0 e8 again with build e0f6d48 (same as MP2) | 11 | cpu-16x8 | ≤4 cpu | submitted cycle 6 |
| hard10gpu | B0 e10, 16O x 5 interactions + 40Ca DN2LOGO394 | 6 | gpu-shared-1x16 | ≤18 gpu | 16O x5 done, published (EM1820 = check only); Ca40 running |
| mp2e10h | MP2 e10, 16O/40Ca x 4 hard interactions | 8 | cpu-8x16 | 1.5 cpu | submitted cycle 6 |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

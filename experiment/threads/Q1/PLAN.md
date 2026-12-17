# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 3: 9 IMSRG(2) densities at e_dens 8 published (16O/40Ca/48Ca B0, 16O B1/B2, 16O B0 for 4 more interactions); all pass T1-T3, none has a negative eigenvalue (F-Q1-002). IMSRG(2) depletion of 16O rises monotonically along the hardness series (F-Q1-003). MP2 densities at emax 8 in the HF basis (11 runs, D1 build e0f6d48) submitted as mp2e8 (63362115); they are the MP2 side of H1/H2. Still running: d8cpu 40Ca/48Ca B2, hard8gpu_Ca40, hard8cpu_O16/Ca40, d10, d12.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, B2 basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | open |
| H2 | The difference grows with interaction hardness | 16O e_dens 8 for EM1.8/2.0, 2.0/2.0, 2.2/2.0, NNLOsat | monotonic rise of block distance | open |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | |n_neg| < 1e-3 | holds at e8 (none at all, F-Q1-002); open at e10/12 |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ by small principal angles at e_small 8, larger at 6 | principal angles (Level 2, needs D1 tooling) | max angle grows as e_small shrinks | open |

## Next cycles

1. Cycle 2 (done): inventory energies, G0 evaluation, hardness series submitted, compare_obdm.py.
2. Cycle 3 (done): 9 e8 products, F-Q1-002 (H3), F-Q1-003 (hardness, IMSRG side), mp2e8 submitted.
3. Next cycle (mp2e8 done, ~1 h): check MP2 density files (trace = Z, N; EHF equal to B0), then per-block MP2-vs-IMSRG(2) comparison in the HF basis with compare_obdm.py (Frobenius distance, eigenvalue differences, principal angles of the top-K subspaces for K = orbits kept at e_small 4, 6) for 16O, 40Ca, 48Ca and the hardness series (H1, H2, first H4 data). Publish the remaining e8 products (40Ca/48Ca B2, 40Ca hardness).
4. Subspace angles at e_small 6, 8 for e_dens 10 (needs MP2 at e10: submit when d10 B0 is back).
4. Then: e10 products (d10), e12 (d12), Level 2 at e_small 10.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| inventory | 16O HF E with/without 3N, 5 interactions | ≤10 | cpu-16x8 | ≤0.7 cpu | done |
| g0 | gate G0 + T1-T3 at e6 | 4 | cpu-4x32 | ≤1.25 cpu | done, G0 pass |
| d8gpu | B0 densities e8, 3 nuclei + GPU check e6 | 4 | gpu-shared-4x4 | ≤0.4 gpu | done, published |
| d8cpu | B2 densities 14->8, 3 nuclei + B1 16O | 4 | cpu-4x32 | ≤2.75 cpu | 16O B1/B2 published; 40Ca/48Ca running |
| d10 | e_dens 10, 16O/40Ca/48Ca, B0/B2 | 6 | cpu-8x16 | 18 cpu | queued (63357524) |
| d12 | e_dens 12, 16O + 40Ca, B0 | 2 | cpu-2x64 | 48 cpu | queued (63357525) |
| hard8 | hardness series 16O and 40Ca e8, B0 (GPU) / B2 (CPU), 4 interactions | 16 | 2x gpu-shared-4x4 + 2x cpu-4x32 | 0.75 gpu + 5.5 cpu | 16O B0 published; rest running |
| mp2e8 | MP2 density, HF basis emax 8 (D1 build e0f6d48), 3 nuclei EM1820 + 16O/40Ca x 4 interactions | 11 | cpu-16x8 | 1.5 cpu | queued (63362115) |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

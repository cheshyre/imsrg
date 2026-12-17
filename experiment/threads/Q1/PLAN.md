# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 2: G0 passed (F-Q1-001, check pending): B0 and B1 16O e6 replicas agree (energies to 9 decimals, OBDM within 2.1e-15), T1-T3 pass, GPU = CPU. ME inventory final (all five interactions usable). e_dens 8 densities running; e10, e12 and the hardness series queued. `tools/compare_obdm.py` exists; the OBDM is written in the run's own basis (HF or NAT), so MP2-vs-IMSRG comparisons are done in the HF basis at equal emax (B0) unless coefficients are written. Working hypothesis unchanged.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, B2 basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | open |
| H2 | The difference grows with interaction hardness | 16O e_dens 8 for EM1.8/2.0, 2.0/2.0, 2.2/2.0, NNLOsat | monotonic rise of block distance | open |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | |n_neg| < 1e-3 | open |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ by small principal angles at e_small 8, larger at 6 | principal angles (Level 2, needs D1 tooling) | max angle grows as e_small shrinks | open |

## Next cycles

1. Cycle 2 (done): inventory energies, G0 evaluation, hardness series submitted, compare_obdm.py.
2. Cycle 3 (when d8gpu/d8cpu finish): parse e8 densities (T1-T3, negative occupations per block) and publish 6 products (16O, 40Ca, 48Ca x B0, B2) plus 16O B1; first H3 finding; compare B1 vs B2 16O e8 occupations (same e_big, different reference).
3. When D1's MP2 density writer is tested: MP2 densities at e = 8 (HF basis, 16O, 40Ca, 48Ca, hardness series) with D1's build, compare with B0 IMSRG(2) densities (H1, H2); then subspace angles at e_small 6, 8 (H4).
4. Then: e10 products (d10), e12 (d12), Level 2 at e_small 10.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| inventory | 16O HF E with/without 3N, 5 interactions | ≤10 | cpu-16x8 | ≤0.7 cpu | done |
| g0 | gate G0 + T1-T3 at e6 | 4 | cpu-4x32 | ≤1.25 cpu | done, G0 pass |
| d8gpu | B0 densities e8, 3 nuclei + GPU check e6 | 4 | gpu-shared-4x4 | ≤0.4 gpu | running |
| d8cpu | B2 densities 14->8, 3 nuclei + B1 16O | 4 | cpu-4x32 | ≤2.75 cpu | running |
| d10 | e_dens 10, 16O/40Ca/48Ca, B0/B2 | 6 | cpu-8x16 | 18 cpu | queued (63357524) |
| d12 | e_dens 12, 16O + 40Ca, B0 | 2 | cpu-2x64 | 48 cpu | queued (63357525) |
| hard8 | hardness series 16O and 40Ca e8, B0 (GPU) / B2 (CPU), 4 interactions | 16 | 2x gpu-shared-4x4 + 2x cpu-4x32 | 0.75 gpu + 5.5 cpu | queued (63358987/88/90/92) |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

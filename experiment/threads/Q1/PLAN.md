# Plan of thread Q1

## Question

How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace, as a function of nucleus, interaction hardness, and model space?

## Where we are

Cycle 1: nothing measured yet. Submitting the inventory, gate G0, and the first densities (e_dens = 8, EM1.8/2.0, three nuclei). Working hypothesis: MP2 and IMSRG(2) occupations agree well for soft EM1.8/2.0 in 16O and diverge with hardness (NNLOsat largest) and with A.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | MP2 occupations differ from IMSRG(2) occupations mostly in the near-Fermi blocks (holes and first particle shell) | per-block occupation differences, B2 basis, e_dens 8 | largest |Δn| in p, sd blocks for 16O | open |
| H2 | The difference grows with interaction hardness | 16O e_dens 8 for EM1.8/2.0, 2.0/2.0, 2.2/2.0, NNLOsat | monotonic rise of block distance | open |
| H3 | Negative IMSRG(2) occupations are small and few | count/size per density | |n_neg| < 1e-3 | open |
| H4 | Subspaces kept by MP2 and IMSRG(2) occupations differ by small principal angles at e_small 8, larger at 6 | principal angles (Level 2, needs D1 tooling) | max angle grows as e_small shrinks | open |

## Next cycles

1. Cycle 1: inventory (A), G0 (B), e_dens 8 densities (C), parser (D).
2. Cycle 2: evaluate G0/T1-T3 and inventory → write ME_INVENTORY HF energies; if pass, submit e_dens 10 (16O, 40Ca; B0 and B2) and e_dens 12 (16O, 40Ca, B0), and hardness-series e8 (16O, 4 interactions incl. DN2LOGO394 16O/40Ca). If G0 fails: diagnose input, nothing else submitted.
3. Then: 48Ca e_dens 10; MP2 occupations from D1's product; comparison tables.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| inventory | 16O HF E with/without 3N, 5 interactions | ≤10 | cpu-16x8 | ≤0.7 cpu | cycle 1 |
| g0 | gate G0 + T1-T3 at e6 | 4 | cpu-4x32 | ≤1.25 cpu | cycle 1 |
| d8gpu | B0 densities e8, 3 nuclei + GPU check e6 | 4 | gpu-shared-4x4 | ≤0.4 gpu | cycle 1 |
| d8cpu | B2 densities 14->8, 3 nuclei + B1 16O | 4 | cpu-4x32 | ≤2.75 cpu | cycle 1 |
| d10 | e_dens 10, 16O/40Ca, B0/B2 | 4 | cpu-8x16 / cpu-4x32 | ~30 cpu (est.) | after G0 |
| d12 | e_dens 12, 16O + 40Ca, B0 | 2 | cpu-2x64 | ≤48 cpu | after G0 |
| hard8 | hardness series 16O e8 B0/B2, DN2LOGO 16O/40Ca | ~12 | gpu-4x4 + cpu-4x32 | ~1 gpu + ~8 cpu | after inventory |

## Stop rule

`done` when B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca, and ANSWER.md gives per-block MP2-vs-IMSRG(2) occupation differences and subspace angles with numbers for nucleus, e_small (6, 8, 10), and the four-step hardness series.

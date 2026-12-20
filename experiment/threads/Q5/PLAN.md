# Plan of thread Q5

## Question

How large must the density space be, is one pass enough, and what must the new production code implement?

## Where we are

For EM1.8/2.0 in IMSRG(2), a larger e_small pays more than the IMSRG(2) density, and frozen MP2 orbitals (B3) are the working recipe. Open: the density space, cheaper densities, and whether a composite density repairs the missing occupations above e_dens.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | eta 1e-2 is enough for the density | cheapd, cheapb eta2/eta3 against runs/Q4/b45 (e_dens 10) and Q2's p14o, p14ca (e_dens 8) | B4/B5 energies change by less than 1 keV, commutators fall by at most 7% | running |
| H2 | fewer Magnus operators make the density much cheaper without harm | w1 (omega_norm_max 1.0) at e_dens 8, 10; ns (no split) at e_dens 8 | fewer commutators; B5 at e_small 8 changes by less than 5 keV | running |
| H3 | e_dens 10 is enough at e_big 14 | runs/Q4/b45 against runs/Q3/q3-l4; e_dens 8 and 12 in Q2 | change of at most 10 keV | open: 21 and 24 keV at e_small 8 in 16O, but with different solver settings in the two sets; Q2's p14o (e_dens 12) is the test at equal settings |
| H4 | a density from a truncated B2 basis is as good as one from the HF basis | trunc: 14 -> 8 read at e_small 6, 14 -> 10 at e_small 6 and 8, against b45 | within 10 keV of B4/B5 from the HF basis | queued |
| H5 | the composite density removes the dependence on e_dens | comp: e_dens 8 and 10, 16O, EM1.8/2.0 and NNLOsat | e_dens 8 and 10 agree within 10 keV (EM1.8/2.0) | queued |

## Next cycles

1. Read cheapd: commutators, wall time, occupations against the default density (runs/Q1/d8gpu, d10).
2. Read trunc. First tools/check_c.py on runs/Q5/trunc/w_o16_B2_eb14/w_o16_B2_eb14_Rank0C.mat with Q1's 14 -> 8 density: R2_p1 must be 50.184438531 and R2_n1 49.394228099 (checks.txt of that density). In every reader: entries read > 0, skipped 0, trace = A, a "Core Energy" line.
3. Read comp: GATE_FAILED must not exist. Compare T(B) and steps in e_small (director, all threads, item 3), not only errors against HF.
4. Read cheapb, then Q2's e_dens series, then one finding on the density space (H3, H5) with a checker.
5. Final recipe.md and ANSWER.md by hour 204; `done` by hour 216.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| cheapd 63517522 | densities with eta 1e-2, 1e-3, omega_norm_max 1.0 and 50000 | 14 | one gpu_shared slot, 24 h | 6 gpu | running |
| cheapb 63517735 | B4, B5 at e_big 14, e_small 6, 8 that read them | 36 | regular, 4 x 32 threads, 12 h | 12 cpu | after cheapd |
| trunc 63517736 | 3 matrix writers, 18 readers of Q1's B2 densities | 21 | regular, 4 x 32 threads, 8 h | 8 cpu | pending |
| comp 63517842 | composite density, pure, hybrid, frozen | 42 | regular, 4 x 32 threads, 14 h | 14 cpu | pending |

## Stop rule

`done` when knowledge/recipe.md has no open step that could change the recommendation, and ANSWER.md states the recipe with its cost for 16O, 40Ca, and 48Ca, by hour 216.

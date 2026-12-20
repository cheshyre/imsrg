# Plan of thread Q5

## Question

How large must the density space be, is one pass enough, and what must the new production code implement?

## Where we are

For EM1.8/2.0 in IMSRG(2), a larger e_small pays more in calcium than the IMSRG(2) density, and frozen MP2 orbitals (B3) are the working recipe for all interactions. An e_dens of 10 costs plain B4 about 0.1 MeV in 40Ca. omega_norm_max 1.0 nearly halves the commutators of a density run. Open: the composite density, B5 at e_big 14, and the energies from the cheaper densities.

For NNLOsat in 40Ca at e_big 14, e_small 10 lowers the energy more than an IMSRG(2) density at e_dens 10 (F-Q5-005); the radius does not follow this order.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | eta 1e-2 is enough for the density | cheapd, cheapb eta2/eta3 against runs/Q4/b45 (e_dens 10) and Q2's p14o, p14ca (e_dens 8) | B4/B5 energies change by less than 1 keV, commutators fall by at most 7% | commutators confirmed at e_dens 8, also for NNLOsat (F-Q5-004); energies queued |
| H2 | fewer Magnus operators make the density much cheaper without harm | w1 (omega_norm_max 1.0) at e_dens 8, 10; ns (no split) at e_dens 8; NNLOsat w1 at e_dens 8 | fewer commutators; B4/B5 energies change by less than 5 keV | commutators -42 to -49% at e_dens 8, occupation loss at most 1.4e-7, also for NNLOsat (F-Q5-004); energies queued (cheapr, cheapb) |
| H3 | e_dens 10 is enough at e_big 14 | B4 from Q2 (F-Q5-003); B5 at e_big 14 with e_dens 8, 10, 12 (Q2 p14o, p14ca; runs/Q4/b45) | change of at most 10 keV | fails for plain B4: 106 keV in 40Ca, 21 keV in 16O at e_small 8; for B5 at e_big 14, e_small 6: 4 keV in 16O, 37 keV in 40Ca (fails); e_small 8, 10 open |
| H4 | a density from a truncated B2 basis is as good as one from the HF basis | trunc: 14 -> 8 read at e_small 6, 14 -> 10 at e_small 6 and 8, against b45 | within 10 keV of B4/B5 from the HF basis | queued |
| H5 | the composite density removes the dependence on e_dens | comp: e_dens 8 and 10, 16O, EM1.8/2.0 and NNLOsat | e_dens 8 and 10 agree within 10 keV (EM1.8/2.0) | queued |

## Next cycles

1. Read comp first: GATE_FAILED must not exist. Compare T(B) and steps in e_small (director, all threads, item 3), not only errors against HF. If the composite removes the dependence on e_dens in 16O, submit compca: `nat.py submit --thread Q5 --name compca --time 12:00:00 --run-dir W/runs/Q5/compca W/runs/Q5/compca/all.sh` (28 runs ready, tasks/Q5-5-B; about 12 node-hours; its first lines stop the job if the gate of comp failed).
2. Read trunc. First tools/check_c.py on runs/Q5/trunc/w_o16_B2_eb14/w_o16_B2_eb14_Rank0C.mat with Q1's 14 -> 8 density: R2_p1 must be 50.184438531 and R2_n1 49.394228099 (checks.txt of that density). In every reader: entries read > 0, skipped 0, trace = A, a "Core Energy" line. rc 0 alone is no proof: a failed trace check also ends with rc 0.
3. cheapd at e_dens 10: tools/cheap_dens.py with --pairs <run>:<runs/Q1/d10 partner> and --out-prefix (otherwise it overwrites data/cheap_dens.*). cheaph is read (data/cheap_dens_nnlosat.csv).
4. Read cheapr against data/cheap8_pairs.csv, then cheapb, and update F-Q5-004.
5. Q2's e_dens series for B5 (p14o, p14ca): run tools/b5_edens.py, then update F-Q5-003 (e_small 6 is in).
6. Final recipe.md and ANSWER.md by hour 204; `done` by hour 216.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| cheapd 63517522 | densities with eta 1e-2, 1e-3, omega_norm_max 1.0 and 50000 | 14 | one gpu_shared slot, 24 h | 6 gpu | running; the 8 runs at e_dens 8 are done and read |
| cheaph 63519852 | NNLOsat densities, e_dens 8, eta 1e-2 and omega_norm_max 1.0 | 4 | one gpu_shared slot, 3 h | 0.75 gpu | done, read |
| cheapr 63519856 | B4, B5 at e_big 8, e_small 6, 8 from cheaph and cheapd (w1, ns); partners in data/cheap8_pairs.csv | 32 | regular, 16 x 8 threads, 3 h | 3 cpu | after cheapd |
| cheapb 63517735 | B4, B5 at e_big 14, e_small 6, 8 that read them | 36 | regular, 4 x 32 threads, 12 h | 12 cpu | after cheapd |
| trunc 63517736 | 3 matrix writers, 18 readers of Q1's B2 densities | 21 | regular, 4 x 32 threads, 8 h | 8 cpu | running |
| comp 63517842 | composite density, pure, hybrid, frozen | 42 | regular, 4 x 32 threads, 14 h | 14 cpu | running |
| compca | composite density in 40Ca, e_small 6, 8 | 28 | regular, 4 x 32 threads, 12 h | 12 cpu | prepared, not submitted |

## Stop rule

`done` when knowledge/recipe.md has no open step that could change the recommendation, and ANSWER.md states the recipe with its cost for 16O, 40Ca, and 48Ca, by hour 216.

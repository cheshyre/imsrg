# Plan of thread Q5

## Question

How large must the density space be, is one pass enough, and what must the new production code implement?

## Where we are

For EM1.8/2.0 in IMSRG(2), a larger e_small pays more in calcium than the IMSRG(2) density, and frozen MP2 orbitals (B3) are the working recipe for all interactions. An e_dens of 10 costs plain B4 about 0.1 MeV in 40Ca. omega_norm_max 1.0 nearly halves the commutators of a density run. A density from the truncated B2 basis lowers the energies by about the size of the basis offset (F-Q5-006). Open: whether its space is better (truncns), the steps in e_small for the composite density, the same two tests for NNLOsat, and the energies from the cheaper densities.

For NNLOsat in 40Ca at e_big 14, e_small 10 lowers the energy more than an IMSRG(2) density at e_dens 10 (F-Q5-005); the radius does not follow this order.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | eta 1e-2 is enough for the density | cheapd, cheapb eta2/eta3 against runs/Q4/b45 (e_dens 10) and Q2's p14o, p14ca (e_dens 8) | B4/B5 energies change by less than 1 keV, commutators fall by at most 7% | commutators confirmed at e_dens 8, also for NNLOsat (F-Q5-004); energies queued |
| H2 | fewer Magnus operators make the density much cheaper without harm | w1 (omega_norm_max 1.0) at e_dens 8, 10; ns (no split) at e_dens 8; NNLOsat w1 at e_dens 8 | fewer commutators; B4/B5 energies change by less than 5 keV | commutators -42 to -49% at e_dens 8, occupation loss at most 1.4e-7, also for NNLOsat (F-Q5-004); energies queued (cheapr, cheapb) |
| H3 | e_dens 10 is enough at e_big 14 | B4 from Q2 (F-Q5-003); B5 at e_big 14 with e_dens 8, 10, 12 (Q2 p14o, p14ca; runs/Q4/b45) | change of at most 10 keV | fails for plain B4: 106 keV in 40Ca, 21 keV in 16O at e_small 8; for B5 at e_big 14, e_small 6: 4 keV in 16O, 37 keV in 40Ca; at e_small 8 and 10 24, 27 and 42, 184 keV: fails (F-Q5-003) |
| H4 | a density from a truncated B2 basis is as good as one from the HF basis | trunc: 14 -> 8 read at e_small 6, 14 -> 10 at e_small 6 and 8, against b45 | within 10 keV of B4/B5 from the HF basis | fails: hybrid 7 to 107 keV lower at e_dens 10, comparable to the basis offset (F-Q5-006); control truncns and NNLOsat trunch queued |
| H5 | the composite density removes the dependence on e_dens | comp: e_dens 8 and 10, 16O, EM1.8/2.0 and NNLOsat | e_dens 8 and 10 agree within 10 keV (EM1.8/2.0) | fails at e_small 8: 18 to 21 keV, but ten times less than plain (F-Q5-007); e_small 6, 10 running |

## Next cycles

1. comp complete: rerun `tools/trunc_comp.py` (no arguments; writes data/trunc_comp.*). Use the steps 6 -> 8 and 8 -> 10 of C4, C5, C5f against B1, B2, B3 and against plain, above all for NNLOsat. Complete F-Q5-007, then send it to a checker.
2. Decide compca after that: only if the steps show a better space than B3 and the director has not refused. Submit: `nat.py submit --thread Q5 --name compca --time 12:00:00 --run-dir W/runs/Q5/compca W/runs/Q5/compca/all.sh` (tasks/Q5-5-B; about 12 node-hours).
3. trunch: first `tools/check_c.py` for the two writers (runs/Q5/trunch/w_*/w_*_Rank0C.mat) with the e_dens 8 densities (16O: R2_p1 54.255655636, R2_n1 53.333898452; 40Ca: 232.415948689, 226.167315073) and with the new e_dens 10 ones (their own out.txt). Then trace and entries of each reader, partners runs/Q4/b45 (e_dens 10, same names with _d10) and runs/Q4/{intnat,b3h2,ca40h} (MP2). tools/trunc_comp.py already looks for the set (T4, T5, T5f).
   truncns: names em1820_<nucleus>_{B2,B5_ed10,B5_ed12,T5_tb10}_eb14_es{8,10}_ns. T5 and B2 at e_small 10 share one space, so T5 - B2 there is the remaining offset (expected below 1 keV). Then compare T5 with B5 at e_dens 10 and 12 at e_small 8, and the step 8 -> 10 of each basis. Check in out.txt for BCH notices.
4. cheapd, omega_norm_max 1.0 at e_dens 10: `tools/cheap_dens.py --esmall 8 --out-prefix data/cheap_dens_e10 --pairs <run>:<runs/Q1/d10 partner>` (list all pairs again, the file is rewritten).
5. cheapr against data/cheap8_pairs.csv, then cheapb; update F-Q5-004.
6. Final recipe.md and ANSWER.md by hour 204; `done` by hour 216.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| cheapd 63517522 | densities with eta 1e-2, 1e-3, omega_norm_max 1.0 and 50000 | 14 | one gpu_shared slot, 24 h | 6 gpu | running; e_dens 8 read, e_dens 10: eta 1e-2 (both) and 1e-3 (16O) read |
| cheaph 63519852 | NNLOsat densities, e_dens 8, eta 1e-2 and omega_norm_max 1.0 | 4 | one gpu_shared slot, 3 h | 0.75 gpu | done, read |
| cheapr 63519856 | B4, B5 at e_big 8, e_small 6, 8 from cheaph and cheapd (w1, ns); partners in data/cheap8_pairs.csv | 32 | regular, 16 x 8 threads, 3 h | 3 cpu | after cheapd |
| cheapb 63517735 | B4, B5 at e_big 14, e_small 6, 8 that read them | 36 | regular, 4 x 32 threads, 12 h | 12 cpu | after cheapd |
| trunc 63517736 | 3 matrix writers, 18 readers of Q1's B2 densities | 21 | regular, 4 x 32 threads, 8 h | 8 cpu | done, read (F-Q5-006) |
| truncns 63537373 | control of F-Q5-006 without splitting of Omega: B2, B5 (e_dens 10, 12), T5 at e_small 8, 10, 16O and 40Ca | 16 | regular, 4 x 32 threads, 8 h | 8 cpu | pending |
| trunch 63537312 | NNLOsat: 2 matrix writers, 2 densities B2 14 -> 10, 18 readers (B4, B5h, B5f), 16O and 40Ca | 22 | regular, 4 x 32 threads, 15 h | 15 cpu | pending |
| comp 63517842 | composite density, pure, hybrid, frozen | 42 | regular, 4 x 32 threads, 14 h | 14 cpu | running; gate passed, e_small 8 read (F-Q5-007) |
| compca | composite density in 40Ca, e_small 6, 8 | 28 | regular, 4 x 32 threads, 12 h | 12 cpu | prepared, not submitted: needs the director's yes (over the 15 node-hours) and a reason from comp |

## Stop rule

`done` when knowledge/recipe.md has no open step that could change the recommendation, and ANSWER.md states the recipe with its cost for 16O, 40Ca, and 48Ca, by hour 216.

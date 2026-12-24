# Plan of thread Q5

## Question

How large must the density space be, is one pass enough, and what must the new production code implement?

## Where we are

Frozen MP2 orbitals (B3) at e_big 14 with extra cost in e_small are the working recipe for all interactions. Where an IMSRG(2) density is wanted: compute it in the truncated MP2 basis at e_dens 10 (F-Q5-006) with omega_norm_max 1.0 (F-Q5-004). The composite density is dropped for its cost (F-Q5-007). The pieces work together in one run (F-Q5-009). For NNLOsat the truncated-basis density gains less than a larger e_small (F-Q5-008). At e_small 10 the same holds (tb10). One pass is enough (F-Q5-010). Q3's NNLOsat numbers are in (cycle 13). Open: one route test of Q3 at (6,9), to be noted at hour 192.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | eta 1e-2 is enough for the density | cheapd, cheapb eta2/eta3 against runs/Q4/b45 (e_dens 10) and Q2's p14o, p14ca (e_dens 8) | B4/B5 energies change by less than 1 keV, commutators fall by at most 7% | fails for NNLOsat: up to 146 keV in 40Ca (F-Q5-004); for EM1.8/2.0 at e_big 14: +0.3 to +3.6 keV, but -11.8 keV in 40Ca at e_small 6 (cheapb); rejected |
| H2 | fewer Magnus operators make the density much cheaper without harm | w1 (omega_norm_max 1.0) at e_dens 8, 10; ns (no split) at e_dens 8; NNLOsat w1 at e_dens 8 | fewer commutators; B4/B5 energies change by less than 5 keV | holds for omega_norm_max 1.0 at e_big 8: commutators -42 to -50%, energies within 3.3 keV; fails without splitting (33 keV) (F-Q5-004); at e_big 14, B5, e_small 8 within 0.4 keV (cheapb); in the truncated MP2 basis -2.9 to +11.0 keV for NNLOsat (F-Q5-009): exceeds 5 keV in 3 of 10 cases |
| H3 | e_dens 10 is enough at e_big 14 | B4 from Q2 (F-Q5-003); B5 at e_big 14 with e_dens 8, 10, 12 (Q2 p14o, p14ca; runs/Q4/b45) | change of at most 10 keV | fails for plain B4: 106 keV in 40Ca, 21 keV in 16O at e_small 8; for B5 at e_big 14, e_small 6: 4 keV in 16O, 37 keV in 40Ca; at e_small 8 and 10 24, 27 and 42, 184 keV: fails (F-Q5-003) |
| H4 | a density from a truncated B2 basis is as good as one from the HF basis | trunc: 14 -> 8 read at e_small 6, 14 -> 10 at e_small 6 and 8, against b45 | within 10 keV of B4/B5 from the HF basis | fails in the good direction: without splitting T5 is 22 (16O) and 49 keV (40Ca) below B5 at e_small 8 and agrees with B5 at e_dens 12 (F-Q5-006); NNLOsat: 251 to 1952 keV below the HF-basis density (F-Q5-008) |
| H5 | the composite density removes the dependence on e_dens | comp: e_dens 8 and 10, 16O, EM1.8/2.0 and NNLOsat | e_dens 8 and 10 agree within 10 keV (EM1.8/2.0) | fails at e_small 6 and 8 (12 to 21 keV, all three forms), holds at e_small 10 (2 to 3 keV); no advantage over MP2 shown for NNLOsat (F-Q5-007). Closed |
| H6 | one pass is enough | b6: pass 2 against pass 1, NNLOsat, 16O and 40Ca, e_small 6, 8 | energies move by less than 5% of the step 6 -> 8 | holds: at most 0.6% (F-Q5-010) |

## Next cycles

1. Done in cycle 13: Q3's final numbers read; the 40Ca NNLOsat row is final (an IMSRG(2) density is worth one run for a direct N7 run at e_small 6 or 8; the 1 MeV rule is replaced by the director's distinction between a direct run and the route); the route row added.
2. Done in cycle 14 (early: Q3 read and checked the job in its cycle 33): B3 miss from e_small 8 at (6,9) 0.051 MeV, below 0.3 MeV; the route stays; number noted in recipe.md and ANSWER.md. Thread closed for good. Original item: read Q3's (6,9) route test at e_small 10. Miss of B3 from e_small 8 above 0.3 MeV: route back to "candidate" in recipe.md and ANSWER.md; otherwise note the number. Job not ended: write "(6,9) from e_small 8: not tested at e_small 10" and close for good. No new compute.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| cheapd 63517522 | densities with eta 1e-2, 1e-3, omega_norm_max 1.0 and 50000 | 14 | one gpu_shared slot, 24 h | 6 gpu | done, read (F-Q5-004) |
| cheaph 63519852 | NNLOsat densities, e_dens 8, eta 1e-2 and omega_norm_max 1.0 | 4 | one gpu_shared slot, 3 h | 0.75 gpu | done, read |
| cheapr 63519856 | B4, B5 at e_big 8, e_small 6, 8 from cheaph and cheapd (w1, ns); partners in data/cheap8_pairs.csv | 32 | regular, 16 x 8 threads, 3 h | 3 cpu | done, read: 30 of 32 with an energy (F-Q5-004) |
| cheapb 63517735 | B4, B5 at e_big 14, e_small 6, 8 that read them | 36 | regular, 4 x 32 threads, 12 h | 12 cpu | done, read (F-Q5-004) |
| trunc 63517736 | 3 matrix writers, 18 readers of Q1's B2 densities | 21 | regular, 4 x 32 threads, 8 h | 8 cpu | done, read (F-Q5-006) |
| truncns 63537373 | control of F-Q5-006 without splitting of Omega: B2, B5 (e_dens 10, 12), T5 at e_small 8, 10, 16O and 40Ca | 16 | regular, 4 x 32 threads, 8 h | 8 cpu | done, read (F-Q5-006) |
| trunch 63537312 | NNLOsat: 2 matrix writers, 2 densities B2 14 -> 10, 18 readers (B4, B5h, B5f), 16O and 40Ca | 22 | regular, 4 x 32 threads, 15 h | 15 cpu | done, read (F-Q5-008) |
| comp 63517842 | composite density, pure, hybrid, frozen | 42 | regular, 4 x 32 threads, 14 h | 14 cpu | done, read (F-Q5-007) |
| onerun 63546949 | cheapest density route in one run: B2 14 -> 10, omega_norm_max 1.0, write_omega; 40Ca, 48Ca EM1.8/2.0, 16O, 40Ca NNLOsat; readers at e_small 8 | 12 | regular, 4 x 32 threads, 10 h | 10 cpu | done, read (F-Q5-009) |
| b6 63568983 | one iteration: 2 densities in the pass-1 hybrid basis (onerun), 4 B6h readers at e_small 6, 8, 2 B5h_w1 partners at e_small 6; NNLOsat 16O, 40Ca | 8 | regular, 4 x 32 threads, 10.5 h | 10.5 cpu | done, read (F-Q5-010) |
| tb10 63573531 | NNLOsat readers of the trunch densities at e_small 10 (pure, hybrid, frozen; 16O, 40Ca); EM1.8/2.0 frozen form from the truncated-basis density, 40Ca, 48Ca, e_small 8 | 8 | regular, 4 x 32 threads, 4.5 h | 4.5 cpu | done, read (F-Q5-008) |
| compca | composite density in 40Ca, e_small 6, 8 | 28 | regular, 4 x 32 threads, 12 h | 12 cpu | dropped (F-Q5-007) |

## Stop rule

`done` when knowledge/recipe.md has no open step that could change the recommendation, and ANSWER.md states the recipe with its cost for 16O, 40Ca, and 48Ca, by hour 216.

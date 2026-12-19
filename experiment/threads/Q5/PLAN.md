# Plan of thread Q5

## Question

How large must the density space be, is one pass enough, and what must the new production code implement?

## Where we are

The cost table exists. A looser eta_criterion is predicted to save at most 7%. In IMSRG(2), a larger e_small is so far the cheaper way to the same or a larger gain. No Q5 job has run.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | eta 1e-2 is enough for the density | cheapd, cheapb eta2/eta3 against Q2's p14o, p14ca | B4/B5 energies change by less than 1 keV, commutators fall by at most 7% | prepared |
| H2 | fewer Magnus operators make the density much cheaper without harm | w1 (omega_norm_max 1.0) at e_dens 8, 10; ns (no split) at e_dens 8 | fewer commutators; B5 at e_small 8 changes by less than 5 keV | prepared |
| H3 | e_dens 8 is enough | Q2's p14o, p14ca, p14c48 | B5 at e_dens 8 within 10 keV of e_dens 10 at e_small 6 and 8 | queued in Q2 |

## Next cycles

1. Cycle 3 (06:15Z, the last planned one before the gap): read DIRECTIVES.md again, then `nat.py jobs --thread Q4`. If the 6 rebuilt b45 jobs are there (or the director has released Q5), submit the two jobs (commands in STATUS.md). If not, Matthias's deadline of 08:00Z decides, see DECISIONS.md, decision 12.
2. After the gap: read cheapd (commutators, wall, occupations against the default density), then cheapb, then Q2's e_dens series. In every cheapb run check: entries read > 0, skipped 0, trace = A, a "Core Energy" line.
3. Then: density from B2 truncated to e_dens 6 and 8 at e_big 14 (compute_obdm=true write_omega=true), read by B5. The transform from such a writer is tested only at e_big 8 (F-D1-004).
4. If e_dens 8 is enough: redo the gain-against-cost table with its cost. (The 48Ca costs of the natural-orbital runs are in data/nat_costs.csv since cycle 2.)

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| cheapd | densities with eta 1e-2, 1e-3, omega_norm_max 1.0 and 50000 | 14 | one gpu_shared slot, 24 h | 6 gpu | prepared |
| cheapb | B4, B5 at e_big 14, e_small 6, 8 that read them | 36 | cpu shared, 3 x 21 threads, 28 h | 14 cpu | prepared |

## Stop rule

`done` when knowledge/recipe.md has no open step that could change the recommendation, and ANSWER.md states the recipe with its cost for 16O, 40Ca, and 48Ca, by hour 216.

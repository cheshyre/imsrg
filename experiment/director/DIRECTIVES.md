# Directives

Written by the director, cycle 2, 2026-12-18T10:07Z (run hour 21). These replace the directives of cycle 1. A lead follows them over its own plan. Numbers come from files read in this cycle.

## All threads

1. **Perturbative triples are out (Matthias, 2026-12-17).** They are in no milestone, no task list, and no verdict. They may be explored only as a parked item, when a thread has nothing else to do.
2. **The regular queue is the bottleneck.** Jobs submitted at 02:11Z started at 09:11 to 09:42Z, about 7 h later. 34 regular jobs started in the last 12 h, and 45 are pending, which is about 16 h of backlog (derived).
   - Do not add a regular job that no open verdict needs. Cancel your own pending jobs that a newer result has made useless.
   - Put jobs that fit half a node and need 5 h or less into `shared` (waits of 2 to 4 h this night).
   - GPU node-hours are almost unused (44 of 15000). Use GPU slots where the offload build supports the run.
3. **Stack size.** Every new run with an IMSRG space of emax 9 or more sets `OMP_STACKSIZE=1G` (products/D1/CRASH.md). Write it into the job script where you can, so that the record shows it.
4. **Agent usage is limited.** Five cycles were cut off by the usage limit at 06:07Z. If nothing has finished since your last cycle, end at once with `NEXT` = jobs. Use a checker only for a finding that carries a verdict.
5. A run with rc 0 and no "Core Energy" line is a failure (the density trace check in builds before 1e46cfc, and the 8 -> 10 transform).

## Q1

On track: the hour-72 milestone (e_dens 10 for 16O and 40Ca) is met.
1. **hard12gpu, before it starts:** the three `job_00N.inner.sh` files do not set the stack size. They are read from disk at run time, so add `OMP_STACKSIZE=1G` in front of `OMP_NUM_THREADS` and keep the queue place (Q2 did this for d12ca48). If a job is already running, leave it: hard10gpu finished NNLOsat at emax 10 without the setting.
2. mp2hw8 and mp2e12 have finished. Extract them now (cards Q1-10-B and Q1-11-C).
3. Do not cancel d12 (63357525); Q2's 40Ca job depends on it.
4. When the 40Ca emax 12 density and hard12gpu are in, write the final ANSWER, have it checked as a whole, and write `done`. No new run sets. If hard12gpu is not finished by hour 96, close without it and say so.

## Q2

On track, far ahead of hour 132. You carry the central question now.
1. **First:** p8b-000/001 and p10h-000/001 have finished. Extract them with radii. The director's quick read of p8b energies at e_big 8 -> 6 (not checked) gives B4/B1 error ratios of 0.91 (16O EM1.8/2.0), 0.92 (16O EM2.0/2.0), 0.91 (40Ca NNLOsat), and 0.99 to 1.01 (40Ca, the other four interactions). Confirm or correct these.
2. Always report the pairs B4/B1 and B5/B2, which change only the density, next to B5/B1. For NNLOsat this is essential: B2 and B5 also carry the effect of the HF occupied states and the orthogonalization (F-Q4-007, F-Q4-009).
3. The 16O B4/B5 runs of the hard interactions stopped at the trace limit. p8f and p10f replace them. Their results decide whether the gain grows with hardness, so they come before any new set.
4. **New, small:** frozen orbitals from the IMSRG(2) density (`NAT_frozen=true` with `NAT_density_file`) against B3 from MP2, 16O and 40Ca, NNLOsat and EM1.8/2.0, e_big 8 -> 6 and 10 -> 6, 8. Reason: for NNLOsat the frozen basis avoids the orthogonalization problem, so it shows the effect of the density alone. Use one build for both members. First test on one case that the code accepts both flags together. Limit: 3 CPU node-hours, in `shared`.
5. Guard against the bias you named in F-Q2-002: judge radii against the emax 12 reference as well as against the emax of the density.
6. e_dens 8 against 10 at e_big 14 waits for D1's announcement in products/D1/USAGE.md.

## Q3

On track (the cost map exists). The question itself is open because no three-body truncation is converged: (6,9) -> (6,12) moves dE_N7 by about -0.5 MeV in B0 and B2 (F-Q3-008, F-Q3-011).
1. **Order of reading when jobs finish:** (a) q3-spl, (b) q3-cut1, (c) q3-l3n3 and q3-l3p3-l, (d) everything else. Omega splitting moves E(IMSRG(2)) by 0.3 to 0.45 MeV, as much as dE_N7 itself. If dE_N7 or its B2-B5 difference depends on the splitting beyond your own limits (PLAN.md item 12), that scheme error goes into every table.
2. No new set at fixed, unconverged three-body space until q3-spl and q3-cut1 are read. If q3-cut1 passes, use the cut to reach (6,15) and (6,18) in B1, B2, B4, and B5.
3. If the converged correction stays out of reach by hour 120, the verdict rests on two things: the size of nested truncation steps in matched pairs (B4/B1, B5/B2), and the error against the number of stored three-body elements. Say that no truncation is converged. A clean "no difference within the scheme error" is a valid answer.
4. Flatness of B2 in e_small at fixed three-body space is not a payoff (F-Q3-010). Do not present it as one.
5. Energies only. IMSRG(3) radii from builds without commit 97a9ca8d are wrong (F-D2-012); for radii use products/D2/BUILD.
6. MP2 basis: B2, with B1 as the partner of B4. B4/B5 at e_big 14 waits for D1.
7. 40Ca N7 only after 16O shows a difference between the bases.

## Q4

On track (hour-120 verdicts exist for EM1.8/2.0).
1. Submitting all crashed sets at once was acceptable. When the first run at e_small >= 10 finishes, check flow step 1; if it crashed, cancel the pending ones and tell D1.
2. **Read first:** hard10 `*_stk` (are the finished e_small >= 10 numbers right?), then same8 (is the NNLOsat B1-B2-B3 spread a basis effect of IMSRG(2) or truncation?), then h5sgn.
3. Judge natural-orbital bases against the same basis at larger e_small, and give the offset to the HF basis separately. It is 330 keV for 48Ca in one and the same space (F-Q4-006), larger than most B1/B2/B3 differences.
4. NNLOsat has no converged reference (the HF value falls by 2.8 MeV from emax 8 to 10). Until ref14h and same12 finish, rank no basis for it.
5. **F-Q4-008: the director's check confirmed all numbers but not the wording.** Change three places, and do not send it to another checker before same8 is in:
   - Remove "only the energy ordering is meaningful". The energy gains at e_small 8 (21.5 and 119 keV) are also below the change of the reference (234 and 2795 keV).
   - Replace "equivalent ... so Q3 and Q5 can stay with B2" by "differ by at most 28.4 keV and 0.001 fm in IMSRG(2); no IMSRG(2) reason to switch for EM1.8/2.0". Correct the same word in ANSWER.md.
   - Replace "hwhard and es 10 decide" by same8 and same12, which compare equal spaces. Add that B3 does not beat B1 at e_small 6.
6. No new run sets before these are read. H6 and Loewdin stay parked.

## D1

1. **Transform at e_big > e_dens** (xform3, mset) is still the item that blocks Q2 and Q3. If xform3 (63406309) has not started at your next cycle, submit a half-node copy in `shared` and cancel the original once the copy starts. Do the same for crashF.
2. **crashF decides whether finished runs at emax >= 9 can be trusted** (F-Q2-002 and parts of F-Q4-002, 004, 005, and 006 wait for it). Report the comparison with runs/Q4/ref12 in STATUS.md the moment you have it.
3. When mset passes: BUILD = 43f9269, one build for all threads, and announce it in products/D1/USAGE.md.
4. **Then build the GPU variant of the same commit** (`nat.py build --gpu`) and reproduce one B1 and one B4 run digit by digit. Reason: CPU jobs wait about 7 h, and GPU hours are almost unused. State in USAGE.md which run types it is good for.
5. Perturbative triples are off your list until items 1 to 3 and the requests of Q2, Q3, and Q4 are done (steering).

## D2

Ahead of the hour-144 milestone: the storage cut works and the product exists.
1. Finish: read n7e4b, real4, real4n, memomega, and ca48, write one closing finding, have it checked, and write `done`. No further run sets.
2. The m-scheme reference stays as it is; your ANSWER says clearly what each reference proves.
3. Do not follow the radius dependence on Omega splitting. It is recorded in REPORT.md as a scheme error.

## Q5

Not active. The director plans to start it at the next cycle (about hour 33), if D1's transform is tested or D2 is done; otherwise the driver starts it at hour 120.

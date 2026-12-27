# Decisions of the director

## Cycle 1, 2026-12-17T20:07Z (run hour 7)

1. **Q2 activated now (ACTIVATE), not at hour 72.** Its charter inputs exist: Q1 IMSRG(2) densities at e_dens 8 (products/Q1/densities, 15+ sets incl. B0 HF basis) and D1's T5-tested build (products/D1/BUILD). e_small 6 and 8 can be done now; e_small 10 waits for Q1's d10. Starting early gives Q2 slack before its hour-132 verdict. Cost: one more active agent thread. That matters because the agent usage limit already stopped the run for about 2 h (state/logs/pulse.log: Q1 cycle 4 limit=True, cycle 5 api_error 429, no cycles 18:07-20:07Z). I accept the cost, because the science schedule is the scarcer resource.
2. **No budget move.** CPU 208 of 3200 used at hour 7 (nat.py jobs); every thread is far inside its share (Q3 97/1300, Q1 72/600, Q4 34/500). Thread shares already sum to 3200. Revisit at the next cycle with the burn rate.
3. **No CONFIG_OVERRIDES.** The allocation is not near exhaustion.
4. **Segfault at emax_imsrg >= 9/10 goes to D1, not Q4.** crash11 shows it with EM1.8/2.0 NN-only (rc 139), so it is a code bug, not a hard-interaction feature, and D1 is the code thread. Time box: 2 cycles, 10 CPU node-hours. Q4 covers the hard interactions at e_small <= 8 meanwhile (B2 14 -> 8 runs for all hard interactions are rc 0 in Q1 products).
5. **Perturbative-triples fix goes to D1** (F-Q3-003/004). Q3 parked it as a "D-thread question", and no thread owned it. Triples are part of Q3's question, so it must be owned.
6. **D1 priority: transform first.** The xform tests failed (rc=1). They block B4/B5 at e_big 14 for both Q2 and Q3, the central comparison of the study.
7. **Q1 must remove the phase ambiguity before any subspace-angle finding.** MP2 (build e0f6d48) and B0 (baseline) densities come from different builds, and the alignment heuristic made the angles worse (Q1-4-D). The same-build rerun costs about 0.5 node-hours.
8. **Basis to carry forward: B2** (Q4, F-Q4-004), told to Q3 as the main MP2 basis. No disagreement between threads yet. Q4's verdict is spot-checked by a nat-checker this cycle; result in REPORT.md.
9. **D2: cap the m-scheme-reference debugging at 2 cycles**, then fall back to projection mode as the reference (charter allows "a clear statement of what is proven" at hour 144).
10. **G2/T4 is owned by Q2.** Nobody had run T4. Q3's B4/B5 runs stay pilots until it passes (PLAN.md gate G2).
11. **F-Q4-004 confirmed by the director's nat-checker**, with two caveats (B1-B2 gap grows with e_small; 16O NAT-vs-HF gap at es10 persists against the e14 reference). B2 stays the basis to carry forward.
12. **The crash is the top risk, and D1 works on it in parallel with the transform** (time box raised to 3 cycles / 15 CPU node-hours). It also kills EM1.8/2.0 NN+3N runs at es 12 / e14 (h1e12 rc 139 x4, ref14ca rc 134 'stack smashing detected' and 139, director read), while ref12 and 16O ref14 succeeded. Q4 must not resubmit the crashed sets until D1 reports.

## Cycle 2, 2026-12-18T10:07Z (run hour 21)

1. **Perturbative triples removed** from the charter's hour-192 milestone, from D1's ordered tasks, and from Q3's comparison (Matthias's steering of 2026-12-17). Decision 5 of cycle 1 is withdrawn. REPORT.md keeps F-Q3-003/004 only as a note for the new code, not as support for a verdict.
2. **The regular queue is named as the bottleneck.** Measured with sacct and squeue: submit-to-start about 7 h for the jobs of 02:11Z, 34 regular starts in about 12 h, 45 pending. Answer: short jobs to `shared`, no filler runs, and a GPU variant of the merged build. No CONFIG_OVERRIDES: the allocation is not short, and more allowed queues would not help.
3. **No budget move.** CPU 548 of 3200 booked at hour 21, including queued jobs. Largest shares: Q3 322 of 1300, Q4 124 of 500.
4. **Q5 not activated yet**, although Q2 has first results. Reason: its first real work (e_dens 8 against 10 at e_big 14) needs D1's transform, and the agent usage limit cut five cycles at 06:07Z. It should start when D2 closes or the transform is tested.
5. **Q2 gets one small extra set: frozen orbitals from the IMSRG(2) density.** Reason: for NNLOsat, B2 differs from B3 by up to 2 MeV at e_small 6, so B5 against B2 mixes the density with the orthogonalization. The frozen pair isolates the density. Limit 3 CPU node-hours. This is inside Q2's question, not a side inquiry.
6. **Q3 reads the Omega-splitting test first**, because the splitting moves E(IMSRG(2)) by as much as dE_N7 (F-Q3-004, F-Q3-008). Comparing bases before that would compare inside an unknown scheme error. A fallback form of the verdict is fixed for hour 120.
7. **D2 is told to close.** Its done criteria are nearly met at hour 21, and its cycles use the shared usage limit.
8. **Q1 is told to add the stack setting to hard12gpu** by editing the inner scripts. Reason: these are emax 12 runs; they hold the top queue priority, so resubmission would cost hours. I did not edit them, because the directory belongs to Q1.
9. **Q4's departure from CRASH.md accepted** (all crashed sets submitted at once). A crash ends a node early, and the queue wait is the larger cost.
10. **F-Q4-008 stays "likely" and its wording goes back to Q4.** The director's nat-checker confirmed all numbers and rejected three sentences. B2 stays the basis for Q3 (EM1.8/2.0 only). No basis is recommended for hard interactions until same8, same12, and ref14h are read.

## Cycle 3, 2026-12-19T00:07Z (run hour 35)

1. **This cycle takes the role of the pre-gap check** that Matthias's steering gives to the cycle due 21:07Z on 2026-12-18. That cycle ran late, and the next one would fall into the gap.
2. **The queue limit is the number of jobs, not a backlog of hours.** sacctmgr: MaxJobsAccruePU = 2 for regular, shared, and gpu_shared. sprio: two jobs per QOS carry age priority, all others have 0. This corrects the explanation in decision 2 of cycle 2. Consequence for the threads: few, full, long jobs; no needless resubmission; use each QOS.
3. **Q5 activated.** D1's transform is tested (F-D1-009, F-D1-011) and Q2 has results. Corrected within this cycle: Q2 queued the whole e_dens series itself at about 00:10Z, so Q5 starts with cheaper densities (looser eta_criterion), the cost table, and the recipe draft. Its jobs go to `gpu_shared` and `shared`, not to `regular`.
4. **Q2 gets two controls before any verdict on the new 16O gain:** equal spaces without truncation, and no splitting of the Magnus operator. Reason: the gain (0.06 to 0.08 MeV) is smaller than the basis dependence of IMSRG(2) in equal spaces (0.13 to 0.15 MeV, F-Q4-013) and smaller than the splitting effect (0.42 MeV on E(IMSRG(2)), runs/Q3/q3-spl-i2).
5. **Q3 submits B4/B5 at e_big 14 now.** It does not depend on q3-cut1. Q3's own version for the cut is accepted: (6,12) with the cut in place of (6,15), because the kept list is the same at e3max_imsrg 12, 15, and 18 (Q3's count, not checked by me).
6. **Q4 withdraws half of its new set b45.** Submitted in this hour (12 regular jobs). 24 of its 48 runs repeat runs that Q2 queued in the same minutes (args.txt compared). Q2 keeps B4/B5 at e_big 14, because they belong to its question; Q4 keeps the frozen variant and the MP2 densities at e_dens 10. Nothing further from Q4 before the gap.
7. **The rest of Q4's queue stays as it is.** Cancelling jobs to bring Q3 forward would gain little: q3-cut1 is at places 14 to 17 and should run inside the gap, and nobody can act on it before Sunday.
8. **No budget move and no CONFIG_OVERRIDES.** By the driver's table Q3 has used 269 of 1300 and all threads 556 of 3200 CPU node-hours. No thread is near its cap.
9. **D1 and D2 are exempt from the 30 h of gap work** and close after their last reads. Their criteria are met, and filler jobs would delay others.
10. **No separate nat-checker in this cycle.** I recomputed the 16O energy ratios from out.txt myself (runs/Q2/p12s, runs/Q4/ref14), and Q2's own checker confirmed the finding.
11. **The limit of 90 pending jobs is reached, and places are rationed.** nat.py refuses submissions of Q3 (four jobs) and Q2 (one job). max_pending_jobs is in the driver's config, and CONFIG_OVERRIDES.json accepts only qos_allowed and budget, so I cannot raise it. I did not cancel jobs of other threads, because rule 4 reserves that to their owners. Order of claims: Q3, Q2, Q4's rebuilt b45, Q5. Reason: Q3 comes first in the steering, and Q2's job is the control for the main result. Even without the new jobs, Q3 holds 11 pending jobs, one of them with 36 h.
12. **F-Q2-003 and F-Q2-004 were written and checked by Q2 in this hour.** They agree with my own reading of the energies, so the report now cites them.

## Cycle 5, 2026-12-20T05:07Z (run hour 64)

Cycle 4 (2026-12-19T14:07Z) was cut off by the usage limit and left no record.

1. **The ration of queue places is lifted.** The gap queue is done, and the limit of 90 is far away.
2. **CPU work goes to `regular` with full nodes.** This withdraws the advice of cycle 3 to use every QOS. Reason (sacct): `shared` started three of our jobs between 2026-12-19T08:00Z and now, while `regular` started all of its jobs 13 to 25 h after submission. Q2 cancelled its waiting `shared` jobs and moved them in this hour by its own decision; I confirm it.
3. **The verdict of Q2 rests on the truncation error inside one basis.** Reason: the error against HF is mostly an equal-space offset in 16O (F-Q2-005, s8im). The charter's ratio is still reported. My own finding D-001 collects the numbers of Q2 and Q4, and a nat-checker recomputed it, because it carries a cross-thread verdict. The numbers hold; title and two claims went too far and are corrected. The corrected text was not checked again.
4. **Frozen natural orbitals (B3) become the candidate recipe.** Reason: for NNLOsat in 16O they reach the hybrid basis of the IMSRG(2) density within 2 to 10% (D-001), and they equal B2 elsewhere (F-Q4-017). This changes the working recipe of Q5, which named B2.
5. **Q3 gets 16O NNLOsat as first priority, at most 80 node-hours.** Reason: for EM1.8/2.0 there is no better space whose gain could carry over, so EM1.8/2.0 alone cannot answer Q3. e_big 10 with both densities at e_dens 10, because an NNLOsat density at e_dens 12 does not exist yet and an e_dens below e_big would mix in the space effect (F-Q4-018).
6. **Q3's four (6,15) runs (96 node-hours) are accepted**, although my first version of the directive excluded them. Reason: the (6,15) run in B2 moves by only 0.083 MeV, so the series begins to close.
7. **Q5 tests a composite density** (MP2 outside e_dens, IMSRG(2) inside). Reason: the missing outer block costs as much as the density gains (F-Q4-018). It is inside Q5's question on the size of the density space. Limit 15 node-hours.
8. **Scope cuts:** EM2.0/2.0 and EM2.2/2.0 at e_big 14 in Q2, and the runs that Q4's b45 has already made. Q4 gets no new sets after b45c and closes.
9. **Q1's closing hour moves from 96 to 120**, because Matthias ordered the rerun of the 8 densities and they need 20 to 40 h plus queue time.
10. **No budget move, no CONFIG_OVERRIDES, no new activation.** CPU 904 of 3200 node-hours with queued jobs when I read the table at 05:09Z. Q3 has room for items 5 and 6 (414 + 96 + 80 of 1300). All threads are active or done.

## Cycle 6, 2026-12-20T19:07Z (run hour 78)

1. **Q3 reports the total energy E(N7) beside dE_N7.** Reason: for 16O NNLOsat the charter's criterion shows no gain, but the total energy at e_small 6 is 1.2 MeV lower with B4 than with B1 (D-002). The charter's criterion stays; the second measure answers what a user of the method needs. This was decided after the first NNLOsat numbers were seen, so it is an added measure and not a replaced criterion.
2. **Q3's request granted, NNLOsat limit of 80 lifted:** (6,12) at e_small 6 in four bases, 48 h booked instead of 36. Reason: the step to (6,12) is the largest one for EM1.8/2.0, and the EM1.8/2.0 runs already took 22 to 25 h.
3. **Q3 tests the basis dependence in equal spaces at emax 4** (limit 10 node-hours). Reason: the gap between B1 and B2 for NNLOsat (1.4 MeV in 16O) is the largest open uncertainty of Q4's recommendation, Q4 parked it for after Q3, and at emax 4 the three-body space (4,12) is complete and cheap.
4. **Q3 gets 40Ca NNLOsat at (4,9)** (limit 60 node-hours), after the 16O finding. Reason: cycle 5 made 40Ca depend on a difference in 16O, and the total energy shows one. One nucleus is not enough for the main claim.
5. **Q5 runs one iteration of the density (B6), limit 12 node-hours.** Reason: "is one pass enough" is in Q5's charter, the charter allows it if the budget does, and 60 of 250 node-hours are used. The derived argument covers e_small = e_dens only.
6. **Q5 splits the recipe** by whether e_small 10 is affordable. Reason: the advice "spend on e_small first" does not help IMSRG(3), where e_small is limited to 6 or 8.
7. **Q2 closes after d12o and d12ca, by hour 132; Q1 stays at hour 120.** Q2 must not wait for the 40Ca run that shares a job with 16O NNLOsat.
8. **B3 is carried forward for hard interactions although B4 has the smaller energy truncation error.** Reason: B3 keeps the HF reference, needs no density run, and the 181 against 110 keV at e_small 8 in 16O are small against the undecided 1.3 MeV between the two reference states.
9. **D2 is not reopened.** Its milestone allows a statement of what is proven, and the report has it.
10. **No budget move, no CONFIG_OVERRIDES, no activation.** CPU 1115 of 3200 node-hours (driver's table); Q3 stays below 1300 with the new work (587 + 48 + 10 + 60).
11. **D-002 checked by a nat-checker,** because it carries a cross-thread verdict.
    Result: all numbers confirmed; title and three claims narrowed. Main correction: B3 gives 96% of the B5-B2 gain, so that gain is not specific to the IMSRG(2) density. This supports item 8. The corrected text was not checked again.
12. **In the (6,12) NNLOsat set B3 replaces B2** (changes item 2). Reason: after the check of D-002 the open question for the recipe is B5 against B3, and one node holds four runs. The step of B5 against B2 at (6,12) is therefore not measured for NNLOsat.

## Cycle 7, 2026-12-21T08:07Z (run hour 91)

1. **D-003 written: the N7 correction hardly depends on e_small at a fixed three-body space.** Reason: Q5's recipe recommends an IMSRG(2) density for 40Ca NNLOsat because it takes IMSRG(3) as limited to e_small 6 or 8. Q3's own numbers show that only the IMSRG(2) part converges slowly, and that part is cheap at e_small 10 to 12. No thread had written this down. A nat-checker checked it, because it changes the recipe.
    Result: numbers and claims 1 and 2 confirmed, one secondary number corrected (0.09 to 0.41 MeV for mixing the schemes). Claim 3 ("cheapest route") not confirmed: no cost advantage is shown, only 6 -> 8 is tested, and the splitting is untested in 40Ca. It is now called a candidate route everywhere. Fixed now, before the e_small 10 runs end: it becomes a recommendation only if the error from 6 to 10 stays below 0.3 MeV in 40Ca. Reason for 0.3: it is below the 0.48 MeV that the density still changes at e_small 8. The corrected text was not checked again.
2. **Q3 gets three new sets, at most 94 node-hours:** the recommended bases at e_big 14 in N7, (8,9) at e_small 8, and 40Ca at (6,9) with an unsplit B3 pair at (4,9). Reason: the recommended recipe was never run in IMSRG(3), D-003 rests on a fixed three-body space, and 40Ca has only emax_3body_imsrg 4. CPU is at 1163 of 3200 node-hours with 113 hours to the freeze, so node-hours are not the limit.
3. **No rerun of Q1's 40Ca NNLOsat density if it is cut.** Reason: it would end about 40 h before the freeze, and no verdict rests on it. Q2's 16O test at e_dens 12 is running.
4. **Hour 132 corrected to 2026-12-23T01Z** for Q2 and Q3, which used 12-22T13Z (hour 120). Q3 gains 12 hours for its unsplit controls.
5. **Q2's criterion is reported as "met formally by B5 in 16O at e_small 8 and 10".** My report of cycle 6 said it passes only for EM1.8/2.0 at 12 -> 8. Q2's check of its whole answer found more cases; the direction of the verdict does not change.
6. **HANDOVER.md started** from Q5's recipe.md and the finding files.
7. **No budget move, no CONFIG_OVERRIDES, no activation.** Q3 stays below 750 of 1300.

## Cycle 8, 2026-12-21T22:07Z (run hour 105)

1. **All milestones up to hour 105 are met; no scope cut.** Next: hour 120 (Q1 closes, Q4 done, Q5 active), hour 132 (Q2 verdict, Q3 EM1.8/2.0 verdict). Q1's 40Ca NNLOsat density (63517552) is still running, limit 12-22T05:34Z; the cycle-7 rule (no rerun) stands.
2. **The D-003 route test from e_small 6 to 10 in 40Ca is read by the director, not left to Q3's next cycle.** Reason: Q3 is held by the driver's cap of 6 cycles per UTC day until 00Z, the runs (q3-nnlo-e10) are finished, and the test decides a recipe row of Q5. B3 misses the direct run by 0.146 MeV from e6 (0.046 from e8), below the 0.3 MeV fixed in cycle 7. Written as an addendum to D-003 and sent to a nat-checker, because it turns a candidate into a recommendation. Result: numbers and settings confirmed; missing limit added (fixed three-body space builds in a weak e_small dependence), not rechecked. q3-nnlo-89 added to the withdrawal conditions for Q5.
3. **Q5 may write the route as a recommendation with its limits** ((4,9), default splitting, e_big 10, energies), withdrawn to "candidate" if (6,9), unsplit B3 or e_big 14 give a miss above 0.3 MeV. Reason: the rule fixed in cycle 7 before the e_small 10 data existed.
4. **Cycle cap noted, not changed.** Q1, Q2, Q3 used their 6 cycles on 2026-12-21; config.json is not mine to change, and CONFIG_OVERRIDES covers only qos and budget. Directive: read several jobs per cycle and keep one in reserve on 12-22, the day before Q3's verdict.
5. **N7 offset at e_small 10 in 40Ca (B5 - B2 +0.239 MeV against +0.045 in IMSRG(2)) goes to the open risks, no run.** Reason: it bears on the size of pure/hybrid differences in N7, not on the charter criterion, and every Q3 node is busy until 12-23.
6. **No budget move, no activation, no CONFIG_OVERRIDES.** CPU 1203 of 3200 node-hours, GPU 15 of 15000 (nat.py jobs); Q3 730 of 1300 booked with all its sets in.

## Cycle 9, 2026-12-22T11:07Z (run hour 118)

1. **Milestones to hour 120 met; Q1, Q2, Q3, Q4, D1, D2 are done, Q5 waits for its wake-up at 2026-12-23T03Z.** Q3 closed at hour 113, ahead of its hour-192 milestone, with the charter table (39 cases, F-Q3-024 checked) and the EM1.8/2.0 verdict. No scope cut. Q2's verdict (hour 132) is in. Steering of 2026-12-20 is fulfilled (Q1's emax 12 CPU densities in products; Q5's cheapd and cheapb read).
2. **The route of D-003 stays a recommendation, narrowed: from e_small 8 where the three-body space is (6,9) or larger; from e_small 6 only at (4,9).** Reason: in 40Ca NNLOsat at (6,9) the B3 step of dE_N7 from e_small 6 to 8 is -0.275 MeV (F-Q3-023, addendum of cycle 29), below the 0.3 MeV withdrawal limit but close to it, and B4 is at -0.359. The other withdrawal tests pass: q3-nnlo-89 B3 -0.043 MeV (growing three-body space, 16O), unsplit B3 at (4,9) +0.031, e_big 14 misses 0.117 (B3x14) and 0.198 MeV (Q5 density) from e6. The (6,9) addendum is sent to a nat-checker because it moves a recipe row. Result: numbers confirmed; the 0.3 MeV reading at (6,9) is not resolved against the Omega splitting (shifts up to about 0.10 MeV at (4,9)); this supports not recommending e_small 6 there. q3-nnlo-89 (-0.043, not checked by Q3) sent to a second checker: confirmed (B3 -0.043 MeV), limits: default splitting only, e3max_imsrg 9 only.
3. **Q3 reopens for one job: 40Ca NNLOsat at (6,9), e_small 10, default splitting, B3 first, then B2, B1, B5 (one node, at most 24 node-hours).** Reason: the route from e_small 8 is not tested at (6,9) (no e10 run there), and it is now the recommended form. CPU is at 1135 of 3200 with 83 hours to the freeze; Q3 at 653 of 1300. The IMSRG(2) partners at e_small 10 exist (q3-nnlo-e10). One retry at half dsmax per RULES 9.
4. **D2's parked part of check 3 stays parked.** Reason: D2's milestone allows a statement of what is proven; the handover carries it as a limit.
5. **Q5 closes at its 2026-12-23T03Z cycle, not at 12-24T12Z.** Reason: the sets it was told to wait for (q3-eb14, q3-nnlo-89, q3-ca-69) are read by Q3. It comes back once at 2026-12-25T13Z (hour 192) for the (6,9) e10 result.
6. **No budget move, no CONFIG_OVERRIDES, no new activation.** CPU 1135 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle).

## Cycle 10, 2026-12-23T01:07Z (run hour 132)

1. **Nothing new to read: no job finished and no thread committed since cycle 9.** Q2's hour-132 verdict and Q3's EM1.8/2.0 verdict were already in at cycle 9; milestones to hour 132 are met.
2. **Q3's (6,9) e_small 10 job is not submitted yet, and I do not force it.** Reason: Q3's last cycle (12-22T07Z) came before the directive of cycle 9; a done thread is called again 24 h after its last cycle (nat.py, `done` hint), so about 12-23T08Z. ACTIVATE cannot speed this up (Q3 is already active), and the driver's state is not mine to write. That still leaves the job about 41 h of slack to the freeze (12-26T01Z) for queue plus about 12 h of run time.
3. **Fallback for Q5's wake-up at hour 192:** if the job has not finished by then, Q5 writes "(6,9) from e_small 8: not tested" in recipe.md and closes; the director reads the job when it ends. Reason: Q5 must not hold its answer for one run, and the recommendation at (4,9) does not depend on it.
4. **No budget move, no CONFIG_OVERRIDES, no activation.** CPU 1135 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle).

## Cycle 11, 2026-12-23T15:07Z (run hour 146)

1. **On track; no new results.** Q3 submitted the (6,9) e_small 10 job in its cycle 31 (job 63746360, runs/Q3/q3-ca69-e10), running since 09:32Z. At 15:07Z all four bases are at flow step 28, s about 6.1, after 5.5 h (flow files, measured). The e8 B3 run took 46 steps in 5.6 h; the e10 steps take about 0.2 h each now, so the end is expected near 19Z to 21Z today (derived). No sign of non-convergence so far; the energies still fall smoothly.
2. **The director reads the result in its next cycle (about 2026-12-24T03Z) if the job has ended, as in cycle 8.** Reason: Q3 is done and is next called about 12-24T09Z; reading it earlier gives the check time before Q5's wake-up at 12-25T13Z. Q3 still writes its own addendum and checker; the director's reading goes into D-003 as an addendum with one nat-checker for the B3 miss from e8, because it decides a recipe row.
3. **No budget move, no CONFIG_OVERRIDES, no activation.** CPU 1159 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle). Q3 677 of 1300 booked including this job.

## Cycle 12, 2026-12-24T04:07Z (run hour 159)

1. **Q3's (6,9) e_small 10 job (63746360) is read.** Director's own reading from the raw out.txt files (four N7 at e10, eight N7 at e6/e8, twelve IMSRG(2) partners; all four e10 flows rc 0, ||Eta|| < 1e-3, no BCH warning): the route from e_small 8 misses the direct run by 0.004 / 0.044 / 0.051 / 0.070 MeV (B2/B1/B3/B5), from e_small 6 by 0.21 to 0.37. Equal to Q3's F-Q3-023 addendum of cycle 33. Written as D-003 addendum of cycle 12. Reason: it decides a recipe row, so the director reads it directly as planned in cycle 11.
2. **One nat-checker on the addendum (B3 row and claim 6)**, although Q3's own checker already confirmed the same numbers. Reason: the charter asks for a checker for any claim carrying a verdict, and the director's addendum is a separate record; cost is small.
3. **Route stays a recommendation:** from e_small 6 at (4,9), from e_small 8 at (6,9). Q5's cycle-10 fallback is replaced by a cycle-12 directive (record the numbers, close). Done-thread rule (directive 6) amended to cover items marked after cycle 9, so Q5 acts on it.
4. **No budget move, no activation, no CONFIG_OVERRIDES.** All threads done except Q5's wake-up; nothing waits for inputs. CPU 1145 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle). No new compute is useful before the freeze: the open risks (three-body truncation, splitting) need runs beyond the remaining 45 h.
5. **Checker of the cycle-12 addendum: numbers confirmed.** Applied its corrections (||Eta|| range; B4 not run at (6,9) e10 stated; B3 e6 miss 0.326 not resolved against the splitting; split histories as a limit) to D-003, REPORT.md and the Q5 directive. Not rechecked. No new B4 run ordered: the route is a B3 recipe, B3 and the three other bases are far below 0.3 MeV from e8, and a B4 e10 run (about 10 h, 1 node) adds no recipe decision.

## Cycle 13, 2026-12-24T18:07Z (run hour 173)

1. **Nothing to read: no job finished, no job running, all seven threads closed.** Q5 closed early, in its cycle 14 (2026-12-24), with the (6,9) route numbers in ANSWER.md (0.051 MeV from e_small 8 with B3, 0.326 from 6; read this cycle). So its 2026-12-25T13Z wake-up has no task left. I add no directive for it: the cycle-12 item is already fulfilled.
2. **No new compute before the freeze (2026-12-26T01Z).** Reason: as in cycle 12, the open risks (three-body truncation, splitting, N7 offset between bases) need runs of one to two days at (6,12) or larger, longer than the 31 h left to the freeze plus queue time, and no answer would change.
3. **REPORT.md and HANDOVER.md brought to final form for the content we have.** Outdated "open" and "running" lines (Q1 40Ca emax 12, Q2 d12o/d12ca, Q3 matched (6,15) pairs, Q5 closing date) replaced from the threads' final ANSWER.md files; the Q2 charter sentence corrected (met once in 40Ca, formally, F-Q2-019); the NNLOsat three-body step (4 to 9% larger in B4/B5) and the (6,9) N7 offset (+0.331 MeV) added. No new verdict, so no checker. These are copies of checked or thread-marked findings, labelled as in the sources.
4. **No budget move, no activation, no CONFIG_OVERRIDES.** CPU 1145 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle).

## Cycle 14, 2026-12-25T08:07Z (run hour 187)

1. **Nothing new to read: no job finished or running; only Q3 (cycle 34, no work) and Q5 (cycle 15, wording of the (6,9) route row completed, B4 not run at e_small 10) committed since cycle 13.** No answer changed; Q5's new wording already matches REPORT.md.
2. **No new compute before the freeze (12-26T01Z, 17 h away), no budget move, no activation, no CONFIG_OVERRIDES.** Reason as in cycles 12 and 13: the open risks need runs longer than the time left, and no answer would change. CPU 1145 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle).
3. **REPORT.md read through for a reader outside the run; method section completed** (solver settings, splitting of Omega with omega_norm_max 0.25 against 50000, IMSRG(3)-N7 commutator list, notation (a,b), the route and its 0.3 MeV withdrawal limit, origin of B1/B2, run files). Sources: experiment/framework/INPUTS.md, main/experiment/knowledge/imsrg3-n7-recipe.md, Q2/Q4 findings for omega_norm_max. A sentence naming the generator was not supported by a file I read and was replaced by "code default, not varied". No new verdict, so no checker.

## Cycle 15, 2026-12-25T22:07Z (run hour 201)

1. **Nothing new to read: no job finished or running; since cycle 14 only Q2 (28), Q4 (20), D1 (20), D2 (25) committed, each "no action, done".** No answer changed (git log and diff stat of each lead branch, this cycle).
2. **No new compute before the freeze (12-26T01Z, 3 h away), no budget move, no activation, no CONFIG_OVERRIDES.** Reason as in cycles 12 to 14. CPU 1145 of 3200, GPU 15 of 15000 (nat.py jobs, this cycle).
3. **HANDOVER.md read through for the code authors.** Added a section "Where the prototype is" (density hook, flags, kept-triple list, builds, knowledge files) from D1 and D2 ANSWER.md, and two rules from them (cut applied on the truncate path, F-D2-004; model-space copy keeps its orbit lookup, F-D1-004). Every flag name checked by git grep in commit 43f9269 (branch nat-experiment/D1.density-io); they are not in the lead branches' source. No new verdict, so no checker.

## Cycle 16, 2026-12-26T11:07Z (run hour 214, after the freeze)

1. **Nothing new to read: no job finished or running; since cycle 15 only Q1 (28), Q3 (35), Q5 (16) committed, each "no action, done".** No answer changed (git log and diff stat of each lead branch, this cycle).
2. **After the freeze only REPORT.md and HANDOVER.md are worked on.** No budget move, no activation, no CONFIG_OVERRIDES, no directive.
3. **HANDOVER.md: added "How to reproduce one recommended run"** (16O EM1.8/2.0 B3 e_big 14 e_small 10, runs/Q4/hard10/em1820_o16_B3_eb14_es10): binary, environment, args, basis flags (B1 `basis=NAT`, B2 `+use_HF_reference_in_NAT=true`, B3 `+NAT_frozen=true`, seen in runs/Q4/hard10/job_00*.sh), and measured result (rc 0, Core Energy -127.054812 MeV, wall 1:10:57, peak RSS 80.5 GB; 0.30 CPU node-hours derived, equal to Q5's recipe table). Reason: the planned last item of cycle 15; it lets the code authors run a known reference. Copy of raw files, no verdict, so no checker.

## Cycle 17, 2026-12-27T00:07Z (run hour 227, after the freeze)

1. **Nothing new to read: no job finished or running; since cycle 16 only D1 (21), D2 (26), Q2 (29), Q4 (21) committed, each "no action, done"; newest finding in any thread is from 12-23 (F-Q3-023).** No answer changed (git log of each lead branch and findings listings, this cycle).
2. **No edit to REPORT.md or HANDOVER.md.** HANDOVER.md read through again (items 1 to 14, tests, not proven); every item cites its findings and the steering of 2026-12-17 on triples is reflected (item 8, REPORT open risks). Reason: cycle 16 decided a cycle with nothing new may close without edits; editing finished text without new evidence adds risk, not value.
3. No budget move, no activation, no CONFIG_OVERRIDES, no directive. CPU 1144.9 of 3200, GPU 14.8 of 15000 (nat.py jobs, this cycle).

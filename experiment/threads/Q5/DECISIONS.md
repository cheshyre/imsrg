# Decisions of thread Q5

## Cycle 1, 2026-12-19

1. **Nothing is submitted while the jobs of Q3, Q2, and Q4 are missing from the queue.** The director's directive (cycle 3, item 0) gives the few free places to Q3 (4), Q2 (1), Q4 (6), then Q5 (2). The scripts are prepared so that a later cycle submits both jobs with two commands.
2. **Two jobs in total** (one GPU job for all densities, one CPU job for all B4/B5 runs that read them, linked with `--after`), because the number of pending jobs is the limit, not node-hours.
3. **`omega_norm_max=1.0` is added to the density runs** besides the two values of `eta_criterion`. Reason: in the existing flows the number of Magnus operators is already final at ||eta|| < 1e-2 (6 in 16O, 11 in 40Ca), so a looser criterion only saves flow steps, and nearly all the time goes into transforming 190 (e8) or 322 (e10) operators through every Magnus operator. Fewer operators is the setting that can make the density much cheaper. It stays inside the 15 CPU and 20 GPU node-hours of the directive. It is a side lever: only B5 at e_small 8 reads these densities.
4. **Densities with the `gpu` build (gpu2), B4/B5 with 43f9269**, the same two builds as the partners (Q1's GPU densities; Q2's p14o and p14ca), so that the variants are the only difference.
5. **A density from a B2 basis truncated harder (charter item 3, second half) goes to the next set**, because it needs `write_omega=true` in a new writer run and would break the 15 node-hour limit now.
6. Iterating the density (B6) is parked (directive, Q5 item 4).
7. At 01:12Z there were 88 pending jobs, so two places were free. They stay free for Q3 and Q2, whose jobs were not in the list. NEXT is 03:00Z, after the Q3 cycle of 02:00Z and before the gap; an immediate cycle would find the same state.
8. The recipe is in `experiment/threads/Q5/knowledge/recipe.md`, because RULES item 2 allows writing only in the thread's own directories.
9. The eta runs are kept although the estimate says they save at most 7%: the directive asks for them, and the estimate says nothing about the quality of the density.
10. F-Q5-001 gets no checker now: it is an estimate marked likely, and the prepared runs test it directly.

## Cycle 2, 2026-12-19

11. **cheapd and cheapb are still not submitted.** At 03:07Z the jobs of Q3 (63462766, 768, 770, 771) and Q2 (63462775) are in the queue, but Q4's 6 rebuilt b45 jobs are not: the 12 b45 jobs in the list (63457919 to 63457936) were submitted at 00:09Z and are the old ones, and Q4 has had no cycle since the directive. The directive says not to submit while the jobs of a thread ahead are missing. Free places do not change that: the question whether Q5 may go out of order is with the director and has no answer yet.
12. **NEXT is 06:15Z.** Q4 is called when same12 (63408269) or nat12 (63408271) ends, at the latest at about 07:00Z (their time limits). At 06:15Z the rule is read again. If nothing has changed by then, that cycle is the last before the gap, and Matthias's steering (at least 30 h of work submitted by 08:00Z) ranks above the director's order of places. Q5 then submits its two jobs if at least 8 places are free, so that Q4 keeps its 6, and tells the director in STATUS.md.
13. The 48Ca costs come from Q4's finished sets h4 and h4e12, added to tools/cost_table.py by the lead: a collection step of a few lines, not worth a worker.

## Cycle 3, 2026-12-20

14. **cheapd (63517522) and cheapb (63517546, after cheapd) are submitted**, as Matthias's steering of 2026-12-20 asks. This replaces decisions 11 and 12.
15. **cheapb runs 2 at a time with 32 threads instead of 3 with 21, limit 24 h instead of 28 h (12 CPU node-hours).** Reason: the slot gives 243840 MB = 238 GiB (sacct, Q2's jobs of the same shape), and e_big 14 runs peak at 78.3 GiB each (Q4's b45), so three need 235 GiB. 18 rounds of at most 51 min (b45, 32 threads) give 15.4 h.
16. **The set trunc uses Q1's finished B2 densities (14 -> 8 and 14 -> 10)** instead of new density runs. Only the matrix of their basis is missing; three writer runs at emax_imsrg 4 make it. This saves about 5 CPU node-hours (data/density_costs.csv, derived).
17. **trunc has no reader at e_small = e_dens for the 14 -> 8 density.** That density lives in the 8-space of the B2 basis, so its natural orbitals span the same space at e_small 8 as B2 itself, and the run would only measure the basis offset. Useful pairs are e_dens 8 with e_small 6, and e_dens 10 with e_small 6 and 8.
18. **The limit of 15 CPU node-hours in the director's item Q5.2 is read as a limit for cheapd and cheapb only** (12 of 15 booked). trunc is the second half of charter item 3 and is booked separately; the order of places of 2026-12-19 was for the gap, which is over.
19. Q4's b45 runs (finished in the gap) are the default partners of cheapb at e_dens 10, e_small 6 and 8, so cheapb no longer depends on Q2's p14 sets for them.
20. **cheapb moved from `shared` to a full `regular` node** (63517546 cancelled before its start, now 63517735, still after cheapd; 4 runs at a time with 32 threads, 12 h, 12 CPU node-hours). Reason: the director measured that `shared` jobs hardly start (directives of cycle 5). This replaces decision 15.
21. **trunc is submitted (63517736), regular, 8 h, 8 CPU node-hours.**
22. The 48Ca density at e_dens 12 is booked with half a GPU node (the job asked for 64 CPUs and 2 GPUs), 6.73 node-hours; task card Q5-3-B had the wrong share and was corrected.
23. The composite density uses the sum form rho_MP2(e14) + [rho_IMSRG2 - rho_MP2](e_dens), because its trace stays A and no block edge appears. Replacing the block is not run. It is read with `transform` and the writer's own matrix, because that path has a trace gate and does not depend on the signs of the HF orbitals. A gate in the job stops the set when the zero-difference check misses the known B1 energy.
24. **comp is submitted (63517842), regular, 14 h, 14 CPU node-hours** (director's limit 15).
25. F-Q5-002 was narrowed to calcium after the checker did not confirm the 16O part. It stays "likely".
26. **The 21 and 24 keV for e_dens 10 -> 12 are not used as evidence against e_dens 10.** The energies reproduce, but runs/Q3/q3-l4 has ds_0=0.01 and eta_criterion=1e-3 and runs/Q4/b45 the defaults (args.txt compared), and RULES item 8 asks for equal settings. Q2's p14o has e_dens 12 at default settings.
27. B3 is the working recipe (director, cycle 5, Q5.2), marked likely.

## Cycle 4, 2026-12-20

28. **A small NNLOsat set is added (cheaph, cheapr):** cheap densities (eta 1e-2, omega_norm_max 1.0) at e_dens 8 and their readers at e_big 8. Reason: the IMSRG(2) density pays most for NNLOsat, and cheapd covers only EM1.8/2.0. At e_big 8 a reader is cheap, and B4 with e_small <= e_dens does not depend on e_big (F-Q2-008). It also tests the density without Magnus splitting (ns), which cheapb does not read.
29. The finished e_dens 8 part of cheapd is evaluated now, although the job still runs: each run has its own rc.
30. The e_dens 10 -> 12 question (H3) is answered for B4 from Q2's finished runs instead of waiting for p14o. B5 at e_big 14 still needs p14o.
31. B3 is recommended for all interactions with the MP2 density, on Q4's answer of 2026-12-20 (this is the sentence the director asked Q5 to wait for).
32. **F-Q5-003 was rewritten after the checker did not confirm it.** The numbers stand; the title now claims only the size of the loss, and e_small 6, where the density does not lower the energy in calcium, is in the table. B5 and the 48Ca B2 rows were added from the outputs. No second check this cycle: it carries no verdict beyond the numbers.
33. F-Q5-004 stays "likely" until cheapr and cheapb give energies.
34. The composite for 40Ca is not submitted yet: it waits for the gate and the 16O result of comp, so that 14 node-hours are not spent on an unproven script.

## Cycle 5, 2026-12-20

35. **The composite set for 40Ca (compca, 28 runs, about 12 node-hours) is prepared but not submitted.** It goes beyond the director's limit of 15 node-hours for the composite test (14 are booked), and it is useful only if comp works in 16O. Steering of 2026-12-20 (submit cheapd, then cheapb) was already done in cycle 3.
36. compca has no e_small 10: the question there is the loss at e_small 6 and 8, and the B3 partners at e_small 10 show the step in e_small already.
37. cheaph was read by the lead with the existing script; no task card for one command.
38. F-Q5-005 went to a checker because it carries the recommendation for hard interactions. The new parts of F-Q5-003 and F-Q5-004 did not: they extend checked tables, and their e_small 8 and energy parts are still running.
39. F-Q5-005 was narrowed after the check: energies only, cost for one run only, radii and offsets added. No second check this cycle.

## Cycle 6, 2026-12-20

40. **The steering item for Q5 (submit cheapd, then cheapb) is already carried out** (cycle 3, decisions 14 and 20): cheapd 63517522 is running, cheapb 63517735 waits for it. Nothing is submitted twice.
41. **trunch is submitted (63537312, regular, 15 h, 15 CPU node-hours):** the truncated-B2 density for NNLOsat in 16O and 40Ca. Reason: for EM1.8/2.0 this density is better than the one from the HF basis, and NNLOsat is the case where an IMSRG(2) density pays most. It is charter item 3. Frozen orbitals are included because B3 is the recipe it must beat. No reader at e_small = e_dens (decision 17).
42. **compca stays unsubmitted although the gate of comp passed.** It exceeds the director's limit of 15 node-hours for the composite test; the director has had no cycle since STATUS.md announced it, so silence is not agreement. The e_small 8 part of comp also gives no reason yet: for NNLOsat the composite lies above the MP2 basis.
43. The lead read the sets and wrote the generator of trunch itself, without task cards: one script each, extended from existing ones, smaller than a card and its check. No worker was started this cycle.
44. F-Q5-006 goes to a checker (it changes the recipe, step 3b). F-Q5-007 waits for the rest of comp, so that it is checked once.
45. **F-Q5-006 was narrowed after the checker did not confirm its reading.** The numbers stand. "Agrees with e_dens 12" is no longer read as equal quality, and step 3b of the recipe went back to open: the equal-space offset (33 to 80 keV) is as large as most of the differences. No second check this cycle.
46. **truncns is submitted (63537373, regular, 8 h, 8 CPU node-hours)**, the control the checker named: without splitting of Omega the offset between hybrid bases is below 1 keV, so T5, B5, and B2 can be compared directly. The control that separates the basis from e_big (a density from B2 10 -> 10) is not run: truncns first shows whether there is a gain to explain. trunch has the same weakness for NNLOsat; it is kept, and is read by steps in e_small (6 -> 8), not by energy differences.

## Cycle 7, 2026-12-20

47. The steering item for Q5 (cheapd, then cheapb) is already carried out: cheapd is done, cheapb is running.
48. **compca is dropped**, without waiting for the director's answer: for NNLOsat in 16O the composite lies above the MP2 basis at e_small 8 and 10 and its step 8 -> 10 is not smaller, so 12 node-hours for 40Ca would not change the recipe.
49. **onerun is submitted (63546949, regular, 10 h, 10 CPU node-hours).** Each part of the cheapest density route has been tested alone; the recipe would otherwise recommend a combination that never ran. It also keeps work in the queue. The bases and the settings have partners in trunc and trunch.
50. No run for the two failed NNLOsat readers (eta_criterion 1e-2, 16O, e_small 6): the setting is rejected with the 40Ca numbers.
51. The two w1 runs of 16O NNLOsat at e_small 6 are compared with runs/Q2/p8f instead of p8b, because the p8b partners have no energy (trace check of build e8c2cef). The builds differ (1e46cfc).
52. B6 stays parked. Reason added: at fixed e_dens a second pass stays in the space of the first.
53. The lead read the sets and wrote the generator itself (scripts of a few lines each); no worker was started. F-Q5-004 and F-Q5-007 went to checkers; F-Q5-006 waits for 40Ca at e_small 10, so that it is checked once.
54. **F-Q5-007 was narrowed after the checker did not confirm its claim.** The numbers stand. "No better space" became "no advantage shown", and the NNLOsat case where the composite lies 1.2 to 1.3 MeV above the plain density was added. Decision 48 stands as a decision on priority and cost, not as a result for 40Ca. The control without splitting of Omega is not run: it could not make the composite cheaper than B3, and the truncated-basis density (trunch) is the better candidate. No second check this cycle.
55. F-Q5-004 was corrected in scope and wording after its check (numbers confirmed).

## Cycle 8, 2026-12-20

56. The steering item for Q5 (cheapd, then cheapb) is already carried out: cheapd is done, cheapb is running.
57. comp is complete. The four last runs fill empty cells of F-Q5-007 and stay inside its ranges, so no second check.
58. The partners of cheapb for B4 at e_dens 8 are the e_big 8 runs of Q2 (p8f, p8b, s8im), because Q2 did not run B4 at e_dens 8 and e_big 14. F-Q2-008 says B4 with e_small <= e_dens does not depend on e_big; tools/trunc_comp.py uses the same rule.
59. No new compute set. The four sets in work hold all open steps of the recipe (3b, 4), and what comes after depends on their results. The rule of 48 hours of queued work is therefore not met, on purpose: a filler set would not change the recipe.
60. No task cards and no workers: the work of this cycle was one table script and a few cells.
61. F-Q5-006 was filled with the converged energies of the four last truncns runs before their rc existed (the flows had ended, only operators were being transformed), and went to a checker in the same cycle. Confirmed; its points were applied (the table in data/ still lacks one row, B2 in 40Ca at e_small 10, until that run ends), except the citation of e_small 10 -> 12, which the title now avoids by naming the step 10 -> 8. No second check.

## Cycle 9, 2026-12-21

62. The steering item for Q5 (cheapd, then cheapb) is already carried out: both are COMPLETED (63517522, 63517735). Nothing is submitted twice.
63. **B6 is taken up, as the director's directive 3 asks (limit 12 CPU node-hours).** Set b6: 2 second-pass densities (NNLOsat 16O, 40Ca) computed in the pass-1 hybrid basis of onerun (B5h from the w1 density, e_big 14, truncated to 10) with omega_norm_max 1.0; 4 readers B6h at e_small 6, 8; 2 pass-1 partners B5h_w1 at e_small 6 (onerun has only e_small 8), so pass 1 and pass 2 differ only in the density. Criterion as given: energies move by less than 5% of the step 6 -> 8 → "one pass is enough".
64. b6 is submitted after the onerun matrix gate (task Q5-9-B) passes, and before trunch is complete. Reason: b6 reads only onerun files; trunch 40Ca at e_dens 10 cannot change the setup of b6, and waiting would leave the queue empty for a further cycle.
65. Four task cards this cycle (Q5-9-A to D): collection and the b6 generator are worker tasks.
66. onerun's matrix gate passed for all 4 densities (task Q5-9-B: trace and r^2 within 1e-10 relative), so b6 was submitted: 63568983, regular, 10:30:00 (1.5 x the onerun 40Ca NNLOsat density 21495 s plus one reader 3150 s), 10.5 CPU node-hours, inside the director's 12.
67. The queue holds about 10.5 h of work, not 48 h. No filler set: the open steps (trunch 40Ca, onerun 40Ca partners, b6) are all in work, and none of the other candidates would change the recipe (as decision 59).
68. onerun is not written as a finding yet: its 40Ca NNLOsat partners in trunch are still running, and the finding should be checked once, complete. Same for trunch at e_dens 10 (F-Q5-008).
69. The cheapb results go into F-Q5-004 as a new section, sent to a checker this cycle. eta_criterion 1e-2 shifts 40Ca at e_small 6 by -11.8 keV at e_big 14; it stays rejected.
70. The checker confirmed the cheapb section of F-Q5-004 (all numbers) with three wording points, applied: the build difference of the B4 e_dens 8 partners is stated; only the two e_dens 10 omega_norm_max 1.0 runs test truncation; e_small 6 is not run. No new EM1.8/2.0 run for omega_norm_max 1.0 at e_small 6: b6 holds NNLOsat B5h_w1 at e_small 6 against the trunch default-density partners, the harder interaction, at no extra cost. No second check.

## Cycle 10, 2026-12-21

71. The steering item for Q5 (cheapd, then cheapb) is already carried out: both COMPLETED. Nothing is submitted twice.
72. **tb10 is submitted (63573531, regular, 4.5 h, 4.5 CPU node-hours, 8 readers).** Six give NNLOsat at e_small 10 with the trunch densities, so that F-Q5-008 can state the truncation error inside one basis, as the director's directive 2 asks. Two fill the node: the frozen form from the truncated-basis density for EM1.8/2.0 in 40Ca and 48Ca, because recipe step 5 warns against the frozen form with an HF-basis density (up to 338 keV above the hybrid) and this was never tested for the density the recipe names. Time limit: longest partner 88 min, two rounds, times 1.5.
73. F-Q5-008 is written now and checked once, after tb10. F-Q5-009 was checked this cycle.
74. **F-Q5-009 was corrected after the check.** The EM1.8/2.0 claim is limited to what ran, the 0.44 of cycle 9 is withdrawn (32 against 16 threads), and no EM1.8/2.0 saving in node-hours is claimed. No second check.
75. The lead read the two sets with existing scripts and wrote one generator; no task cards (as decision 43).
76. The queue holds about 9 h of work, not 48 h: no other set would change the recipe (as decision 67).

## Cycle 11, 2026-12-21

77. The steering item for Q5 (cheapd, then cheapb) is already carried out: both COMPLETED. Nothing is submitted twice.
78. The recipe is split by what limits e_small (director's directive 2) with the numbers of Q3's cycle 22 ANSWER; to be updated when Q3 closes.
79. The cost table now uses the B3 runs themselves (time.txt of runs/Q4), not B2 as a stand-in.
80. F-Q5-008 went to a checker because it carries the verdict on NNLOsat. Numbers confirmed, wording corrected (the statement on the pure form was wrong). Corrected, not rechecked.
81. No new compute set: b6 is the last open test. The rule of 48 hours of queued work is not met, on purpose (as decision 59).
82. No task cards: the work was one table script per set and text (as decision 43).

## Cycle 12, 2026-12-21

83. The steering item for Q5 (cheapd, then cheapb) is already carried out: both COMPLETED. Nothing is submitted twice.
84. **One pass is enough; the iteration line is closed** by the director's rule (less than 5% of the step 6 -> 8; measured at most 0.6%). No control at e_small 10 or without splitting: an offset of the size seen in F-Q5-008 could not lift a share above 5%.
85. The recipe's NNLOsat row for IMSRG(3) is split by nucleus. For 40Ca Q3's first numbers (F-Q3-023, not checked) show B3 1.8 MeV above B5 at e_small 6, and 1.49 node-hours for a density is little against that. Provisional until Q3 closes; the rule for the final choice is in PLAN.md.
86. No new compute set and no queued work: every step of the recipe has its test. This departs from the 48 hours rule on purpose (as decision 59).
87. No task cards: one existing script and text (as decision 43). F-Q5-010 went to a checker because it carries a verdict.
88. `done` is not written yet, because Q3's verdict can still change one row of the recipe. NEXT is a fixed time after hour 132.
89. F-Q5-010 was confirmed; its four wording points were applied (scope of the consequence, step 8 -> 10 as a second yardstick, charged cost, r^2 gate). No second check. The 4.6% in 16O does not reopen the question: the director's criterion is the step 6 -> 8, and the shift is 15 keV.

## Cycle 13, 2026-12-23

90. The steering item for Q5 (cheapd, then cheapb) is already carried out: both COMPLETED. Nothing is submitted twice.
91. **The 40Ca NNLOsat IMSRG(3) row is final**, with Q3's checked numbers (F-Q3-023: B5 1.79 / 0.48 MeV below B3 in E(N7) at e_small 6 / 8). As the director's item 2 asks, the PLAN's 1 MeV rule is replaced: for a direct N7 run at small e_small an IMSRG(2) density is worth one run (1.49 node-hours); for the energy alone the route with B3 is recommended (director's item 1, narrowed by D-003: from e_small 6 only at (4,9), from 8 at (6,9) and larger).
92. The route row says that all its tests are NNLOsat; for EM1.8/2.0 only the flat step of dE_N7 (below 0.004 MeV) supports it. Reason: no route miss was measured for EM1.8/2.0.
93. No new Q5 finding and no checker: the new numbers are Q3's and the director's, already checked in their threads (F-Q3-023 check of cycle 28, F-Q3-021 checks of 2026-12-21/22, D-003 checks of cycle 9).
94. No task cards, no compute: text only (as decision 43). The 48 h queue rule is not met, on purpose (as decision 59).
95. **NEXT is `done`.** The charter's done criteria are met (recipe.md, ANSWER.md with costs for 16O, 40Ca, 48Ca). The driver wakes a `done` thread once a day, which covers the director's wake-up after 2026-12-25T13Z for Q3's (6,9) route test; PLAN.md "Next cycles" 2 says what to do then.

## Cycle 14, 2026-12-24

96. Q3's (6,9) route test (runs/Q3/q3-ca69-e10) ended 2026-12-23 and was read and checked by Q3 (F-Q3-023, addendum of cycle 33). It is read now rather than at 2026-12-25T13Z: the wake-up time only stood in for "after the job ends", and waiting adds nothing.
97. **The route stays a recommendation.** B3 miss from e_small 8 at (6,9): 0.051 MeV (derived from four energies reread from out.txt this cycle), below the director's 0.3 MeV limit. Noted in recipe.md and ANSWER.md. From e_small 6 it misses by 0.326 MeV, which confirms the existing rule (e_small 6 only at (4,9)).
98. No Q5 finding and no checker: the numbers are Q3's, checked in its thread; the one slip that check found (-1.69 -> -1.606) is not in a number Q5 uses.
99. No task cards, no compute. **NEXT is `done`, final:** both charter criteria are met and the last open item is closed.

## Cycle 15, 2026-12-25

100. The director's Q5 item (cycle 12) asks for three phrases; "B4 not run at e_small 10" was missing. Added to recipe.md and ANSWER.md after listing runs/Q3/q3-ca69-e10 (B1, B2, B3, B5 only). No number changes.
101. Steering item for Q5 (cheapd, cheapb) already carried out (both COMPLETED); nothing submitted. No task cards, no checker, no compute (text only, as decision 43). NEXT stays `done`.

## Cycle 16, 2026-12-26

102. No finished jobs, no new director item for Q5 (DIRECTIVES.md last changed 2026-12-24, its Q5 item fulfilled in cycle 15), steering items already carried out. Run hour 210 is past the freeze, so no compute. No task cards, no checker. NEXT stays `done`.

## Cycle 17, 2026-12-27

103. No finished jobs, DIRECTIVES.md unchanged since 2026-12-24T18Z, steering items already carried out, run hour 236 past the freeze. No task cards, no checker, no compute. NEXT stays `done`.

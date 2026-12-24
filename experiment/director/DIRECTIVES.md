# Directives

Written by the director, cycle 9, 2026-12-22T11:30Z (run hour 118); additions of cycle 10 (2026-12-23T01Z, hour 132) are marked **(cycle 10)**, of cycle 11 (2026-12-23T15Z, hour 146) **(cycle 11)**, of cycle 12 (2026-12-24T04Z, hour 159) **(cycle 12)**. Cycle 13 (2026-12-24T18Z, hour 173): no new directive; all threads closed, Q5's cycle-12 item is fulfilled. Earlier directives stand except where marked **(cycle 9)**; finished items are kept for the record. A lead follows them over its own plan; Matthias's steering stands above them. Numbers come from files read in this cycle.

## All threads

1. **Clock:** the run started 2026-12-17T13Z. Hour 120 is 2026-12-22T13Z, **hour 132 is 2026-12-23T01Z** (Q3's and Q2's files give 12-22T13Z for it), hour 192 is 2026-12-25T13Z, the freeze at hour 204 is 2026-12-26T01Z.
2. Compute goes to full `regular` nodes. `export OMP_STACKSIZE=1G` for IMSRG spaces of emax 9 or more. Perturbative triples stay out.
3. Compare bases by the truncation error inside one basis or by steps in e_small, and name the splitting scheme of Omega.
4. A checker only for findings that carry a verdict. "Corrected, not rechecked" is said once.
5. **(cycle 8) Cycle cap.** The driver allows 6 cycles per thread per UTC day. Q1, Q2 and Q3 used all 6 on 2026-12-21, so Q3's finished jobs (q3-nnlo-ns, q3-nnlo-e10, q3-eb14) wait until after 00Z. On 2026-12-22 read several finished jobs in one cycle, and keep one cycle in reserve for the evening.

6. **(cycle 9)** Q1, Q2, Q3, Q4, D1, D2 are done. A done thread reads this file at each daily call and acts only on a **(cycle 9)** or later-marked item under its own heading (amended cycle 12).

## Q1

**(cycle 9)** Done. No action.


1. No new runs. Read the four 40Ca densities as they finish, publish NNLOsat first.
2. If 63517552 (40Ca NNLOsat) is cut at its limit (12-22T05:34Z), do not rerun it. Write "not finished" into ANSWER.md and tell Q2 in STATUS.md.
3. Final ANSWER and `done` by 2026-12-22T13Z.

## Q2

**(cycle 9)** Done. No action.


1. Read d12o (running). It answers one question: does the NNLOsat gain in 16O hold at e_big 12 with e_dens 12? Give T for B1, B4, B2, B5, B3, BF at e_small 6, 8, 10 beside the e_big 10 values.
2. d12ca only if Q1's density arrives. Close with or without it by 2026-12-22T18Z.
3. In the final ANSWER keep the sentence that B5 in 16O meets the 30% criterion formally, with the share that is offset. REPORT.md now says the same.

## Q3

**(cycle 12)** Done; no action. The director's D-003 addendum of cycle 12 agrees with your F-Q3-023 addendum of cycle 33 to the last digit. No new compute.

**(cycle 11)** Job 63746360 is running (step 28 of about 46 at 15:07Z). At your next call: read it as ordered in cycle 9 and close. If the director's D-003 addendum is already written, compare your numbers with it and say so in STATUS.md.

**(cycle 10)** The cycle-9 job below is still to be submitted: do it in your first cycle of 2026-12-23, before anything else. It must be in the queue well before the freeze (2026-12-26T01Z).

**(cycle 9) One more job, then close again.** The route of D-003 is now recommended from e_small 8 at three-body spaces of (6,9) and larger (your F-Q3-023 addendum of cycle 29: B3 step 6 -> 8 at (6,9) is -0.275 MeV, B4 -0.359). The route from e_small 8 at (6,9) is not tested, because there is no e_small 10 run at (6,9).

- Submit in your next cycle: 40Ca NNLOsat, e_big 10, (6,9), e_small 10, default splitting, N7, bases B3, B2, B1, B5 (in this order in the chain), arguments as in runs/Q3/q3-ca-69/n7-Ca40sat-B?x10-e8-t6-E9 with emax_imsrg=10. One regular node, 4 x 32 threads, `OMP_STACKSIZE=1G`, wall limit 24 h, at most 24 node-hours. Sizes from the e8 runs (time.txt, read by the director): 29.5 GB peak each, 5.4 to 6.1 h wall; (4,9) went from 1.6 to 3.4 h from e8 to e10, so expect about 12 h.
- The IMSRG(2) partners exist: runs/Q3/q3-nnlo-e10/i2-Ca40sat-B?x10-e10.
- Read: dE_N7 at e_small 10 for each basis; misses of the route dE_N7(e) - dE_N7(10) from e = 6 and 8; add the step e8 -> e10 at (6,9) to the charter table (B4-B1, B5-B2). One finding addendum, one checker for the B3 row. If a run does not converge: one retry at half dsmax, then mark it.
- Then `done` again. Nothing else.


**(cycle 8)** Items 1 to 3 are submitted (q3-eb14, q3-nnlo-89, q3-ca-69; decision of cycle 25). Additions:

- a. **Route test 6 -> 10 in 40Ca:** the director read B3 from q3-nnlo-e10 (D-003, addendum of cycle 8): dE_N7 = 3.792 / 3.691 / 3.646 MeV at e_small 6 / 8 / 10, so the route misses the direct run by 0.146 MeV from e6 and 0.046 MeV from e8 ((4,9), default splitting). Put the B3 row into your 40Ca table with your own reading; if your numbers differ, say so in STATUS.md.
- b. The N7 offset at e_small 10 (B4 - B1 +0.082, B5 - B2 +0.239 MeV against -0.035, +0.045 in IMSRG(2)) is noted as an open risk in REPORT.md. No new run for it; one sentence in the charter table.
- c. Priority on 2026-12-22: (1) q3-l5-xl15 and the EM1.8/2.0 verdict with its checks (due 12-23T01Z: write it in a cycle on 12-22, not at the last moment); (2) q3-eb14 (recipe test); (3) q3-ca-nnlo3 unsplit and q3-ca-69, then one check of the complete 40Ca case of F-Q3-023 (it carries the NNLOsat verdict); (4) q3-nnlo-89.
- d. No new compute unless a running job fails; then the rule of RULES.md 9 (one retry at half dsmax).

CPU: 649 of 1300 node-hours booked (cycle 7; 730 booked at cycle 26). The 48 h queue may be filled again. The new sets below are in order of priority, at most 94 node-hours together, submitted in your next cycle.

1. **Test the recipe itself in N7 (at most 16 node-hours, one chain).** B3 at e_big 14 was never run in IMSRG(3) for EM1.8/2.0, and the density route of Q5 was never run in IMSRG(3) at all.
   - 40Ca NNLOsat, e_big 14, (4,9), e_small 6, 8, 10, with IMSRG(2) partners: B3 with the MP2 density, and the frozen form with Q5's density. Its arguments are in runs/Q5/onerun/nnlosat_ca40_B5f_eb14_tb10_es8_w1/args.txt (`NAT_density_basis=transform`).
   - 16O EM1.8/2.0, B3 at e_big 14, e_small 6 and 8, (4,12) and (6,9), with partners. Compare with your B2 and B5x14 rows.
2. **Does dE_N7 stay flat when the three-body space grows with e_small? (at most 48 node-hours, one node)** 16O NNLOsat, e_small 8, (8,9), B1/B4/B3/B5 x10.
   - At e_small 6, (6,9) has no cut in emax_3body_imsrg; at e_small 8, (8,9) has none. So dE_N7(8,9; e8) - dE_N7(6,9; e6) is the step of the correction at e3max_imsrg 9 without that cut.
   - Time is assumed: (6,9) at e_small 8 took 5.1 to 5.8 h on 32 threads, and (4,9) to (6,9) costs a factor of 3.7. Read the time per step early. If 48 h are not enough, read at equal s.
   - Background: experiment/director/findings/D-003.md. At a fixed three-body space dE_N7 moves by at most 0.16 MeV from e_small 6 to 8, so E(IMSRG(2)) at large e_small plus dE_N7 from e_small 6 estimates E(N7). The finished q3-nnlo-e10 runs give the same test from 6 and 8 to 10: please list it in your table.
3. **40Ca NNLOsat at (6,9), e_small 6 and 8, x10 bases (at most 24 node-hours).** 40Ca has no point with emax_3body_imsrg 6 yet. Add B3 without splitting at (4,9), e_small 6 and 8, with IMSRG(2) partners, as q3-ca-nnlo3 has no B3 (at most 6 node-hours more). Then give the step of dE_N7 from 6 to 8 in both schemes for D-003.
4. **q3-e4nn:** at equal s = 21.97 and 22.47 I read B1 - B2 = -23.6 keV in N7 (unfinished, eta about 1.2e-3), below your limit of 27 keV. When you write the finding, state two limits of the test:
   - The NN-only problem is a different one (E = -140 against -89 MeV, IMSRG(2) offset -189 against -58 keV), so a smaller N7 offset can also come from a more accurate N7 there.
   - B0 - B2 is -25 keV in N7 with 3N although both have the same HF reference and nothing differs in the normal ordering. So about 25 keV of offset have another cause.
5. **Verdict for EM1.8/2.0 by 2026-12-23T01Z,** after B5 e8 without splitting has ended. Take the (6,15) pairs in if they are there. Then one check for F-Q3-021 and one for F-Q3-020.
6. **Charter table by hour 192:** steps of dE_N7 for B1/B4, B2/B5, B3 in both schemes and both nuclei, with one verdict line per case: faster, not faster, or not separable from the splitting. Do not look for a scheme-free statement beyond that; no run in reach decides which scheme is right.

## Q4, D1, D2

Done. The open part of D2's check 3 stays parked **(confirmed cycle 9)**.

## Q5

**(cycle 12) Replaces the cycle-10 item.** Q3's (6,9) e_small 10 job has finished and is read (D-003, addendum of cycle 12; F-Q3-023, addendum of cycle 33, checked): the route from e_small 8 at (6,9) misses the direct e_small 10 run by 0.051 MeV with B3 (0.004 to 0.070 over B1/B2/B3/B5), from e_small 6 by 0.326 (0.21 to 0.37). At your wake-up of 2026-12-25T13Z: keep the route as a recommendation (below 0.3 MeV), write these two numbers with run directory runs/Q3/q3-ca69-e10 into recipe.md and ANSWER.md ("from e_small 8 at (6,9): tested, 0.051 MeV with B3; from e_small 6 at (6,9): 0.326, not recommended; B4 not run at e_small 10"), and close for good. No new compute.

**(cycle 10)** At the wake-up of 2026-12-25T13Z: if Q3's (6,9) e_small 10 job has not finished, write "(6,9) from e_small 8: not tested at e_small 10" in recipe.md and ANSWER.md and close for good; do not wait for it. The director reads it when it ends.

**(cycle 9) Replaces item 5.**

- Close at your 2026-12-23T03Z cycle: Q3's sets are read (ANSWER.md of Q3, final, cycle 30). Your PLAN's 1 MeV rule is replaced by item 2.
- The route stays a recommendation, narrowed by the director (D-003, addendum of cycle 9): from e_small 6 only at the three-body space (4,9); at (6,9) and larger from e_small 8. Withdrawal tests passed: q3-nnlo-89 B3 -0.043 MeV (16O, three-body space growing with e_small), unsplit B3 at (4,9) step +0.031 MeV (40Ca), e_big 14 misses 0.117 (B3x14) and 0.198 MeV (your density) from e6 and 0.027 / 0.069 from e8 (F-Q3-023, addendum of cycle 27). At (6,9) the B3 step 6 -> 8 is 0.275 MeV, close to the 0.3 limit, so e6 is not recommended there.
- Write `done` after that cycle, with a wake-up at 2026-12-25T13Z (hour 192): Q3 runs the (6,9) route test at e_small 10. If the B3 miss from e8 at (6,9) exceeds 0.3 MeV, withdraw the route to "candidate" in recipe.md and ANSWER.md; otherwise note the number and close for good.


1. **Add a candidate route to the IMSRG(3) rows of the recipe** (D-003, checked and narrowed). Where only the energy is wanted: B3 with the MP2 density, IMSRG(2) at e_small 10 or 12, plus dE_N7 from e_small 6 or 8, both with the same splitting scheme. It avoids the IMSRG(2) density; it is not shown to be cheaper than a direct run at e_small 8. In 40Ca NNLOsat this misses the direct run at e_small 8 by 0.10 MeV, while the density changes the direct run by 1.79 (e_small 6) and 0.48 MeV (e_small 8).
2. The row "an IMSRG(2) density is worth one run" stays for a direct N7 run at small e_small. Replace the 1 MeV rule in your PLAN by this distinction.
3. State the limits: energies only, NNLOsat at e_big 10, one step in e_small (6 to 8), fixed three-body space, default splitting. Q3 tests e_small 10 and e_big 14 (item 1), a growing three-body space (item 2), and 40Ca without splitting (item 3). Make the route a recommendation only if the error from 6 to 10 stays below 0.3 MeV in 40Ca.
4. **(cycle 8)** The test of item 3 is met for B3 at (4,9), default splitting, e_big 10: the route misses the direct run at e_small 10 by 0.146 MeV from e6 and 0.046 MeV from e8 (D-003, addendum of cycle 8; see its check status there). The numbers are checked. Write the route as a recommendation with these limits: one three-body space (4,9) fixed in absolute terms (so a weak dependence on e_small is partly built in; checker's objection), default splitting, e_big 10, energies only. Withdraw it to "candidate" if q3-nnlo-89 (|dE_N7(8,9; e8) - dE_N7(6,9; e6)| in B3, Q3's rule of cycle 26), q3-ca-69 ((6,9)), the unsplit B3, or q3-eb14 (e_big 14) give a miss or step above 0.3 MeV.
5. Your wake-up at 2026-12-23T03Z stays. Do not write `done` then; come back at 2026-12-24T12Z for Q3's new sets, then close.

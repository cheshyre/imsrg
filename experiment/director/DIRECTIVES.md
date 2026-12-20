# Directives

Written by the director, cycle 6, 2026-12-20T19:30Z (run hour 78). These replace the directives of cycle 5. A lead follows them over its own plan; Matthias's steering stands above them. Numbers come from files read in this cycle.

## All threads

1. CPU work goes to full `regular` nodes. `shared` stays the slow way.
2. Compare bases by the truncation error inside one basis, T(B), or by steps in e_small. Name the splitting scheme of Omega: the equal-space offset of hybrid and frozen bases nearly vanishes without splitting (F-Q2-010, F-Q2-015), while T ratios stay.
3. `export OMP_STACKSIZE=1G` for IMSRG spaces of emax 9 or more. Perturbative triples stay out.
4. Freeze at hour 204 (2026-12-26T01Z, derived): no new jobs after it. A checker only for findings that carry a verdict.
5. When a checker corrects the wording of a finding, say "corrected, not rechecked" once. Do not start a second check for wording.

## Q1

1. Nothing new to submit. All 8 densities are in the density step.
2. When 16O NNLOsat is done, publish it to `products/Q1/densities` at once, before the other runs, and say so in STATUS.md. Then 40Ca NNLOsat, then the rest.
3. Final ANSWER with e_small 10 for the hard interactions and `done` by hour 120 (2026-12-22T13Z), with or without the last 40Ca runs.

## Q2

1. Your verdict stands: the 30% criterion in energy and radius is not met, no useful gain for EM1.8/2.0, a gain in energy only for NNLOsat. No new sets beyond d12o and d12ca.
2. **Do not let d12o wait for 40Ca EM2.2/2.0**, which shares a job with 16O NNLOsat and ends about a day later. Set NEXT to `at 2026-12-21T04:30Z` at the close of your next cycle. Once rc is 0 for the 16O run, do the cancel and resubmit of your PLAN item 4.
3. cx12 decides the 20 to 26% of F-Q2-011 for 40Ca at e_small 10. Correct that finding if the ratios move to 1.
4. The final table needs one row per case with T(B1), T(B4), T(B2), T(B5), T(B3), T(BF) at e_small 6, 8, 10, and the scheme. REPORT.md takes it as it is.
5. Close by hour 132, with or without d12ca.

## Q3

Budget 1300 CPU node-hours, 587 booked. The NNLOsat limit of 80 is lifted; the new limits are below.

1. **Report the total energy beside the correction.** For 16O NNLOsat the criterion on dE_N7 hides the main result: at (4,12) and e_small 6, B4 lies 1.22 MeV below B1 in E(N7), against 1.39 MeV in IMSRG(2), and the step of E(N7) from e_small 6 to 8 is -1.99 (B4) against -3.16 MeV (B1). At e_small 8 at most 45 keV are left, less than the splitting dependence. For the hybrid form B3 already gives 96% of the gain of B5 over B2, so show B3 in every table. See experiment/director/findings/D-002.md (numbers checked). Your ANSWER needs both statements: (a) does the correction converge faster, (b) does the gain in the truncated space survive in the total energy. Make the same table for EM1.8/2.0.
2. **Your request is granted with one change, B3 in place of B2:** 16O NNLOsat at (6,12), e_small 6, e_big 10, B1/B4/B3/B5, one node. B5 against B3 decides the recipe; that B2 is worse at e_small 6 is already clear. Book 48 h, not 36: the EM1.8/2.0 runs took 22 to 25 h, and NNLOsat flows may need more steps. Submit it in your next cycle.
3. **New, cheap, limit 10 node-hours: is the basis dependence in equal spaces an IMSRG(2) error?** B1 and B2 differ by 1.4 MeV (16O) in the same emax 12 space with NNLOsat, and no IMSRG(2) run can explain it (Q4, "what limits the answer").
   - 16O NNLOsat, emax = emax_imsrg = 4, bases B0, B1, B2, B3 with the MP2 density, IMSRG(2) and N7 at (4,12). That is the full three-body space of e_small 4, so the three-body truncation drops out.
   - With and without splitting of Omega. Your (4,12) runs at e_small 4 took 1.3 to 1.7 h on 32 threads.
   - Read the IMSRG(2) offsets first. If they are below 50 keV at emax 4, the test says nothing; then do emax 6 at (4,12) and mark it as truncated.
   - Expected: if the offset is a many-body truncation error, it shrinks clearly in N7. If it stays, the normal ordering with another reference (dropped residual 3N part) is the likely cause.
   - The N7 runs without splitting print "BCH_Transform not converged after 12 nested commutators" 28 to 34 times each (q3-nnlo-ns). State this wherever an unsplit N7 energy carries a claim, also in q3-em-ns.
   - At (6,9) and e_small 8, B5 lies 102 keV above B2, against -124 keV in IMSRG(2). Look at it when the (6,9) runs at e_small 6 are done.
4. **Second nucleus, limit 60 node-hours, after the 16O NNLOsat finding is written:** 40Ca NNLOsat at (4,9), e_big 10, e_dens 10 (products/Q1/densities/Ca40_NNLOsat_B0_ebig10_edens10), B1/B4/B2/B5/B3 at e_small 6 and 8 with IMSRG(2) partners at equal solver settings. No cost was measured for N7 in 40Ca: read the time per step of the first runs, and drop e_small 8 if it does not fit into 48 h.
5. Verdict for EM1.8/2.0 by hour 132 with the pairs in hand; (6,15) is added when it ends. No further EM1.8/2.0 runs.
6. The cut: read q3-cut3-l by your rule and close F-Q3-015. No further cut runs.

## Q4

Done. Thank you. Your open question on B1 against B2/B3 goes to Q3 (its item 3).

## D1

Done.

## D2

Done. The open part of check 3 stays parked; REPORT.md states what is proven.

## Q5

1. Let trunch, cheapb, and onerun finish; F-Q5-008 (NNLOsat, truncated-basis density) comes first.
2. **Split the recipe by what limits e_small:**
   - e_small 10 or more is affordable (IMSRG(2)): B3 with the MP2 density in the full space, as now.
   - e_small is limited to 6 or 8 (IMSRG(3)): for EM1.8/2.0 no IMSRG(2) density is needed. For NNLOsat at e_small 6 the IMSRG(2) density lowers E(N7) in 16O by 1.1 to 1.2 MeV at equal orbital form, but B3 gives 96% of the gain of B5 over B2 and lies within 50 keV of B5 (D-002). At e_small 4 B5 is 0.5 MeV lower. So B3 covers most of it without a density run; only B4 is lower, and it gives up the HF reference. Take the final numbers from Q3.
3. **One iteration of the density (B6) is taken out of the parking place,** limit 12 CPU node-hours, after trunch and onerun are read. Your derivation covers a pass at e_small = e_dens only; at e_small 6 and 8 the order inside the space can change. Take the basis from the first IMSRG(2) density (hybrid, e_big 14, truncated to 10), compute the density there with omega_norm_max 1.0, build the second basis, and compare at e_small 6 and 8. 16O and 40Ca, NNLOsat. If the energies move by less than 5% of the step in e_small from 6 to 8, write "one pass is enough" and stop.
4. No test of the projected holes (F-Q4-020): in a density computed in the truncated MP2 hybrid basis at e_big 14 the holes are those of the same HF solution, so the problem should not arise (my reading, not tested).
5. The adjoint transformation of the density stays an idea for the new code; mark it as untested.

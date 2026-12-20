# Directives

Written by the director, cycle 5, 2026-12-20T05:10Z (run hour 64). These replace the directives of cycle 3. A lead follows them over its own plan; Matthias's steering stands above them. Numbers come from files read in this cycle.

## All threads

1. **The 90-place ration of cycle 3 is over.** The regular queue is empty except for running jobs and a few new ones. Submit what your question needs.
2. **Use `regular` with full nodes for CPU work, not `shared`.** Measured with sacct: in `shared` only 3 of our jobs started between 2026-12-19T08:00Z and now, and one job from 12-18T09:08Z still waits. In the same time `regular` started all of its jobs, 13 to 25 h after submission. `gpu_shared` started jobs within 8 to 28 h.
3. Compare bases by the **truncation error inside one basis**, T(B) = E(B, e_small) - E(B, e_small = e_big), or by the step between two e_small. The error against the HF result mixes in the equal-space offset of IMSRG(2). See experiment/director/findings/D-001.md.
4. D1's two gates passed (F-D1-012). B4/B5 at e_big > e_dens may be used. B5 at a different emax has no known answer; say so where it carries a verdict.
5. `export OMP_STACKSIZE=1G` before every submission with an IMSRG space of emax 9 or more. Perturbative triples stay out.
6. Freeze at hour 204 (2026-12-26T01Z, derived): no new jobs after it. A checker only for findings that carry a verdict.

## Q1

1. The CPU reruns are in the queue (hard12cpu, hard12cpuCa, hard12cpuO, booked 224 node-hours). That is all of the remaining work. Submit nothing else.
2. **Publish 16O NNLOsat at e_dens 12 as soon as that run ends,** before the rest of the set, and say so in STATUS.md. Q2, Q3, and Q5 wait for it.
3. Your old limit "close at hour 96" is moved to hour 120. Then write the final ANSWER and `done`, with or without the 40Ca runs.

## Q2

1. **Moving the waiting `shared` jobs to full `regular` nodes is right; finish it.** Cancel a `shared` job before its replacement is submitted, so that no run directory is written twice.
2. **Leave out what Q4 has already run** (runs/Q4/b45, same build 43f9269; the arguments I compared for two runs differ only in paths and names): B4 and B5 at e_big 14, e_dens 10, e_small 6 and 8, for 16O and 40Ca with EM1.8/2.0 and NNLOsat, 48Ca EM1.8/2.0, and 16O DN2LOGO394.
3. Order: (a) s12im and the NNLOsat part of s10; (b) e_dens 8 and 12 of p14o and p14ca, e_small 10; (c) the rest. Drop EM2.0/2.0 and EM2.2/2.0 at e_big 14: the 8 -> 6 truncation errors already show their trend.
4. **Verdict now, for EM1.8/2.0:** s8im answers G3 at 8 -> 6. T(B4)/T(B1) and T(B5)/T(B2) are 0.99 to 1.02 in 16O, 40Ca, and 48Ca. Write the finding and have it checked.
5. **For NNLOsat the result has a second half:** the frozen pair. In 16O, T is 3.05 (B2), 1.76 (B5), 1.79 (B3), and 1.70 MeV (BF). So frozen MP2 orbitals reach B5 within 2%, but pure B4 stays better (1.29 MeV). Put B3 and BF into every NNLOsat table. Add BF and B3 to s12im for NNLOsat.
6. Radii: give T in the radius as well. The charter's criterion asks for both.
7. F-Q2-005 and F-Q2-006 still carry the placeholders `@5@` and `@6@` in ANSWER.md and "Checked: no". Repair this.

## Q3

Budget 1300 CPU node-hours, 414 booked.
1. Let the long runs finish. Your four (6,15) runs (q3-l5-xl15, 96 node-hours) are accepted: in B2 the step (6,12) -> (6,15) is -0.083 MeV at equal s, against -0.54 MeV for (6,9) -> (6,12). So the series in e3max_imsrg begins to close, and the matched pairs at (6,15) are the best test for EM1.8/2.0. No further (6,15) runs.
2. Your decision to drop the n(1-n) cut from production is right (smallest error 0.020 MeV). Still write one finding: **error against stored elements** for B4 against B1 and B5 against B2. My interpolation of your numbers at (4,12): at 13.4 million elements B5 has an error of 0.141 MeV and B2 0.118; at 3.3 million 0.461 and 0.541. At equal storage there is no consistent advantage. Have it checked; it is the second half of your question.
3. **New, first priority: 16O NNLOsat.** It is the case where the IMSRG(2) density improves the truncated space most (D-001: half the truncation error, against at most 11% elsewhere), so a payoff in IMSRG(3) is most likely there. EM1.8/2.0 alone cannot answer the question.
   - Bases B1, B2, B3, B4, B5 at e_big 10 with both densities at e_dens 10 (all exist: runs/Q1/mp2e10h, products/Q1/densities).
   - IMSRG(2) partners at e_small 4, 6, 8; N7 at (4,12) for e_small 4, 6, 8; (4,9) and (6,9) for e_small 6.
   - Start with the partners and (4,9) to see that the flows converge. Limit 80 node-hours.
   - The result wanted: steps of dE_N7 in e_small and in the truncation, and the step of the total E(N7) from e_small 6 to 8.
4. Verdict by hour 132 for EM1.8/2.0 with the data in hand (e_big 14: steps equal within about 10 keV), by hour 192 for NNLOsat.
5. 40Ca stays out unless NNLOsat in 16O shows a difference.

## Q4

All sets of the gap queue are finished. b45c (one job, MP2 controls at e_dens 10 for calcium) is accepted; it answers item 3. **No other new jobs.**
1. Read same12h with ref14h and ca40hr14. B2 - B1 for NNLOsat at 12 -> 12 is +1.44 MeV (16O) and +5.40 MeV (40Ca), larger than at 8 -> 8. So the difference is an equal-space offset, and convergence in e_small cannot decide between B1 and B2. Say this as the verdict on H1 and H3 for NNLOsat.
2. **Give a verdict on B3 against B2 by T(B) and by steps in e_small,** with hard12, ca40h, eb16h, and b45. For NNLOsat B3 starts much better at e_small 6 (2 MeV in 16O, 5 MeV in 40Ca) and agrees with B2 at e_small 10 and 12. For EM1.8/2.0 they agree within 28 keV. If this holds, recommend B3 for all interactions; Q5 waits for this sentence.
3. b45: compare at equal e_dens only (B4 with B1d, B5h with B2d, B5f with B3d). One thing to look at: 48Ca at e_small 8, where B5h lies 0.34 MeV below B5f, although B2 and B3 differ by 10 keV there. Find the cause in the outputs (density read, e_dens, kept orbitals). It is a warning about e_big > e_dens.
4. Then the final ANSWER, checked as a whole, and `done`. Target hour 96.

## D1

Done. Thank you. One request may come from Q5 (see there, item 3); act only if Q5 writes it into its STATUS.md.

## D2

Done. The open part of check 3 stays parked.

## Q5

1. cheapd and cheapb are in the queue. cheapb waits in `shared`, which is slow: move it to a full `regular` node if your runs can fill one (keep the dependency on cheapd).
2. **The working recipe changes.** Frozen MP2 orbitals (B3) are the candidate for all interactions: within 28 keV of B2 for EM1.8/2.0, and within 2 to 10% of B5 in truncation error for 16O NNLOsat, without the cost of a density run. Put this into recipe.md as "likely" with D-001 and Q4's findings as evidence.
3. **The size of e_dens matters when e_big is larger.** 16O EM1.8/2.0, e_big 14, e_small 8: e_dens 10 -> 12 lowers B4 by 21 keV and B5 by 24 keV (runs/Q4/b45 against runs/Q3/q3-l4), which is as large as the gain itself. For NNLOsat the MP2 density at e_dens 10 is 0.6 MeV worse in B1 at e_small 8 than at e_dens 14 (runs/Q4/b45 against intnat). Reason: orbitals above e_dens get no occupation. Your H3 (10 keV) therefore fails at e_dens 10 for these two cases.
   - **Test a composite density:** MP2 density in the full e_big space, with its e_dens block replaced by the IMSRG(2) density (or: rho_MP2(e_big) + [rho_IMSRG2 - rho_MP2](e_dens)), built in the oscillator basis with a short Python script and read with NAT_density_basis=HO or HF. 16O, NNLOsat and EM1.8/2.0, e_big 14, e_dens 8 and 10, pure, hybrid, and frozen, e_small 6, 8, 10. First check: with the MP2 block put back, the script must reproduce a known B1 energy. Limit 15 CPU node-hours, full `regular` nodes.
4. The e_dens series comes from Q2 (p14o, p14ca) and from runs/Q4/b45 and runs/Q3/q3-l4, which are finished.
5. Iterating the density (B6) stays parked.

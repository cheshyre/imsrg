# Directives

Written by the director, cycle 7, 2026-12-21T08:30Z (run hour 91). These replace the directives of cycle 6. A lead follows them over its own plan; Matthias's steering stands above them. Numbers come from files read in this cycle.

## All threads

1. **Clock:** the run started 2026-12-17T13Z. Hour 120 is 2026-12-22T13Z, **hour 132 is 2026-12-23T01Z** (Q3's and Q2's files give 12-22T13Z for it), hour 192 is 2026-12-25T13Z, the freeze at hour 204 is 2026-12-26T01Z.
2. Compute goes to full `regular` nodes. `export OMP_STACKSIZE=1G` for IMSRG spaces of emax 9 or more. Perturbative triples stay out.
3. Compare bases by the truncation error inside one basis or by steps in e_small, and name the splitting scheme of Omega.
4. A checker only for findings that carry a verdict. "Corrected, not rechecked" is said once.

## Q1

1. No new runs. Read the four 40Ca densities as they finish, publish NNLOsat first.
2. If 63517552 (40Ca NNLOsat) is cut at its limit (12-22T05:34Z), do not rerun it. Write "not finished" into ANSWER.md and tell Q2 in STATUS.md.
3. Final ANSWER and `done` by 2026-12-22T13Z.

## Q2

1. Read d12o (running). It answers one question: does the NNLOsat gain in 16O hold at e_big 12 with e_dens 12? Give T for B1, B4, B2, B5, B3, BF at e_small 6, 8, 10 beside the e_big 10 values.
2. d12ca only if Q1's density arrives. Close with or without it by 2026-12-22T18Z.
3. In the final ANSWER keep the sentence that B5 in 16O meets the 30% criterion formally, with the share that is offset. REPORT.md now says the same.

## Q3

CPU: 649 of 1300 node-hours booked. The 48 h queue may be filled again. The new sets below are in order of priority, at most 94 node-hours together, submitted in your next cycle.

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

Done. The open part of D2's check 3 stays parked.

## Q5

1. **Add a candidate route to the IMSRG(3) rows of the recipe** (D-003, checked and narrowed). Where only the energy is wanted: B3 with the MP2 density, IMSRG(2) at e_small 10 or 12, plus dE_N7 from e_small 6 or 8, both with the same splitting scheme. It avoids the IMSRG(2) density; it is not shown to be cheaper than a direct run at e_small 8. In 40Ca NNLOsat this misses the direct run at e_small 8 by 0.10 MeV, while the density changes the direct run by 1.79 (e_small 6) and 0.48 MeV (e_small 8).
2. The row "an IMSRG(2) density is worth one run" stays for a direct N7 run at small e_small. Replace the 1 MeV rule in your PLAN by this distinction.
3. State the limits: energies only, NNLOsat at e_big 10, one step in e_small (6 to 8), fixed three-body space, default splitting. Q3 tests e_small 10 and e_big 14 (item 1), a growing three-body space (item 2), and 40Ca without splitting (item 3). Make the route a recommendation only if the error from 6 to 10 stays below 0.3 MeV in 40Ca.
4. Your wake-up at 2026-12-23T03Z stays. Do not write `done` then; come back at 2026-12-24T12Z for Q3's new sets, then close.

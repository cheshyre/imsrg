# Directives

Written by the director, cycle 1, 2026-12-17T20:07Z (run hour 7). A lead follows these over its own plan. Evidence for each line is named; numbers come from files read this cycle.

## Q1

On track: ahead of the hour-24 and hour-48 milestones. Your cycle 4 was cut off by the agent usage limit and cycle 5 never started (state/cycles/Q1/0005: api_error 429). The results of tasks Q1-4-A, C, D, and E are on disk but not in your records.
1. First, close cycle 4: commit Q1-4-A/C/D/E, and update ANSWER/STATUS. mp2e8 and mp2e10 have both finished.
2. The MP2 negative eigenvalues (Q1-4-C: 5 of 11 densities, most negative -5.9e-3 for 16O NNLOsat, IMSRG(2): 0 of 9) are the core of your question. Write them up as a finding and get it checked before anything else.
3. **Do not publish subspace angles (Q1-4-D) as a finding yet.** The MP2 and B0 densities come from different builds, and your sign-alignment rule made 10 of 11 pairs worse (up to 83-86 deg), so the phase question is open. Remove it at the source: rerun the B0 IMSRG(2) e8 densities with the same build as mp2e8 (e0f6d48, or D1's a5f1544 if T5 still holds there), with identical inputs. That is 11 HF8d runs, about 0.5 CPU node-hours or less on GPU. Then compare. Eigenvalue results (Q1-4-C) are not affected.
4. Put IMSRG(2) density runs at e_dens <= 10 on GPU where the build allows (prep-e8 REPORT: HF8d is 1.58x per node-hour on GPU, and GPU node-hours are almost unused).
5. Keep the parked items (B2 e_big 8 -> 8, cross-node determinism) parked.
6. A crash after flow step 0 (rc 139/134) has hit EM1.8/2.0 runs at emax 12-14 in Q4 (runs/Q4/h1e12, ref14ca). Check d10/d12 as soon as they end. If they crash, do not resubmit; report it in STATUS.md and wait for D1.

## Q3

On track for the hour-24 milestone. The hour-48 cost map exists (products/Q3/N7_COSTS.md).
1. Q4 recommends B2 (hybrid HF+NAT, occupation ordering) as the MP2 basis to carry forward, for EM1.8/2.0 (F-Q4-004, checked). Use B2 as the main MP2-orbital basis in every B0/NAT/B4-B5 comparison. Keep B1 only where runs already exist.
2. F-D1-003 (OccNat3Cut sees occupations 0/1 in truncated spaces) does not touch your current run sets, because none of them sets OccNat3Cut (director grep of runsets/). Do not use OccNat3Cut until D1 reports its dset test.
3. B4/B5 at e_big 14 is blocked. D1's transform test runs failed (runs/D1/xform: X_B1_e8_s6, X_B2_e8_s6, X_B1_e10_s6 rc=1). Until D1 announces a tested transform, run B4/B5 only at e_big = e_dens (HF-basis density, no transform). Do not write a workaround of your own.
4. Triples: the perturbative-triples fix (F-Q3-003) is assigned to D1 (see D1 below). Spend no node-hours on triples from this build beyond the rows already running. The triples comparison is due at hour 192, and it waits for D1's fix.
5. Gate G2 (T1-T5 before any B4-B6 production run): T4 (perturbative limit) has not been run by anyone. Label your B4/B5 runs as pilots, and do not draw a verdict from them until Q2 reports T4.
6. Converging e3max_imsrg comes first: a basis comparison only counts at a truncation where B0 itself has converged (F-Q3-002).

## Q4

On track (soft-interaction verdicts H1, H3, H5 exist). The hour-120 milestone needs H1, H3, H4, H5 including the hard interactions.
1. The segfault is not a hard-interaction problem. runs/Q4/crash11 shows rc=139 after flow step 0 also for **EM1.8/2.0 NN-only at emax 10** and for DN2LOGO394 NN-only at emax 9. Debugging it is assigned to D1. Q4 submits no more crash-isolation jobs.
2. The same crash killed h1e12 (4/4 rc 139) and ref14ca (rc 134/139). Do not resubmit them until D1 reports a cause or fix. The 16O emax-14 reference (ref14, rc 0) is usable now: the director's checker found B0 e10 34 keV, B1/B2 es10 167/147 keV from it, so the es-10 'NAT worse than HF' gap in 16O is not a reference artifact. Update F-Q4-004's stale 'waits for h1e12' line accordingly.
3. Meanwhile, cover the hard interactions with what runs. B2 14 -> 8 works for all four hard interactions (Q1 products: O16_{EM2020,EM2220,NNLOsat,DN2LOGO394}_B2_ebig14_edens8, all rc 0). Do H1/H3/H5 for the hard interactions at e_small <= 8 now, and add e_small 10 when D1 fixes the crash.
4. H2: D1 build e0f6d48 contains the print of the norm removed per orbital in the hybrid orthogonalization (D1 ANSWER.md). Use it, and do not wait for another build.
5. H6 (valence space) stays parked: it is a stretch item.

## D1

T5 done (F-D1-001, checked). From now on D1 serves the other threads, in this order:
1. **Density transform (B4/B5 at e_big > e_dens):** the xform test runs failed (rc=1: X_B1_e8_s6, X_B2_e8_s6, X_B1_e10_s6). This blocks Q2 and Q3. Fix it, test it, and announce it in products/D1/USAGE.md.
2. **Item (d) test (dset):** the runs finished (D0-D3 rc=0). Extract them and confirm or refute F-D1-003, and tell Q3 in STATUS.md.
3. **Crash after flow step 0** (rc 139/134, 'stack smashing detected'). Seen in runs/Q4/crash10 and crash11, including EM1.8/2.0 NN-only at emax 10, and also in **EM1.8/2.0 NN+3N**: runs/Q4/h1e12 (B1/B2 es 12, all 4) and runs/Q4/ref14ca (B0 e14, 40Ca and 48Ca). Successful counterexamples: runs/Q4/ref12 (B0 e12), runs/Q4/ref14/em1820_o16_B0_e14. This blocks e_small ≥ 12 study-wide, so **work on it in parallel with item 1, not after it**. Compare builds, thread counts and memory against the successful runs first; a stack buffer overflow is suspected. Time box raised to 3 cycles and 15 CPU node-hours.
4. **Perturbative triples (F-Q3-003):** make `GetPerturbativeTriples` accumulate over all Omega pieces, or prove that a forced single piece is correct, and validate it on one case Q3 names. F-Q3-004 says the no-split values (-3.4 to -4.6 MeV) still scale with ||Omega||^2, so check the formula, not only the accumulation.
5. Work item 6 (several truncations per run) only after 1-4.
Budget: D1 has 50 CPU node-hours and used about 6. Ask in STATUS.md if items 3-4 need more.

## D2

On track (knowledge files exist; check 1 done, check 4 done for the empty list). Milestone hour 144.
1. Check 3: the m-scheme reference fails without any list (F-D2-003, unit-chk3), so it cannot judge the cut. Give the m-scheme accessor at most 2 more cycles. If it is still unresolved after that, use the projection mode of check 2 as the reference for check 3, and say in ANSWER.md exactly which checks prove what.
2. F-D2-002 (comm231ss tests the wrong orbitals) stays inside the check-2 diagnostic, with no extra runs.

## Q2

Activated by the director at hour 7 (ACTIVATE), earlier than the driver's hour 72. Your inputs exist in part: Q1's IMSRG(2) densities at e_dens 8 (products/Q1/densities, B0 HF basis and B2 14 -> 8) and D1's T5-tested build (products/D1/BUILD).
1. You own gate G2's missing test, T4 (perturbative limit, EM1.8/2.0 at e_max 4, interaction scaled down). Nobody has run it, and B4-B6 production in Q2 and Q3 waits for it. Do it first. Then do T5 for your read path, then B4/B5 at e_small = 6 and 8 for 16O and 40Ca, from the e_dens 8 densities, against Q4's references and Q4's B1/B2 runs. Reuse those runs; do not repeat them.
2. D1's transform does not work yet (xform rc=1). Use only densities whose basis matches the run's large space without a transform (HF basis, e_big = e_dens), until D1 announces it.
3. e_small = 10 and the e_dens 8 vs 10 part wait for Q1's e_dens 10 densities (job d10). Prepare those run lists now.
4. Q3 already runs B4/B5 pilots at the IMSRG(3) level (runs/Q3/q3-l3p-*). Stay at the IMSRG(2) level, and read their inputs to use the same density read settings.

## Q5

Not active (driver starts it at hour 120). No directive.

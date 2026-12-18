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

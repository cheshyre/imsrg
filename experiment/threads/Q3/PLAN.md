# Plan of thread Q3

## Question

Do the IMSRG(3)-N7 and perturbative-triples corrections converge faster in e_small (and in the three-body truncations) with IMSRG(2)-density orbitals than with MP2 orbitals?

## Where we are

Cycle 33, hour 151. q3-ca69-e10 read (route from e8 at (6,9) misses at most 0.070 MeV; case 40 not faster); thread done again. Earlier: Cycle 31, hour 139. Charter answered (ANSWER.md final, cycle 30). One more job by director directive: q3-ca69-e10 (job 63746360), 40Ca NNLOsat (6,9) e_small 10, B3/B2/B1/B5, default splitting; expected about 12 h per run, all four in parallel. Earlier: Cycle 29, hour 111. 40Ca complete; (6,15) provisional: no difference; draft charter table (30 cases) in ANSWER.md. Earlier: cycle 28, hour 110. 40Ca no-split, (4,12) e8 and (6,9) read: the sign of the B4/B5 step difference changes with the three-body space; NNLOsat three-body truncation steps are 4 to 9% larger in B4/B5; (8,9) is flat in B3. Earlier: cycle 26, hour 94. EM1.8/2.0: no gain from e_small 6 to 8 in either splitting scheme; from 4 to 6 B4/B5 change 0.02 to 0.03 MeV less without splitting only, through the IMSRG(2) reference (F-Q3-021, checked). 16O NNLOsat: B4 against B1 not separable from the scheme; the energy gain of 1.2 MeV at e6 is gone at e8 (F-Q3-020). 40Ca NNLOsat: gain 7.4 to 8 MeV at e6 at both (4,9) and (4,12), 1.7 to 2.1 MeV at e8 (F-Q3-023). The pure/hybrid offset at emax 4 comes likely from the normal ordering (F-Q3-022). The director's three new sets run.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H3a | (closed by steering 2026-12-17, parked P2) Triples correction changes less between successive e_small in B2 than in B0 | q3-tri-ns-* (no Omega split), 16O and 40Ca, e_small 4-10 | smaller |dE_T(e)-dE_T(e-2)| for B2 | no-split steps equal in B0 and B1/B2 (e6->e8 -0.24 vs -0.21), but values doubtful (F-Q3-004); not usable without a code fix (P1) |
| H3b | N7 correction E(N7)-E(IMSRG2) converges faster in e_small in NAT bases than HF | q3-n7p-*, q3-n7t2-nat | smaller differences for B2 at converged truncation | at (4,12): B2 steps <= 0.016 MeV, B0 0.08-0.18 (F-Q3-005, established; may reflect B2's fixed three-body orbitals: control q3-hf14-*); emax_3body 6 series queued (q3-n7t3-xl, q3-n7t4-*); open |
| H3c | Bases from the IMSRG(2) density (B4/B5) beat B1/B2 on H3a/H3b | q3-l3p-s/m (e_big 8, e_small 4/6, equal-binary B1/B2 partners) | smaller differences for B4/B5 | pilot e_big 8 done (density read 190 entries, skipped 0); e6 (4,12) done: steps equal to B1/B2 (F-Q3-006); e6 (6,9) done: truncation steps 4-13% smaller than B1/B2 (F-Q3-007); e_big 10 e4/6/8 (4,12) queued (q3-l3p3-*); pilot only until Q2 reports T4 |

## Next cycles

- (done in cycle 33) When q3-ca69-e10 ends: one card reads dE_N7(e10) per basis (partners runs/Q3/q3-nnlo-e10/i2-Ca40sat-B?x10-e10), route misses dE_N7(e) - dE_N7(10) from e6 and e8, steps e8 -> e10 for B5-B2 (and B1; B4 not in the set) at (6,9) into the charter table; F-Q3-023 addendum; one nat-checker for the B3 row. A non-converged run: one retry at half dsmax. Then NEXT = done.
1. Cycle 1 (done): 11 jobs submitted (38 runs, 55 node-hours reserved); collector `tools/collect.py` reproduces prep Part E numbers.
2. Cycle 2 (done): preliminary products/Q3/N7_COSTS.md; q3-n7p-b0 and q3-n7p-nat submitted (28 runs).
3. Cycle 3 (done): collected 66 runs, full N7_COSTS.md, findings F-Q3-001..003, queued q3-tri-ns-b0/nat and q3-n7t2-nat.
4. Cycle 4 (done): collected 99 runs, F-Q3-004; queued tier 3 (q3-n7t3-m/l/xl) and level-3 pilot (q3-l3p-s/m).
5. Cycle 5 (done): collected 139 runs, F-Q3-005, queued tier 4 (q3-n7t4-m/l/xl), q3-l3p2-m/l and the frozen-HF14 control q3-hf14-n7/i2 (F-Q3-005 check).
6. Cycle 6+: collect NAT (4,10)/(4,12), tier 3, pilot; e3max/emax_3body curve per basis and e_small; decide whether B4/B5 go to e_big 14 (needs D1 `transform` or a Q1 HF-basis density at e_big 14).
7. Cycle 6 (done): collected 161 runs; F-Q3-006; e_big-10 pilot q3-l3p3-s/m/l (Q3-6-A).
8. Cycle 7 (done): collected 185 runs; F-Q3-007; (4,9) runs q3-n7t5-* (Q3-7-A) and e_big-10 truncation runs q3-l3p4-* (Q3-7-B); cost map rows (Q3-7-C).
9. Cycle 8 (done): collected 209 rows (1 newly finished N7 run and i2 B0x14 e4); F-Q3-005 addendum complete; q3-l3p5-m and q3-n7t6-xl (Q3-8-A); cost map rows (Q3-8-B); F-Q3-008 checked; splitting test q3-spl-* (Q3-8-C).
10. Cycle 9 (done): collected q3-n7t4-l and q3-hf14-i2, F-Q3-009, cost map rows (Q3-9-A); nothing new submitted (16 jobs pending).
11. Cycle 10 (done): F-Q3-010 (frozen-HF14 control), F-Q3-011 (B0 (6,12)), e_big-10 runs resubmitted (Q3-10-A), cost map rows (Q3-10-B).
11b. Cycle 11 (now): B1x10/B2x10 e4 (4,12) collected; calibration of the n(1-n) three-body cut submitted (q3-cut1, Q3-11-A), because every open question waits for a converged three-body truncation.
11c. Reading q3-cut1 (criteria fixed before the runs): (i) controls c0-* must equal -125.959297 (B2x8) and -126.013516 MeV (B5x8) within 1e-5, else stop using the cut; (ii) printed elements must equal data/cut_counts_cycle11.csv; (iii) error = E(cut) - E(uncut) at (4,12): uncut B1x8 -126.518944, B2x8 -126.521099, B4x8 -126.502679, B5x8 -126.542875; (6,9): B2x8 -126.269064, B5x8 -126.303307; (iv) the cut is usable at the largest eps with |error| <= 0.01 MeV in all four bases and at (6,9); then run e6 (6,15) and (6,18) with it in B1/B2/B4/B5; (v) compare the bases by error against stored elements, not at equal eps (B4/B5 keep 1.1 to 2.7 times more elements than B1/B2 at equal eps from 1e-5 to 1e-8): this is the charter's question for the three-body truncation. If no eps passes, keep the existing truncations.
12. Cycle 12 (done): splitting test and clean step evaluated; q3-l4, q3-l4-xl6, q3-l4-xl8, q3-cut2 prepared (cards Q3-12-A, Q3-12-B).
12b. Cycle 13 (done): q3-l4, q3-l4-xl6, q3-cut2, q3-l4-xl8 submitted (63462766, 63462768, 63462770, 63462771).
13. Cycle 15 (now): gap results read (a: passed; b: cut not usable). Cards Q3-15-A to D.
13a2. Cycle 17 (now): cards Q3-17-A (NNLOsat), B (collect), C (cut error), D (cut at equal storage). Next cycle: (1) q3-nnlo-a: i2 and (4,9) first, do the flows converge; (2) steps of dE_N7 for NNLOsat with the reading rule of DECISIONS.md, cycle 17; (3) q3-spl2-n7 with its rule of cycle 15; (4) q3-cut3; (5) EM1.8/2.0 verdict by hour 132, NNLOsat verdict by hour 192.
13a3. Cycle 19 (done): q3-cut3-s read, NNLOsat reader written (tools/nnlo_table.py), F-Q3-018, q3-em-ns submitted (Q3-19-C).
13a4. Cycle 20 (done): q3-l4-xl6 read, F-Q3-019, first NNLOsat steps. Next cycle (21), for what has finished: (1) q3-spl2-n7 (6,9), limit 2026-12-20T23:45Z, rule of cycle 15; (2) q3-cut3-l, limit 2026-12-21T02:31Z (cm2 was at s = 9.4 after 5.6 h), rule of cycle 17, then have F-Q3-015 checked; (3) `python3 tools/nnlo_table.py cycle21`: q3-nnlo-b (limit 2026-12-21T03:25Z) and q3-nnlo-a (11:18Z), rule of cycle 17; (4) q3-l4, limit 2026-12-21T07:06Z; (5) q3-nnlo-ns (limit 2026-12-21T16:14Z) and q3-em-ns, rule of cycles 18 and 19.
13a5. Cycle 21 (done): spl2 and cut3-l read; total-energy tables (data/total_*_cycle21.csv); F-Q3-020 checked and restated; q3-nnlo-612, q3-e4test, q3-ca-nnlo submitted. Next cycle (22), for what has finished: (1) q3-e4test (10 h): IMSRG(2) offsets B0/B1/B2/B3 at emax 4 first; below 50 keV -> test uninformative, consider emax 6 at (4,12) (directive Q3.3); else compare the offsets in IMSRG(2) and N7, both schemes; (2) q3-nnlo-a B3/B5 (6,9) e6 (limit 11:18Z), add to F-Q3-020; also directive Q3.3 last item (B5 vs B2 at (6,9)); (3) q3-nnlo-ns (16:14Z): rule of cycle 18, then F-Q3-020 verdict on (a), with the BCH warning count; (4) q3-l4-xl8 and q3-em-ns: EM1.8/2.0 verdict by hour 132 (2026-12-22T13Z); (5) q3-ca-nnlo: time per step of the first N7 runs.
13a6. Cycle 22 (done): q3-nnlo-a complete; F-Q3-020 addendum; F-Q3-021 drafted; q3-ca-nnlo failed (A=16), q3-ca-nnlo2 submitted. Next cycle (23), for what has finished: (0) q3-ca-nnlo2, as soon as it has started: EHF must be -94.5768920 (as in Q1's 40Ca density run) and no "Mass != Tr(rho)" line; if it is wrong, cancel at once; (1) q3-e4test N7: offsets B1 - B2, B3 - B2, B0 - B2 against IMSRG(2), both schemes; (2) B1 (6,12) e8 in q3-l4-xl8: replace the provisional value (tools/cycle22_em.py); (3) q3-nnlo-ns and q3-em-ns: rerun tools/nnlo_table.py and tools/cycle22_em.py, apply the rule of cycle 18, then send F-Q3-021 and the updated F-Q3-020 to a checker; EM1.8/2.0 verdict by hour 132 (2026-12-22T13Z); (4) 40Ca: time per step of the first N7 runs.
13a7. Cycle 23 (done): q3-e4test, q3-l4-xl8 read; F-Q3-022, F-Q3-023 drafted; q3-ca-nnlo3, q3-e4nn, q3-nnlo-e10 submitted. Next cycle (24), for what has finished: (0) q3-e4nn: B1 - B2 in N7 against the rule of cycle 23 (below 27 keV: normal ordering likely; above 68 keV: not), then complete F-Q3-022; (1) q3-ca-nnlo2: `python3 -I tools/cycle23_ca.py`, B5/B3 e8 into F-Q3-023; (2) first runs of q3-ca-nnlo3 and q3-nnlo-e10: EHF -94.5768920 for 40Ca, no trace warning; ids in q3-ca-nnlo3 are wns-Ca40sat-* (without i2/n7; N7 runs end in -t4-E9); (3) `python3 tools/nnlo_table.py cycle24` and a copy of tools/cycle23_em.py for the last unsplit runs: rule of cycle 18 for B5 against B2; (4) then F-Q3-021 and F-Q3-020 to a checker; EM1.8/2.0 verdict by hour 132 (2026-12-22T13Z).
13a8. Cycle 24 (done): q3-ca-nnlo2 complete, F-Q3-023 checked. Next cycle (25), for what has finished: (0) q3-e4nn (63586766, limit about 2026-12-21T09:21Z): the final B1 - B2 in N7, rule of cycle 23 (27 / 68 keV); if the runs were cut at the limit, read at the last common s, no rerun; then complete F-Q3-022 and have it checked; (1) q3-nnlo-ns (16:14Z) and q3-em-ns (17:19Z): `python3 tools/nnlo_table.py cycle25` and a copy of tools/cycle23_em.py, rule of cycle 18 for B5 against B2; then F-Q3-021 and F-Q3-020 to a checker, EM1.8/2.0 verdict by hour 132 (2026-12-23T01Z); (2) q3-nnlo-e10: T(B) = E(B,e) - E(B,e10) in IMSRG(2) and N7 for 40Ca (4,9) and 16O (4,12); third step of dE_N7; (3) q3-ca-nnlo3: rule of cycle 18 applied to 40Ca, B4/B1 and B5/B2, step e6 -> e8 at (4,9), and the (4,12) table.
13a9. Cycle 25 (done): F-Q3-022 completed; q3-eb14, q3-nnlo-89, q3-ca-69 submitted. Next cycle (26), for what has finished:
   - (0) First runs of the three new sets: 40Ca EHF at e_big 14 equal to Q5's nnlosat_ca40_B5f_eb14_tb10_es8_w1, -94.5768920 at e_big 10; no "Mass != Tr(rho)" line; i2 BFx14 e8 against that Q5 run (Q5 uses other solver settings, so compare only roughly).
   - (1) Minutes per step of q3-nnlo-89. If 48 h are not enough, read at equal s.
   - (2) q3-nnlo-ns (limit 16:14Z) and q3-em-ns (17:19Z): `python3 tools/nnlo_table.py cycle26`, a copy of tools/cycle25_em.py; rule of cycle 18 for B5 against B2. Then F-Q3-021 and F-Q3-020 to a checker; EM1.8/2.0 verdict by 2026-12-23T01Z, with the (6,15) pairs if they are there.
   - (3) q3-nnlo-e10: T(B) = E(B,e) - E(B,e10) in IMSRG(2) and N7; steps of dE_N7 from 6 and 8 to 10, for D-003 and Q5 (limit 0.3 MeV in 40Ca).
   - (4) q3-ca-nnlo3: rule of cycle 18 for 40Ca (4,9), copy of tools/cycle25_ca.py for (4,12) e8.
   - (5) q3-nnlo-89: dE_N7(8,9; e8) - dE_N7(6,9; e6) for B1/B4/B3/B5.
   - (6) By hour 192: charter table, steps of dE_N7 for B1/B4, B2/B5, B3 in both schemes and both nuclei, one verdict line per case.
13a10. Cycle 26 (done): q3-em-ns complete, F-Q3-021 completed; 40Ca e_small 10 at (4,9) read (card Q3-26-A); no new compute. First runs of the three new sets pass item (0): EHF -95.5456413 at e_big 14 as in Q5's run. Next cycle (27), for what has finished; the job limits in brackets:
   - (1) q3-nnlo-ns (2026-12-21T16:13Z): B5 e8 only, at s = 16 now. `python3 tools/nnlo_table.py cycle27`; rule of cycle 18 for B5 against B2; then F-Q3-020 to a checker.
   - (2) q3-nnlo-e10 (22:32Z): B3 40Ca into data/ca_e10 (rerun tools/cycle26_ca10.py), then 16O (4,12) e10, five bases; B3 may be cut, read at equal s.
   - (3) q3-eb14 (12-22T02:35Z): dE_N7 at e6/e8/e10 in B3 and BF (40Ca), B3 x14 against B2 and B5x14 (EM1.8/2.0).
   - (4) q3-l5-xl15 (12-22T05:43Z): equal s against B2 of q3-n7t6-xl; addendum to F-Q3-021; EM1.8/2.0 verdict by 12-23T01Z.
   - (5) q3-ca-nnlo3 (12-22T06:21Z): unsplit (4,9), rule of cycle 18; (4,12) e8, steps e6 -> e8.
   - (6) q3-ca-69 (12-22T10:22Z): (6,9) e6/e8; unsplit B3.
   - (7) q3-nnlo-612 (12-23T00:18Z), q3-nnlo-89 (12-23T10:21Z, about 16 h needed): dE_N7(8,9; e8) - dE_N7(6,9; e6), rule in DECISIONS.md, cycle 26.
   - (8) By hour 192 (12-25T13Z): charter table, steps of dE_N7 for B1/B4, B2/B5, B3 in both schemes and both nuclei, one verdict line per case.
13a11. Cycle 27 (done): q3-nnlo-ns, q3-nnlo-e10, q3-eb14 read (cards Q3-27-A to C); F-Q3-020 addendum 3 (verdict for (a)) sent to a checker; addenda to F-Q3-021 and F-Q3-023. No new compute (directive Q3 d). Next cycle (28), after q3-l5-xl15 (limit 2026-12-22T05:43Z) and q3-ca-nnlo3 (06:21Z):
   - (1) q3-l5-xl15: equal s against B2 of q3-n7t6-xl (rule of cycle 15); addendum to F-Q3-021; EM1.8/2.0 verdict written that cycle (due 12-23T01Z), with F-Q3-021 sent to a checker once more for the (6,15) addendum and the B3x14 addendum.
   - (2) q3-ca-nnlo3: unsplit (4,9) with the rule of cycle 18 (B4/B1, B5/B2, step e6 -> e8); (4,12) e8.
   - (3) If q3-ca-69 (10:22Z) is done: (6,9) e6/e8, unsplit B3; then one check of the complete 40Ca case of F-Q3-023.
   - (4) Read the checker's report on F-Q3-020 (findings/F-Q3-020.check-cycle27.md) if it was not read in cycle 27.
   - (5) q3-nnlo-612 (12-23T00:18Z), q3-nnlo-89 (12-23T10:21Z): later cycles; charter table by hour 192 (12-25T13Z).
13a12. Cycle 28 (done): q3-ca-nnlo3, q3-ca-69 (13 of 14), q3-nnlo-89, q3-nnlo-612 read (cards Q3-28-A to D); addenda to F-Q3-023 and F-Q3-020; F-Q3-023 sent to a checker. No new compute (directive Q3 d). Next cycle (29), woken by q3-l5-xl15 (limit 2026-12-22T05:43Z) or q3-ca-69 (10:22Z):
   - (1) q3-l5-xl15: equal s against B2 of q3-n7t6-xl (rule of cycle 15; tools/equal_s.py); addendum to F-Q3-021; EM1.8/2.0 verdict written that cycle (due 12-23T01Z); F-Q3-021 to a checker for the (6,15) and B3x14 addenda.
   - (2) (done in cycle 28: F-Q3-023 checked, corrections accepted.)
   - (3) q3-ca-69 B3 e6 (6,9): rerun python3 -I tools/cycle28_ca69.py; B3 row into F-Q3-023.
   - (4) F-Q3-020 addendum of cycle 28 to a checker.
   - (5) Charter table by hour 192 (12-25T13Z): data/charter_table.csv and a section in ANSWER.md, one verdict line per case (faster / not faster / not separable), steps of E(IMSRG(2)), E(N7), dE_N7.
13a13. Cycle 29 (done): q3-ca-69 complete (B3 (6,9) e6, F-Q3-023 addendum); provisional (6,15) reading at s = 11: no difference (F-Q3-021 addendum); F-Q3-020 addendum checked; draft charter table (data/charter_verdicts.csv, ANSWER.md). Next cycle (30), woken by q3-l5-xl15 (limit 2026-12-22T05:43Z):
   - (1) Rerun card Q3-29-B at the largest common s of B1, B4x14, B5x14 (B2 up to 18.5), S - 2 beside it; final addendum to F-Q3-021; F-Q3-021 to a checker (the (6,15) and B3x14 addenda).
   - (2) EM1.8/2.0 verdict written into ANSWER.md (due 2026-12-23T01Z).
   - (3) Charter table final: add the (6,15) row, rerun tools/charter_table.py if its sources change; then the charter's done criteria are met and NEXT = done can be considered (by hour 192, 2026-12-25T13Z).
13a14. Cycle 30 (done): q3-l5-xl15 read at equal s = 13.45 (rc 124, not converged): (6,12) -> (6,15) equal within 0.002 MeV; F-Q3-021 addenda checked; EM1.8/2.0 verdict in ANSWER.md; charter table completed to 39 cases (Q3-30-B) and checked (F-Q3-024). Done criteria met; ANSWER.md final; NEXT = done. If the director reopens the thread, the open risks in ANSWER.md ("What is still open") are the candidates; none needs a run before the freeze to answer the charter.
13b. Runs of the EM1.8/2.0 line, in this order: (a) q3-l3p5-m, (6,12) e6 at e_big 10: done (F-Q3-016); (b) q3-l4-xl6, (6,12) e6 at e_big 14, limit 2026-12-21T07:06Z; (c) q3-l4-xl8, (6,12) e8 at e_big 14, limit 2026-12-21T15:25Z; (d) q3-n7t6-xl, (6,15) B2, limit 2026-12-20T11:59Z: read the last flow row at equal s; (e) q3-l5-xl15, (6,15) e6 in B0/B1/B4x14/B5x14, rule: DECISIONS.md, cycle 15. A run cut by its limit is read at equal s against its partner and marked as not converged.
13c. At e_small 4, (4,12) is the full three-body space, so dE_N7 there has no truncation error. At e_small 6 the full space is (6,18). The step e4 -> e6 in the full space is therefore the direct test of the charter's question; (6,15) is its best affordable approximation.
14. Verdict table (hour 120 to 192): steps of dE_N7 in e_small and in the three-body truncation for B4/B1 and B5/B2 at e_big 14, error against stored elements from the cut, scheme uncertainty from F-Q3-012. If nothing is converged by hour 120, say so and give the fallback verdict (directive Q3.5).
15. 40Ca N7 only if 16O shows a difference between the bases.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| q3-tri-b0 | IMSRG(2)+triples, B0, 16O/40Ca, e 4-10 | 8 | cpu-8x16, 03:00:00 | <= 3 | e4-e8 done, e10 running |
| q3-tri-nat | IMSRG(2)+triples, B1/B2 (NAT14), 16O/40Ca, e 4-10 | 16 | cpu-4x32, 03:00:00 | <= 12 | submitted 12:43Z, running |
| q3-n7c-s | N7 cost map, B0, e 4/6/8, truncations up to (4,8) | 8 | cpu-4x32, 08:00:00 | <= 16 | 6 done, 2 running |
| q3-n7c-l | N7 cost map, B0, e4 (4,12), e6 (6,9) | 2 | cpu-1x128, 08:00:00 | <= 16 | submitted 12:43Z, running |
| q3-n7c-nat | N7 cost map, B2 NAT14 -> 4/6/8 | 4 | cpu-2x64, 04:00:00 | <= 8 | running |
| q3-n7p-b0 | N7 production B0 (e4-10, t2E6..t4E10) | 8 | cpu-4x32, 06:00:00 | <= 12 | submitted cycle 2 (63358817/18) |
| q3-n7p-nat | N7 production B1 + B2 (e4-10, t2E6/t4E6/t4E8) | 20 | cpu-4x32, 07:00:00 | <= 35 | submitted cycle 2 (63358820-24) |
| q3-tri-ns-b0 | triples, no Omega split, B0 16O/40Ca e4-10 | 8 | cpu-8x16, 01:30:00 | <= 1.5 | submitted cycle 3 (63362121) |
| q3-tri-ns-nat | triples, no Omega split, B1/B2 16O/40Ca e4-10 | 16 | cpu-4x32, 03:00:00 | <= 12 | submitted cycle 3 (63362122-25) |
| q3-n7t2-nat | N7 e3max convergence B1/B2: e4 (4,10),(4,12), e6/e8 (4,10) | 8 | cpu-4x32, 07:00:00 | <= 14 | submitted cycle 3 (63362126/27) |
| q3-n7t3-m | N7 B0/B2 e6, e8 at (4,12) | 4 | cpu-4x32, 11:00:00 | <= 11 | submitted cycle 4 (63365589-603) |
| q3-n7t3-l | N7 B2 e6 (6,9), B0/B2 e8 (6,9) | 3 | cpu-1x128, 10:00:00 | <= 30 | submitted cycle 4 (63365589-603) |
| q3-n7t3-xl | N7 B0/B2 e6 (6,12) | 2 | cpu-1x128, 24:00:00 | <= 48 | done, 2/2 rc 0 (63365601/603) |
| q3-l3p-s | B1/B2/B4/B5 at e_big 8: IMSRG2+triples e4/6, N7 (2,6),(4,8) | 24 | cpu-4x32, 01:30:00 | <= 9 | submitted cycle 4 (63365620-28), density check passed 20/20 signs |
| q3-l3p-m | same bases: N7 e4 (4,12), e6 (4,10) | 8 | cpu-4x32, 05:00:00 | <= 10 | submitted cycle 4 (63365620-28), density check passed 20/20 signs |
| q3-n7t4-m | N7 B0/B2 e10 (4,10),(4,12) | 4 | cpu-4x32, 10:00:00 | <= 10 | submitted cycle 5 (63382109) |
| q3-n7t4-l | N7 B0/B2 e10 (6,9) | 2 | cpu-1x128, 14:00:00 | <= 28 | done, 2/2 rc 0 (63382112/13) |
| q3-n7t4-xl | N7 B0/B2 e8 (6,12) | 2 | cpu-1x128, 40:00:00 | <= 80 | submitted cycle 5 (63382114/15) |
| q3-l3p2-m | pilot B1/B2/B4/B5 e_big 8, e6 (4,12) | 4 | cpu-4x32, 04:00:00 | <= 4 | done, 4/4 rc 0 (63382100) |
| q3-hf14-n7 | control: B0 orbitals from emax-14 HF, N7 (4,12) e4/6/8 + IMSRG2 e4 | 4 | cpu-4x32, 05:00:00 | <= 5 | done, 4/4 rc 0 (63382261) |
| q3-hf14-i2 | control: IMSRG2 partners e6/e8 | 2 | cpu-4x32, 01:30:00 | <= 1.5 | done, 2/2 rc 0 (63382262) |
| q3-l3p2-l | pilot B1/B2/B4/B5 e_big 8, e6 (6,9) | 4 | cpu-4x32, 10:00:00 | <= 10 | done, 4/4 rc 0 (63382105) |
| q3-l3p3-s | pilot e_big 10: IMSRG(2) partners B1/B2/B4/B5 x10, e4/6/8 | 12 | cpu-8x16, 01:30:00 | <= 3 | B1x10/B2x10 done (6); B4x10/B5x10 stopped at the trace check, no energy; replaced by q3-l3n3-s |
| q3-l3p3-m | pilot e_big 10: N7 (4,12) e4/e6 | 8 | cpu-4x32, 03:00:00 | <= 6 | B1x10/B2x10 running (63388890); B4x10/B5x10 cancelled, replaced by q3-l3n3-m |
| q3-l3p3-l | pilot e_big 10: N7 (4,12) e8 | 4 | cpu-4x32, 05:00:00 | <= 5 | cancelled and resubmitted cycle 10 with the normalised density (Q3-10-A) |
| q3-n7t5-p | pilot e_big 8, e6 (4,9): clean emax_3body step | 4 | cpu-4x32, 01:45:00 | <= 1.75 | submitted cycle 7 (63396278, 63396282) |
| q3-n7t5-b | B0/B2 e6/e8 (4,9): clean emax_3body step | 4 | cpu-4x32, 03:00:00 | <= 3 | submitted cycle 7 (63396278, 63396282) |
| q3-l3p4-s | pilot e_big 10: (4,9) e6/e8 | 8 | cpu-4x32, 02:45:00 | <= 5.5 | cancelled and resubmitted cycle 10 with the normalised density (Q3-10-A) |
| q3-l3p4-m | pilot e_big 10: (6,9) e6 | 4 | cpu-4x32, 06:15:00 | <= 6.25 | cancelled and resubmitted cycle 10 with the normalised density (Q3-10-A) |
| q3-l3p4-l | pilot e_big 10: (6,9) e8 | 4 | cpu-4x32, 10:00:00 | <= 10 | cancelled and resubmitted cycle 10 with the normalised density (Q3-10-A) |
| q3-l3p5-m | pilot e_big 10: (6,12) e6 | 4 | cpu-4x32, 36:00:00 | <= 36 | done, 4/4 rc 0 (63408436, F-Q3-016) |
| q3-n7t6-xl | B2 e6 (6,15): is (6,12) converged in e3max_imsrg | 1 | cpu-1x128, 48:00:00 | <= 48 | stopped at 48 h, rc 124, s = 18.5; read at equal s (F-Q3-017) |
| q3-l3n3-s | IMSRG(2) B4x10/B5x10 e4/6/8, normalised density; control B4x8norm/B5x8norm e6 | 8 | cpu-8x16, 01:30:00 | <= 1.5 | cycle 10 (Q3-10-A) |
| q3-l3n3-m | N7 (4,12) B4x10/B5x10 e4/6, normalised density | 4 | cpu-4x32, 03:00:00 | <= 3 | cycle 10 (Q3-10-A) |
| q3-cut1 | n(1-n) cut calibration, e_big 8, e6: (4,12) B1/B2/B4/B5 at eps 1e-6/1e-7/1e-8, (6,9) B2/B5 at 1e-7, uncut (4,8) B2/B5 as build control | 16 | cpu-4x32, 02:45:00 | <= 11 | submitted cycle 11 (63411155 to 63411158) |
| q3-spl-n7 | Omega splitting test, e_big 8, B2/B5 e6 (4,8),(4,12), omega_norm_max 0.125 and 50000 | 8 | cpu-4x32, 04:00:00 | <= 8 | submitted cycle 8 (63399060, 63399061, 63399063) |
| q3-spl-i2 | its IMSRG(2) partners e4/e6 | 8 | cpu-8x16, 00:45:00 | <= 0.75 | submitted cycle 8 (63399060, 63399061, 63399063) |
| q3-l4 | e_big 14, B4x14/B5x14 (e_dens 12) and missing B1: i2 e4-10, N7 (4,12), (6,9), (4,9), (4,10); 2 runs without splitting at e4 | 37 | chain.py, 40:00:00 | <= 40 | submitted cycle 13 (63462766) |
| q3-l4-xl6 | (6,12) e6 B1/B4x14/B5x14; B2 with the cut 1e-8 (control) | 4 | chain.py, 40:00:00 | <= 40 | done, 4/4 rc 0 (63462768, F-Q3-019); the cut control is not tabulated |
| q3-l4-xl8 | (6,12) e8 B1/B4x14/B5x14, e10 B0 | 4 | chain.py, 48:00:00 | <= 48 | done, 4/4 rc 0 (63462771, F-Q3-021) |
| q3-cut2 | (6,12) e6 x10 bases with the n(1-n) cut at 1e-7 and 1e-8 | 8 | chain.py, 36:00:00 | <= 36 | done, 8/8 rc 0 (63462770, F-Q3-015) |
| q3-nnlo-a | 16O NNLOsat, B1/B2/B3/B4/B5 x10: i2 e4/6/8, N7 (4,9) e6, (4,12) e4/6/8, (6,9) e6 | 40 | chain.py, 24:00:00 | <= 24 | done, 40/40 rc 0 (63533006) |
| q3-nnlo-b | same bases: (6,9), (4,9) e8 | 10 | chain.py, 16:00:00 | <= 16 | submitted cycle 17 (63533007) |
| q3-cut3-s / -l | B4/B5 with the cut at the element counts of B1/B2, (4,12) and (6,12) | 4 + 4 | cpu-4x32, 02:00:00 / 15:00:00 | <= 17 | submitted cycle 17 (63533319, 63533322) |
| q3-nnlo-ns | NNLOsat without Omega splitting, B1/B4/B2/B5 x10: i2 and (4,12) at e4/6/8 | 24 | chain.py, 28:00:00 | <= 28 | submitted cycle 18 (63537298) |
| q3-em-ns | EM1.8/2.0 without Omega splitting, B1/B4/B2/B5 x10: i2 and (4,12) at e4/6/8 | 24 | chain.py, 28:00:00 | <= 28 | done, 24/24 rc 0 (63538603, F-Q3-021) |
| q3-l5-xl15 | (6,15) e6 B0/B1/B4x14/B5x14, partner of B2 in q3-n7t6-xl | 4 | cpu-2x64, 48:00:00 | <= 96 | cycle 15 (Q3-15-A) |
| q3-spl2-n7 | no Omega splitting, e_big 8, B2/B5 e6 (4,12), (6,9) | 4 | cpu-4x32, 17:00:00 | <= 17 | done, 4/4 rc 0 (63517789; F-Q3-016 addendum) |
| q3-nnlo-612 | 16O NNLOsat (6,12) e6, B1/B4/B3/B5 x10 | 4 | chain.py, 48:00:00 | <= 48 | done, 4/4 rc 0 (63568622, F-Q3-020 addendum of cycle 28) |
| q3-e4test | 16O NNLOsat emax = emax_imsrg = 4, B0/B1/B2/B3, i2 and N7 (4,12), with and without splitting | 16 | chain.py, 10:00:00 | <= 10 | done, 16/16 rc 0 (63568630, F-Q3-022) |
| q3-ca-nnlo | 40Ca NNLOsat (4,9), e_big 10, B1/B4/B2/B5/B3 x10, i2 and N7 at e6/e8 | 20 | chain.py, 48:00:00 | <= 48 | failed, 20/20 rc 1: A=16 in the input (63569014) |
| q3-ca-nnlo2 | the same with A=40 | 20 | chain.py, 48:00:00 | <= 48 | done, 20/20 rc 0 (63573562, F-Q3-023) |
| q3-ca-nnlo3 | 40Ca NNLOsat: (4,12) e6/e8 in five bases; no-split control (4,9) in B1/B4/B2/B5 with IMSRG(2) partners | 26 | chain.py, 24:00:00 | <= 24 | done, 26/26 rc 0 (63586761, F-Q3-023 addendum of cycle 28) |
| q3-e4nn | NN-only copy of q3-e4test: i2 both schemes, N7 default, B0 to B3 | 12 | chain.py, 03:00:00 | <= 3 | done, 10/12 rc 0; N7 B2, B3 rc 124 at eta 1.003e-3 (63586766, F-Q3-022) |
| q3-nnlo-e10 | NNLOsat e_small 10 = e_big: 40Ca (4,9), 16O (4,12), five bases, i2 and N7 | 20 | chain.py, 16:00:00 | <= 16 | running since cycle 23 (63586990) |
| q3-eb14 | e_big 14: 40Ca NNLOsat (4,9) e6/8/10 in B3 and frozen Q5 density; 16O EM1.8/2.0 B3 e6/8 at (4,12), (6,9); IMSRG(2) partners | 18 | chain.py, 16:00:00 | <= 16 | submitted cycle 25 (63601150) |
| q3-nnlo-89 | 16O NNLOsat (8,9) e8, B1/B4/B3/B5 x10 | 4 | chain.py, 48:00:00 | <= 48 | done, 4/4 rc 0 (63601148, F-Q3-020 addendum of cycle 28) |
| q3-ca-69 | 40Ca NNLOsat (6,9) e6/e8 in five bases; B3 without splitting at (4,9) with partners | 14 | chain.py, 24:00:00 | <= 24 | done, 14/14 rc 0 (63601149, F-Q3-023 addenda of cycles 28, 29) |

## Stop rule

`done` when (1) `products/Q3/N7_COSTS.md` exists (due hour 48) and (2) by hour 192 a table of the N7 correction vs e_small (triples dropped by steering 2026-12-17) for MP2-based (B1, B2) and IMSRG-density-based (B4/B5) bases exists with a verdict on "corrections change less between successive e_small than with B1 or B2".

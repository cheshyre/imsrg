Done: data/unit-chk3.csv has 35 rows; with e3max=6 (ModelSpace default) all seven commutators pass in ref mode with and without a kept list (max summed error 2.1e-12), while the m-scheme mode fails comm331ss/231ss/132ss/232ss/133ss with and without the list, and comm223ss passes.

Task D2-3-P. Done check: pass (35 data rows; step 2 answered below with file:line).

## Step 2: what `kept_random=0.5 seed=1` does (src/unit_test.cc and src/UnitTest.cc at 628d4c0)

- Triples kept: src/unit_test.cc:52-72. Loops over sorted orbit triples a<=b<=c with every orbit e<=emax_3body and E3<=e3max, draws one uniform number per triple from std::mt19937_64(seed), keeps the triple if u < 0.5. Log: "KEPT triples=184 of 364" (ref_e2_k50.log line 2). I regenerated the list in tools/classify_unit.py and got 184 of 364 (derived).
- The list is set (unit_test.cc:73, ModelSpace::SetThreeBodyKeptTriples, ModelSpace.cc:1433-1443, which calls Setup3bKets) before the random operators are created (unit_test.cc:82-83). Setup3bKets drops non-kept triples from the ket list (ModelSpace.cc:1497, "D2 kept-triple cut"). UnitTest::RandomOp fills only kets in the channel lists (UnitTest.cc:82-98, 140: loop over three-body channels and their kets). So the random 3-body operators are generated directly on the cut storage; nothing is projected afterwards. 3b norm: 248.0 (no list) vs 129.1 (list) in the logs.
- Which side runs on what: in ref mode, Test_against_ref_impl (UnitTest.cc:867-890) calls the optimized Commutator::commXXXss and ReferenceImplementations::commXXXss on the same X, Y (same cut storage) and compares. Both on the same storage; no projected full operators. The reference code has no kept-list guard (grep of IsThreeBodyTripleKept finds none in the reference file); absent kets read as zero through ThreeBodyStorage.cc:231-246.
- The optimized commutators got kept-list guards in Commutator.cc:2654-2668 (comm231ss), :2990-3017 (comm132ss), :6298-6301 (comm133ss), Commutator232.cc:781,800 and Commutator331.cc:537-630 (basis builders).
- mode=mscheme restricts: Mscheme_Test_* (unit_test.cc:95-102). 3-body input matrix elements read as zero when bra or ket triple is not IsKetInEMaxTruncations (UnitTest.cc:740), i.e. outside emax_3body, e3max (ThreeBodyStorage.cc:193-199) or the kept list (:204-207). comm223ss and comm133ss compare output only where both output kets exist (UnitTest.cc:2791, 2970). e3max: default ModelSpace value 6 unless `e3max=` is given (unit_test.cc:37; printed "SETUP emax=2 e3max=6"). With emax=2 and 12 orbits, e3max=6 cuts nothing (364 triples); the only cut is the kept list.

## Step 3: mscheme_e2.log (628d4c0) vs unit-base (c13a0ed), summed error, emax=2 He4 seed 1 (measured)

| Commutator | unit-base c13a0ed (e3max=2) | mscheme_e2 628d4c0 (e3max=6) |
|---|---|---|
| comm330ss | 0 | 0 |
| comm331ss | 0.446768 FAIL | 133.824 FAIL |
| comm231ss | 1.81e-28 PASS | 8.04483 FAIL |
| comm132ss | 2.67e-29 PASS | 0.118833 FAIL |
| comm232ss | 1.02e-27 PASS | 53.0185 FAIL |
| comm223ss | 2.25e7 FAIL | 2.15e-23 PASS |
| comm133ss | 1.24e4 FAIL | 2.19547 FAIL |

Sources: /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-base/unit_e2_He4_seed1.log, /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-chk3/mscheme_e2.log.

Differences found (git diff c13a0ed 628d4c0):
1. Argument: old driver forced e3max=emax=2 (c13a0ed unit_test.cc:23,29); new driver leaves the ModelSpace default, e3max=6 (unit_test.cc:37). Evidence: 3b norm of the random operators 22.6 (X, unit-base) vs 248.0 (chk3); the unit-base log norm lines. Equal settings otherwise (emax=2, He4, seed 1).
2. Code: UnitTest.cc:740 (new guard in GetMschemeMatrixElement_3b) and :2791, :2970 (new skip in Mscheme_Test_comm223ss/133ss, comparing only on existing kets). These explain comm223ss passing: the old 1.8e6 mismatches all lay outside e3max (F-D2-003 checker, derived there); at e3max=6 nothing is outside, and the guard is inert, so the old failure was the e3max mismatch between m-scheme and storage, which the new default removes.
3. Not explained: comm231ss/132ss/232ss pass at e3max=2 but fail at e3max=6 in m-scheme mode, while the same operators pass in ref mode (ref_e2.log, all <=2.2e-12). The guards at UnitTest.cc:740 are inert at e3max=6 without a list, so the new fail comes from the larger e3max itself (more 3-body kets exercised), pointing to the m-scheme reference or its inputs, not the J-coupled code. Cause not investigated.

## Step 4: Trouble-line classification (tools/classify_unit.py; measured counts, kept list regenerated = derived)

| Log | commutator | Trouble lines | classification |
|---|---|---|---|
| mscheme_e2_k50 | comm231ss | 1 | not classifiable (lines carry only 1b indices i,j) |
| mscheme_e2_k50 | comm132ss | 2 | not classifiable (2b output indices) |
| mscheme_e2_k50 | comm232ss | 55 | not classifiable (2b output indices) |
| mscheme_e2_k50 | comm133ss | 22 | 22 of 22 inside kept list and e3max; 22 of 22 contain a repeated j=1/2 orbit (e.g. 1 1 11 / 1 11 11) |
| mscheme_e2 (no list) | comm133ss | 84 | 84 of 84 inside; 84 of 84 with repeated j=1/2 orbit |

Only comm133ss lines name bra/ket triples. So the answer for the card's question: none of the classifiable mismatches (comm133ss) lies outside the kept list or e3max; the other three cannot be classified from the log.

Step 5: not applicable. ref_e2_k50 passes all seven (summed error <= 7.4e-13), but step 2 shows both sides run on the same cut storage; there is no projected full reference. F-D2-006 not drafted.

## Numbers

| What | Value | Kind | Source file |
|---|---|---|---|
| ref_e1 all 7 | PASS, max err 1.0e-13 | measured | runs/D2/unit-chk3/ref_e1.log |
| ref_e2 all 7 | PASS, max err 2.15e-12 (comm232ss) | measured | ref_e2.log |
| ref_e2_k50 all 7 | PASS, max err 7.4e-13 (comm232ss) | measured | ref_e2_k50.log |
| mscheme_e2_k50 | comm330ss, comm223ss PASS; 331: 29.1, 231: 0.273, 132: 0.0348, 232: 17.7, 133: 0.336 FAIL | measured | mscheme_e2_k50.log |
| mscheme_e2 / _k50 rc | 1 / 1 (test failures, run completed) | measured | logs, last line |
| Kept triples | 184 of 364 | measured | ref_e2_k50.log |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/data/unit-chk3.csv, .../tools/classify_unit.py, .../tasks/D2-3-P/RESULT.md.

Not done or not verified: why comm231ss/132ss/232ss fail in m-scheme mode at e3max=6; comm133ss mismatches (all with repeated j=1/2 orbit) not investigated; F-D2-006 not drafted (step 5 condition not met).

Notes: The seed column is "1(default)" for runs without an explicit seed argument (unit_test.cc:23). The "(1b) comm331ss" mscheme reference defect from F-D2-003 is unchanged (not re-examined).

Next: run the m-scheme mode at e3max=2 with a kept list (so the earlier passing comm231ss/132ss/232ss regime is combined with the list), and separately ask why e3max=6 breaks those three m-scheme references.

# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Checks 1, 3 (projection reference), 4 and 5 pass. Check 2 passes in all finished pairs (F-D2-012 to 015, now with n(1-n) 1e-5 at emax_3body 4). The dE list, native truncations with EM1.8/2.0, the scratch-free radius and one weak 48Ca pair agree too (F-D2-017). Product regression passed (F-D2-016).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | holds in all cases read (F-D2-011 to 013) |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | dE3max: yes, 5.35 keV at dE4 (F-D2-008, energy); OccNat3Cut 1e-6: no difference; 2 cases only |

## Next cycles

1. close: tools/check2.py (s = j, expected identical flow rows) and check5.py on the s runs. Compare with ca48/c-none and prodreg/g-none (other orbitals) to see that the cuts act.
2. final: tools/flowdiff.py of f-none, f-s-occ, f-s-occ-B2, f-s-occ-read against prodreg/g-*, f-s-fno against close/s-o-fno, f-s-ca48 against close/s-c-occ5. Expected: 0 differing rows. Then name 43f9269 in USAGE.md; BUILD changes only if all six agree.
3. Addendum to F-D2-017 with one nat-checker, then `done`. Build 43f9269 completed (2026-12-18T20:05Z), so the final jobs can start.

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | present-code references | 16 | cpu-16x8 | 1.5 | done; emax 2 two cases not converged |
| ref-mn-retry | rule-9 retries | 2 | shared | 0.01 | done, not converged |
| chk14 | checks 1 and 4 | 19 | cpu-32x4 | 0.75 | done (F-D2-004, F-D2-005) |
| unit-chk3 | check 3 | 5 | shared 8 | 0.03 | done; m-scheme fails 5/7 with and without list |
| unit-e3scan | check 3 blocker, e3max 2-5 | 9 | shared 8 | 0.02 | done; m-scheme fails at e1 E3 without truncation; k50 crash at e2 E4 |
| unit-ketscan | repeated-orbit lists (D2-4-S) | 7 | shared 8 | 0.03 | done, F-D2-007 |
| unit-crash | gdb backtrace of k50 crash (D2-4-T) | 1 | shared 4 | 0.01 | done (GetLocalIndex via comm331ss_expand) |
| build dba0388 | KetMap sized to Kets3 (D2-4-V) | - | build | - | cancelled (folded into 97a9ca8) |
| build 97a9ca8 | KetMap + WriteBinary fix | - | build | 0.125 | done, CHECK ok |
| chk2b | check 2, nontrivial eps incl. E3max | 16 | cpu-16x8 | 0.75 | done, F-D2-013 |
| fix9 | F-D2-009 test: chk2 nontrivial pairs + none refs on 97a9ca8 | 8 | cpu-8x16 | 0.5 | cancelled, replaced by fix9s |
| lowE3f | checks 2, 5 at e3max < 3*emax_3body, build 97a9ca8 | 16 | cpu-16x8 | 0.75 | done, F-D2-014, F-D2-015 |
| unit-proj | check 3 via projection, all 7 commutators | 6 | shared 8 | 0.03 | done: 7/7 PASS in 6 runs, output norms not printed |
| unit-norep | check 3 on norep subsets, crash regression | 8 | shared 8 | 0.03 | done, INVALID (97a9ca8 unit_test ignores lists) |
| unit-norep2 | same as unit-norep on 1d0d6f6 | 8 | shared 8 | 0.06 | done, F-D2-010 |
| n7e4 | check 2 at emax 4 e3b4 E8, N7, 4 s/j pairs | 8 | cpu-8x16 | 1.5 | done, 4 of 4 pairs agree; the two 1e-6 lists keep everything, F-D2-015 |
| unit-proj2 | check 3 by projection with output norms, negative control, O16 | 10 | shared 8 | 0.03 | done, F-D2-011 |
| unit-proj3 | the same in 16O: 5 lists, 2 negative controls (comm330ss) | 7 | shared 8 | 0.02 | done, F-D2-011 addendum |
| fix9s | fix9 without the thesis pair, shared QOS | 6 | shared 96 | 0.19 | done, F-D2-012 |
| build c63d4c3 | D2.unittest + D1 product a5f1544 | - | build | 0.125 | done, CHECK ok |
| prodreg | regression of the merged build | 8 | cpu-8x16 | 0.35 | done, F-D2-016 |
| e3proj | check 2 for native emax_3body/E3max | 8 | cpu-8x16 | 0.75 | done, F-D2-014 |
| real4 | check 2, EM1.8/2.0, NAT 8 -> 4 | 8 | cpu-8x16 | 1.5 | done, F-D2-015; j-r-dE4 added (63408468) |
| occE6 | check 2, partial occupation lists (eps 1e-5) inside e3max 6, distinct thesis list | 8 | shared 16 | 0.2 | done, F-D2-015 |
| nosplit | radius with one Omega piece, fixed and old build | 2 | shared 16 | 0.06 | done, F-D2-012 addendum |
| n7e4b | check 2, n(1-n) 1e-5 at emax_3body 4, build c63d4c3 | 2 | shared 16 | 0.25 | done, PASS, F-D2-015 addendum |
| real4n | check 2, native truncations against lists, EM1.8/2.0 | 4 | shared 16 | 0.19 | done, PASS, F-D2-017 |
| memomega | split run with Omega in memory (radius) | 1 | shared 16 | 0.05 | done, F-D2-017 |
| ca48 | check 2 in 48Ca (N != Z), EM1.8/2.0, NAT 8 -> 4, e3max 9, build c63d4c3: s, j, no cut | 3 | shared 16 | 0.28 | done, PASS but weak (1 triple removed), F-D2-017 |
| close | stronger 48Ca pair (n(1-n) 5e-5) and frozen-orbital pair, build c63d4c3 | 4 | shared 16 | 0.25 requested | 63437597, 63437599, 63437600 |
| final | cut runs repeated on merged build 43f9269 | 6 | shared 16 | 0.23 requested | 63437601, 63437602; the build job 63410782 completed, so they wait only for the queue |
| lowE3 | (build 654e758) | 16 | cpu-16x8 | 0 | cancelled before start, replaced by lowE3f |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | done, F-D2-006 |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | done, F-D2-008 |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

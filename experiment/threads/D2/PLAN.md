# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Check 1 done (F-D2-005), check 4 trivial list done (F-D2-004), check 5 passes for nontrivial lists (F-D2-006, at checker). Build 654e758 (projection mode) ok; chk2 and lowE3 queued. m-scheme reference fails at emax 1 e3max 3 without any truncation (unit-e3scan); kept list at e3max < 3*emax_3body crashes unit_test (D2-4-T).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | open |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | open |

## Next cycles

1. Cycle 5 (when chk2/lowE3/unit-ketscan/unit-crash finish): check 2 = s-* vs j-* in chk2 and lowE3 (finding if equal within 1e-8 MeV); check 5 on lowE3 (check5.py); read unit-crash gdb.log, fix the crash in a worktree (if it is in D2 code, also in imsrg++ path), build; read unit-ketscan: if repeated-orbit kets explain the m-scheme failures, check 3 with a list that excludes them, else switch check 3 to the projection reference (director, after cycle 5).
2. Cycle 6: merge D2.kept, D2.unittest, D2.proj into nat-experiment/D2; check 4 with a nontrivial list vs projection; product BUILD/USAGE final draft.
3. Then: N7 commutators at larger size (emax 4, e3b4 E8) for one cut; final products by hour 144.

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | present-code references | 16 | cpu-16x8 | 1.5 | done; emax 2 two cases not converged |
| ref-mn-retry | rule-9 retries | 2 | shared | 0.01 | done, not converged |
| chk14 | checks 1 and 4 | 19 | cpu-32x4 | 0.75 | done (F-D2-004, F-D2-005) |
| unit-chk3 | check 3 | 5 | shared 8 | 0.03 | done; m-scheme fails 5/7 with and without list |
| unit-e3scan | check 3 blocker, e3max 2-5 | 9 | shared 8 | 0.02 | done; m-scheme fails at e1 E3 without truncation; k50 crash at e2 E4 |
| unit-ketscan | repeated-orbit lists (D2-4-S) | 7 | shared 8 | 0.03 | cycle 4 |
| unit-crash | gdb backtrace of k50 crash (D2-4-T) | 1 | shared 4 | 0.01 | cycle 4 |
| build dba0388 | KetMap sized to Kets3 (D2-4-V) | - | build | - | job 63382230 |
| lowE3 | checks 2, 5 at e3max < 3*emax_3body | 16 | cpu-16x8 | 0.75 | job 63382166 |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | done, F-D2-006 |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | job 63381964 (build 654e758) |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

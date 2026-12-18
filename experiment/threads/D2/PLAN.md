# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Checks 1, 4 (empty list, both branches), 5 (dE/occnat/thesis) established. Check 2: energies equal in the 2 nontrivial pairs (F-D2-008); Rp2 differs, likely the present code's WriteBinary bug (F-D2-009), reruns pending on 97a9ca8. Check 3: m-scheme passes for 7 lists without repeated orbits (F-D2-007, F-D2-010); projection reference passes 7/7 but without output norms (unit-proj), rerun as unit-proj2.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | open |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | dE3max: yes, 5.35 keV at dE4 (F-D2-008, energy); OccNat3Cut 1e-6: no difference; 2 cases only |

## Next cycles

1. Cycle 9 (jobs finish): lowE3f (check 5 E3max with tools/check5.py; imsrg++ crash regression), chk2b and fix9 (check 2 energy and Rp2, F-D2-009 effect), unit-proj2 (check 3 by projection, nontrivial?), e3proj, real4. Extract with tools/extract.py and tools/parse_unit.py.
2. Findings: check 3 by projection; check 2 incl. Rp2 and E3max/emax_3body; each to a nat-checker.
3. n7e4 read. Then choose the product build (one commit holding the imsrg++ fixes and unit_test), write products/D2/BUILD and the five check outputs, final USAGE.md. Milestone hour 144.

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
| chk2b | check 2, nontrivial eps incl. E3max | 16 | cpu-16x8 | 0.75 | job 63386922 |
| fix9 | F-D2-009 test: chk2 nontrivial pairs + none refs on 97a9ca8 | 8 | cpu-8x16 | 0.5 | job 63386924 |
| lowE3f | checks 2, 5 at e3max < 3*emax_3body, build 97a9ca8 | 16 | cpu-16x8 | 0.75 | job 63386920 |
| unit-proj | check 3 via projection, all 7 commutators | 6 | shared 8 | 0.03 | done: 7/7 PASS in 6 runs, output norms not printed |
| unit-norep | check 3 on norep subsets, crash regression | 8 | shared 8 | 0.03 | done, INVALID (97a9ca8 unit_test ignores lists) |
| unit-norep2 | same as unit-norep on 1d0d6f6 | 8 | shared 8 | 0.06 | done, F-D2-010 |
| n7e4 | check 2 at emax 4 e3b4 E8, N7, 4 s/j pairs | 8 | cpu-8x16 | 1.5 | job 63388844 |
| unit-proj2 | check 3 by projection with output norms, negative control, O16 | 10 | shared 8 | 0.03 | job 63391350, after build cc3c88b (63391340) |
| e3proj | check 2 for native emax_3body/E3max | 8 | cpu-8x16 | 0.75 | job 63391318 |
| real4 | check 2, EM1.8/2.0, NAT 8 -> 4 | 8 | cpu-8x16 | 1.5 | job 63391337 |
| lowE3 | (build 654e758) | 16 | cpu-16x8 | 0 | cancelled before start, replaced by lowE3f |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | done, F-D2-006 |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | done, F-D2-008 |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

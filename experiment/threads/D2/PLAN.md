# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Checks 1, 4 (empty list), 5 (dE/occnat/thesis) established. Check 2: energies equal in the 2 nontrivial pairs (F-D2-008); Rp2 differs, likely the present code's WriteBinary bug (F-D2-009, fix 97a9ca8 building, job 63384390). Check 3: m-scheme passes for lists without repeated orbits (F-D2-007), comm330ss untested. Kept-list crash located (gdb), fix in the same build 97a9ca8 (KetMap + WriteBinary).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | open |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | dE3max: yes, 5.35 keV at dE4 (F-D2-008, energy); OccNat3Cut 1e-6: no difference; 2 cases only |

## Next cycles

1. Cycle 6 (when build 97a9ca8 passes CHECK): change binary paths in data/chk2b-runs.txt and runs/D2/unit-norep/run_unit.sh to 97a9ca8, add the pairs e3-dE4 and nat3-occnat1e-6 (rerun on the fixed build) to chk2b, submit both; read lowE3 (check 5 for E3max with check5.py; crash or not on 654e758).
2. Cycle 7: chk2b read: check 2 for energy and Rp2 at nontrivial eps incl. e3max < 3*emax_3body; F-D2-009 tested (dRp2 -> 0). unit-norep read: check 3 on more lists, crash fix. comm330ss check 3 via projection reference (unit job: ref mode vs projection, or imsrg++ pair). Merge D2.kept, D2.unittest, D2.proj into nat-experiment/D2.
3. Then: check 4 with a nontrivial list vs projection; N7 at emax 4 e3b4 E8 for one cut; products by hour 144.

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
| build 97a9ca8 | KetMap + WriteBinary fix | - | build | 0.125 | job 63384390 |
| chk2b | check 2, nontrivial eps, F-D2-009 test | 20 | cpu-16x8 or 32x4 | 0.75 | cycle 6 |
| unit-norep | check 3 on norep subsets, crash regression | 10 | shared 8 | 0.06 | cycle 6 |
| lowE3 | checks 2, 5 at e3max < 3*emax_3body | 16 | cpu-16x8 | 0.75 | job 63382166 |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | done, F-D2-006 |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | done, F-D2-008 |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

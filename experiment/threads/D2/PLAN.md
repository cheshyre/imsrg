# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Checks 1, 4 (empty list, both branches), 5 (dE/occnat/thesis) established. Check 2: energies equal in the 2 nontrivial pairs (F-D2-008); Rp2 differs, likely the present code's WriteBinary bug (F-D2-009), reruns pending on 97a9ca8. Check 3: m-scheme passes for 7 lists without repeated orbits (F-D2-007, F-D2-010); the projection reference passes for all 7 commutators with nonzero output (F-D2-011).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | open |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | dE3max: yes, 5.35 keV at dE4 (F-D2-008, energy); OccNat3Cut 1e-6: no difference; 2 cases only |

## Next cycles

1. When jobs finish: run tools/check2.py on every finished set (fix9s or fix9, chk2b, lowE3f, e3proj, n7e4, real4, prodreg). fix9s first: Rp2 storage vs projection, and the size of F-D2-009 (new minus old Rp2 for f-e3-none, f-nat3-none). Cancel fix9 (63386924) if fix9s finished first.
2. lowE3f also gives check 5 for E3max (tools/check5.py). unit-proj3: comm330ss in 16O (tools/parse_unit.py).
3. prodreg: g-D1 = -121.742968581 and g-none = -121.898702845 (runs/D1/dset D1, D3); g-s-occ = g-j-occ; g-s-occ-read = g-s-occ; g-s-occ-B2 = g-j-occ-B2. If all hold, this build becomes products/D2/BUILD.
4. Findings: check 2 incl. Rp2, E3max/emax_3body and the real interaction; each to a nat-checker. Then the five check outputs and the final USAGE.md. Milestone hour 144.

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
| unit-proj2 | check 3 by projection with output norms, negative control, O16 | 10 | shared 8 | 0.03 | done, F-D2-011 |
| unit-proj3 | the same in 16O: 5 lists, 2 negative controls (comm330ss) | 7 | shared 8 | 0.02 | job 63393977 |
| fix9s | fix9 without the thesis pair, shared QOS | 6 | shared 96 | 0.19 | job 63393849 |
| build c63d4c3 | D2.unittest + D1 product a5f1544 | - | build | 0.125 | job 63393919 |
| prodreg | regression of the merged build | 8 | cpu-8x16 | 0.35 | job 63393973, after the build |
| e3proj | check 2 for native emax_3body/E3max | 8 | cpu-8x16 | 0.75 | job 63391318 |
| real4 | check 2, EM1.8/2.0, NAT 8 -> 4 | 8 | cpu-8x16 | 1.5 | job 63391337 |
| lowE3 | (build 654e758) | 16 | cpu-16x8 | 0 | cancelled before start, replaced by lowE3f |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | done, F-D2-006 |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | done, F-D2-008 |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

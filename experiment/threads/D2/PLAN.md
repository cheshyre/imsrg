# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Interface (kept orbit-triple list in Setup3bKets), N7 guards, file/occnat/thesis/dE builders written. Check 1 passes, check 4 passes for the empty list (F-D2-004). Builds 4ebff99 (builders), 1ed0a9e (cut always via separate IMSRG model space), 628d4c0 (unit-test driver with ref mode and kept lists) are pending.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | The present storage enumerates states per channel in a way a kept-state list can filter without changing the commutator loops (only their index tables). | Reading cards A, B | Storage indexed through per-channel ket lists | open |
| H2 | OccNat3Cut inside the commutators differs from the projection reference (loose pre-filter). | Check 2 vs diagnostic runs | Difference above 1e-8 MeV | open |

## Next cycles

1. Cycle 2: check builds 1ed0a9e and 628d4c0 (CHECK). Bundle `part` (data/part-runs.txt, 13 runs, cpu-16x8, build 1ed0a9e, 00:45:00). Read unit-chk3 (job 63360747). Compare THREEBODY_STORAGE of `part` with count3b using each run's kept.txt (--triples-in): check 5. Card: projection-reference mode (`threebody_projection=true`, cut-design.md section 5) in the kept checkout. Card: fix count3b for the dE/occ cut counts if needed for check 5 (only the list-based count matters).
2. Cycle 3: check 2 (storage cut vs projection reference, emax 3 and 4, dE, occnat, thesis); check 3 with kept lists; merge kept and unittest branches into nat-experiment/D2; product draft.
3. Then: products/D2/BUILD, USAGE.md, check outputs; the diagnostic comparison with the in-commutator cut (F-D2-002).

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | Present-code references: IMSRG(2), N7 at several emax_3body/e3max_imsrg, dE3max and OccNat3Cut diagnostics | 16 | cpu-16x8 | 1.5 | 14 done, e2-n7-e3b1-E3 diverged (retry), e4-e3b4-E8 likely to hit the time limit |
| unit-base | N7 m-scheme unit tests, present code, He4 emax 2, seeds 1-2 | 2 | shared 8 cpus | 0.03 | done (F-D2-003) |
| chk14 | check 1 (19 runs) and check 4 (4 runs), build e1c1a4f | 19 | cpu-32x4 | 0.75 | job 63359617, 15 of 19 read (F-D2-004) |
| ref-mn-retry | rule-9 retries dsmax 0.25 of the two diverged emax-2 runs | 2 | shared 4 cpus | 0.01 | jobs 63359618, 63359640 |
| unit-chk3 | unit tests ref mode and m-scheme, with and without random kept list | 5 | shared 8 cpus | 0.13 | job 63360747 after build 628d4c0 |
| part | nontrivial kept lists (dE, occnat, thesis), storage for check 5 | 13 | cpu-16x8 | 0.75 | cycle 2, needs build 1ed0a9e |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least the emax_3body/E3max and the two occupation metrics: no cut equal within 1e-8 MeV; projection reference equal (target 1e-8 MeV); unit tests pass; empty cut equals IMSRG(2); measured storage follows the independent count. Milestone hour 144: deliver what is proven.

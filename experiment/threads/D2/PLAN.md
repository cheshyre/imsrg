# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Storage and cuts read (knowledge/*.md), design fixed (kept orbit-triple list filtered in Setup3bKets; cut-design.md). Interface code 0792f8b committed, N7 guards in progress (card F). References (ref-mn) and unit-test baseline queued.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | The present storage enumerates states per channel in a way a kept-state list can filter without changing the commutator loops (only their index tables). | Reading cards A, B | Storage indexed through per-channel ket lists | open |
| H2 | OccNat3Cut inside the commutators differs from the projection reference (loose pre-filter). | Check 2 vs diagnostic runs | Difference above 1e-8 MeV | open |

## Next cycles

1. Cycle 1 (done): docs A, B; design; unit-test driver (c13a0ed, build passes CHECK); interface E (0792f8b); counter G; guards F; jobs ref-mn, unit-base.
2. Cycle 2: read ref-mn and unit-base; when the guard build passes CHECK: bundle check-1 (same ref-mn lines, threebody_cut=none) and check-4 (empty list file) and a kept-list run with a nontrivial list (emax 3, from count3b.py --triples-out) to compare THREEBODY_STORAGE with count3b (check 5, after fixing Pauli exclusions in count3b). Cards: metric builders (occnat, thesis, dE) in code; unit_test driver option to apply a kept list.
3. Cycle 3+: projection-reference mode, check 2, check 3 with lists, product BUILD/USAGE.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | Present-code references: IMSRG(2), N7 at several emax_3body/e3max_imsrg, dE3max and OccNat3Cut diagnostics | 16 | cpu-16x8 | 1.5 | job 63357381 pending |
| unit-base | N7 m-scheme unit tests, present code, He4 emax 2, seeds 1-2 | 2 | shared 8 cpus | 0.06 | job 63358281 pending |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least the emax_3body/E3max and the two occupation metrics: no cut equal within 1e-8 MeV; projection reference equal (target 1e-8 MeV); unit tests pass; empty cut equals IMSRG(2); measured storage follows the independent count. Milestone hour 144: deliver what is proven.

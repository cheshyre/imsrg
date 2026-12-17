# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Cycle 1: nothing established. Reading the storage and cut code; building a unit-test driver; queuing reference runs with the present code.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | The present storage enumerates states per channel in a way a kept-state list can filter without changing the commutator loops (only their index tables). | Reading cards A, B | Storage indexed through per-channel ket lists | open |
| H2 | OccNat3Cut inside the commutators differs from the projection reference (loose pre-filter). | Check 2 vs diagnostic runs | Difference above 1e-8 MeV | open |

## Next cycles

1. Cycle 1: A storage doc, B existing-cuts doc, C unit-test driver + build, D reference runs (baseline build, Minnesota 16O emax 2-4).
2. Cycle 2: merge docs, write `knowledge/cut-design.md`; run unit tests on the present code (baseline pass/fail per N7 commutator); start implementation in a code checkout behind a new parameter.
3. Later: projection-reference mode (full storage, project after each step), the five checks, product.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | Present-code references: IMSRG(2), N7 at several emax_3body/e3max_imsrg, dE3max and OccNat3Cut diagnostics | about 16 | cpu-16x8 | about 1 | cycle 1 |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least the emax_3body/E3max and the two occupation metrics: no cut equal within 1e-8 MeV; projection reference equal (target 1e-8 MeV); unit tests pass; empty cut equals IMSRG(2); measured storage follows the independent count. Milestone hour 144: deliver what is proven.

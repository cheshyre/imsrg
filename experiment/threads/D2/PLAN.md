# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Check 1 done (F-D2-005), check 4 trivial list done (F-D2-004). Projection mode committed (agents/proj 3843f0d). check5.py validated on no-cut runs. All further checks wait for builds 1ed0a9e, 628d4c0, 3843f0d (pending in the shared queue since 13:38Z).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | open |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | open |

## Next cycles

1. Cycle 3 (when builds finish): if 1ed0a9e CHECK ok, bundle `part` (data/part-runs.txt, 13 runs, cpu-16x8, --build builds/1ed0a9e/libsci-zen3/imsrg++, 00:45:00). If 3843f0d CHECK ok, bundle `chk2` (data/chk2-runs.txt, 16 runs, cpu-16x8, 00:45:00). Read unit-chk3 (check 3). Run tools/check5.py on part runs (check 5). A failed build: card to read build.log and fix in its checkout.
2. Cycle 4: evaluate check 2 (s-* vs j-*) and the diagnostic (ref-mn in-commutator cuts vs j-*); check 3 with kept lists; merge D2.kept, D2.unittest, D2.proj into nat-experiment/D2; product draft (products/D2/BUILD, USAGE.md).
3. Then: check 4 with a nontrivial list compared to projection; final products.

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | present-code references | 16 | cpu-16x8 | 1.5 | done; emax 2 two cases not converged |
| ref-mn-retry | rule-9 retries | 2 | shared | 0.01 | done, not converged |
| chk14 | checks 1 and 4 | 19 | cpu-32x4 | 0.75 | done (F-D2-004, F-D2-005) |
| unit-chk3 | check 3 | 5 | shared 8 | 0.03 | job 63360747 after build 628d4c0 |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | waits for build 1ed0a9e |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | waits for build 3843f0d |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

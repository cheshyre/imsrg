# Plan of thread D2

## Question

Can every three-body truncation (emax_3body/E3max, thesis occupation metric, n(1-n) OccNat3Cut, if possible dE3max) be applied at the storage level through one kept-state-list interface, so that memory follows the number of kept states, and do the five checks pass for the N7 commutators?

## Where we are

Check 1 done (F-D2-005), check 4 trivial list done (F-D2-004). Projection mode committed (agents/proj 3843f0d). check5.py validated on no-cut runs. Builds 1ed0a9e, 628d4c0 ok; part submitted; projection build re-submitted as 654e758; check 3 m-scheme reference fails at e3max 6 even without a list.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Storage filtered per channel without changing commutator loops | checks 2, 3 with nontrivial lists | equal to projection reference | open |
| H2 | OccNat3Cut/dE3max inside the commutators differ from the projection reference | ref-mn diagnostics vs chk2 j-* runs | difference above 1e-8 MeV | open |

## Next cycles

1. Cycle 4 (when jobs finish): run tools/check5.py on runs/D2/part (kept.txt files) -> check 5 finding; part vs ref-mn in-commutator cuts (diagnostic H2, only where settings equal). If build 654e758 CHECK ok: bundle chk2 (data/chk2-runs.txt, cpu-16x8, 00:45:00, build 654e758). Read unit-e3scan: find the e3max where m-scheme starts failing; if m-scheme passes with the list wherever it passes without, count check 3 at that e3max (decision 15:40Z) and send to a checker.
2. Cycle 5: evaluate check 2 (s-* vs j-*); merge D2.kept, D2.unittest, D2.proj into nat-experiment/D2; product draft (products/D2/BUILD, USAGE.md).
3. Then: m-scheme accessor fix if unit-e3scan confirms it is the cause; check 4 with a nontrivial list compared to projection; final products.

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-mn | present-code references | 16 | cpu-16x8 | 1.5 | done; emax 2 two cases not converged |
| ref-mn-retry | rule-9 retries | 2 | shared | 0.01 | done, not converged |
| chk14 | checks 1 and 4 | 19 | cpu-32x4 | 0.75 | done (F-D2-004, F-D2-005) |
| unit-chk3 | check 3 | 5 | shared 8 | 0.03 | done; m-scheme fails 5/7 with and without list |
| unit-e3scan | check 3 blocker, e3max 2-5 | 9 | shared 8 | 0.02 | job 63365606 |
| part | nontrivial lists, check 5 | 13 | cpu-16x8 | 0.75 | job 63365462 |
| chk2 | check 2, storage vs projection, one build | 16 | cpu-16x8 | 0.75 | waits for build 654e758 (3843f0d failed) |

## Stop rule

`done` when checks 1-5 pass for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss with at least emax_3body/E3max and the two occupation metrics. Milestone hour 144: deliver what is proven.

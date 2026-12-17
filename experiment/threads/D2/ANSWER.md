Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level. Check 1 passes (11 runs equal to the present code at 9 decimals), and check 4 passes for the empty list (0 stored 3-body elements, IMSRG(2) reproduced exactly). Checks 2, 3 and 5 and the nontrivial metrics are not tested yet. Confidence: open (2 of 5 checks, check 4 only for the trivial list).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-004 | Check 1 holds (cut none = present code); check 4 holds for the empty list with a separate IMSRG model space; the other branch crashed (fixed in 1ed0a9e, not yet tested) | emax 3 and 4: E = -127.811509989 / -142.649618054 = IMSRG(2), elements=0 | yes |
| F-D2-003 | The unit-test failures on the present code (comm331ss, comm223ss, comm133ss) are test artifacts except one comm133ss element pair | comm223ss: 1,808,626 of 1,808,626 mismatches outside e3max | yes |
| F-D2-001 | comm331ss/comm232ss lack the in-commutator cut; this matters only with input 3N kept | code reading | yes (restated) |
| F-D2-002 | comm231ss cut tests bra orbitals for c,d | Commutator.cc:2631-2633 | yes |

Deliverables: `knowledge/three-body-storage.md`, `knowledge/existing-cuts.md`, `knowledge/cut-design.md`; `tools/count3b.py` (reproduces the code's no-cut counts 2099, 13223, 58246; not yet the cut counts).

## What is still open

- Check 2: the projection-reference mode is not written yet.
- Check 3: unit tests in reference-implementation mode with random kept lists (job unit-chk3, after build 628d4c0).
- Check 4 with a nontrivial list, and check 5 (THREEBODY_STORAGE vs count3b): run set `part` (data/part-runs.txt) after build 1ed0a9e.
- dE3max: builder written (4ebff99), not tested.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and memory follows `Kets3` (cut-design.md).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

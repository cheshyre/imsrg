Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level. Check 1 is complete (15 of 15 cases equal to the present code in every flow row), check 4 passes for the empty list, and the storage count script matches the code on 6 no-cut/empty runs; checks 2, 3, 5 with nontrivial lists are not run yet. Confidence: open (checks 1 and 4-trivial established).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-005 | Check 1 complete: 15 of 15 cases equal to the present code (13 converged, 2 diverge identically) | all flow rows identical | yes |
| F-D2-004 | Check 1 holds (cut none = present code); check 4 holds for the empty list with a separate IMSRG model space; the other branch crashed (fixed in 1ed0a9e, not yet tested) | emax 3 and 4: E = -127.811509989 / -142.649618054 = IMSRG(2), elements=0 | yes |
| F-D2-003 | The unit-test failures on the present code (comm331ss, comm223ss, comm133ss) are test artifacts except one comm133ss element pair | comm223ss: 1,808,626 of 1,808,626 mismatches outside e3max | yes |
| F-D2-001 | comm331ss/comm232ss lack the in-commutator cut; this matters only with input 3N kept | code reading | yes (restated) |
| F-D2-002 | comm231ss cut tests bra orbitals for c,d | Commutator.cc:2631-2633 | yes |

Deliverables: `knowledge/three-body-storage.md`, `knowledge/existing-cuts.md`, `knowledge/cut-design.md`; `tools/count3b.py` (reproduces the code's no-cut counts 2099, 13223, 58246; not yet the cut counts).

## What is still open

- Check 2: projection mode written (agents/proj, commit 3843f0d, build pending); run list data/chk2-runs.txt (16 runs, both sides on one build).
- Check 3: unit tests in reference-implementation mode with random kept lists (job unit-chk3, after build 628d4c0).
- Check 5: tools/check5.py matches 6 of 6 no-cut/empty runs (data/check5-nocut.csv; not a finding yet, the cut lists are the real test); run set `part` (data/part-runs.txt) after build 1ed0a9e.
- dE3max: builder written (4ebff99), not tested.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and memory follows `Kets3` (cut-design.md).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

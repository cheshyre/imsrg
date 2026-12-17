Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level and memory follows the kept states; check 1 is complete, check 4 passes for the empty list, and check 5 matches exactly for 9 nontrivial dE/occnat/thesis lists (F-D2-006, checked; E3max cut not yet covered, lowE3 queued); check 2 runs are queued (chk2, lowE3), check 3 is blocked by an m-scheme reference that fails even without any truncation (emax 1, e3max 3), and a unit_test crash with a kept list at e3max 4 < 3*emax_3body is not understood. Confidence: open (checks 1, 4-trivial, and 5 for dE/occnat/thesis established).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-006 | Check 5 for dE/occnat/thesis lists: code storage = count3b in 9 of 9 nontrivial-list runs (13/13 incl. none/empty); E3max not covered | e.g. dE2 35256 elements both, occnat1e-4 12400 both | yes |
| F-D2-005 | Check 1 complete: 15 of 15 cases equal to the present code (13 converged, 2 diverge identically) | all flow rows identical | yes |
| F-D2-004 | Check 1 holds (cut none = present code); check 4 holds for the empty list with a separate IMSRG model space; the other branch crashed (fixed in 1ed0a9e, not yet tested) | emax 3 and 4: E = -127.811509989 / -142.649618054 = IMSRG(2), elements=0 | yes |
| F-D2-003 | The unit-test failures on the present code (comm331ss, comm223ss, comm133ss) are test artifacts except one comm133ss element pair | comm223ss: 1,808,626 of 1,808,626 mismatches outside e3max | yes |
| F-D2-001 | comm331ss/comm232ss lack the in-commutator cut; this matters only with input 3N kept | code reading | yes (restated) |
| F-D2-002 | comm231ss cut tests bra orbitals for c,d | Commutator.cc:2631-2633 | yes |

Deliverables: `knowledge/three-body-storage.md`, `knowledge/existing-cuts.md`, `knowledge/cut-design.md`; `tools/count3b.py` (reproduces the code's no-cut counts 2099, 13223, 58246; not yet the cut counts).

## What is still open

- Check 2: projection mode written (agents/proj; build 3843f0d failed on a parameter type, fixed in 654e758, build job 63365497 pending); run list data/chk2-runs.txt (16 runs, both sides on one build).
- Check 3: unit-chk3 read (data/unit-chk3.csv, tasks/D2-3-P): ref mode passes all 7 with a random 184-of-364 kept list (consistency only, both sides on cut storage); m-scheme mode (= the charter's check 3) fails comm331ss/231ss/132ss/232ss/133ss with and without the list at e3max 6, so the failure is in the reference or its setup, cause open (tasks/D2-3-R: suspected GetMschemeMatrixElement_3b on E3>=3 kets, not verified). Job unit-e3scan (63365606) localizes it in e3max.
- Check 5: tools/check5.py matches 6 of 6 no-cut/empty runs (data/check5-nocut.csv; not a finding yet, the cut lists are the real test); run set `part` (data/part-runs.txt, job 63365462, build 1ed0a9e) pending.
- dE3max: builder written (4ebff99), not tested.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and memory follows `Kets3` (cut-design.md).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

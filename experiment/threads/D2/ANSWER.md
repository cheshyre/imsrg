Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level and memory follows the kept states; check 1 is complete, check 4 passes for the empty list (with and without an explicit separate IMSRG model space), check 5 matches exactly for 9 dE/occnat/thesis lists (F-D2-006), check 2 gives equal energies (1e-9 MeV) in the 2 nontrivial cases so far but the evolved Rp2 differs by 1.77e-4 fm^2 there (F-D2-008; likely the present code's WriteBinary bug F-D2-009, rerun fix9 pending), and check 3 passes with the m-scheme reference for lists without repeated orbits (6/7 commutators nontrivially at emax 2 e3max 4, comm330ss untested; F-D2-007); E3max lists, the crash fix, and a projection-reference unit test (mode=proj, for comm330ss and repeated-orbit lists) are on build 97a9ca8 / in preparation. Confidence: open (checks 1, 4, 5 for dE/occnat/thesis established; 2 energy and 3 norep established in narrow scope).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-008 | Check 2, energy: storage = projection to 1e-9 MeV in 6 distinct pairs, 2 with real 3-body flow (dE4, occnat 1e-6); Rp2 differs +1.77e-4 fm^2 in exactly those 2 | E -127.717250236 both (dE4) | yes (restated) |
| F-D2-007 | m-scheme failures occur only with repeated-orbit kets; norep lists pass (6/7 nontrivial at e2E4, 5/7 at e1E3; comm330ss 0=0) | max norep error 2.4e-24 | yes (restated) |
| F-D2-006 | Check 5 for dE/occnat/thesis lists: code storage = count3b in 9 of 9 nontrivial-list runs (13/13 incl. none/empty); E3max not covered | e.g. dE2 35256 elements both, occnat1e-4 12400 both | yes |
| F-D2-005 | Check 1 complete: 15 of 15 cases equal to the present code (13 converged, 2 diverge identically) | all flow rows identical | yes |
| F-D2-004 | Check 1 holds (cut none = present code); check 4 holds for the empty list with a separate IMSRG model space; the other branch crashed (fixed in 1ed0a9e, not yet tested) | emax 3 and 4: E = -127.811509989 / -142.649618054 = IMSRG(2), elements=0 | yes |
| F-D2-003 | The unit-test failures on the present code (comm331ss, comm223ss, comm133ss) are test artifacts except one comm133ss element pair | comm223ss: 1,808,626 of 1,808,626 mismatches outside e3max | yes |
| F-D2-001 | comm331ss/comm232ss lack the in-commutator cut; this matters only with input 3N kept | code reading | yes (restated) |
| F-D2-002 | comm231ss cut tests bra orbitals for c,d | Commutator.cc:2631-2633 | yes |

Deliverables: `knowledge/three-body-storage.md`, `knowledge/existing-cuts.md`, `knowledge/cut-design.md`; `tools/count3b.py` (reproduces the code's no-cut counts 2099, 13223, 58246; not yet the cut counts).

## What is still open

- Check 4, other branch: part/c4-e3-empty-nosep (build 1ed0a9e) rc 0, E = -127.811509989 = IMSRG(2), 0 stored 3b elements (measured, data/part.csv; not separately checked by a second agent).
- Cycle 6 jobs on build 97a9ca8: lowE3f 63386920 (E3max, check 5 and 2), chk2b 63386922 (check 2, nontrivial eps), fix9 63386924 (F-D2-009 effect on Rp2) still pending at 2026-12-18T00:07Z.
- unit-norep (job 63386926) is invalid: run with the 97a9ca8 unit_test, which ignores kept lists (data/unit-norep.csv, DECISIONS 2026-12-18T00:20Z). Rerun as unit-norep2 on build 1d0d6f6 (job 63388761). No conclusion drawn from it.
- n7e4 (cycle 7): check 2 at emax 4, emax_3body 4, e3max 8 with N7, 4 storage/projection pairs (data/n7e4-runs.txt, job 63388844, pending).

- Check 2: Rp2 differs in both nontrivial pairs (card D2-5-Z reads code); more nontrivial pairs incl. e3max < 3*emax_3body in run list chk2b (data/chk2b-runs.txt, on build dba0388). lowE3 (job 63382166, build 654e758) uses only trivial eps; it counts for check 5 E3max and as a crash test.
- Check 3: comm330ss (and comm132ss at e1E3) is not tested by norep lists with He4; needs the projection reference. Repeated-orbit failures may be a test-harness artifact (RandomOp), PARKED. unit-norep2 (runs/D2/unit-norep2) waits for build 1d0d6f6.
- Kept-list crash at e3max < 3*emax_3body: located (gdb, comm331ss_expand_impl -> GetKetIndex_withRecoupling -> GetLocalIndex); fix dba03885 builds in job 63382230 (pending).
- Check 4 with a nontrivial list; dE3max builder tested only as the 'dE' list (count3b now reproduces it independently, data/count3b-dE.csv).
- The present in-commutator dE3max cut differs from the projection by 5.35 keV at dE4 (diagnostic H2), OccNat3Cut 1e-6 does not.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and memory follows `Kets3` (cut-design.md).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

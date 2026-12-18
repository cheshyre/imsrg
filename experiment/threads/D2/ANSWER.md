Partly: a kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` works at the storage level and memory follows the kept states; check 1 is complete, check 4 passes for the empty list (with and without an explicit separate IMSRG model space), check 5 matches exactly for 9 dE/occnat/thesis lists (F-D2-006), check 2 gives equal energies (1e-9 MeV) in the 2 nontrivial cases so far but the evolved Rp2 differs by 1.77e-4 fm^2 there (F-D2-008; likely the present code's WriteBinary bug F-D2-009, rerun fix9 pending), and check 3 passes with the m-scheme reference for lists without repeated orbits (7 distinct lists, 6/7 commutators nontrivially up to emax 2 e3max 6, comm330ss untested; F-D2-007, F-D2-010); the projection-reference unit test passes for all 7 commutators, but whether five of these passes are nontrivial is not yet shown; E3max lists and the real interaction are queued. Confidence: open (checks 1, 4, 5 for dE/occnat/thesis established; 2 energy and 3 norep established in narrow scope).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-010 | Check 3, m-scheme: five further no-repeated-orbit lists and one rerun pass (7 distinct lists in total with F-D2-007, up to emax 2 e3max 6); the kept-list crash is gone in unit_test | max error 9.4e-24; comm330ss 0 = 0 | yes (restated) |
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

- Check 2: jobs pending on build 97a9ca8: chk2b 63386922 (nontrivial lists, incl. e3max < 3*emax_3body), fix9 63386924 (F-D2-009 effect on Rp2), lowE3f 63386920 (metric lists inside an E3max space; also check 5 for E3max), n7e4 63388844 (emax 4, emax_3body 4, e3max 8). Cycle 8 adds e3proj 63391318 (native emax_3body/E3max against the same truncation as a projected list) and real4 63391337 (EM1.8/2.0 NN+3N, NAT 8 -> 4).
- Check 3 by projection (unit_test mode=proj, runs/D2/unit-proj, build 1d0d6f6, data/unit-proj.csv): all 7 N7 commutators PASS for three random 50% lists, the repeated-orbit list, the full list, and the empty list. The 3-body outputs (comm223ss, comm133ss) are nonzero in the five runs with a non-empty list and agree exactly. For the other five commutators the program did not print the size of the output, so it is not shown that those passes are nontrivial; unit-proj2 63391350 (build cc3c88b; output norms and a negative control) decides. Not counted as passed until then.
- The E3max kept-list crash is fixed in unit_test (F-D2-010); the imsrg++ regression is lowE3f.
- The m-scheme reference fails for lists with repeated orbits (F-D2-007); whether the accessor, the test input, or the J-scheme code causes it is parked.
- The present in-commutator dE3max cut differs from the projection by 5.35 keV at dE4 (diagnostic H2); OccNat3Cut 1e-6 does not.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and memory follows `Kets3` (cut-design.md).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

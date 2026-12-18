Yes for the cases read so far: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts three-body storage itself, memory follows the kept states, and cut storage gives the same energy (1e-9 MeV) and radius (1e-6 fm^2) as the projection reference. Checks 1, 4 and 5 pass; check 3 passes for all 7 N7 commutators against the projection reference, and against the m-scheme reference only for lists without repeated orbits; check 2 passes in 6 pairs with partial lists (5 distinct lists; Minnesota, 16O, emax 3 and 4), while occupation lists inside a smaller e3max, the native emax_3body truncation, a thesis list that differs from the n(1-n) list, emax_3body 4 and the real interaction wait for jobs. Confidence: likely as a whole, established for the parts marked as checked below.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-013 | Check 2 (E and Rp2) in all 8 pairs of chk2b, 4 with partial lists, incl. one dE list at e3max 6 < 3*emax_3body; check 5 inside E3max 6: counts equal in 8 of 8 | E to 1e-9 MeV, Rp2 to 1e-6 fm^2; 439707 elements both | yes (restated) |
| F-D2-012 | With the scratch write fixed, Rp2 agrees too in the 2 pairs of F-D2-008; the write bug lowered the N7 Rp2 by a third of the IMSRG(3) correction | +0.0050 fm^2 (6.342403 -> 6.347391, no cut) | yes (consequence narrowed) |
| F-D2-011 | Check 3, projection: cut storage = projected full storage for all 7 N7 commutators on 7 partial lists with repeated orbits; addendum: 5 more 16O lists, comm330ss nonzero on 2 of them | max difference 1.2e-13; nonzero output on 7 of 7 lists for five commutators, 6 for comm132ss, 4 for comm330ss | yes (restated) |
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

- Check 2, jobs pending (builds as in PLAN.md): rest of e3proj (native emax_3body 2 against the same truncation as a list), real4 (EM1.8/2.0 NN+3N, NAT 8 -> 4, distinct thesis list), occE6 (n(1-n) and thesis lists at eps 1e-5 inside e3max 6, and a distinct thesis list), n7e4 (emax 4, emax_3body 4, e3max 8), lowE3f (more lists inside E3max 6).
- Is the fixed radius itself right? s = j cannot show it, both sides share the scratch path. Set nosplit (one Omega piece) tests it.
- Check 3, which reference proves what: the m-scheme reference (independent code) covers 6 of 7 commutators and only lists without repeated orbits (F-D2-007, F-D2-010). The projection reference covers all 7 and lists with repeated orbits (F-D2-011), but it uses the same J-scheme code on both sides, so it shows that the cut is consistent, not that the commutator is correct. comm330ss rests on the projection reference alone (6 lists with nonzero output, 3 of them 16O at e3max 6).
- The E3max kept-list crash is fixed in unit_test (F-D2-010) and in imsrg++ (F-D2-013).
- The m-scheme reference fails for lists with repeated orbits (F-D2-007); whether the accessor, the test input, or the J-scheme code causes it is parked.
- The present in-commutator dE3max cut differs from the projection by 5.35 keV at dE4 (diagnostic H2); OccNat3Cut 1e-6 does not.

- Product: build c63d4c3 (D1's natural-orbital features and D2's cut) compiled and passed the build check; its regression set prodreg is queued, so it is not yet tested.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and memory follows `Kets3` (cut-design.md).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

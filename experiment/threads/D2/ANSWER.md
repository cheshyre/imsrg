Yes: one list of kept orbit triples, applied in `ModelSpace::Setup3bKets`, cuts the three-body storage itself, and it gives the same IMSRG(3)-N7 energy (1e-9 MeV) and radius (1e-6 fm^2) as the full-storage projection reference in every finished pair on builds with the scratch fix 97a9ca8. Confidence: established for the checked cases below (16O, and 48Ca for n(1-n) lists), likely beyond them.

Checks 1, 2, 4 and 5 pass. Check 3 passes only in part: all 7 commutators agree with the projection reference, but the m-scheme reference, which the charter names, agrees only for lists without repeated orbits, and comm330ss is zero in those tests. Check 2 covers n(1-n), thesis and dE lists, the native emax_3body and E3max truncations, NAT, hybrid and frozen orbitals, Minnesota and EM1.8/2.0 (NO2B 3N). In 48Ca a list with 34% of the elements agrees. A nonzero input three-body H is not tested. At emax_imsrg 6 only checks 1 and 5 are covered, not check 2 (F-D2-019).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-019 | Q3's runs at emax_imsrg 6 (16O, EM1.8/2.0, n(1-n) lists): storage = separate count; at (6,12) the cut lowers flow memory and process peak, at (4,12) the peak stays (it is reached before the flow) | 32 of 32 counts equal; (6,12): flow 33 -> 12-16 GiB, peak 47 -> 28 GiB, wall time 22-25 h -> 9-10 h (eps 1e-8) or 6-7 h (1e-7) (all finished, uncut runs on an older build) | yes (restated); cycle 21 update confirmed 2026-12-22 |
| F-D2-018 | Check 2 for a 48Ca list with 34% of the elements and for frozen orbitals in 16O; merged build 43f9269 = c63d4c3 in 6 runs, 5 with n(1-n) cuts | 48Ca: -354.525608465 MeV, 10.000462 fm^2 on all three sides; the cut moves E by 54.4 keV | yes (restated) |
| F-D2-017 | Check 2 in 4 more pairs with EM1.8/2.0: dE 4 and both native truncations in 16O, n(1-n) 1e-5 in 48Ca (weak); Rp2 does not depend on the scratch files in one case | E to 1e-9 MeV, Rp2 to 1e-6 fm^2; all flow rows identical | yes (restated) |
| F-D2-016 | Product build c63d4c3 reproduces two D1 runs and one uncut D2 run exactly; storage cut = projection with B1 and B2 orbitals | 0 differing flow digits in 6 of 6 comparisons | yes (restated) |
| F-D2-015 | Check 2 in 9 more partial-list pairs (8 lists): 3 with EM1.8/2.0 NAT 8 -> 4, 5 Minnesota occupation pairs (4 at e3max 6), 1 dE list at emax_3body 4; addenda: a second one (dE 6) and n(1-n) 1e-5, both at emax_3body 4 | E to 1e-9 MeV, Rp2 to 1e-6 fm^2; 104859 of 1854411 elements at n(1-n) 1e-5 | yes (restated) |
| F-D2-014 | Native emax_3body 2 and E3max 6 = the same truncation as a list, 4 cases, Minnesota | -126.925959663 MeV, 6.333995 fm^2 on all three sides | yes (restated) |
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

Deliverables: `knowledge/three-body-storage.md`, `knowledge/existing-cuts.md`, `knowledge/cut-design.md`; `tools/count3b.py` (reproduces the code's no-cut counts 2099, 13223, 58246, and the cut counts of the checked runs, F-D2-006, 013 to 018).

## What is still open

- A partial thesis list at emax_3body 4 is not tested (thesis 1e-6 keeps everything there); it is at emax_3body 3 (F-D2-015).
- N != Z is tested in 48Ca with n(1-n) lists only (F-D2-017, F-D2-018).
- The merged build 43f9269 is tested with n(1-n) cuts only; dE and thesis lists, the projection mode, and NAT_occ_recompute with a cut are not (F-D2-018).
- Is the fixed radius itself right? s = j cannot show it, both sides share the scratch path. The one-Omega run (nosplit) is a different approximation and cannot decide it (F-D2-012 addendum). With Omega split and kept in memory, Rp2 is the same (memomega, F-D2-017), so the scratch path is right in that case; the splitting dependence stays (parked).
- Check 3, which reference proves what: the m-scheme reference (independent code) covers 6 of 7 commutators and only lists without repeated orbits (F-D2-007, F-D2-010). The projection reference covers all 7 and lists with repeated orbits (F-D2-011), but it uses the same J-scheme code on both sides, so it shows that the cut is consistent, not that the commutator is correct. comm330ss rests on the projection reference alone (6 lists with nonzero output, 3 of them 16O at e3max 6).
- The E3max kept-list crash is fixed in unit_test (F-D2-010) and in imsrg++ (F-D2-013).
- The m-scheme reference fails for lists with repeated orbits (F-D2-007); whether the accessor, the test input, or the J-scheme code causes it is parked.
- The present in-commutator dE3max cut differs from the projection by 5.35 keV at dE4 (diagnostic H2); OccNat3Cut 1e-6 does not.

- Product: products/D2/BUILD = c63d4c3 (F-D2-016), USAGE.md and checks/ written. 43f9269 may be used with threebody_cut=occnat (F-D2-018). Not run: density bases other than HF together with a cut, emax_imsrg above 4 in check 2.

## For the new production code

- All charter cuts depend only on the orbit triple; one kept-triple list in the model space is enough, and the storage follows `Kets3` (cut-design.md). Process memory falls only where the three-body operators outweigh the steps before the flow: not at (4,12), clearly at (6,12) in 16O (F-D2-019).
- The cut must go through the separate IMSRG model space (truncate path); applying it to an existing model space after operators exist leaves storage at full size (F-D2-004).

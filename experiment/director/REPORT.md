# Cross-thread report

At run hour 21 (2026-12-18T10:07Z) the central claim of the study is not supported so far: orbitals from the IMSRG(2) density change the energy error of a truncated space by less than 10% against MP2 natural orbitals in every checked case (40Ca and 48Ca, EM1.8/2.0). MP2 orbitals are clearly worse in occupation for the hard interaction NNLOsat, and whether that matters for energies is not decided.

Director cycle 2. Sources: each thread's ANSWER.md, STATUS.md, and findings as read in this cycle. "Checked" means that a second agent recomputed the finding from raw outputs; the thread arranged this unless the text says the director did. Numbers are measured or derived as stated in the finding.

| Question | Current answer | Confidence |
|---|---|---|
| Q1: where do MP2 natural orbitals fail? | For NNLOsat: they miss 24 to 80 times more IMSRG(2) occupation than for EM1.8/2.0 at e_small 6 | established at ħω 16, with IMSRG(2) as the reference |
| Q2: does the IMSRG(2) density give a better truncated basis? | Not in energy for EM1.8/2.0 in calcium; charge-radius error 10 to 40% smaller | likely for calcium, open for 16O and hard interactions |
| Q3: does the gain carry over to IMSRG(3)? | Not decided: the three-body truncation is not converged | open |
| Q4: which orbitals for occupied states and reference? | B2 (2024 hybrid) for EM1.8/2.0; frozen orbitals (B3) within 28 keV at e_small 6 and 8 | likely for EM1.8/2.0, open for hard interactions |
| Q5: cheapest recipe? | Not started | open |

## Method

- **Code:** imsrg++ on the study branch; builds under `<workdir>/builds/`. Jobs only through `tools/nat/nat.py`.
- **Interactions:** EM1.8/2.0 (soft, main), EM2.0/2.0, EM2.2/2.0, NNLOsat, ΔNNLO_GO(394) ("DN2LOGO394"). Two-body files up to emax 18, e2max 36. Three-body files in the normal-ordered two-body form, E3max 24, single precision (products/Q1/ME_INVENTORY.md). ħω = 16 MeV unless stated. Nuclei 16O, 40Ca, 48Ca.
- **Spaces:** natural orbitals are built in a large space e_big and truncated to e_small, where the flow runs. The IMSRG(2) density is computed in the HF basis at e_dens.
- **Bases:** B0 HF. B1 natural orbitals of the MP2 density. B2 the same with HF orbitals for the occupied states and Gram-Schmidt orthogonalization. B3 frozen natural orbitals: only the particle-particle block of the MP2 density is diagonalized. B4 and B5 are B1 and B2 built from the IMSRG(2) one-body density. B6 is iterated (stretch).
- **Ordering:** the code keeps orbitals by descending absolute occupation in each channel. MP2 occupations can be negative.
- **Density from a file:** replace the MP2 density in `HFMBPT::GetDensityMatrix`; everything after it is unchanged (F-D1-001). If the density was computed at another emax, it is carried through the oscillator basis with the HO->HF matrix of its own run.
- **Density validation (gate G2, now met):** T1 trace, T2 block structure, T3 radius from the density against the evolved operator (F-Q1-001); T4 perturbative limit (F-Q2-001); T5 file round trip (F-D1-001).
- **Q2's error measure:** run minus HF-basis IMSRG(2) in the full e_big space. Criterion: B4 or B5 cuts the error in energy and charge radius by at least 30% against B1; within 10% is no effect.
- **Q3's quantity:** dE_N7 = E(IMSRG(3)-N7) - E(IMSRG(2)) at equal basis and solver settings. Three-body truncations are written (emax_3body_imsrg, e3max_imsrg).

## Q1: Where do perturbative natural orbitals fail?

**Answer: for the hard interaction NNLOsat.** Established at ħω 16. All findings below are checked.

- **Subspace loss** (IMSRG(2) occupation that the MP2-selected orbitals miss, against the best subspace of the same size), emax 10 (F-Q1-008):

| Case | e_small 6 | e_small 8 |
|---|---|---|
| 16O EM1.8/2.0 | 1.3e-4 | 1.4e-4 |
| 40Ca EM1.8/2.0 | 2.0e-3 | 2.1e-4 |
| 16O NNLOsat | 1.0e-2 | 1.0e-3 |
| 40Ca NNLOsat | 4.8e-2 | 9.6e-3 |

- MP2 orbitals still lose 19 to 800 times less than plain HF orbitals.
- At e_small 10 only 16O EM1.8/2.0 is measured: 3.5e-5 at emax 12 (F-Q1-010).
- **Negative occupations:** MP2 has them in 5 of 11 cases at emax 8, and in all 8 hard-interaction cases at emax 10, down to -1.1e-2 (16O NNLOsat). No IMSRG(2) density has any (F-Q1-004, F-Q1-008).
- **Total depletion is misleading:** in 16O the proton ratio MP2/IMSRG(2) goes from 0.72 (EM1.8/2.0) to 1.00 (NNLOsat), so it looks best where the subspace is worst (F-Q1-004).
- **Correction:** Q1 said for some cycles that the code drops negative-occupation orbitals first. That was wrong and is withdrawn. The code sorts by absolute occupation, which is better than or equal to a signed order in 54 of 55 rows (F-Q1-008).
- Limits: IMSRG(2) is the reference, so its own error for hard interactions is not excluded. The loss is an occupation, not an energy.
- Open: e_small 10 for 40Ca and the hard interactions, and the MP2 side at other ħω.

## Q2: Does the IMSRG(2) density give a better truncated basis?

**Answer: likely not for EM1.8/2.0 in calcium; open otherwise.**

- T4 passes: the relative difference between IMSRG(2) and MP2 densities falls linearly with the interaction strength in 16O at emax 4 (F-Q2-001, checked).
- 40Ca and 48Ca, EM1.8/2.0, e_big 10 (F-Q2-002, checked, likely). Ratios of absolute errors to B1:

| Case | Energy B4, B5 | Charge radius B4, B5 |
|---|---|---|
| 40Ca, e_small 6 | 1.005, 1.005 | 0.73, 0.60 |
| 40Ca, e_small 8 | 0.95, 0.91 | 0.83, 0.85 |
| 48Ca, e_small 6 | 1.003, 1.005 | 0.78, 0.70 |
| 48Ca, e_small 8 | 0.96, 0.96 | 0.90, 0.90 |

- The 30% criterion is met in no case. At e_small 8, B5 gains only 4% in radius over B2, so most of its gain over B1 comes from the HF occupied states and not from the density.
- Not excluded: the radius gain is a cancellation, or a bias from building B4 and B5 from the same calculation that defines the error.
- **Preliminary, director's quick read, not checked** (energies only, e_big 8 -> 6, runs/Q2/p8b against runs/Q1/b0e8sb): B4/B1 is 0.91 and 0.92 (16O EM1.8/2.0 and EM2.0/2.0), 0.91 (40Ca NNLOsat), and 0.99 to 1.01 (40Ca, the other four interactions). No case comes near 0.70, including NNLOsat in 40Ca, where MP2 orbitals are worst by Q1's measure. Q2 will confirm or correct this.
- Open: 16O at larger e_big, hard interactions in 16O (the runs stopped at a trace limit and are repeated), e_small 10, and e_dens 8 against 10.

## Q3: Does the better basis carry over to IMSRG(3)?

**Answer: open.** The verdict will rest on IMSRG(3)-N7 energies only. All findings below are checked; they hold for 16O, EM1.8/2.0.

- **No three-body truncation is converged.** From (6,9) to (6,12), dE_N7 at e_small 6 moves by -0.48 MeV in B0 and -0.54 MeV in B2. From (4,12) to (6,12) it moves by +0.02 MeV (B0) and -0.28 MeV (B2) (F-Q3-008, F-Q3-011).
- **Flat in e_small, but not evidence of a gain:** at fixed (4,12) or (6,9), dE_N7 in B2 changes by 0.016 MeV or less per step of 2 in e_small; B0 changes by 0.02 to 0.18 MeV (F-Q3-005, F-Q3-009). Freezing HF orbitals at emax 14 does not give this flatness (F-Q3-010). The cause can be the small fixed three-body space together with a nearly complete two-body space.
- **IMSRG(2)-density orbitals, pilot at e_big 8:** the same e_small steps as MP2 orbitals (F-Q3-006), and steps in the three-body truncation that are 4 to 13% smaller from (4,8) on (F-Q3-007). This is too small to change which spaces are needed.
- **Scheme error:** dropping the splitting of the Magnus operator shifts E(IMSRG(2)) in 16O by 0.29 to 0.45 MeV, as much as dE_N7 itself (F-Q3-004). Whether dE_N7 is stable against it is being tested (q3-spl). Until then the sign of dE_N7 is not established.
- **Cost:** the time per step depends on the three-body truncation only; a natural-orbital basis adds only its setup (products/Q3/N7_COSTS.md).
- Next: calibrate D2's storage cut (q3-cut1) to reach (6,15) and (6,18).

## Q4: Which orbitals should the occupied states and the reference use?

**Answer: likely B2 for EM1.8/2.0, with B3 within 28 keV of it; open for hard interactions.**

| Claim of the 2024 paper | EM1.8/2.0 | Hard interactions (16O) |
|---|---|---|
| H1: the hybrid converges like pure natural orbitals | supported, within 65 keV and 0.004 fm up to e_small 10 (F-Q4-004) | DN2LOGO394 within 80 keV; NNLOsat differs by 2.07 and 1.51 MeV at e_small 6 and 8 (F-Q4-007) |
| H2: orthogonalization changes little | supported, at most 4.1e-4 of the norm (F-Q4-009); Loewdin not tested | not supported for NNLOsat, 2.9e-2 |
| H3: the HF reference avoids an energy shift | supported; the B1 shift is +86, +171, +312 keV in 16O, 40Ca, 48Ca (F-Q4-002) | open; the B1 shift is 2.64 MeV for NNLOsat (F-Q4-007) |
| H4: e_big 16, e_small 10 is converged for 48Ca | supported: e_small 10 -> 12 gives -258 keV, +0.0008 fm, skin -0.0009 fm (F-Q4-005); E3max was not varied | not tested |
| H5: ordering by occupation is right | supported; energy ordering is worse by 0.4 to 4.4 MeV (F-Q4-001, F-Q4-003) | queued |

- **Frozen orbitals (B3)** against B2 at e_big 14: within 28 keV and 0.001 fm for EM1.8/2.0. For 16O NNLOsat B3 is lower by 1.96 MeV (e_small 6) and 0.12 MeV (e_small 8) (F-Q4-008, likely). Director's check in this cycle: all numbers confirmed, the wording **not confirmed**. What the numbers support:
  - For EM1.8/2.0 the two bases differ by at most 28.4 keV and 0.001 fm at the IMSRG(2) level. This gives no reason to switch, and it says nothing about IMSRG(3). e_small 6 was run at ħω 16 only.
  - B3 being lower than B2 does not show that it keeps a better space, because IMSRG(2) is not variational and its energy depends on the basis. By the same logic B1 would be best for NNLOsat at e_small 8, 1.39 MeV below B3.
  - At e_small 6, B1 is closer to the HF-basis value than B3 in all three nuclei with EM1.8/2.0 and for NNLOsat (by 109 keV).
  - The run sets same8 and same12 test the alternative (basis dependence in equal spaces).
- **Basis dependence of IMSRG(2):** in the same emax 12 space, B2 lies 330 keV above the HF basis for 48Ca (F-Q4-006). This is larger than most differences between B1, B2, and B3. A natural-orbital basis should be judged against itself at larger e_small, with this offset given separately.
- In 16O with EM1.8/2.0, HF at emax 10 is within 34 keV of the emax 14 value, and B1 and B2 at e_small 10 are 167 and 147 keV away. The gain of natural orbitals there is at e_small 8 and below (F-Q4-006).
- Provisional: the parts of H1, H3, and H4 that use e_small 10 or more, until the stack check is done (risk 1).

## D1: basis tooling

- The code writes the MP2 density, reads a density, and builds pure, hybrid, and frozen natural orbitals (F-D1-001, F-D1-002, checked).
- It carries natural-orbital occupations into truncated spaces. Without `NAT_occ_imsrg=true`, OccNat3Cut removes all of IMSRG(3) there (F-D1-003, checked).
- A density from another basis works at equal emax (F-D1-004, checked). At different emax the reader found no orbits; the fix is built, and its test is queued (xform3).
- The matrices that carry Q1's 33 HF-basis densities to another space exist (F-D1-006, checked).
- **The crash after flow step 0** is likely an overflow of the 2 MB OpenMP thread stack in LibSci's dgemm. With `OMP_STACKSIZE=1G`, the two crashing inputs that were tested run (F-D1-005, checked, two-body input only).

## D2: three-body storage cut

- One list of kept orbit triples in `ModelSpace::Setup3bKets` cuts the stored three-body elements. It gives the same energy (1e-9 MeV) and radius (1e-6 fm²) as full storage with projection, in every finished pair, all in 16O (F-D2-011 to F-D2-016, checked).
- Both sides of that comparison use the same commutator code, so it proves that the cut is consistent, not that the commutators are right. The independent m-scheme reference covers 6 of 7 commutators and only lists without repeated orbits (F-D2-007, F-D2-010).
- **IMSRG(3) radii from builds without commit 97a9ca8d are wrong** when the Magnus operator is split; in one test a third of the IMSRG(3) correction was lost. Energies are not affected (F-D2-012, checked). No finding of Q3 uses radii.
- Product: products/D2/BUILD (c63d4c3).

## Q5

Not started. The director plans to start it at about hour 33; the driver does at hour 120 at the latest.

## Open risks

1. **Wrong numbers without a crash.** Finished runs at emax 9 or more were made with the small thread stack. There is no sign of wrong numbers, and it is not excluded. D1's crashF and Q4's hard10 test it. F-Q2-002 and parts of F-Q4-002, 004, 005, and 006 depend on it.
2. **Queue.** Regular CPU jobs wait about 7 h, and 45 are pending. The compute budget is not the limit: 548 of 3200 CPU and 44 of 15000 GPU node-hours are booked at hour 21.
3. **Q3 may not converge** in the three-body truncation within the run. A fallback form of the verdict is fixed (DIRECTIVES.md, Q3.3).
4. **Transform at e_big > e_dens untested.** It blocks B4 and B5 at e_big 14 in Q2 and Q3, and the e_dens comparison.
5. **No converged NNLOsat reference.** The HF result for 16O falls by 2.8 MeV from emax 8 to 10.
6. **Agent usage limit.** Five cycles were cut off at 06:07Z; their work was recovered in later cycles.

## Disagreements between threads

- **Basis to carry forward for hard interactions.** B1, B2, and B3 differ by up to 2 MeV for 16O NNLOsat at e_small 6, and there is no converged reference. Q3 uses EM1.8/2.0 only and stays with B2, where B2 and B3 agree within 28 keV.
- **Occupation loss against energy.** By Q1's measure MP2 orbitals are far worse for 40Ca NNLOsat, but the preliminary energies of Q2 improve by only about 10% with the IMSRG(2) density. This is the most interesting open point of Part A. A possible reason is that truncation to e_small 6 itself costs 31 MeV there, so the choice of orbitals inside that space is a small part of the error (not tested).

## Parked

- Perturbative triples (Matthias, 2026-12-17). No finding or verdict uses them. For the new code: the present routine uses only the last piece of a split Magnus operator (F-Q3-003).

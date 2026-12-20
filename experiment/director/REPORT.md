# Cross-thread report

At run hour 64 (2026-12-20T05:30Z) the central question has a first answer in IMSRG(2): for EM1.8/2.0 the IMSRG(2) density does **not** give a better truncated space than the MP2 density. In equal spaces the truncation error 8 -> 6 changes by 2% at most in 16O, 40Ca, and 48Ca. The gain of 34 to 36% reported at hour 35 for 16O is mostly an equal-space offset of IMSRG(2). For NNLOsat in 16O the gain is real for the pure and the hybrid form (truncation error 1.3 instead of 2.5 MeV, and 1.8 instead of 3.1 MeV). But frozen natural orbitals from MP2 (B3) come within 5% of the hybrid result without any IMSRG(2) density, where tested (EM1.8/2.0 and NNLOsat). The pure form from the IMSRG(2) density keeps the smallest truncation error for NNLOsat (B3 is 39% above it in 16O), but it gives up the HF reference. B3 is now the candidate recipe (likely). IMSRG(3) is open.

Director cycle 5. Sources: each thread's records and data as read in this cycle. "Checked" means that a second agent recomputed the finding from raw outputs. "Director's reading" means that I read the energies from out.txt or a thread's table myself and no second agent checked them.

| Question | Current answer | Confidence |
|---|---|---|
| Q1: where do MP2 natural orbitals fail? | For NNLOsat: they miss 24 to 80 times more IMSRG(2) occupation than for EM1.8/2.0 at e_small 6 | established at ħω 16, with IMSRG(2) as the reference |
| Q2: does the IMSRG(2) density give a better truncated basis? | EM1.8/2.0: no. NNLOsat: yes in 16O (about half the truncation error), 9 to 11% in 40Ca; about 5% or less with frozen orbitals | likely, at 8 -> 6 (D-001); larger spaces queued |
| Q3: does the gain carry over to IMSRG(3)? | EM1.8/2.0: no difference in the steps so far (within 0.01 MeV up to (6,9)); NNLOsat not run yet | open |
| Q4: which orbitals for occupied states and reference? | B3 (frozen): equal to B2 within 30 keV in equal spaces, up to 5 MeV lower for NNLOsat at e_small 6, at most 15 keV higher elsewhere at e_big = e_dens | likely (F-Q4-017, check pending) |
| Q5: cheapest recipe? | MP2 density in the full space, frozen orbitals, larger e_small before a better density | likely for IMSRG(2), open for IMSRG(3) |

## Method

- **Code:** imsrg++ on the study branch; builds under `<workdir>/builds/`. Jobs only through `tools/nat/nat.py`.
- **Interactions:** EM1.8/2.0 (soft, main), EM2.0/2.0, EM2.2/2.0, NNLOsat, ΔNNLO_GO(394) ("DN2LOGO394"). Two-body files up to emax 18, e2max 36. Three-body files in the normal-ordered two-body form, E3max 24, single precision (products/Q1/ME_INVENTORY.md). ħω = 16 MeV unless stated. Nuclei 16O, 40Ca, 48Ca.
- **Spaces:** natural orbitals are built in a large space e_big and truncated to e_small, where the flow runs. The IMSRG(2) density is computed in the HF basis at e_dens.
- **Bases:** B0 HF. B1 natural orbitals of the MP2 density. B2 the same with HF orbitals for the occupied states and Gram-Schmidt orthogonalization. B3 frozen natural orbitals: only the particle-particle block of the MP2 density is diagonalized. B4 and B5 are B1 and B2 built from the IMSRG(2) one-body density. B6 is iterated (stretch).
- **Ordering:** the code keeps orbitals by descending absolute occupation in each channel. MP2 occupations can be negative.
- **Density from a file:** replace the MP2 density in `HFMBPT::GetDensityMatrix`; everything after it is unchanged (F-D1-001). If the density was computed at another emax, it is carried through the oscillator basis with the HO->HF matrix of its own run.
- **Density validation (gate G2, now met):** T1 trace, T2 block structure, T3 radius from the density against the evolved operator (F-Q1-001); T4 perturbative limit (F-Q2-001); T5 file round trip (F-D1-001).
- **Q2's two error measures.** (1) Charter: run minus HF-basis IMSRG(2) in the full e_big space. Criterion: B4 or B5 cuts the error in energy and charge radius by at least 30% against B1; within 10% is no effect. (2) Since hour 39: the truncation error inside one basis, T(B) = E(B, e_small) - E(B, e_small = e_big), and the offset O(B) = E(B, e_small = e_big) - E(HF basis, e_big). Measure (1) is O + T. O does not vanish, because IMSRG(2) depends on the basis even in one and the same space. The verdict rests on T.
- **BF** is the frozen form (B3) built from the IMSRG(2) density.
- **Q3's quantity:** dE_N7 = E(IMSRG(3)-N7) - E(IMSRG(2)) at equal basis and solver settings. Three-body truncations are written (emax_3body_imsrg, e3max_imsrg).

## Q1: Where do perturbative natural orbitals fail?

**Answer: for the hard interaction NNLOsat.** Established at ħω 16. Findings are checked unless marked.

- **Subspace loss** (IMSRG(2) occupation that the MP2-selected orbitals miss, against the best subspace of the same size), emax 10 (F-Q1-008):

| Case | e_small 6 | e_small 8 |
|---|---|---|
| 16O EM1.8/2.0 | 1.3e-4 | 1.4e-4 |
| 40Ca EM1.8/2.0 | 2.0e-3 | 2.1e-4 |
| 16O NNLOsat | 1.0e-2 | 1.0e-3 |
| 40Ca NNLOsat | 4.8e-2 | 9.6e-3 |

- MP2 orbitals still lose 19 to 800 times less than plain HF orbitals.
- At e_small 10 and emax 12, EM1.8/2.0 loses 3.5e-5 in 16O (F-Q1-010) and 1.7e-4 in 40Ca (F-Q1-011, established). For 40Ca the loss at e_small 6 is the same at emax 8, 10, and 12 (2.0e-3).
- **Where the space is wrong** (F-Q1-012, likely, numbers checked): for NNLOsat at e_small 6 the affected blocks are p1/2 in 16O and s1/2 and d3/2 in 40Ca. Use the loss and not the principal angle to judge a space: at e_small 8 and 10 large angles also appear for EM1.8/2.0, in blocks that carry less than 1e-4 particles.
- **Other frequencies:** in 16O at emax 8 the NNLOsat loss is 71 times that of EM1.8/2.0 at ħω 12 and 87 times at ħω 16 (F-Q1-009, numbers checked).
- **Negative occupations:** MP2 has them in 5 of 11 cases at emax 8, and in all 8 hard-interaction cases at emax 10, down to -1.1e-2 (16O NNLOsat). At emax 12 they reach -1.5e-2 (16O) and -1.8e-2 (40Ca) for NNLOsat, so they do not converge up to emax 12 (F-Q1-011). No IMSRG(2) density has any (F-Q1-004, F-Q1-008).
- **Total depletion is misleading:** in 16O the proton ratio MP2/IMSRG(2) goes from 0.72 (EM1.8/2.0) to 1.00 (NNLOsat), so it looks best where the subspace is worst (F-Q1-004).
- **Correction:** Q1 said for some cycles that the code drops negative-occupation orbitals first. That was wrong and is withdrawn. The code sorts by absolute occupation, which is better than or equal to a signed order in 54 of 55 rows (F-Q1-008).
- Limits: IMSRG(2) is the reference, so its own error for hard interactions is not excluded. The loss is an occupation, not an energy.
- Open: e_small 10 for the hard interactions. All 8 GPU density runs at emax 12 were killed for memory while reading the 3N file. They are queued again on CPU nodes (hard12cpu, expected 20 to 40 h per run by Q1's estimate).

## Q2: Does the IMSRG(2) density give a better truncated basis?

**Answer: not for EM1.8/2.0; yes for NNLOsat in 16O in the pure and hybrid forms, hardly in the frozen form.** Status likely. A second agent confirmed the numbers of D-001 and corrected its wording.

- T4 passes: the relative difference between IMSRG(2) and MP2 densities falls linearly with the interaction strength in 16O at emax 4 (F-Q2-001, checked).
- **Truncation error T(B) at 8 -> 6**, ħω 16, e_dens 8, in MeV (experiment/director/findings/D-001.md; runs/Q2/{s8im,p8b,p8f,fr8}, runs/Q4/same8):

| Case | B1 | B4 | B4/B1 | B2 | B5 | B5/B2 | B3 | BF |
|---|---|---|---|---|---|---|---|---|
| 16O EM1.8/2.0 | 0.340 | 0.336 | 0.99 | 0.370 | 0.367 | 0.99 | 0.366 | 0.367 |
| 16O EM2.0/2.0 | 0.629 | 0.610 | 0.97 | 0.711 | 0.683 | 0.96 | | |
| 16O EM2.2/2.0 | 1.016 | 0.961 | 0.95 | 1.218 | 1.111 | 0.91 | | |
| 16O DN2LOGO394 | 0.514 | 0.486 | 0.95 | 0.621 | 0.578 | 0.93 | | |
| 16O NNLOsat | 2.477 | 1.285 | 0.52 | 3.054 | 1.757 | 0.58 | 1.790 | 1.697 |
| 40Ca EM1.8/2.0 | 7.675 | 7.809 | 1.02 | 7.733 | 7.860 | 1.02 | 7.739 | 7.868 |
| 48Ca EM1.8/2.0 | 11.473 | 11.617 | 1.01 | 11.530 | 11.656 | 1.01 | | |
| 40Ca DN2LOGO394 | 13.146 | 13.112 | 1.00 | 13.316 | 13.268 | 1.00 | | |
| 40Ca NNLOsat | 34.399 | 31.430 | 0.91 | 36.435 | 32.355 | 0.89 | 33.894 | 32.549 |

- **NNLOsat, step from e_small 6 to 8 in 16O** at e_big 10: B1 3.19, B4 1.94, B2 3.91, B5 2.49 MeV (F-Q2-006, not checked), B3 2.59, BF 2.46 MeV (runs/Q2/fr10). The picture is the same at e_big 14 with both densities at e_dens 10 (runs/Q4/b45).
- **So the hybrid form, not only the density, causes the poor MP2 result for NNLOsat.** Freezing the occupied HF orbitals repairs it about as well as the IMSRG(2) density does (B3 1.79, B5 1.76 MeV). The pure form B4 is better still (1.29 MeV).
- **What happened to the 16O gain of hour 35:** against HF at emax 14, B5/B1 is 0.64 and 0.66 at e_big 12, e_small 8 and 10 (F-Q2-003, checked). The same-space offset of B1 alone is 161 keV, of the 167 keV total error at 12 -> 10. B5 at 12 -> 10 lies below the untruncated B1 (F-Q2-005, not checked). At 8 -> 8 the offsets are 154 (B1), 135 (B2), 116 (B4), and 101 keV (B5). In 16O the IMSRG(2) density lowers the offset; it does not keep a better space. In calcium at e_small 6 and e_big 8 it gives no gain at all (49 to 71 keV worse, D-001).
- The charter's 30% criterion in energy and radius, against HF, is met in 1 of 5 cases for 16O EM1.8/2.0 (12 -> 8) and in none for calcium or NNLOsat. Calcium at e_big 10: energy ratios 0.91 to 1.005, radius ratios 0.60 to 0.90 (F-Q2-002, established).
- **Radius, NNLOsat 16O at 8 -> 6**, truncation part in fm: B1 -0.009, B4 -0.010, B2 +0.016, B5 +0.007, B3 +0.003, BF -0.005 (Q2's data/trunc.md, director's reading). B3 has the smallest one here, but a cancellation is not excluded.
- Open: T at 10 -> 6, 8 and 12 -> 6, 8, 10 (Q2's jobs eq10 and eq12), the Magnus-splitting control ns10, and the dependence on e_dens.

## Q3: Does the better basis carry over to IMSRG(3)?

**Answer: open. For EM1.8/2.0 in 16O no payoff is visible; NNLOsat, the case with the largest gain in space, is ordered now.** The verdict will rest on IMSRG(3)-N7 energies only.

- **Matched pairs at e_big 14**, 16O EM1.8/2.0, B4/B5 with e_dens 12 (Q3's data/n7_correction_cycle15.csv, director's reading, not checked). Steps of dE_N7 in MeV:

| Step | B1 | B4 | B2 | B5 |
|---|---|---|---|---|
| (4,9) -> (6,9), e_small 6 | +0.106 | +0.105 | +0.108 | +0.104 |
| (4,9) -> (4,12), e_small 6 | -0.146 | -0.138 | -0.147 | -0.139 |
| e_small 6 -> 8 at (4,12) | -0.003 | -0.003 | 0.000 | +0.001 |

  The bases differ by less than 0.01 MeV, the limit that Q3 had fixed before the runs. The pilots at e_big 8 and 10 agree (F-Q3-006, F-Q3-007, F-Q3-013, checked).
- **The three-body truncation begins to close in e3max_imsrg.** In B2 at e_small 6, dE_N7 moves by -0.538 MeV from (6,9) to (6,12) (F-Q3-008, checked) and by -0.083 MeV from (6,12) to (6,15) at equal flow parameter s = 15 (runs/Q3/q3-n7t6-xl, still running; director's reading). Partners for B0, B1, B4, and B5 are queued (q3-l5-xl15). emax_3body_imsrg above 6 is not tested.
- **The correction depends on the Magnus scheme** (F-Q3-012, likely, checked and narrowed): without splitting, dE_N7 at (4,8) is 0.3 MeV larger (B2 +0.736 against +0.423, B5 +0.683 against +0.405). The step (4,8) -> (4,12) changes by 3%. So the verdict compares steps. The sign of dE_N7 is not established.
- **Storage cut by n(1-n) >= eps** (runs/Q3/q3-cut1, 16O, e_big 8, e_small 6, (4,12); data/cut_error_cycle15.csv, not checked):

| eps | Elements B1/B2, B4/B5 (millions) | Error B1, B2 (MeV) | Error B4, B5 (MeV) |
|---|---|---|---|
| 1e-6 | 1.7, 3.3 | 0.784, 0.788 | 0.451, 0.461 |
| 1e-7 | 8.9, 13.4 | 0.304, 0.305 | 0.139, 0.141 |
| 1e-8 | 23.2, 25.9 | 0.032, 0.033 | 0.020, 0.020 |

  At equal eps B4/B5 are better, but they store more. At an equal number of elements (my interpolation in logarithms) B5 against B2 is 0.46 against 0.54 MeV at 3.3 million and 0.14 against 0.12 MeV at 13.4 million. There is no consistent advantage. No eps meets the 0.01 MeV limit, so the cut is not used for production.
- **Flat in e_small is not evidence of a gain:** at a fixed small three-body space all natural bases are flat (F-Q3-005, F-Q3-009, F-Q3-010, checked).
- **Cost:** the time per step depends on the three-body truncation only (products/Q3/N7_COSTS.md).

## Q4: Which orbitals should the occupied states and the reference use?

**Answer: likely frozen natural orbitals (B3), with the HF reference.** F-Q4-016 to F-Q4-019 were written in this hour and are not checked yet. I compared several of their energies with out.txt and they agree. Earlier findings are checked.

| Claim of the 2024 paper | EM1.8/2.0 | Hard interactions |
|---|---|---|
| H1: the hybrid converges like pure natural orbitals | supported, within 65 keV and 0.004 fm (F-Q4-004, F-Q4-014) | supported in rate: distances to e_small 12 agree within 11% for B1 and B2 from e_small 8 on (F-Q4-016) |
| H2: orthogonalization changes little | supported, at most 4.1e-4 of the norm (F-Q4-009); Loewdin not tested | 1.3e-3 for DN2LOGO394; not supported for NNLOsat, 2.9e-2 |
| H3: the HF reference avoids an energy shift | supported; the B1 shift is +86, +171, +312 keV in 16O, 40Ca, 48Ca (F-Q4-002) | the reference shift of B1 is 2.6 MeV (16O) and 7.0 MeV (40Ca) for NNLOsat; which result is closer to the truth is not decidable here |
| H4: e_big 16, e_small 10 is converged for 48Ca | supported for B2 (F-Q4-005) and B3 (F-Q4-017): -246 keV, +0.0009 fm, skin -0.0003 fm from e_small 10 to 12; E3max was not varied | not tested |
| H5: ordering by occupation is right | supported; energy ordering is worse by 0.4 to 4.4 MeV (F-Q4-001, F-Q4-003) | supported against energy ordering (F-Q4-011); mp2 ordering has no consistent advantage (F-Q4-011, F-Q4-019); the signed order is worse at e_small 8 (F-Q4-015) |

- **B3 against B2**, B3 - B2 in keV at e_big 14 (F-Q4-017):

| Case | 8 -> 8 | es 6 | es 8 | es 10 | es 12 |
|---|---|---|---|---|---|
| 16O EM1.8/2.0 | 0 | -7 | -28 | -1 | |
| 40Ca EM1.8/2.0 | 0 | +3 | -23 | -26 | 0 |
| 48Ca EM1.8/2.0 | 0 | +15 | -10 | -25 | -24 |
| 16O NNLOsat | +18 | -1965 | -119 | +21 | +26 |
| 40Ca NNLOsat | +30 | -5306 | -1651 | -115 | +12 |

  B2 and B3 agree without truncation and at large e_small. So the lower energy of B3 at small e_small is a smaller truncation error.
- **The B1 - B2 gap for NNLOsat is an equal-space offset.** At 12 -> 12, B2 lies 1.44 MeV (16O) and 5.40 MeV (40Ca) above B1, and the gap does not close up to e_small 12 (F-Q4-016). Convergence in e_small cannot decide between B1 and B2/B3. The choice of B3 rests on the kept HF reference and on its truncation error.
- **NNLOsat reference:** HF at emax 12 and 14 gives -124.375 and -124.473 MeV in 16O, and -326.584 and -327.266 MeV in 40Ca (runs/Q4/{same12,ref14h,ca40hr,ca40hr14}). 16O is converged to about 0.1 MeV, 40Ca to about 0.7 MeV.
- **Basis dependence of IMSRG(2):** in the same emax 12 space, B2 lies 139, 332, and 330 keV above the HF basis in 16O, 40Ca, and 48Ca for EM1.8/2.0 (Q2's data/trunc.md, F-Q4-006). This is larger than most differences between B1, B2, and B3 and should be given as an own uncertainty.
- **The density space matters as much as the density type** (F-Q4-018): see Q5.

## D1: basis tooling (done)

- **One build for all threads: 43f9269** (products/D1/BUILD). Its 8 tests give the known digits (F-D1-011, checked). It contains D2's storage cut and radius fix.
- The code writes the MP2 density, reads a density, and builds pure, hybrid, and frozen natural orbitals (F-D1-001, F-D1-002, checked).
- **A density from a smaller space works.** Tested with pure natural orbitals: 8 -> 10, 8 -> 14, 10 -> 12, and 10 -> 14 in 16O and 40Ca, for EM1.8/2.0 and NNLOsat. The known energies come back within 3.3e-7 MeV at every flow step (F-D1-009, F-D1-012, checked). The hybrid and frozen forms at different emax have no known answer.
- It carries natural-orbital occupations into truncated spaces. Without `NAT_occ_imsrg=true`, OccNat3Cut removes all of IMSRG(3) there (F-D1-003, checked).
- **The crash after flow step 0** is likely an overflow of the 2 MB OpenMP thread stack in LibSci's dgemm (F-D1-005). With `OMP_STACKSIZE=1G` all gap runs at emax 10 to 14 that I read finished with rc 0.
- The GPU build gives no gain for truncated natural-orbital runs: the offload switches itself off there (F-D1-007).

## D2: three-body storage cut (done)

- One list of kept orbit triples in `ModelSpace::Setup3bKets` cuts the stored three-body elements. It gives the same energy (1e-9 MeV) and radius (1e-6 fm²) as full storage with projection, in every finished pair (F-D2-011 to F-D2-017, checked). The pairs are in 16O except one in 48Ca, whose list removes only 1 of 1540 triples, a weak test.
- Both sides of that comparison use the same commutator code, so it proves that the cut is consistent, not that the commutators are right. The independent m-scheme reference covers 6 of 7 commutators and only lists without repeated orbits (F-D2-007, F-D2-010).
- **IMSRG(3) radii from builds without commit 97a9ca8d are wrong** when the Magnus operator is split; in one test a third of the IMSRG(3) correction was lost. Energies are not affected (F-D2-012, checked). No finding of Q3 uses radii.
- 43f9269 may be used with `threebody_cut=occnat` (F-D2-018); for the other lists use products/D2/BUILD (c63d4c3).

## Q5: What is the cheapest recipe, and what must the new code implement?

**Answer so far: MP2 density in the full large space, frozen natural orbitals, HF reference, and extra cost into e_small first.** Likely for IMSRG(2), open for IMSRG(3).

- **A larger e_small beats a better density for EM1.8/2.0.** The step from e_small 8 to 10 (B2, e_big 12) lowers the error in 40Ca from 1.72 to 0.47 MeV for about 0.07 CPU node-hours. An IMSRG(2) density at e_dens 10 costs 1.1 node-hours and gains 0.09 MeV (Q5's knowledge/recipe.md, not checked).
- **A density from e_dens < e_big loses accuracy.** Orbitals above e_dens get no occupation. With e_dens 10 at e_big 14 (F-Q4-018, not checked; controls with MP2 densities at both sizes exist for NNLOsat):
  - 40Ca and 48Ca EM1.8/2.0: most B4 and BF runs lie 36 to 340 keV above their partners with the MP2 density at e 14.
  - 16O NNLOsat at e_small 8: the smaller space costs 0.5 to 0.7 MeV, and the better density gains 0.1 to 0.2 MeV.
  - 16O EM1.8/2.0 at e_small 8: e_dens 10 -> 12 lowers B4 by 21 and B5 by 24 keV (runs/Q4/b45 against runs/Q3/q3-l4, director's reading).
- A way out is ordered as a test: the MP2 density in the full space with its inner block replaced by the IMSRG(2) density.
- A looser eta_criterion is estimated to save at most 7% of a density run (F-Q5-001, not checked); cheaper densities are queued (cheapd, cheapb).

## Open risks

1. **The verdict of Q2 rests on one truncation (8 -> 6)** in small spaces. The runs at 10 and 12 are queued.
2. **Q3 may stay undecided for NNLOsat.** The flows may converge badly, and the three-body truncation is not converged even for EM1.8/2.0.
3. **Offsets against truncation.** T may still contain a part of the equal-space offset if that offset depends on e_small.
4. **No method beyond IMSRG(2)** tells which equal-space result is right for NNLOsat, where B1 and B2 differ by 1.4 MeV (16O) and 5.4 MeV (40Ca).
5. **Agent usage limit.** Cycles of Q1 to Q4 and of the director were cut off on 2026-12-19. Work in unfinished cycles may be lost; threads commit early.
6. **Queue.** Our jobs in `shared` start slowly: three CPU jobs started between 2026-12-19T08:00Z and now. `regular` started all of its jobs 13 to 25 h after submission. Threads now use full `regular` nodes.
7. Runs at emax 10 and above without the stack setting and without a repeat are not individually proven; all repeats made so far agree (F-D1-008, F-D1-010, F-Q4-014).

## Disagreements between threads

- **B2 or B3 to carry forward.** Q4 now names B3. Q3's long runs use B1, B2, B4, and B5 with EM1.8/2.0, where B2 and B3 agree within 28 keV, so they stay valid. For NNLOsat Q3 adds B3.
- **Occupation loss against energy.** By Q1's measure MP2 orbitals are far worse for 40Ca NNLOsat, but the truncation error at 8 -> 6 falls only by 9 to 11% with the IMSRG(2) density. A likely reason, not tested: truncation to e_small 6 itself costs 31 to 36 MeV there, so the choice of orbitals is a small part.

## Parked

- Perturbative triples (Matthias, 2026-12-17). No finding or verdict uses them. For the new code: the present routine uses only the last piece of a split Magnus operator (F-Q3-003).

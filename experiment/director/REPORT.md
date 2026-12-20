# Cross-thread report

At run hour 78 (2026-12-20T19:30Z) the IMSRG(2) part of the study has its verdict, and IMSRG(3) has a first answer for both interactions. For EM1.8/2.0 the IMSRG(2) density brings no useful gain over the MP2 density. For NNLOsat it gives a clearly better truncated space in energy, not in radius, so the charter's criterion (30% less error in both) is not met in any useful case. Frozen natural orbitals from the MP2 density (B3) give most of the gain of the hybrid form without an IMSRG(2) density. In 16O with NNLOsat the lower energy at e_small 6 is still there in IMSRG(3)-N7 (tested at emax_3body_imsrg 4), and for the hybrid form B3 gives 96% of it; at e_small 8 no clear gain is left. The recommended recipe is B3 at e_big 14, with extra cost spent on e_small first.

Director cycle 6. Sources: each thread's records as read in this cycle. "Checked" means that a second agent recomputed the finding from raw outputs; in many findings it confirmed the numbers and the thread then narrowed the wording without a second check. "Director's reading" means that I read the numbers myself and no second agent checked them.

| Question | Current answer | Confidence |
|---|---|---|
| Q1: where do MP2 natural orbitals fail? | For NNLOsat: they miss 24 to 80 times more IMSRG(2) occupation than for EM1.8/2.0 at e_small 6 | established at ħω 16, with IMSRG(2) as the reference; e_small 10 for hard interactions open |
| Q2: does the IMSRG(2) density give a better truncated basis? | EM1.8/2.0: no useful gain. NNLOsat: energy truncation error 25 to 56% smaller in 16O and 14 to 27% in 40Ca (pure and hybrid), no gain in radius at e_small 8 | likely; e_dens 12 for NNLOsat open |
| Q3: does the gain carry over to IMSRG(3)? | The correction does not converge faster (EM1.8/2.0, likely). For 16O NNLOsat the total energy keeps most of the gain at e_small 6, not resolved at 8 | likely for EM1.8/2.0; first result for NNLOsat (D-002) |
| Q4: which orbitals for occupied states and reference? | Frozen MP2 orbitals (B3) with the HF reference, density in the full e_big space | likely, thread closed |
| Q5: cheapest recipe? | B3 at e_big 14, 0.30 to 0.37 CPU node-hours per run at e_small 10 | likely for IMSRG(2); for IMSRG(3) it waits for Q3 |

## Method

- **Code:** imsrg++ on the study branch; builds under `<workdir>/builds/`. Jobs only through `tools/nat/nat.py`.
- **Interactions:** EM1.8/2.0 (soft, main), EM2.0/2.0, EM2.2/2.0, NNLOsat, ΔNNLO_GO(394) ("DN2LOGO394"). Two-body files up to emax 18, e2max 36. Three-body files in the normal-ordered two-body form, E3max 24, single precision (products/Q1/ME_INVENTORY.md). ħω = 16 MeV unless stated. Nuclei 16O, 40Ca, 48Ca.
- **Spaces:** natural orbitals are built in a large space e_big and truncated to e_small, where the flow runs. The IMSRG(2) density is computed in the HF basis at e_dens.
- **Bases:** B0 HF. B1 natural orbitals of the MP2 density. B2 the same with HF orbitals for the occupied states and Gram-Schmidt orthogonalization. B3 frozen natural orbitals: only the particle-particle block of the MP2 density is diagonalized. B4 and B5 are B1 and B2 built from the IMSRG(2) one-body density. B6 is iterated (stretch).
- **Ordering:** the code keeps orbitals by descending absolute occupation in each channel. MP2 occupations can be negative.
- **Density from a file:** replace the MP2 density in `HFMBPT::GetDensityMatrix`; everything after it is unchanged (F-D1-001). If the density was computed at another emax, it is carried through the oscillator basis with the HO->HF matrix of its own run.
- **Density validation (gate G2, now met):** T1 trace, T2 block structure, T3 radius from the density against the evolved operator (F-Q1-001); T4 perturbative limit (F-Q2-001); T5 file round trip (F-D1-001).
- **Q2's two error measures.** (1) Charter: run minus HF-basis IMSRG(2) in the full e_big space. Criterion: B4 or B5 cuts the error in energy and charge radius by at least 30% against B1; within 10% is no effect. (2) Since hour 39: the truncation error inside one basis, T(B) = E(B, e_small) - E(B, e_small = e_big), and the offset O(B) = E(B, e_small = e_big) - E(HF basis, e_big). Measure (1) is O + T. O does not vanish, because IMSRG(2) depends on the basis even in one and the same space. The verdict rests on T.
- **The offset O comes mostly from splitting the Magnus operator.** For bases with the HF reference (B2, B5, and B3 where run) it falls to at most 10 keV when Omega is never split (16O and, for EM1.8/2.0, 40Ca and 48Ca at e_big 10; F-Q2-010, F-Q2-015). The ratios of T stay within 0.07. This shows basis independence, not that the unsplit energy is more accurate. The pure bases keep an offset: -1.6 MeV for 16O NNLOsat, 21 to 86 keV for EM1.8/2.0.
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
- Open: e_small 10 for the hard interactions. After a memory failure on GPU nodes, all 8 densities at emax 12 run on CPU nodes; their flows converged and they are in the density step (Q1, cycle 16). 16O is expected on 2026-12-21 at 01Z to 03Z, 40Ca at 17Z to 22Z (Q1's estimate).

## Q2: Does the IMSRG(2) density give a better truncated basis?

**Answer: no useful gain for EM1.8/2.0; for NNLOsat a gain in energy and none in radius.** Status likely. The 30% criterion in energy and charge radius is not met in any useful case. It passes only for 16O EM1.8/2.0 at 12 -> 8 against HF, where 54 of 78 keV are offset (F-Q2-011).

- T4 passes: the IMSRG(2) density goes to the MP2 density in the perturbative limit (F-Q2-001, established).
- **Truncation error T in energy**, ħω 16, e_dens = e_big, default splitting, in keV (F-Q2-009, 011, 013, 016; numbers checked):

| Case | e_big -> e_small | B1 | B4 | B4/B1 | B2 | B5 | B5/B2 | B3 | BF |
|---|---|---|---|---|---|---|---|---|---|
| 16O EM1.8/2.0 | 12 -> 6 | 475.5 | 468.6 | 0.99 | 512.5 | 507.0 | 0.99 | | |
| 16O EM1.8/2.0 | 12 -> 8 | 52.1 | 25.2 | 0.48 | 62.4 | 28.7 | 0.46 | | |
| 40Ca EM1.8/2.0 | 12 -> 6 | 9770 | 9898 | 1.01 | 9855 | 9978 | 1.01 | | |
| 40Ca EM1.8/2.0 | 12 -> 8 | 1354 | 1348 | 1.00 | 1385 | 1365 | 0.99 | | |
| 40Ca EM1.8/2.0 | 12 -> 10 | 122.3 | 98.3 | 0.80 | 134.3 | 99.9 | 0.74 | | |
| 48Ca EM1.8/2.0 | 12 -> 8 | 2438 | 2437 | 1.00 | 2485 | 2471 | 0.99 | | |
| 48Ca EM1.8/2.0 | 12 -> 10 | 207.8 | 198.0 | 0.95 | 219.4 | 201.5 | 0.92 | | |
| 16O DN2LOGO394 | 10 -> 8 | 61.5 | 42.3 | 0.69 | 67.0 | 47.9 | 0.72 | | |
| 40Ca DN2LOGO394 | 10 -> 8 | 1987 | 1676 | 0.84 | 2118 | 1726 | 0.82 | | |
| 16O NNLOsat | 10 -> 6 | 3441 | 2054 | 0.60 | 4186 | 2697 | 0.64 | 2773 | 2616 |
| 16O NNLOsat | 10 -> 8 | 249 | 110 | 0.44 | 281 | 211 | 0.75 | 181 | 154 |
| 40Ca NNLOsat | 10 -> 6 | 53984 | 45822 | 0.85 | 54587 | 46794 | 0.86 | 48753 | 47026 |
| 40Ca NNLOsat | 10 -> 8 | 8145 | 5933 | 0.73 | 8651 | 6647 | 0.77 | 7292 | 6497 |

  The earlier 8 -> 6 table with more interactions is in experiment/director/findings/D-001.md; it agrees.
- **EM1.8/2.0:** the ratio falls to 0.5 in 16O at e_small 8, but the whole energy gain in T is at most 34 keV in all measured cases. In calcium there is none at e_small 6 and 8, with and without splitting of Omega (F-Q2-015).
- **Frozen MP2 orbitals (B3)** reach B5 within 3% at e_small 6 in 16O NNLOsat and are better at e_small 8. In 40Ca they give 68 to 75% of the gain of B5 over B2. The pure form B4 has the smallest energy error for NNLOsat, but it gives up the HF reference and its radius is worse than that of B1.
- **Radius:** for NNLOsat the truncation error at e_small 8 does not improve (F-Q2-009, F-Q2-016). For calcium with EM1.8/2.0 at e_small 6, B5 lowers the radius error against HF to 0.60 (40Ca) and 0.70 (48Ca) of that of B1, without a gain in energy (F-Q2-015).
- **The splitting is not the cause of the gain:** without it B4/B1 is 0.62 and 0.50 in 16O NNLOsat and 0.86 and 0.75 in 40Ca at e_small 6 and 8 (F-Q2-010, F-Q2-016).
- **Size of the density space (e_dens) at e_big 14** (F-Q2-012, F-Q2-014): a density from e_dens 8 is worse than the MP2 density of the full space for EM1.8/2.0 at every e_small, by 0.10 to 1.9 MeV. With e_dens 10 and NNLOsat at e_small 10, B5 lies above B2 by 0.6 MeV (16O) and 3.4 MeV (40Ca).
- Open: 40Ca EM1.8/2.0 at e_small 10 without splitting (cx12, running), the hybrid and frozen NNLOsat pairs in 40Ca without splitting (cn10, finished, not read by Q2 yet), and NNLOsat at e_big 12 with e_dens 12 (waits for Q1).

## Q3: Does the better basis carry over to IMSRG(3)?

**Answer: the correction does not converge faster with the IMSRG(2) density, likely for EM1.8/2.0. But for 16O NNLOsat at e_small 6 the total IMSRG(3)-N7 energy stays 1.1 to 1.2 MeV lower than with the MP2 density in the same form.** For the hybrid form, frozen MP2 orbitals give 96% of that gain. The verdict rests on IMSRG(3)-N7 energies only.

Two measures are kept apart. (a) The charter's criterion: does dE_N7 change less between successive e_small? (b) The total energy E(N7): does the smaller truncation error survive?

### EM1.8/2.0, 16O

- **Criterion (a) is not met.** At a fixed three-body space B4 changes more than B1 in 10 of 10 steps in e_small, by at most 0.0054 MeV; B5 against B2 is undecided (F-Q3-014, F-Q3-016, checked). These differences do not rank the bases: at (4,8) the order of B5 and B2 reverses when Omega is not split (F-Q3-018, checked). The same control at (4,12) is running.
- **Steps in the three-body truncation** are up to 6% smaller in B4/B5 from (4,9) on. At e_big 14 and e_small 6, (6,9) -> (6,12) is -0.540 (B1), -0.512 (B4), -0.538 (B2), -0.511 MeV (B5) (F-Q3-019, checked). The step (4,9) -> (4,12) shrinks by a similar share. This gives no evidence for faster convergence and saves no truncation step.
- **The truncation is not converged:** in B2, (6,15) lies 0.083 MeV below (6,12) at equal s, after a step of 0.538 MeV from (6,9) (F-Q3-017, checked). Matched pairs at (6,15) are running.

### NNLOsat, 16O

- e_big 10, e_dens 10 (D-002; numbers checked, wording corrected after the check and not checked again). Differences of total energies in keV:

| Method | B4 - B1, e_small 6 / 8 | B5 - B2, e_small 6 | B5 - B3, e_small 6 |
|---|---|---|---|
| IMSRG(2) | -1390 / -142 | -1543 | -154 |
| N7 (4,12) | -1216 / -45 | -1141 | -50 |
| N7 (4,9) | -1197 / -20 | -1137 | -35 |

- The step of E(N7) at (4,12) from e_small 6 to 8 is -3.16 (B1) and -1.99 MeV (B4), against -3.19 and -1.94 MeV in IMSRG(2). So the smaller step is kept at emax_3body_imsrg 4.
- Criterion (a) is not met here either: the step 6 -> 8 of dE_N7 is +0.035 (B1) and -0.041 MeV (B4).
- **Frozen MP2 orbitals do most of it:** B3 - B2 is -1091 keV at (4,12) and e_small 6, 96% of B5 - B2, and B3 lies within 50 keV of B5. At e_small 4 B5 is 496 keV below B3. For B4 against B1 no such control exists.
- **At e_small 8 nothing is resolved:** B4 - B1 (7 to 45 keV) is below the 62 keV by which the splitting moves it in IMSRG(2), and at (6,9) B5 lies 102 keV above B2 (cause open).
- dE_N7 is large for NNLOsat, +1.2 to +2.0 MeV at (4,12), and its three-body truncation is not converged. (6,12) is ordered.
- Without splitting of Omega, B4 - B1 at e_small 6 is -1313 (IMSRG(2)) and -1222 keV (N7). This is a weak control, because the N7 runs warn that the commutator series was not converged. The rest of this control is running.

### Cost and storage cut

- The time per step depends on the three-body truncation only (products/Q3/N7_COSTS.md, 16O). (6,12) at e_small 6 takes 22 to 25 h on 32 threads (runs/Q3/q3-l3p5-m).
- **The cut n(1-n) >= eps is not used for production.** It misses 0.01 MeV at every eps down to 1e-8: 0.020 to 0.033 MeV at (4,12) and 0.114 to 0.193 MeV at (6,12) (F-Q3-015, checked). At equal storage at (4,12), B4/B5 have a 6% (8.9 million elements) and 1% (23.2 million) smaller error (not checked). (6,12) at equal storage is running. The occupation metric of the thesis was not tested.
- **The correction depends on the Magnus scheme:** without splitting, dE_N7 at (4,8) and e_big 8 is 0.3 MeV larger (F-Q3-012, checked). Its sign is not established.

## Q4: Which orbitals should the occupied states and the reference use?

**Answer: likely frozen natural orbitals (B3) with the HF reference and a density in the full e_big space.** The thread is closed. F-Q4-016 to F-Q4-020 were checked: numbers confirmed, wording corrected and not checked again.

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
- **Condition for the frozen form** (F-Q4-020): in calcium with EM1.8/2.0 at 14 -> 8, frozen orbitals from a density at e_dens 10 lie 100 to 358 keV above the hybrid ones, for the MP2 and the IMSRG(2) density alike. The cause is the smaller density space, not the type of density. Likely mechanism: the holes of the e 10 solution differ slightly from those at e 14 and leave occupation in the particle block (tested on the orbitals only).
- **What limits the answer:** for NNLOsat no IMSRG(2) run can say whether B1 or B2/B3 is closer to the exact energy. Q3 now tests whether the gap shrinks with IMSRG(3)-N7 in equal, small spaces.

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

**Answer so far: MP2 density in the full e_big 14 space, frozen natural orbitals, HF reference, and extra cost into e_small first.** Likely for IMSRG(2) energies. The full recipe with the list for the new code is in Q5's knowledge/recipe.md.

- **Cost per run** (EM1.8/2.0, measured with B2, CPU node-hours, 16O / 40Ca / 48Ca): 14 -> 8 0.24 / 0.29 / 0.30; 14 -> 10 0.30 / 0.36 / 0.37.
- **A larger e_small beats a better density in calcium.** EM1.8/2.0 at e_big 14: e_small 8 -> 10 lowers the energy by 1266 (40Ca) and 2255 keV (48Ca); the IMSRG(2) density at e_dens 10 gives 57 and 8 keV (F-Q5-002, checked). NNLOsat in 40Ca: 10.0 to 11.5 MeV against -1.8 to +0.2 MeV (F-Q5-005, checked). In 16O EM1.8/2.0 no order follows.
- **This holds where e_small 10 is affordable.** With IMSRG(3), e_small is limited to 6 or 8, and for NNLOsat the basis matters there (Q3).
- **If an IMSRG(2) density is wanted, compute it in the truncated MP2 basis** (B2, 14 -> 10), not in the HF basis at emax 10 (F-Q5-006, checked). In 16O EM1.8/2.0 without splitting it halves the loss from e_small 10 to 8 (28 against 59 keV), as a density at e_dens 12 does at about 10 times the cost. In 40Ca it gains 32 keV at e_small 8, 2% of the loss. NNLOsat is running.
- **Cheaper solver settings for the density** (F-Q5-004, checked): omega_norm_max 1.0 instead of 0.25 needs 42 to 50% fewer commutators and changes the energies by at most 3.3 keV at e_big 8. eta_criterion 1e-2 saves at most 7% and shifts 40Ca NNLOsat by up to 146 keV, so it is rejected.
- **The composite density** (MP2 in the full space, inner block from IMSRG(2)) removes most of the dependence on e_dens in 16O, but shows no advantage over MP2 for NNLOsat at e_small 8 and 10 and gains at most 56 keV for EM1.8/2.0. Dropped for its cost (F-Q5-007, checked; 40Ca not tested).
- **One pass:** at fixed e_dens and e_small = e_dens a second pass cannot leave the space of the first (derived, and measured with MP2 as the first pass: 0.5 and 0.2 keV, F-Q5-006). One full iteration for NNLOsat at e_small 6 and 8 is ordered.

## Open risks

1. **The three-body truncation of IMSRG(3)-N7 is not converged** in any case. For NNLOsat, emax_3body_imsrg 4 -> 6 moves the energy by 1.2 to 1.3 MeV at e_small 8. For NNLOsat the result stops at (4,12) and (6,9) until the (6,12) runs are done.
2. **The NNLOsat result of Q3 rests on 16O at one frequency.** 40Ca is ordered at (4,9); its cost is not known.
3. **The NNLOsat gain of Q2 is shown at e_big 10.** At e_big 12 with e_dens 10 it is smaller (B5/B2 0.89 at e_small 8 in 40Ca, F-Q2-016). The test with e_dens 12 waits for Q1's densities.
4. **No method beyond IMSRG(2) tells which equal-space result is right** for NNLOsat, where B1 and B2 differ by 1.4 MeV (16O) and 5.4 MeV (40Ca). A test in emax 4 with IMSRG(3)-N7 is ordered.
5. **Splitting of Omega** shifts total energies by 0.3 to 0.9 MeV and the size of small differences in dE_N7. Which scheme is closer to exact is not known.
6. **Wording after checks.** Many findings were narrowed after their check and not checked again. The numbers are confirmed, the final sentences are the threads' own.
7. Runs at emax 10 and above without the stack setting and without a repeat are not individually proven; all repeats made so far agree (F-D1-008, F-D1-010, F-Q4-014).

## Disagreements between threads

- **B4 or B3 for hard interactions at small e_small.** Q2 finds the smallest energy truncation error for B4. Q4 recommends B3, because it keeps the HF reference. In 16O NNLOsat at e_small 8, T is 110 (B4) and 181 keV (B3). B3 is carried forward: it needs no IMSRG(2) density, its radius error is smaller (9.4 against 14.7 in 1e-4 fm), and the choice between the two reference states is open. Q3 runs both.
- **Occupation loss against energy.** By Q1's measure MP2 orbitals are worse for 40Ca than for 16O with NNLOsat (4.8e-2 against 1.0e-2 particles at e_small 6), but the relative energy gain from the IMSRG(2) density is smaller in 40Ca (15 against 40% for B4/B1). In absolute terms it is larger: 8.2 against 1.4 MeV. Truncation to e_small 6 itself costs 46 to 55 MeV in 40Ca, so the choice of orbitals is a small part of it.

## Parked

- Perturbative triples (Matthias, 2026-12-17). No finding or verdict uses them. For the new code: the present routine uses only the last piece of a split Magnus operator (F-Q3-003).

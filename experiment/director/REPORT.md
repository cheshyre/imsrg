# Cross-thread report

At run hour 201 (2026-12-25T22Z; answers unchanged since hour 118) all five questions have final answers and all seven threads are closed; Q5 recorded the last route test early, in its cycle 14 (2026-12-24). What is open is how far IMSRG(3) can be trusted. For EM1.8/2.0 the IMSRG(2) density brings no useful gain over the MP2 density. For NNLOsat it gives a better truncated space in energy, not in radius, and the gain survives in the total IMSRG(3)-N7 energy at e_small 6 (1.2 MeV in 16O, 7.5 to 8.0 MeV in 40Ca). Frozen natural orbitals from the MP2 density (B3) give most of that gain in the hybrid form, and a larger e_small gives more than any better density. The recommended recipe is B3 at e_big 14 with e_small 10 (12 for 40Ca with NNLOsat). For IMSRG(3) a candidate route adds the correction from e_small 6 to IMSRG(2) at large e_small; in 40Ca NNLOsat with B3 it misses the direct run at e_small 10 by 0.15 MeV from e_small 6 at the three-body space (4,9); at (6,9) the step from 6 to 8 alone is 0.275 MeV, so there the route starts at e_small 8; tested from 8 to 10 at (6,9), it misses the direct run by 0.004 to 0.070 MeV (B3 0.051; D-003, addenda of cycles 9 and 12).

Director cycle 16 (no number changed since cycle 13; cycle 14 completed the method section; cycle 15 added code locations to HANDOVER.md; cycle 16 added a reproduction example of one recommended run to HANDOVER.md). Sources: each thread's records as read in this cycle. "Checked" means that a second agent recomputed the finding from raw outputs; in many findings it confirmed the numbers and the thread then narrowed the wording without a second check. "Director's reading" means that I read the numbers myself and no second agent checked them.

| Question | Current answer | Confidence |
|---|---|---|
| Q1: where do MP2 natural orbitals fail? | For NNLOsat at small e_small: they miss 24 to 80 times more IMSRG(2) occupation than for EM1.8/2.0 at e_small 6. At e_small 10 (emax 12) the loss is at most 1.9e-4 particles in 16O for all five interactions and 1.7e-4 to 6.4e-4 in 40Ca, except NNLOsat (1.6e-3) | established at ħω 16, with IMSRG(2) as the reference; final; e_small 10 measured at emax 12 only |
| Q2: does the IMSRG(2) density give a better truncated basis? | EM1.8/2.0: no useful gain. NNLOsat: energy truncation error 21 to 56% smaller in 16O and 13 to 27% in 40Ca (pure and hybrid), no gain in radius at e_small 8 | likely; final (e_dens 12 done in 16O and 40Ca, F-Q2-018, F-Q2-019) |
| Q3: does the gain carry over to IMSRG(3)? | In the total energy yes, at e_small 6 for NNLOsat; at e_small 8 it is gone in 16O and 1.7 to 2.1 MeV in 40Ca. A faster convergence of the correction itself is not seen in a way that holds across schemes, spaces and nuclei (charter table, 39 cases, F-Q3-024 checked) | likely; final |
| Q4: which orbitals for occupied states and reference? | Frozen MP2 orbitals (B3) with the HF reference, density in the full e_big space | likely, thread closed |
| Q5: cheapest recipe? | B3 at e_big 14, 0.30 to 0.37 CPU node-hours per run at e_small 10, one pass. For IMSRG(3) energies: B3 in IMSRG(2) at large e_small plus dE_N7 from e_small 6 or 8 (D-003, 0.15 MeV from the direct run at e_small 10 in 40Ca NNLOsat); from e_small 6 at (4,9), from e_small 8 at (6,9) and larger (tested at (6,9): 0.004 to 0.070 MeV from e_small 8, 0.21 to 0.37 from 6); an IMSRG(2) density only for a direct N7 run at small e_small | likely for IMSRG(2); likely within narrow limits for IMSRG(3); final (Q5 closed 2026-12-24) |

## Method

- **Code:** imsrg++ on the study branch; builds under `<workdir>/builds/` (production build 43f9269, products/D1/BUILD). Jobs only through `tools/nat/nat.py`.
- **Solver:** Magnus formulation (`method=magnus`), generator as in the code's default (not varied); for IMSRG(3) runs and the IMSRG(2) runs compared with them `eta_criterion=1e-3 ds_0=0.01` (experiment/framework/INPUTS.md). A flow counts as converged when ||Eta|| falls below eta_criterion.
- **Splitting of Omega:** by default the code starts a new Magnus operator when ||Omega|| exceeds `omega_norm_max` = 0.25 and keeps the transformed Hamiltonian, so the final transformation is a product of exponentials. "Unsplit" (or "no splitting") means `omega_norm_max=50000`: one Omega for the whole flow. The two schemes are both approximations of IMSRG(2); they differ by up to 2.1 MeV in total energy (open risk 6).
- **IMSRG(3)-N7:** IMSRG(3) with the code's `imsrg3_n7=true` (`IMSRG3=true imsrg3_n7=true imsrg3_mp4=false`): of the commutators with three-body operators it keeps [3,3]->0, [3,3]->1, [2,3]->1, [1,3]->2, [2,3]->2, [2,2]->3, [1,3]->3 and skips the expensive [2,3]->3, [3,3]->2 and [3,3]->3 terms (main/experiment/knowledge/imsrg3-n7-recipe.md). The three-body operator is kept only for orbits with 2n+l <= emax_3body_imsrg and summed 2n+l <= e3max_imsrg; a pair such as (4,9) means emax_3body_imsrg 4, e3max_imsrg 9. The full IMSRG(3) was not run (memory).
- **Natural-orbital bases, origin:** B1 is the scheme of the 2020 paper (MP2 natural orbitals, pure), B2 the 2024 hybrid (HF reference kept, natural orbitals for the particle states); "the 2024 paper" in Q4 means this hybrid paper.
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
- **The route (D-003):** E(IMSRG(2), large e_small) + dE_N7(small e_small), both in the same basis, splitting scheme and three-body space. It is tested against a direct IMSRG(3)-N7 run at e_small 10; a miss above 0.3 MeV (limit fixed in director cycle 7, before the test runs ended) withdraws it.
- **Run status:** "rc 0" is the exit code of a finished run. Every run directory holds args.txt, out.txt and time.txt; numbers in this report were read from out.txt unless a finding file is named.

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
- **At e_small 10 and emax 12 the loss is small everywhere measured:** in 16O 3.5e-5 (EM1.8/2.0), 7.7e-5 (EM2.0/2.0), 1.2e-4 (EM2.2/2.0), 8.6e-5 (DN2LOGO394), and 1.9e-4 (NNLOsat) (F-Q1-013, established); in 40Ca EM1.8/2.0 1.7e-4 (F-Q1-011, established). It is still 1.8 to 2.7 times what the best space of that size discards.
- **Where the space is wrong** (F-Q1-012, likely, numbers checked): for NNLOsat at e_small 6 the affected blocks are p1/2 in 16O and s1/2 and d3/2 in 40Ca. Use the loss and not the principal angle to judge a space: at e_small 8 and 10 large angles also appear for EM1.8/2.0, in blocks that carry less than 1e-4 particles.
- **Other frequencies:** in 16O at emax 8 the NNLOsat loss is 71 times that of EM1.8/2.0 at ħω 12 and 87 times at ħω 16 (F-Q1-009, numbers checked).
- **Negative occupations:** MP2 has them in 5 of 11 cases at emax 8, and in all 8 hard-interaction cases at emax 10, down to -1.1e-2 (16O NNLOsat). At emax 12 they reach -1.5e-2 (16O) and -1.8e-2 (40Ca) for NNLOsat, so they do not converge up to emax 12 (F-Q1-011). No IMSRG(2) density has any (F-Q1-004, F-Q1-008).
- **Total depletion is misleading:** in 16O the proton ratio MP2/IMSRG(2) goes from 0.72 (EM1.8/2.0) to 1.00 (NNLOsat), so it looks best where the subspace is worst (F-Q1-004).
- **Correction:** Q1 said for some cycles that the code drops negative-occupation orbitals first. That was wrong and is withdrawn. The code sorts by absolute occupation, which is better than or equal to a signed order in 54 of 55 rows at emax 8 and 10 (F-Q1-008). At emax 12 it is not always the best choice: for 16O NNLOsat it loses 1.7 (e_small 4) and 1.4 times (e_small 6) what the best choice of the same orbits loses, because orbits with negative occupation displace positive ones of nearly the same size. So the loss at e_small 6 grows from 1.0e-2 to 1.5e-2 from emax 10 to 12, but only to 1.1e-2 with the best choice (F-Q1-013).
- Limits: IMSRG(2) is the reference, so its own error for hard interactions is not excluded. The loss is an occupation, not an energy.
- **40Ca at emax 12, hard interactions** (F-Q1-014, checked in Q1's cycle 24): at e_small 10 the loss is 2.9e-4 (EM2.0/2.0), 6.4e-4 (EM2.2/2.0), 1.9e-4 (DN2LOGO394) and 1.6e-3 (NNLOsat). NNLOsat loses 5.9e-2 / 4.7e-2 / 1.3e-2 / 1.6e-3 at e_small 4 / 6 / 8 / 10; at e_small 8 the loss still grows by 1.32 times from emax 10 to 12, at e_small 6 it is flat. For every interaction the e_small 8 loss grows 1.14 to 1.70 times from emax 10 to 12.
- Limit: e_small 10 is measured at emax 12 only; its convergence in emax is not tested.

## Q2: Does the IMSRG(2) density give a better truncated basis?

**Answer: no useful gain for EM1.8/2.0; for NNLOsat a gain in energy and none in radius at e_small 8.** Status likely. Q2's whole answer was checked against the raw outputs in its cycle 19. The charter's criterion (30% less error than B1 in energy and charge radius, both against HF) is met only formally: by B5 in 16O, at e_small 8 for five interactions and at e_small 10 for EM1.8/2.0. In calcium it is met once, formally and by offset: 40Ca NNLOsat at 12 -> 10 with e_dens 12 (B5, energy 0.66, radius 0.47; F-Q2-019). It is never met at e_small 6. Where the equal-space offset is measured, most of this energy gain is offset: 54 of 78 keV (EM1.8/2.0), 106 of 126 keV (EM2.0/2.0), 187 of 208 keV (EM2.2/2.0).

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
- **EM1.8/2.0:** the ratio falls to 0.5 in 16O at e_small 8 and to 0.74 to 0.81 in 40Ca at 12 -> 10, but the gain in T is at most 37 keV in all measured cases. In calcium there is none at e_small 6 and 8 (F-Q2-011, F-Q2-015, F-Q2-017).
- **Frozen MP2 orbitals (B3)** reach B5 within 3% at e_small 6 in 16O NNLOsat and are better at e_small 8. In 40Ca they give 68 to 75% of the gain of B5 over B2. The pure form B4 has the smallest energy error for NNLOsat, but it gives up the HF reference and its radius is worse than that of B1.
- **Radius:** for NNLOsat the truncation error at e_small 8 does not improve (F-Q2-009, F-Q2-016). For calcium with EM1.8/2.0 at e_small 6, B5 lowers the radius error against HF to 0.60 (40Ca) and 0.70 (48Ca) of that of B1, without a gain in energy (F-Q2-015).
- **The splitting is not the cause of the gain:** without it the T ratios in 40Ca stay within 0.03 for EM1.8/2.0 at 12 -> 8 and 12 -> 10, for NNLOsat at 10 -> 6 and 10 -> 8, and for DN2LOGO394 at 10 -> 8 (F-Q2-017); in 16O NNLOsat B4/B1 is 0.62 and 0.50 at e_small 6 and 8 (F-Q2-010). The densities themselves come from runs with splitting.
- **Size of the density space (e_dens) at e_big 14** (F-Q2-012, F-Q2-014): a density from e_dens 8 is worse than the MP2 density of the full space for EM1.8/2.0 at every e_small, by 0.10 to 1.9 MeV. With e_dens 10 and NNLOsat at e_small 10, B5 lies above B2 by 0.6 MeV (16O) and 3.4 MeV (40Ca).
- **NNLOsat at e_big 12 with e_dens 12** (done; F-Q2-018, F-Q2-019, numbers checked): 16O B4/B1 0.52 / 0.48 / 0.27 and B5/B2 0.60 / 0.79 / 1.08 at e_small 6 / 8 / 10 (T(10) only 10 to 43 keV, not resolved); 40Ca B4/B1 0.86 / 0.74 / 0.67, B5/B2 0.87 / 0.79 / 0.79, BF/B3 0.97 / 0.89 / 0.80, as at e_big 10. The full table is Q2's data/final_table.md.

## Q3: Does the better basis carry over to IMSRG(3)?

**Answer: likely yes for the total energy with NNLOsat at small e_small, and no for the convergence of the correction itself.** The IMSRG(2)-density bases lower the total IMSRG(3)-N7 energy at e_small 6 by 1.2 MeV in 16O and 7.5 to 8.0 MeV in 40Ca. A faster convergence of the correction is not seen in a way that is independent of the splitting of Omega. All results use IMSRG(3)-N7.

Two measures are kept apart. (a) The charter's criterion: does dE_N7 change less between successive e_small? (b) The total energy E(N7): does the smaller truncation error survive?

### NNLOsat: total energy

Default splitting, e_big 10, e_dens 10, differences in MeV. 16O: F-Q3-020 (checked, later rows not) and D-002. 40Ca: F-Q3-023 (checked).

| Nucleus, method | B4 - B1, e_small 6 / 8 | B5 - B2, e_small 6 / 8 | B3 - B2, e_small 6 / 8 |
|---|---|---|---|
| 16O, IMSRG(2) | -1.39 / -0.14 | -1.54 / -0.12 | -1.39 / -0.08 |
| 16O, N7 (4,12) | -1.22 / -0.05 | -1.14 / +0.15 | -1.09 / +0.08 |
| 40Ca, IMSRG(2) | -8.20 / -2.25 | -7.75 / -1.96 | -5.80 / -1.33 |
| 40Ca, N7 (4,9) | -8.00 / -2.09 | -7.46 / -1.71 | -5.66 / -1.22 |

- N7 keeps 87 to 98% of the IMSRG(2) gain in 40Ca. In 16O it keeps 74 to 88% at e_small 6 and nothing resolvable at e_small 8.
- **Frozen MP2 orbitals (B3) give most of the hybrid gain without a density run:** 96% at (4,12) and 89% at (6,9) in 16O at e_small 6, 76 and 72% in 40Ca at e_small 6 and 8. B5 stays 1.79 and 0.48 MeV below B3 in 40Ca.
- **The splitting of Omega does not change this in 16O:** without it B4 - B1 is -1.22 and -0.04 MeV at e_small 6 and 8 (F-Q3-020), and B5 - B2 is -1.14 MeV at e_small 6 (director's reading, runs/Q3/q3-nnlo-ns). In 40Ca the control exists for IMSRG(2) only, where the gains shrink by 0.13 to 0.29 MeV; unsplit N7 at (4,9) moves dE_N7 by 0.19 to 0.51 MeV, differently per basis (F-Q3-023, addendum of cycle 28, numbers checked).
- In 16O at e_small 8 both B5 and B3 lie above B2 in all three spaces. The hybrid MP2 run at e_small 8 has an unusual split history. The unsplit B5 run has finished; the e_small 6 -> 8 comparison with it is in the charter table below (F-Q3-020).
- At e_small 10 = e_big the IMSRG(2) energies of 40Ca agree within 0.05 MeV inside the pure and the hybrid class, so the gain is a truncation gain (F-Q3-023).
- With e_small 10 as the reference inside each basis, the truncation error of E(N7) in 40Ca ((4,9), default splitting) is 15% (B4/B1) and 14% (B5/B2) smaller at e_small 6 and 27% and 22% smaller at e_small 8; T(8) is 8.2 / 6.0 / 8.7 / 6.7 MeV (B1/B4/B2/B5). The same ratios hold in IMSRG(2) within 0.7 points (F-Q3-023, addendum of cycle 26, not checked; runs/Q3/q3-nnlo-e10).

### Criterion (a), convergence of the correction

Q3's final charter table (F-Q3-024, checked 2026-12-22 from 216 raw outputs): D = |step(density basis)| - |step(MP2 basis)| of dE_N7 for one e_small step, pairs B4-B1 and B5-B2, 39 cases. Counts: no difference 21, faster 5, not faster 6, not separable from the splitting 5, one scheme only 2.

- **EM1.8/2.0, 16O** (F-Q3-021, checked): 21 cases, all "no difference" from e_small 6 to 8 and 8 to 10 (|D| at most 0.0042 MeV), at e_big 10 and 14, in four three-body spaces. From e_small 4 to 6 the reading depends on the splitting, through the IMSRG(2) reference. The e3max_imsrg step (6,12) -> (6,15) at e_small 6 is the same within 0.0015 MeV (q3-l5-xl15, equal s = 13.45, flows not converged).
- **NNLOsat, 16O** (F-Q3-020): B4 against B1 not separable from the scheme; B5 changes less than B2 from 6 to 8 in both schemes (-0.132 default, -0.040 MeV unsplit), mainly because B2's step is large; from 8 to 10 no difference.
- **NNLOsat, 40Ca** (F-Q3-023, checked): "faster" at (4,12), "not faster" at (4,9) and (6,9) (0.04 to 0.07 MeV, default splitting); the splitting moves dE_N7 by 0.19 to 0.51 MeV per basis, so these signs are read as scheme noise.
- **Three-body truncation, EM1.8/2.0:** the steps are up to 6% smaller in B4/B5 from (4,9) on (F-Q3-016, F-Q3-019, checked). This saves no truncation step. For NNLOsat the steps are 4 to 9% larger in B4/B5 (16O (6,9) -> (6,12), 40Ca (4,9) -> (6,9); F-Q3-020, F-Q3-023, Q3's cycle 28). (6,15) lies 0.083 MeV below (6,12) in B2 (F-Q3-017, checked); the matched EM1.8/2.0 pairs give no difference in the step (6,12) -> (6,15) at e_small 6 (B4x14 - B1 -0.0015, B5x14 - B2 -0.0014 MeV at equal s = 13.45, flows cut at 48 h; F-Q3-021, addendum of cycle 30, checked).

### The correction hardly depends on e_small (D-003)

For NNLOsat at e_big 10 and default splitting, dE_N7 changes by 4 to 149 keV in 16O and 65 to 158 keV in 40Ca from e_small 6 to 8, at a fixed three-body space, while the IMSRG(2) energy changes by 1.9 to 3.9 and 40 to 46 MeV. For 16O EM1.8/2.0 (B4 and B5 at e_big 14) dE_N7 moves by at most 13 keV. (D-003; numbers checked, wording narrowed after the check.)

- E(IMSRG(2)) at e_small 8 plus dE_N7 from e_small 6 therefore reproduces the direct run within 0.16 MeV in all five bases. With B3 the error is 8 to 64 keV in 16O and 100 keV in 40Ca. That is less than what the density changes in the direct run in 40Ca (0.48 MeV at e_small 8).
- **Step to e_small 10 (40Ca NNLOsat, (4,9), default splitting; D-003 addendum of cycle 8, director's reading, numbers confirmed by a nat-checker):** dE_N7 in B3 is 3.792 / 3.691 / 3.646 MeV at e_small 6 / 8 / 10, so the route misses the direct run at e_small 10 by 0.146 MeV from e_small 6 and 0.046 MeV from 8. In B1, B4, B2, B5 the misses are 0.07 to 0.23 MeV from 6 and 0.005 to 0.073 MeV from 8 (F-Q3-023, addendum of cycle 26, not checked). All are below the 0.3 MeV fixed in cycle 7 before these runs ended (runs/Q3/q3-ca-nnlo2, q3-nnlo-e10). The checker's objection: the three-body space (4,9) is fixed in absolute terms while e_small grows, so a weak dependence on e_small is partly built in; q3-nnlo-89 is the direct test.
- This makes a route: B3 in IMSRG(2) at large e_small plus dE_N7 from a small e_small, both in the same splitting scheme. Withdrawal tests (D-003, addendum of cycle 9): a three-body space growing with e_small in 16O, B3, -0.043 MeV (q3-nnlo-89; confirmed by the director's checker, at e3max_imsrg 9 only, default splitting, partly by cancellation in B1); unsplit B3 in 40Ca at (4,9) step +0.031 MeV (checked); e_big 14 misses 0.117 (B3x14) and 0.198 MeV (Q5's density) from e6, 0.027 and 0.069 from e8 (q3-eb14). All pass. **At (6,9) in 40Ca the step of dE_N7 from e6 to e8 is 0.205 to 0.359 MeV (B3 0.275), 2.7 times the (4,9) step** (F-Q3-023, addendum of cycle 29, numbers confirmed by the director's checker; not resolved against the splitting, which shifts single steps by up to 0.10 MeV). So the route starts at e_small 8 for (6,9) and larger spaces. **Tested at (6,9) from e_small 8 to 10** (D-003, addendum of cycle 12, director's reading from raw outputs, agrees with Q3's checked F-Q3-023 addendum of cycle 33; runs/Q3/q3-ca69-e10 with partners q3-nnlo-e10, q3-ca-69, q3-ca-nnlo2): dE_N7 in B3 6.263 / 5.988 / 5.937 MeV at e_small 6 / 8 / 10, so the route misses by 0.051 MeV from e8 and 0.326 MeV from e6; over B1/B2/B3/B5 0.004 to 0.070 from e8 and 0.21 to 0.37 from e6. All four flows converged (||Eta|| below 1e-3, no BCH warning). Numbers confirmed by a nat-checker (cycle 12). B4 was not run at e_small 10 at (6,9); B4 has the largest step 6 -> 8 there (0.359). The B3 miss from e6 (0.326) is not resolved against the splitting; the e8 conclusion is (0.07 against a scheme shift of about 0.1). Not shown: an advantage in cost over a direct run.
- In 40Ca the splitting moves the IMSRG(2) step by 0.4 to 0.8 MeV, more than the steps of dE_N7, so the 40Ca numbers may depend on the scheme.

### Is the gap between pure and hybrid orbitals an IMSRG(2) error?

- In 16O NNLOsat at emax 4 with the full three-body space, B1 - B2 does not shrink in N7 but grows from -58 to -136 keV, in both splitting schemes (F-Q3-022, not checked).
- The same runs with the NN force only go the other way: -189 keV in IMSRG(2) and -23.6 keV in N7 at equal s = 22 (director's reading of runs/Q3/q3-e4nn, not finished). This is what the dropped part of the normal-ordered 3N force would give, because it depends on the reference state.
- The test has two limits. The NN-only system is a different problem, bound by 140 instead of 89 MeV. And B0 - B2 is -25 keV in N7 with the 3N force although both have the same reference, so part of the offset has another cause.

### Cost and storage cut

- The time per step depends on the three-body truncation and e_small, not on the basis (products/Q3/N7_COSTS.md). For NNLOsat on 32 threads: 16O (4,12) 1.7 h at e_small 6 and 2.4 to 2.8 h at e_small 8; 16O (6,9) at e_small 8 5.1 to 5.8 h; 40Ca (4,9) about 0.9 h and 1.6 h (time.txt of runs/Q3/{q3-nnlo-a,q3-nnlo-b,q3-ca-nnlo2}). (6,12) at e_small 8 takes 31 to 36 h (q3-l4-xl8).
- **The cut n(1-n) >= eps is not used for production.** It misses 0.01 MeV at every eps down to 1e-8: 0.020 to 0.033 MeV at (4,12) and 0.114 to 0.193 MeV at (6,12). At equal storage the density bases have no consistent advantage (F-Q3-015, checked).
- **The correction depends on the Magnus scheme:** without splitting, dE_N7 at (4,8) and e_big 8 is 0.3 MeV larger (F-Q3-012, checked). Its sign is not established for EM1.8/2.0.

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
- **Basis dependence of IMSRG(2) in one space has two parts** (F-Q4-021, numbers checked, wording corrected after the check). HF, B2, and B3 share the reference: with the default splitting B2 lies 139 to 332 keV above HF for EM1.8/2.0 and 0.53 to 1.12 MeV for NNLOsat, and without splitting they agree within 11 keV at emax 10. So this part measures the sensitivity to omega_norm_max, not the orbitals. The energies themselves move by 0.04 to 2.1 MeV when the splitting is removed, and that is the uncertainty to quote. B1 has another reference: its gap to B2 for NNLOsat grows without splitting, from 1.34 to 1.64 MeV in 16O and from 4.94 to 5.92 MeV in 40Ca.
- **Condition for the frozen form** (F-Q4-020): in calcium with EM1.8/2.0 at 14 -> 8, frozen orbitals from a density at e_dens 10 lie 100 to 358 keV above the hybrid ones, for the MP2 and the IMSRG(2) density alike. The cause is the smaller density space, not the type of density. Likely mechanism: the holes of the e 10 solution differ slightly from those at e 14 and leave occupation in the particle block (tested on the orbitals only).
- **What limits the answer:** for NNLOsat no IMSRG(2) run can say whether B1 or B2/B3 is closer to the exact energy. At emax 4 the gap does not shrink in IMSRG(3)-N7, and the dropped part of the 3N force is the first candidate for its cause (Q3, F-Q3-022, open).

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

**Answer: MP2 density in the full e_big 14 space, frozen natural orbitals, HF reference, one pass, and extra cost into e_small.** Likely. The recipe with all costs is Q5's knowledge/recipe.md; the list for the new code is HANDOVER.md.

- **Cost per run** with B3 (CPU node-hours, 16O / 40Ca / 48Ca, EM1.8/2.0): 14 -> 8 0.24 / 0.29 / 0.30; 14 -> 10 0.30 / 0.35 / 0.37; 14 -> 12 0.50 / 0.60 / 0.63. NNLOsat costs the same within 0.02.
- **Which e_small:** 10 leaves a step to 12 of -4 / -113 / -246 keV for EM1.8/2.0 and -28 keV for 16O NNLOsat. 40Ca NNLOsat needs 12: the step from 10 to 12 is still -1.4 MeV.
- **A larger e_small beats a better density** where both were compared. NNLOsat, frozen form, at e_small 8: the best cheap IMSRG(2) density gains 72 keV in 16O and 1.26 MeV in 40Ca, e_small 10 gains 278 keV and 9.99 MeV (F-Q5-008, numbers checked). EM1.8/2.0 in calcium: 57 and 8 keV against 1.3 and 2.3 MeV (F-Q5-002, checked). In 16O EM1.8/2.0 no order follows.
- **If an IMSRG(2) density is wanted,** compute it in the truncated MP2 basis (B2, 14 -> 10) with omega_norm_max 1.0, in one run that also writes its basis: 0.9 to 1.5 CPU node-hours (F-Q5-006, F-Q5-009, checked). For NNLOsat it gives energies 0.25 to 1.95 MeV below those from the HF-basis density at emax 10 (F-Q5-008).
- **One pass is enough** at e_dens 10 in the hybrid form: a second pass moves the NNLOsat energies by 15 to 74 keV, at most 0.6% of the step from e_small 6 to 8 (F-Q5-010, checked).
- **Rejected:** eta_criterion 1e-2 for the density (saves 7%, shifts 40Ca NNLOsat by up to 146 keV, F-Q5-004) and the composite density (no advantage for its cost in 16O, F-Q5-007).
- **For IMSRG(3)**: For a direct run at e_small 6 or 8 in 40Ca NNLOsat, and at e_small 4, an IMSRG(2) density is worth its cost. The route of D-003 avoids it; it passed its test from e_small 6 to 10 in 40Ca (0.146 MeV with B3) and is a recommendation for energies with B3, from e_small 6 at (4,9) and from e_small 8 at (6,9) and larger, same splitting scheme on both sides. At (6,9) the route from e_small 8 misses the direct e_small 10 run by 0.051 MeV with B3 (from e_small 6 by 0.326, above the limit; D-003 addendum of cycle 12). B3 at e_big 14 in N7 misses 0.117 MeV from e6 (q3-eb14).

## Open risks

1. **The three-body truncation of IMSRG(3)-N7 is not converged** in any case. For NNLOsat, emax_3body_imsrg 4 -> 6 at e3max_imsrg 9 moves dE_N7 by 1.2 to 1.4 MeV in 16O and 2.3 to 2.5 MeV in 40Ca (B3 2.471 at e6); (4,9) -> (4,12) moves it by 2.4 to 3.0 MeV in 40Ca.
2. **The dependence of dE_N7 on e_small grows with the three-body space in 40Ca** (step e6 -> e8 0.07 to 0.16 MeV at (4,9), 0.21 to 0.36 at (6,9)); the 16O growing-space test does not show it (-0.043 MeV in B3). The step e8 -> e10 at (6,9) is small again (0.004 to 0.070 MeV, runs/Q3/q3-ca69-e10), so the route from e_small 8 holds at (6,9). Not tested: B4 at (6,9) e_small 10; a larger three-body space in 40Ca ((8,9) or e3max_imsrg 12) at e_small 10, and any unsplit control at (6,9).
3. **The recommended basis (B3, e_big 14) was run in N7 only for 40Ca NNLOsat at (4,9) and 16O EM1.8/2.0** (q3-eb14); it behaves like the e_big 10 bases there.
4. **The NNLOsat gain of Q2 depends on e_dens:** with e_dens 10 at e_big 12 it is lost at e_small 8 and 10; with e_dens 12 it returns (16O B4/B1 0.48 at e_small 8, 40Ca 0.74; F-Q2-018, F-Q2-019).
5. **Pure and hybrid orbitals disagree in one and the same space** for NNLOsat by 1.3 to 1.6 MeV (16O) and 4.9 to 5.9 MeV (40Ca). IMSRG(3)-N7 at emax 4 does not remove the gap. The energy of the recommended recipe carries this as an uncertainty of the reference state.
6. **Splitting of Omega** shifts total energies by up to 2.1 MeV (40Ca NNLOsat, e_big 10) and decides the size of small differences in dE_N7. Which scheme is closer to exact is not known. The unsplit NNLOsat runs in N7 warn that the commutator series was not converged.
7. **Wording after checks.** Many findings were narrowed after their check and not checked again. The numbers are confirmed, the final sentences are the threads' own.
8. **The N7 offset between bases at e_small 10 is larger than in IMSRG(2)** in 40Ca NNLOsat: B4 - B1 +0.082 and B5 - B2 +0.239 MeV against -0.035 and +0.045 MeV (F-Q3-023, addendum of cycle 26; nucleus corrected after Q3's check of cycle 33). At (6,9) B5 - B2 in E(N7) is +0.331 MeV at e_small 10 (F-Q3-023, addendum of cycle 33), so the offset grows with the three-body space. The one-body space is equal, so the three-body truncation (4,9) or the splitting picks up the choice of orbitals. Not tested.
9. **Unused compute.** CPU 1145 of 3200 and GPU 15 of 15000 node-hours are used at hour 187, with nothing running (nat.py jobs); every thread finished inside its cap. The budget did not limit any answer; the open risks above are limits of method and of the three-body truncation, not of node-hours.
10. Runs at emax 10 and above without the stack setting and without a repeat are not individually proven; all 31 repeat pairs with rc 0 agree (F-D1-008).

## Disagreements between threads

- **An IMSRG(2) density for IMSRG(3) in 40Ca NNLOsat.** Q5's recipe recommends one, because B5 lies 1.8 MeV below B3 at e_small 6. D-003 offers another route for energies: the correction from e_small 6 misses the direct value at e_small 8 by 0.10 MeV, and the slowly converging part is IMSRG(2). From e_small 6 to 10 the miss is 0.146 MeV with B3 at (4,9) (D-003, addendum of cycle 8); at (6,9) the route starts at e_small 8 (miss 0.051 MeV, addendum of cycle 12). So for energies the route is preferred over a density run, within its limits. For a direct N7 run at small e_small the density row of Q5 stays.
- **B4 or B3 for hard interactions at small e_small.** Q2 finds the smallest energy truncation error for B4. Q4 recommends B3, because it keeps the HF reference. In 16O NNLOsat at e_small 8, T is 110 (B4) and 181 keV (B3). B3 is carried forward: it needs no IMSRG(2) density, its radius error is smaller (9.4 against 14.7 in 1e-4 fm), and the choice between the two reference states is open. Q3 runs both.
- **Occupation loss against energy.** By Q1's measure MP2 orbitals are worse for 40Ca than for 16O with NNLOsat (4.8e-2 against 1.0e-2 particles at e_small 6), but the relative energy gain from the IMSRG(2) density is smaller in 40Ca (15 against 40% for B4/B1). In absolute terms it is larger: 8.2 against 1.4 MeV. Truncation to e_small 6 itself costs 46 to 55 MeV in 40Ca, so the choice of orbitals is a small part of it.

## Parked

- Perturbative triples (Matthias, 2026-12-17). No finding or verdict uses them. For the new code: the present routine uses only the last piece of a split Magnus operator (F-Q3-003).

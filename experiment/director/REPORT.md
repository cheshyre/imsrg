# Cross-thread report

At run hour 35 (2026-12-19T00:07Z) the first gain of the IMSRG(2) density in energy has appeared, in 16O only: at e_big 12 with EM1.8/2.0, the hybrid basis from the IMSRG(2) density (B5) has 34 to 36% less energy error than MP2 natural orbitals (B1) at e_small 8 and 10, and 4% less at e_small 6. The numbers are checked (F-Q2-003); the meaning is open. The gain is 0.06 to 0.08 MeV, smaller than two known scheme effects, and two controls are missing. In 40Ca and 48Ca the energy error changes by less than 10%.

Director cycle 3. Sources: each thread's ANSWER.md, STATUS.md, findings, and data tables as read in this cycle. "Checked" means that a second agent recomputed the finding from raw outputs. "Director's reading" means that I read the energies from out.txt myself and no second agent checked them.

| Question | Current answer | Confidence |
|---|---|---|
| Q1: where do MP2 natural orbitals fail? | For NNLOsat: they miss 24 to 80 times more IMSRG(2) occupation than for EM1.8/2.0 at e_small 6 | established at ħω 16, with IMSRG(2) as the reference |
| Q2: does the IMSRG(2) density give a better truncated basis? | 16O: yes at e_small 8 and 10, no at 6. Calcium: not in energy; charge-radius error 10 to 40% smaller | 16O likely against HF and open as a truncation gain; calcium established at e_big 10; NNLOsat open |
| Q3: does the gain carry over to IMSRG(3)? | Not decided: the three-body truncation is not converged, and the correction depends on the Magnus splitting | open |
| Q4: which orbitals for occupied states and reference? | B2 (2024 hybrid) for EM1.8/2.0; frozen orbitals (B3) within 28 keV of it | likely for EM1.8/2.0, open for NNLOsat |
| Q5: cheapest recipe? | Started in this cycle | open |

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
- Open: e_small 10 for the hard interactions (emax 12 densities are queued on GPU nodes).

## Q2: Does the IMSRG(2) density give a better truncated basis?

**Answer: it depends on the nucleus and on e_small.** In 16O the energy error falls by about a third at e_small 8 and 10. In calcium it does not change by more than 10% (established at e_big 10). Whether the 16O gain is a better space is open.

- T4 passes: the relative difference between IMSRG(2) and MP2 densities falls linearly with the interaction strength in 16O at emax 4 (F-Q2-001, checked).
- **16O, EM1.8/2.0, e_big 12**, against HF-basis IMSRG(2) at emax 14 (-127.201031 MeV). F-Q2-003 (likely, checked), runs/Q2/p12s and runs/Q4/ref14; I recomputed the energies from out.txt with the same result. The input differs only in basis, density file, and e_small:

| e_small | Error B1, B2, B4, B5 (MeV) | B4/B1 | B5/B1 |
|---|---|---|---|
| 6 | 0.641, 0.657, 0.598, 0.618 | 0.93 | 0.96 |
| 8 | 0.217, 0.207, 0.155, 0.140 | 0.71 | 0.64 |
| 10 | 0.172, 0.151, 0.131, 0.114 | 0.76 | 0.66 |

- The charge-radius ratios B5/B1 are 0.28, 0.65, and 0.79. The 30% criterion in both quantities is met only at 12 -> 8, in 1 of the 5 cases with EM1.8/2.0. The radius errors are 0.001 to 0.005 fm and do not converge with e_small, so the radius part is weak evidence.
- Harder interactions in 16O at 10 -> 8, against HF at emax 10 (F-Q2-004, checked): B5/B1 in energy is 0.65, 0.64, and 0.64 for EM1.8/2.0, EM2.0/2.0, and EM2.2/2.0. The relative gain does not grow with hardness in this series. NNLOsat has no B4 or B5 result in 16O yet.
- **Calcium** (F-Q2-002, established), EM1.8/2.0, e_big 10. Ratios of absolute errors to B1:

| Case | Energy B4, B5 | Charge radius B4, B5 |
|---|---|---|
| 40Ca, e_small 6 | 1.005, 1.005 | 0.73, 0.60 |
| 40Ca, e_small 8 | 0.95, 0.91 | 0.83, 0.85 |
| 48Ca, e_small 6 | 1.003, 1.005 | 0.78, 0.70 |
| 48Ca, e_small 8 | 0.96, 0.96 | 0.90, 0.90 |

- A plausible reading, not tested: where truncation itself costs many MeV (calcium, e_small 6), the choice of orbitals is a small part of the error. Calcium at e_small 10 is the test (queued).
- **Why the 16O gain is not a verdict yet:**
  1. IMSRG(2) depends on the basis even without truncation. In 16O at 8 -> 8, B1 and B2 lie 0.15 and 0.13 MeV above the HF basis (F-Q4-013). The remaining errors at e_small 8 and 10 have this size. B5 may keep a better space, or only have a smaller offset. The control (B4, B5 at 8 -> 8 and 12 -> 12) is queued.
  2. The result may depend on the splitting of the Magnus operator. At 8 -> 6 the B5 - B2 difference is -36 keV with splitting and -5 keV without (director's reading of runs/Q3/q3-spl-i2). Q2 is told to repeat the 10 -> 8 comparison without splitting.
  3. The steps of each basis against itself support part of the gain: from e_small 8 to 10, B1 moves by -46 keV, B2 by -56, B4 by -24, and B5 by -26 keV (derived from the same runs).
- Queued: B4 and B5 at e_big 14 for 16O, 40Ca, and 48Ca with e_dens 8, 10, and 12 (48Ca: 8 and 10), the hard interactions, and a frozen-orbital pair that isolates the density.

## Q3: Does the better basis carry over to IMSRG(3)?

**Answer: open.** The verdict will rest on IMSRG(3)-N7 energies only. The numbered findings are checked; they hold for 16O, EM1.8/2.0.

- **No three-body truncation is converged.** From (6,9) to (6,12), dE_N7 at e_small 6 moves by -0.48 MeV in B0 and -0.54 MeV in B2. From (4,12) to (6,12) it moves by +0.02 MeV (B0) and -0.28 MeV (B2) (F-Q3-008, F-Q3-011).
- **The correction depends on the Magnus scheme** (F-Q3-012, likely, not checked by a second agent; my own reading of the runs gives the same numbers; 16O, 8 -> 6, truncation (4,8)):

| omega_norm_max | E(IMSRG(2)) B2, B5 (MeV) | dE_N7 B2, B5 (MeV) | B5 - B2 in dE_N7 |
|---|---|---|---|
| 0.125 | -126.384, -126.420 | +0.423, +0.405 | -0.019 |
| 50000 (no splitting) | -126.806, -126.811 | +0.736, +0.683 | -0.053 |

  The default value 0.25 gives the same dE_N7 as 0.125 within 0.1 keV. So the split result is stable against the size of the pieces, but it differs from the unsplit one by 0.3 MeV. At (4,12) the unsplit runs reached their time limit; their last values point to the same shift. The truncation step (4,8) -> (4,12) changes by 3% at most, so the verdict will compare steps and not values. Every dE_N7 of the study therefore needs a scheme uncertainty. Its sign is not established.
- **Flat in e_small, but not evidence of a gain:** at fixed (4,12) or (6,9), dE_N7 in B2 changes by 0.016 MeV or less per step of 2 in e_small; B0 changes by 0.02 to 0.18 MeV (F-Q3-005, F-Q3-009). The new (6,12) runs agree: B2 gives -0.414 MeV at e_small 6 and -0.419 MeV at 8, B0 gives +0.081 and +0.165 MeV (Q3's data/n7_correction_cycle12.csv, not checked). Freezing HF orbitals at emax 14 does not give this flatness (F-Q3-010). The cause can be the small fixed three-body space together with a nearly complete two-body space.
- **IMSRG(2)-density orbitals, pilot at e_big 8:** the same e_small steps as MP2 orbitals (F-Q3-006), and steps in the three-body truncation that are 4 to 13% smaller from (4,8) on (F-Q3-007). This is too small to change which spaces are needed. The advantage comes from e3max_imsrg; the clean step (4,9) -> (6,9) is the same in all four bases within 0.005 MeV (F-Q3-013, not checked).
- **Cost:** the time per step depends on the three-body truncation only; a natural-orbital basis adds only its setup (products/Q3/N7_COSTS.md).
- Next: calibration of D2's storage cut (q3-cut1), then (6,15); B4 and B5 at e_big 10 and 14.

## Q4: Which orbitals should the occupied states and the reference use?

**Answer: likely B2 for EM1.8/2.0, with B3 within 28 keV of it; open for NNLOsat.**

| Claim of the 2024 paper | EM1.8/2.0 | Hard interactions (16O) |
|---|---|---|
| H1: the hybrid converges like pure natural orbitals | supported, within 65 keV and 0.004 fm up to e_small 10 (F-Q4-004, F-Q4-014) | DN2LOGO394 within 80 keV; NNLOsat: B2 lies 2.07, 1.51, 1.48 MeV above B1 at e_small 6, 8, 10 (F-Q4-007, F-Q4-014) |
| H2: orthogonalization changes little | supported, at most 4.1e-4 of the norm (F-Q4-009); Loewdin not tested | 1.3e-3 for DN2LOGO394; not supported for NNLOsat, 2.9e-2 |
| H3: the HF reference avoids an energy shift | supported; the B1 shift is +86, +171, +312 keV in 16O, 40Ca, 48Ca (F-Q4-002) | open; the B1 shift is 2.64 MeV for NNLOsat (F-Q4-007) |
| H4: e_big 16, e_small 10 is converged for 48Ca | supported: e_small 10 -> 12 gives -258 keV, +0.0008 fm, skin -0.0009 fm (F-Q4-005); E3max was not varied | not tested |
| H5: ordering by occupation is right | supported; energy ordering is worse by 0.4 to 4.4 MeV (F-Q4-001, F-Q4-003) | supported against energy ordering, worse by 0.35 to 14.5 MeV (F-Q4-011); the signed order is worse at e_small 8 by 0.03 to 2.9 MeV (F-Q4-015) |

F-Q4-014 and F-Q4-015 are checked (likely).

- **The B1 - B2 gap for NNLOsat is not a truncation error alone.** Without any truncation (8 -> 8), B2 lies 1.05 MeV (16O) and 3.88 MeV (40Ca) above B1 (F-Q4-013, likely). From e_small 8 to 10 the gap changes by only 30 keV (F-Q4-014). So convergence in e_small may not decide between B1 and B2. The test at 12 -> 12 is queued.
- **Frozen orbitals (B3)** agree with B2 without truncation: within 1 keV for EM1.8/2.0 and DN2LOGO394, 18 and 30 keV for NNLOsat in 16O and 40Ca (F-Q4-013). At e_big 14 and e_small 10 they differ by at most 26 keV in five cases. Only at NNLOsat with e_small 6 does the choice matter, by 2 MeV.
- **The gaps for NNLOsat do not depend on ħω:** they change by less than 90 keV between ħω 12, 14, and 16 (F-Q4-012, likely).
- **Large negative occupations are not the cause of the B2 offset:** putting them last makes B2 worse, not better (F-Q4-015).
- **Basis dependence of IMSRG(2):** in the same emax 12 space, B2 lies 330 keV above the HF basis for 48Ca (F-Q4-006). This is larger than most differences between B1, B2, and B3. A natural-orbital basis should be judged against itself at larger e_small, with this offset given separately.
- In 16O with EM1.8/2.0, HF at emax 10 is within 34 keV of the emax 14 value, and B1 and B2 at e_small 10 are 167 and 147 keV away. The gain of natural orbitals there is at e_small 8 and below (F-Q4-006).

## D1: basis tooling

- **One build for all threads: 43f9269** (products/D1/BUILD). Its 8 tests give the known digits (F-D1-011, checked). It contains D2's storage cut and radius fix.
- The code writes the MP2 density, reads a density, and builds pure, hybrid, and frozen natural orbitals (F-D1-001, F-D1-002, checked).
- **A density from a smaller space works.** A full emax 8 density read at emax 10 and 14 gives the known B1 energy to 9 decimals at every flow step (F-D1-009, checked, 16O, pure natural orbitals). The hybrid at different emax has no known answer; only its equal-emax case is tested (F-D1-004).
- It carries natural-orbital occupations into truncated spaces. Without `NAT_occ_imsrg=true`, OccNat3Cut removes all of IMSRG(3) there (F-D1-003, checked).
- **The crash after flow step 0** is likely an overflow of the 2 MB OpenMP thread stack in LibSci's dgemm (F-D1-005). With `OMP_STACKSIZE=1G`, NN+3N runs that had crashed finish (F-D1-010, likely). That the setting is the reason is inferred; a control without it is queued.
- The GPU build gives no gain for truncated natural-orbital runs: the offload switches itself off there (F-D1-007).

## D2: three-body storage cut

- One list of kept orbit triples in `ModelSpace::Setup3bKets` cuts the stored three-body elements. It gives the same energy (1e-9 MeV) and radius (1e-6 fm²) as full storage with projection, in every finished pair (F-D2-011 to F-D2-017, checked). The pairs are in 16O except one in 48Ca, whose list removes only 1 of 1540 triples, a weak test.
- Both sides of that comparison use the same commutator code, so it proves that the cut is consistent, not that the commutators are right. The independent m-scheme reference covers 6 of 7 commutators and only lists without repeated orbits (F-D2-007, F-D2-010).
- **IMSRG(3) radii from builds without commit 97a9ca8d are wrong** when the Magnus operator is split; in one test a third of the IMSRG(3) correction was lost. Energies are not affected (F-D2-012, checked). No finding of Q3 uses radii.
- Product: products/D2/BUILD (c63d4c3).

## Q5

Activated in this cycle. First steps: cheaper densities (looser `eta_criterion`), a cost table, and a first recipe with each step marked as shown, likely, or open. The dependence on e_dens comes from Q2's queued runs.

## Open risks

1. **The 24-hour gap** (about 2026-12-19 08:00Z to 2026-12-20 10:00Z): no agent runs. Jobs of one set can fail for a shared reason without anybody noticing until Sunday. Sets with dependencies on a calibration (Q3's cut) may turn out void.
2. **Queue.** NERSC gives age priority to only two jobs per QOS (measured: MaxJobsAccruePU 2). Our 40 to 50 regular jobs start in pairs, in the order of submission. The driver also refuses new jobs at 90 pending, and that limit is reached: four jobs of Q3 and one of Q2 wait for places. The compute budget is not the limit: 556 of 3200 CPU and 44 of 15000 GPU node-hours are used at hour 35 (driver's table).
3. **Small gains against scheme effects.** The 16O gain (0.06 to 0.08 MeV) is smaller than the basis dependence of IMSRG(2) (0.13 to 0.15 MeV) and the splitting effect (0.42 MeV in E(IMSRG(2))).
4. **Q3 may not converge** in the three-body truncation within the run. A fallback form of the verdict is fixed (DIRECTIVES.md, Q3.5).
5. **No converged NNLOsat reference.** The HF result for 16O falls by 2.8 MeV from emax 8 to 10. The emax 12 and 14 runs are queued.
6. **Wrong numbers without a crash: mostly settled.** Seven finished runs at emax 10 and 12 made without the stack setting agree with a repeat in the energy at every flow step (F-D1-008, likely). Five such runs were repeated with the setting, and they agree exactly (F-D1-010, F-Q4-014). Runs without a repeat are not individually proven.

## Disagreements between threads

- **Basis to carry forward for hard interactions.** B1, B2, and B3 differ by up to 2 MeV for 16O NNLOsat at e_small 6, and there is no converged reference. Q3 uses EM1.8/2.0 only and stays with B2, where B2 and B3 agree within 28 keV.
- **Occupation loss against energy.** By Q1's measure MP2 orbitals are far worse for 40Ca NNLOsat, but the energies of Q2 at 8 -> 6 improve by only 10% with the IMSRG(2) density (B4/B1 0.905, Q2's table, not checked). This is the most interesting open point of Part A. A possible reason is that truncation to e_small 6 itself costs 31 MeV there, so the choice of orbitals inside that space is a small part of the error (not tested).

## Parked

- Perturbative triples (Matthias, 2026-12-17). No finding or verdict uses them. For the new code: the present routine uses only the last piece of a split Magnus operator (F-Q3-003).

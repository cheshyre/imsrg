# Handover: what the new production code has to implement

Director cycle 7 (run hour 91), updated through cycle 16 (hour 214). All threads are closed; no item waits for a run. Findings are in experiment/threads/<thread>/findings on the branch nat-experiment/<thread>; D-00x are in experiment/director/findings.

The recommended calculation is IMSRG(2) in frozen natural orbitals from the MP2 density: large space e_big 14, truncation to e_small 10 (12 for 40Ca with NNLOsat), HF reference. It needs one new orbital construction and no IMSRG(2) density.

## Needed

| Item | What to build | Evidence |
|---|---|---|
| 1. Frozen natural orbitals | Keep the HF holes. Diagonalize only the particle-particle block of the MP2 density in the HF basis of the full e_big space. Keep pure and hybrid natural orbitals beside it for comparison | F-D1-002; F-Q4-008, F-Q4-017; D-001; F-Q4-020 (density from e_dens 10 instead of the full e_big 14 puts frozen orbitals 100 to 358 keV above the hybrid in calcium). For NNLOsat it lies 0.02 to 5.3 MeV below the hybrid at e_small 6 and 8, for EM1.8/2.0 within 29 keV of it |
| 2. Ordering | Order by descending absolute occupation in each (l, j, tz) channel. Print signed occupations. Say explicitly what happens with negative ones | F-Q4-001, F-Q4-003 (energy ordering is worse by 0.4 to 4.4 MeV); F-Q1-008, F-Q1-011 (negative MP2 occupations down to -1.8e-2 for NNLOsat, not converged up to emax 12); F-Q1-013 (absolute order costs up to 1.7 times the best choice in 16O NNLOsat at emax 12; a signed order is worse from e_small 6 on) |
| 3. Density as an input | One replaceable function that returns the one-body density in the HF basis. Everything after it stays the same | F-D1-001 |
| 4. Occupations in truncated spaces | Carry the natural-orbital occupations into the truncated model space, separate from the reference occupations 0 and 1 | F-D1-003: without this an occupation cut removes all of IMSRG(3) |
| 5. Splitting of the Magnus operator | Make the threshold a stated input, print the number of pieces, and compare runs only at equal threshold | F-Q2-010, F-Q2-015, F-Q2-017, F-Q4-021: without splitting, HF, hybrid, and frozen orbitals agree within 11 keV in equal spaces at emax 10; with the default they differ by up to 1.1 MeV. Which scheme is more accurate is not known |
| 6. IMSRG(3)-N7 correction from a small space (recommended within limits) | Print E(IMSRG(2)) and the N7 correction separately at equal splitting, so that the correction from e_small 6 or 8 can be added to IMSRG(2) at large e_small | D-003: from e_small 6 to 8 within 0.16 MeV (16O, 40Ca NNLOsat, e_big 10); from 6 to 10 in 40Ca NNLOsat within 0.146 MeV with B3 and 0.07 to 0.23 MeV in the other bases ((4,9), default splitting; addendum of cycle 8). Numbers checked. Withdrawal tests passed (addendum of cycle 9): growing three-body space in 16O B3 -0.043 MeV (q3-nnlo-89), unsplit B3 in 40Ca step +0.031 MeV, e_big 14 misses 0.117 MeV from e6 (q3-eb14). At (6,9) in 40Ca the step e6 -> e8 is 0.275 MeV (B3, checked; not resolved against the splitting), so start the correction at e_small 8 when the three-body space is (6,9) or larger. Tested at (6,9) from e_small 8 to 10: miss 0.051 MeV with B3, 0.004 to 0.070 over four bases; from e_small 6 0.326 (runs/Q3/q3-ca69-e10; D-003 addendum of cycle 12, F-Q3-023 addendum of cycle 33, checked) |
| 7. Three-body storage | One list of kept orbit triples in the model space; storage follows from it. Emax, E3max, and occupation cuts are all such lists. Apply the list when the separate IMSRG model space is built (truncate path), not to a model space whose operators already exist, or storage stays at full size | F-D2-004, F-D2-011 to F-D2-019; cut-design.md of D2. At (6,12) in 16O the peak memory falls from 47 to 28 GiB. The occupation cut n(1-n) costs 0.11 to 0.19 MeV there at eps 1e-8, so it is no default (F-Q3-015) |
| 8. Operators with split Omega | Every operator must pass through all pieces of Omega, three-body pieces included | F-D2-012 (radii were wrong until commit 97a9ca8); F-Q3-003 (the perturbative triples use only the last piece; parked, no result rests on them) |
| 9. Failure behaviour | A failed trace or particle-number check stops with a nonzero exit code. Copying a model space copies its orbit lookup. The BLAS thread stack is set by the program (or a BLAS that packs on the heap is used) | F-D1-004, F-Q5-004; F-D1-005 (likely) |

## Where the prototype is (code pointers from D1 and D2 ANSWER.md; names checked by the director in cycle 15 with git grep on commit 43f9269)

| Piece | Location | Source |
|---|---|---|
| Density hook | `HFMBPT::GetDensityMatrix`; diagonalization, ordering, and the hybrid act downstream of it | D1 ANSWER.md, F-D1-001 |
| Frozen orbitals, occupations in truncated spaces | flags `NAT_frozen`, `NAT_occ_imsrg=true`, `NAT_occ_recompute` (occ_nat re-attached to orbitals after re-sort and hybrid step) | D1 ANSWER.md, F-D1-002, F-D1-003, F-D1-011 |
| Density from another space | `NAT_density_basis=transform` (example arguments: runs/Q5/onerun/nnlosat_ca40_B5f_eb14_tb10_es8_w1/args.txt) | D1 ANSWER.md, F-D1-009, F-D1-012 |
| Kept-triple list | `ModelSpace::Setup3bKets`, option `threebody_cut` (e.g. `occnat`); scratch-write fix 97a9ca8 | D2 ANSWER.md, F-D2-012, F-D2-018 |
| Builds | merged build 43f9269 (products/D1/BUILD; D1 and the n(1-n) cut of D2); c63d4c3 (products/D2/BUILD, for dE and thesis lists) | D1, D2 ANSWER.md |
| Description | knowledge/nat-construction.md (D1); knowledge/three-body-storage.md, existing-cuts.md, cut-design.md, tools/count3b.py (D2) | D1, D2 ANSWER.md |

All five flags are in commit 43f9269 (src/Parameters.hh, src/imsrg++.cc; `threebody_cut` also src/ThreeBodyCut.cc, `NAT_density_basis` also src/HFMBPT.cc), reachable from branch nat-experiment/D1.density-io. They are not in the source trees of the lead branches (nat-experiment/D1, D2, director), which carry only `GetDensityMatrix` and `Setup3bKets`. Builds: /pscratch/sd/h/heinzm/nat-study/builds/<commit>/libsci-zen3/imsrg++.

## How to reproduce one recommended run (read by the director in cycle 16 from the run's own files)

Example: 16O, EM1.8/2.0, B3, e_big 14, e_small 10, run directory runs/Q4/hard10/em1820_o16_B3_eb14_es10 (job script runs/Q4/hard10/job_002.sh, written by `nat.py bundle`, layout cpu-4x32).

- Binary: /pscratch/sd/h/heinzm/nat-study/builds/e0f6d48/libsci-zen3/imsrg++ (exists, checked this cycle). Environment: `OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1`, pinned to 32 cores plus their hyperthreads (`taskset -c 64-95,192-223`), four such runs on one CPU node.
- Arguments (args.txt): `A=16 reference=O16 valence_space=O16 2bme=.../1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=.../1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=NAT emax=14 emax_imsrg=10 NAT_frozen=true` (matrix elements under /pscratch/sd/h/heinzm/MEs). The basis choice is `basis=NAT` plus `NAT_frozen=true` (B3); `use_HF_reference_in_NAT=true` instead gives B2 (hybrid), neither gives B1 (pure), all three seen in the job scripts of runs/Q4/hard10. e_big is `emax`, e_small is `emax_imsrg`.
- Result (out.txt, measured): rc 0; last flow step 136 at s = 65.95; Core Energy = -127.054812 MeV; wall time 1:10:57; peak resident memory 80.5 GB (time.txt) or 78.7 GB (code's own count). Derived cost: 1.18 h on a quarter node = 0.30 CPU node-hours, equal to the recipe table.
- For a check of a new code: the same arguments must give the same core energy at equal splitting (default `omega_norm_max`, not set here). Use the e_small and e_big scans in runs/Q4/{b3h2,hard10,hard12,ca40h,ca48b3} for the other nuclei and interactions.

## Only if a density beyond MP2 is wanted

A better density lowers the energy at small e_small for hard interactions only. For EM1.8/2.0 it brings no useful gain (Q2).

| Item | What to build | Evidence |
|---|---|---|
| 10. Where to compute it | In the truncated MP2 basis (14 -> 10), not in the HF basis at emax 10. The density space must not be much smaller than e_big | F-Q5-006, F-Q5-008: for NNLOsat 0.25 to 1.95 MeV lower. F-Q2-018, F-Q2-019: at e_big 12 an e_dens 10 density loses the NNLOsat gain at e_small 8 and 10 (B5/B2 2.1 and 15 in 16O), e_dens 12 restores it |
| 11. Write density and orbitals together | One run writes both. Read them in a larger space through the oscillator basis | F-Q5-009, F-D1-009, F-D1-012. The hybrid and frozen forms at different emax have no known answer to test against |
| 12. Cheaper settings | omega_norm_max 1.0 for a density that serves as a basis only: about half the commutators, energies within 11 keV | F-Q5-004, F-Q5-009 |
| 13. No iteration loop | One pass is enough at e_dens 10 in the hybrid form | F-Q5-010 |
| 14. One adjoint pass instead of one transformation per matrix element | The present code transforms 190, 322, or 504 operators at e_dens 8, 10, 12. The expectation value is linear in the operator, so one adjoint pass should give all elements | Idea, not tested |

## Tests to carry over

| Test | Known answer |
|---|---|
| Density written and read back gives the same natural orbitals | Equal E0 at 9 decimals (F-D1-001) |
| Density from a smaller space, pure natural orbitals | Equal E0 at every flow step (F-D1-009, F-D1-012) |
| Trace, block structure, radius from the density against the evolved operator | F-Q1-001 |
| IMSRG(2) density goes to the MP2 density in the perturbative limit | F-Q2-001 |
| HF, hybrid, and frozen orbitals in one equal space without splitting | Energies within 11 keV at emax 10 (F-Q4-021, numbers checked) |
| Three-body cut in storage against projection of full storage | Energy to 1e-9 MeV, radius to 1e-6 fm² (F-D2-013 to F-D2-018) |

## Not proven

- The independent m-scheme test of the three-body commutators covers 6 of 7 and only lists without repeated orbits (F-D2-007, F-D2-010).
- No three-body truncation of IMSRG(3)-N7 is converged.
- Pure and hybrid orbitals give different energies in the same space for NNLOsat (1.3 to 1.6 MeV in 16O, 4.9 to 5.9 MeV in 40Ca). The normal ordering of the three-body force is a candidate for the cause (F-Q3-022, open).
- All tests use ħω = 16 MeV except part of Q1.
- e_small 10 is measured only at emax 12 for the occupation loss (Q1); its convergence in emax is not tested.
- The recommended basis B3 at e_big 14 was run in IMSRG(3)-N7 only for 40Ca NNLOsat at (4,9) and 16O EM1.8/2.0 (runs/Q3/q3-eb14).
- In 40Ca NNLOsat at e_small 10 the N7 energies of bases that agree in IMSRG(2) differ more (B5 - B2 +0.239 MeV at (4,9), +0.331 at (6,9), against +0.045 in IMSRG(2); F-Q3-023, addenda of cycles 26 and 33). The cause (three-body truncation or splitting) is not tested.

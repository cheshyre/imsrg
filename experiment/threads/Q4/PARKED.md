# Parked items of thread Q4

- H6 (HF orbitals for valence states, 48Ca 2+ in VS-IMSRG; flag `use_HF_valence_in_NAT`): stretch item by charter. Cost: about 4 runs at eb 14 (cpu-4x32, about 4 node-hours) plus a valence-space setup. Not started.
- Crash after flow step 0 (F-Q4-010): likely a 2 MB OpenMP thread stack, caused by an unlimited stack limit passed from the submitting process to the job. Belongs to D1; D1's queued crashD tests it. Cost for Q4: none.
- `occ_nat` is stale in B1 (code reading of baseline and a5f1544, seen in the output): GetNaturalOrbitals sets it before the re-sort by |occupation| and not again, so after a swap the printed occupations belong to other orbitals (runs/Q4/intnat/nnlosat_o16_B1_eb14_es8: position 18 prints 0.013727, the re-sorted value is -0.018042). Energies without OccNat3Cut are not affected; OccNat3Cut and NAT_occ_imsrg would use wrong values in B1. For D1 and Q3. Cost: a one-line fix.
- H2 with symmetric (Loewdin) orthogonalization as a third variant next to Gram-Schmidt and B3: needs a code change and about 2 node-hours (16O NNLOsat and EM1.8/2.0, es 6/8). Only worth it if h5sgn leaves the B2 offset for NNLOsat unexplained.
- (taken up in cycle 7 as set same8) B3 against B2 at e_big = e_small (separates basis dependence from truncation, F-Q4-008): 16O and 40Ca 8 -> 8, below 1 node-hour.
- Which of B1 and B2/B3 is right for NNLOsat (gap of 1.4 MeV in 16O at 12 -> 12, F-Q4-016): needs a method beyond IMSRG(2), for example IMSRG(3)-N7 for 16O in all three bases at equal spaces. Cost not estimated; Q3 reports that no three-body truncation is converged, so it belongs after Q3's verdict.
- (taken up in cycle 14 as set b45c) B5f is 100 (40Ca) and 338 keV (48Ca) above B5h at 14 -> 8 with EM1.8/2.0 and e_dens 10 (F-Q4-018).

- Frozen orbitals from a density with the e_dens holes projected out first (F-Q4-020, tools/clean_holes.py): needs a small code change or a prepared density file, then 2 to 4 runs at 14 -> 8 (40Ca, 48Ca), about 2.5 node-hours. Interesting for Q5's composite density.

Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 and 14->8), builds frozen NAT (B3), and with NAT_occ_imsrg=true sets the OccNat3Cut occupations from the density in truncated IMSRG(3) spaces (without it the cut removes all of IMSRG(3)); densities from another basis (transform) still fail on a parameter bug, fix built but untested. Confidence: established for (a)-(d) and T5, open for the transform.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D1-001 | MP2 density written and read back reproduces built-in B1/B2 (T5) | |dE0| = 0 at 9 decimals for B1 and B2 at 8->6 and 14->8; operator files byte-identical at 14->8 (runs/D1/t5-read, t5-write, ref-b12) | yes (both halves) |
| F-D1-002 | Frozen NAT keeps HF holes; the hybrid removes at most 2.6e-4 of norm per orbital | E_Nat = EHF in B3; B3 is 0.0284 MeV below B2 at 14->8 (runs/D1/fno, ref-b12) | yes |
| F-D1-003 | In truncated IMSRG spaces OccNat3Cut sees occ 0/1 and cuts all of IMSRG(3); NAT_occ_imsrg=true fixes it | D0 (flag off) ||Omega_3|| = 0 at every step; D1 on: kept 1886 of 2099, E0 -121.742968581; D2 (read file) = D1 to 9 decimals (runs/D1/dset) | yes |

Product: `products/D1/BUILD` = builds/a5f1544 since cycle 3 (H2: O_B1_e8_s6 E0 = baseline B1 -126.392345185; T5 tested on e8c2cef), `products/D1/USAGE.md`, `products/D1/TESTS.md`. Later builds: e0f6d48 (NAT_frozen, removed-norm printout), a1e4b71 (NAT_density_basis=transform, untested), a5f1544 (NAT_occ_imsrg, untested; contains all of the above).

## What is still open

- Transform (densities from another basis, B4-B6): a5f1544 reads NAT_density_emax as 0 (string map read with parameters.i), so runs/D1/xform/X_* stop with rc 1. Fixed in 27b2492 (built, CHECK passed, cycle 4); set xform2 (job 63384238, queued) (tasks/D1-3-D/xform2.runs: X_B1/X_B2 8->6 must give B1/B2 E0, X_B1_e10, Y_B1 reading the IMSRG(2) density of O_B1_e8_s6, trace 16 measured) waits for it.
- Crash after flow step 0 (director item 3): no single variable separates the 22 crashing from 8 working runs (data/crash_runs.csv, tasks/D1-3-B). Discriminating sets running: crashA (openblas build), crashB (4 threads), crashC (smaller emax).
- Perturbative triples (director item 4): code computes the [T]-like form from Omega.back() only (tasks/D1-3-C, code reading); ||Omega||^2 scaling is expected for this form. pert_triples_omega=bch (all pieces BCH-combined) in 0fb82ab, build pending, untested.
- Hybrid occ_nat keeps pre-orthogonalization eigenvalues (PARKED.md, code reading).

## For the new production code

- Hook for a density from outside: replace HFMBPT::GetDensityMatrix. Diagonalization, ordering, and the hybrid act downstream and need no change (F-D1-001).
- Frozen NAT means diagonalizing only the particle-particle block of rho in the HF basis (F-D1-002).
- The truncation to emax_imsrg must carry occ_nat, not only occ (F-D1-003, established).
- knowledge/nat-construction.md describes the construction and how to carry a density back to the HO basis.

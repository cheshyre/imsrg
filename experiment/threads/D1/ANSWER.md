Yes for (a), (b), (c), (d): the code writes the MP2 density, reads it back to build pure (B1) and hybrid (B2) natural orbitals (T5 passed exactly at 16O 8->6 and 14->8), builds frozen NAT (B3), and with NAT_occ_imsrg=true sets the OccNat3Cut occupations from the density in truncated IMSRG(3) spaces (without it the cut removes all of IMSRG(3)); densities from another basis (transform) reproduce B1 and B2 exactly at equal emax, and B1 exactly at 8 -> 10 and 8 -> 14. Confidence: established for (a)-(d) and T5, and for the transform at equal emax (16O, emax 8), and for pure natural orbitals at 8 -> 10 and 8 -> 14 (F-D1-009); the hybrid at different emax is untested.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D1-001 | MP2 density written and read back reproduces built-in B1/B2 (T5) | |dE0| = 0 at 9 decimals for B1 and B2 at 8->6 and 14->8; operator files byte-identical at 14->8 (runs/D1/t5-read, t5-write, ref-b12) | yes (both halves) |
| F-D1-002 | Frozen NAT keeps HF holes; the hybrid removes at most 2.6e-4 of norm per orbital | E_Nat = EHF in B3; B3 is 0.0284 MeV below B2 at 14->8 (runs/D1/fno, ref-b12) | yes |
| F-D1-003 | In truncated IMSRG spaces OccNat3Cut sees occ 0/1 and cuts all of IMSRG(3); NAT_occ_imsrg=true fixes it | D0 (flag off) ||Omega_3|| = 0 at every step; D1 on: kept 1886 of 2099, E0 -121.742968581; D2 (read file) = D1 to 9 decimals (runs/D1/dset) | yes |
| F-D1-004 | The transform reproduces B1/B2 at equal emax; the one run at different emax read nothing | dE0 = 0 at 9 decimals for X_B1, X_B2 at 8->6; 0 of 190 entries at 8->10 (runs/D1/xform2) | yes |
| F-D1-005 | The crash after flow step 0 is likely an OpenMP thread stack overflow in LibSci dgemm; OMP_STACKSIZE=1G avoids it | 2 of 2 crashing inputs run with it, same digits as the OpenBLAS build (runs/D1/crashA-D) | yes (status: likely; NN-only inputs) |
| F-D1-006 | Q1's 33 B0 densities can be paired with the HO->HF matrices of Q1's MP2 runs | elementwise agreement to 5e-7, radii to 1.6e-9 (data/transform_pairs.csv) | yes |
| F-D1-007 | An IMSRG(2) density from emax 8 (entries up to e = 6) read at emax 10 gives the known energy; the GPU offload does not run in truncated NAT spaces | dE0 = 0 at 9 decimals at all 125 steps (runs/D1/gset/G_Y_B1_e10_s6) | numbers yes; wording corrected after the check |
| F-D1-008 | Finished NN+3N runs at emax 10 and 12 without the stack setting are reproducible where a repeat exists | 7 Q4 runs: E0 equal at every step, 16O emax 10 also against a GPU run (data/repeat_pairs.csv) | yes (status: likely) |
| F-D1-009 | A full emax 8 density read at emax 10 and 14 gives the known B1 energy (CPU build 916139d) | dE0 = 0 at 9 decimals at all 133 steps, radii equal (runs/D1/xform3) | yes |
| F-D1-010 | In a job submitted with OMP_STACKSIZE=1G two NN+3N inputs that had crashed converge, and two finished runs repeat | 16O B0 emax 10 and 12: equal to Q4/ref12 at all 104 steps (runs/D1/crashF) | first version not confirmed, corrected (status: likely) |

Product: `products/D1/BUILD` = builds/916139d since cycle 10 (baseline digits in runs/D1/xform3/H_B1_e8_s6); before that a5f1544 (H2: O_B1_e8_s6 E0 = baseline B1 -126.392345185; T5 tested on e8c2cef), `products/D1/USAGE.md`, `products/D1/TESTS.md`. Later builds: e0f6d48 (NAT_frozen, removed-norm printout), a5f1544 (NAT_occ_imsrg, tested in dset; its transform does not work), 27b2492 (transform at equal emax, tested).

## What is still open

- Transform: the hybrid (B5) at different emax has no known answer. Build 916139d stops for 21 of Q1's 33 B0 densities (trace limit 1e-8); 43f9269 (limit 1e-6) is built and passed its CHECK; its tests are queued.
- Crash: that the setting is the reason in crashF is inferred; envcheck (63436685) tests whether the export reaches a job, crashG (63428847) is the 2 MB control. Both queued.
- Perturbative triples: parked by Matthias's steering (2026-12-17); needs a run where Omega is never split. pert_triples_omega=bch exists in 0fb82ab (built, CHECK passed), untested and unused. No D1 claim rests on triples.
- occ_nat belongs to other orbitals after the re-sort (B1) and the hybrid step (B2) (code reading, and Q4's output); the new flag NAT_occ_recompute is in build 43f9269 (built; hybrid test in mset, queued).
- One build for all threads: 43f9269 merges the transform fix, D2's product (storage cut, radius fix), and the 1e-6 trace tolerance for read densities. Test set mset (63410817, queued).

## For the new production code

- Hook for a density from outside: replace HFMBPT::GetDensityMatrix. Diagonalization, ordering, and the hybrid act downstream and need no change (F-D1-001).
- Frozen NAT means diagonalizing only the particle-particle block of rho in the HF basis (F-D1-002).
- The truncation to emax_imsrg must carry occ_nat, not only occ (F-D1-003, established).
- Do not let BLAS packing buffers depend on the default thread stack: set the stack size in the program or use a library that allocates on the heap (F-D1-005).
- Copying a model space must copy its orbit lookup, and a failed particle-number check must end with a nonzero exit code (F-D1-004).
- knowledge/nat-construction.md describes the construction and how to carry a density back to the HO basis.

The code now writes the MP2 density, reads it back for pure (B1) and hybrid (B2) natural orbitals, and builds frozen natural orbitals (B3). The read-back reproduces built-in B1 and B2 exactly at 16O 8->6, but T5 at 14->8, item (d) (occupations for the 3-body cuts from a density) and reading IMSRG-basis densities are not yet shown. Confidence: likely.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D1-001 | MP2 density written and read back reproduces built-in B1/B2 (T5, 8->6 half) | |dE0| < 1e-9 MeV for B1 and B2 (runs/D1/t5-read, t5-write, ref-b12) | yes (8->6) |
| F-D1-002 | Frozen NAT keeps HF holes; the hybrid removes at most 2.6e-4 of norm per orbital | E_Nat = EHF in B3; B3 is 0.0284 MeV below B2 at 14->8 (runs/D1/fno, ref-b12) | yes |

Builds: e8c2cef (a, b) and e0f6d48 (a, b, c, removed-norm printout); both pass the build check. Parameters: `NAT_write_density`, `NAT_density_file`, `NAT_density_basis` (HF|HO), `NAT_frozen`.

## What is still open

- T5 at 14->8: runs/D1/t5-read/R_B*_e14_s8 (job 63357866, running).
- Products `products/D1/BUILD` and `USAGE.md`: after T5 at 14->8.
- Reading densities from an IMSRG calculation in a truncated basis (NAT_density_basis=NAT with the writer's C.mat and label map), needed for B4-B6.
- (d): the read path already feeds the OccNat3Cut call in the HF basis (same SetDensityIO), but this is untested. In the hybrid, occ_nat keeps the pre-orthogonalization eigenvalues (PARKED.md).

## For the new production code

- Hook for a density from outside: replace HFMBPT::GetDensityMatrix. Diagonalization, ordering, and the hybrid act downstream and need no change (F-D1-001).
- Frozen NAT means diagonalizing only the particle-particle block of rho in the HF basis (F-D1-002).
- knowledge/nat-construction.md describes the construction and how to carry a density back to the HO basis.

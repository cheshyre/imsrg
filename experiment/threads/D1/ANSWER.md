Yes for (a), (b), (c): the code writes the MP2 density and reads it back to build pure (B1) and hybrid (B2) natural orbitals with T5 passed exactly at 16O 8->6 and 14->8, and builds frozen NAT (B3); (d) is open, because the truncation to emax_imsrg resets the natural-orbital occupations used by OccNat3Cut (code reading; fix NAT_occ_imsrg built, test pending). Confidence: established for (a)-(c) and T5, open for (d) and for densities from another basis.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D1-001 | MP2 density written and read back reproduces built-in B1/B2 (T5) | |dE0| = 0 at 9 decimals for B1 and B2 at 8->6 and 14->8; operator files byte-identical at 14->8 (runs/D1/t5-read, t5-write, ref-b12) | yes (both halves) |
| F-D1-002 | Frozen NAT keeps HF holes; the hybrid removes at most 2.6e-4 of norm per orbital | E_Nat = EHF in B3; B3 is 0.0284 MeV below B2 at 14->8 (runs/D1/fno, ref-b12) | yes |
| F-D1-003 | In truncated IMSRG spaces occ_nat falls back to 0/1, so OccNat3Cut does not see NAT occupations | code reading (imsrg++.cc ~943-960), no run yet | no |

Product: `products/D1/BUILD` = builds/e8c2cef (T5-tested), `products/D1/USAGE.md`, `products/D1/TESTS.md`. Later builds: e0f6d48 (NAT_frozen, removed-norm printout), a1e4b71 (NAT_density_basis=transform, untested), a5f1544 (NAT_occ_imsrg, untested; contains all of the above).

## What is still open

- Reading densities from another calculation's basis (IMSRG densities, B4-B6): set xform with a5f1544 (transform round trip must give B1/B2 8->6 E0; 8->10 label map; IMSRG(2) density writer O_B1_e8_s6).
- (d): set dset (IMSRG(3)-N7 8->4, OccNat3Cut=1e-5, NAT_occ_imsrg off/on/on+file/cut off).
- Hybrid occ_nat keeps pre-orthogonalization eigenvalues (PARKED.md, code reading).

## For the new production code

- Hook for a density from outside: replace HFMBPT::GetDensityMatrix. Diagonalization, ordering, and the hybrid act downstream and need no change (F-D1-001).
- Frozen NAT means diagonalizing only the particle-particle block of rho in the HF basis (F-D1-002).
- The truncation to emax_imsrg must carry occ_nat, not only occ (F-D1-003, pending test).
- knowledge/nat-construction.md describes the construction and how to carry a density back to the HO basis.

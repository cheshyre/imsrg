Partly built, not yet tested: (a) writing the MP2 density and (b) reading it back for pure and hybrid natural orbitals are implemented and compiled (build e8c2cef passed the build check); (c) frozen NAT and (5) the hybrid removed-norm printout are implemented (build e0f6d48 pending); T5 is submitted but has no results. Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| (none yet) | | | |

Build check of e8c2cef (measured, builds/e8c2cef/CHECK): EHF = -104.7160805, Core Energy = -142.649636, equal to the reference values.

## What is still open

- T5: runs/D1/t5-write and runs/D1/t5-read (jobs 63357597, 63357601) against runs/D1/ref-b12 (baseline, job 63357412); |dE| < 1e-6 MeV required for B1 and B2 at 8->6 and 14->8.
- (c): frozen-NAT runs (runs/D1/fno, after build e0f6d48): hole columns of C_HF2NAT are unit vectors, and the reference energy equals B2's.
- (d): occupations for the 3-body cuts from a read density. In the HF basis this already goes through the same read path (SetDensityIO is called before the OccNat3Cut GetNaturalOrbitals call), but it is untested. Reading IMSRG-basis densities (C.mat plus the label map) is not implemented yet.
- Product files `products/D1/BUILD` and `USAGE.md`: after T5.

## For the new production code

- See knowledge/nat-construction.md. The hook for reading a density is a replacement of HFMBPT::GetDensityMatrix; diagonalization, ordering, and hybrid act downstream and need no change.

Open: in 16O the IMSRG(3)-N7 correction is not converged in e3max_imsrg at (4,6)/(4,8) (established). At the one truncation where B0 and MP2 bases differ clearly, (2,6), the NAT correction is flat in e_small only because the three-body orbitals are fixed; at (4,8) B0 and B2 change alike (-0.023 vs -0.020 MeV). No IMSRG-density basis (B4/B5) has been run, and the triples numbers so far are invalid. Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q3-001 | dE_N7 at (2,6): B1/B2 change < 0.01 MeV per +2 in e_small, B0 0.03-0.09 MeV; not evidence for H3b (fixed NAT orbitals, different limits, comparable steps at (4,8)) | B0 +0.329/+0.238/+0.198/+0.172, B2 +0.435/+0.445/+0.449 MeV | yes (2026-12-17) |
| F-Q3-002 | dE_N7 not converged in e3max_imsrg at E6/E8 (established) | B0 e4 (4,6)/(4,8)/(4,10)/(4,12): +0.84/+0.51/-0.02/-0.12 MeV | yes (2026-12-17) |
| F-Q3-003 | printed perturbative triples use only the last Magnus Omega piece (established) | value = -(0.9-1.5) x ||Omega_last||^2 in all 24 runs | yes (2026-12-17) |

Numbers: measured energies, derived differences; tables data/n7_correction_cycle3.csv, data/triples_cycle3.csv.

## What is still open

- Triples vs e_small with one Omega piece (q3-tri-ns-*, queued).
- e3max_imsrg convergence of dE_N7 in B0 (q3-n7p-b0) and B1/B2 (q3-n7t2-nat); emax_3body_imsrg > 4.
- B1/B2 e10 N7 rows (q3-n7p-nat, running).
- Level 3: B4/B5 (needs D1's build and the basis choice of Q2/Q4).

## For the new production code

- IMSRGSolver::GetPerturbativeTriples should accumulate over all Omega pieces or the run must force one piece (F-Q3-003).
- N7 time per step depends on the three-body truncation only; a NAT basis adds only its setup (products/Q3/N7_COSTS.md).

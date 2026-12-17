Open: in 16O the IMSRG(3)-N7 correction is still not converged in e3max_imsrg (B0 e4 E6..E12: +0.84/+0.51/-0.02/-0.12 MeV; established), so B0 and MP2 bases cannot yet be compared at converged truncation; the printed perturbative triples are unusable for the verdict (F-Q3-003 established, F-Q3-004 established), and the first IMSRG-density (B4/B5) runs (e_big 8) are queued. Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q3-001 | dE_N7 at (2,6): B1/B2 change < 0.01 MeV per +2 in e_small, B0 0.03-0.09 MeV; not evidence for H3b (fixed NAT orbitals, different limits, comparable steps at (4,8)) | B0 +0.329/+0.238/+0.198/+0.172, B2 +0.435/+0.445/+0.449 MeV | yes (2026-12-17) |
| F-Q3-002 | dE_N7 not converged in e3max_imsrg at E6/E8 (established) | B0 e4 (4,6)/(4,8)/(4,10)/(4,12): +0.84/+0.51/-0.02/-0.12 MeV | yes (2026-12-17) |
| F-Q3-004 | no-split triples -3.4 to -4.6 MeV in 16O scale with ||Omega||^2 (artifact likely); no consistent B0/NAT difference in e_small steps; no-split E(IMSRG2) shifted 0.29-0.45 MeV | steps e4->6/e6->8: B0 -0.84/-0.24, B2 -1.02/-0.21 MeV | yes (2026-12-17) |
| F-Q3-003 | printed perturbative triples use only the last Magnus Omega piece (established) | value = -(0.9-1.5) x ||Omega_last||^2 in all 24 runs | yes (2026-12-17) |

Numbers: measured energies, derived differences; tables data/n7_correction_cycle4.csv, data/triples_cycle3.csv, data/triples_nosplit_cycle4.csv.

## What is still open

- Triples: no valid evaluation with this build (F-Q3-003/004); NAT e10 and 40Ca NAT no-split rows still running.
- e3max_imsrg convergence: B0 (4,10) done at e4/e6/e8 (-0.02/+0.10/+0.17 MeV); B1/B2 (4,10)/(4,12) running (q3-n7t2-nat); e6/e8 (4,12) and (6,9)/(6,12) queued (q3-n7t3-*).
- B1/B2 e10 N7 rows (q3-n7p-nat, running).
- Level 3: B4/B5 pilot at e_big 8 from Q1's IMSRG(2) density (q3-l3p-*, cycle 4).

## For the new production code

- IMSRGSolver::GetPerturbativeTriples should accumulate over all Omega pieces or the run must force one piece (F-Q3-003).
- N7 time per step depends on the three-body truncation only; a NAT basis adds only its setup (products/Q3/N7_COSTS.md).

Open: in 16O at the full emax_3body_imsrg=4 three-body space (4,12) the IMSRG(3)-N7 correction changes by at most 0.016 MeV per +2 in e_small in B2 (MP2 orbitals) but by 0.08-0.18 MeV in B0 (F-Q3-005, established for these truncations; not yet evidence for H3b because B2's three-body orbitals are fixed while B0's move with e_small, and a frozen-HF14 control is queued), and dE_N7 still moves 0.2-0.4 MeV from emax_3body 4 to 6, so no basis comparison at a converged truncation exists; IMSRG-density bases (B4/B5) exist only as e_big-8 pilots, and the printed perturbative triples are unusable until D1's fix (F-Q3-003/004). Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q3-005 | at (4,12) B2 dE_N7 steps <= 0.016 MeV per +2 e_small, B0 0.08-0.18 MeV; not converged in emax_3body; not evidence for H3b until the frozen-HF14 control exists | B0 -0.121/+0.060/+0.137, B2 -0.115/-0.131/-0.131 MeV (e4/e6/e8) | yes (2026-12-17) |
| F-Q3-001 | dE_N7 at (2,6): B1/B2 change < 0.01 MeV per +2 in e_small, B0 0.03-0.09 MeV; not evidence for H3b (fixed NAT orbitals, different limits, comparable steps at (4,8)) | B0 +0.329/+0.238/+0.198/+0.172, B2 +0.435/+0.445/+0.449 MeV | yes (2026-12-17) |
| F-Q3-002 | dE_N7 not converged in e3max_imsrg at E6/E8 (established) | B0 e4 (4,6)/(4,8)/(4,10)/(4,12): +0.84/+0.51/-0.02/-0.12 MeV | yes (2026-12-17) |
| F-Q3-004 | no-split triples -3.4 to -4.6 MeV in 16O scale with ||Omega||^2 (artifact likely); no consistent B0/NAT difference in e_small steps; no-split E(IMSRG2) shifted 0.29-0.45 MeV | steps e4->6/e6->8: B0 -0.84/-0.24, B2 -1.02/-0.21 MeV | yes (2026-12-17) |
| F-Q3-003 | printed perturbative triples use only the last Magnus Omega piece (established) | value = -(0.9-1.5) x ||Omega_last||^2 in all 24 runs | yes (2026-12-17) |

Numbers: measured energies, derived differences; tables data/n7_correction_cycle5.csv, data/triples_cycle3.csv, data/triples_nosplit_cycle4.csv.

## What is still open

- emax_3body_imsrg convergence: (6,12) at e6 running (q3-n7t3-xl); e8 (6,12), e10 (6,9), e10 (4,10)/(4,12) queued (q3-n7t4-*).
- Level 3 (pilot, G2/T4 open): at e_big 8, dE_N7 (4,12) e4: B4x8 -0.034, B5x8 -0.103, B2x8 -0.118, B1x8 -0.099 MeV; e6 (4,12)/(6,9) queued (q3-l3p2-*). B4/B5 at e_big 14 blocked on D1's transform.
- Control for F-Q3-005: B0 orbitals from emax-14 HF, truncated to e_small 4/6/8, N7 at (4,12) (q3-hf14-n7/i2).
- Triples: wait for D1's fix of GetPerturbativeTriples (directive); no Q3 node-hours on triples.

## For the new production code

- IMSRGSolver::GetPerturbativeTriples should accumulate over all Omega pieces or the run must force one piece (F-Q3-003).
- N7 time per step depends on the three-body truncation only; a NAT basis adds only its setup (products/Q3/N7_COSTS.md).

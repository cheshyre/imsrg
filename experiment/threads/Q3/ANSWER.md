Open: in 16O at the full emax_3body_imsrg=4 three-body space (4,12) the IMSRG(3)-N7 correction changes by at most 0.016 MeV per +2 in e_small in B2 (MP2 orbitals, e_big 14) but by 0.08-0.18 MeV in B0 (F-Q3-005, established; not yet evidence for the study's basis because B2's three-body orbitals are fixed, frozen-HF14 control queued), while the first IMSRG(2)-density pilot (e_big 8) shows B4/B5 stepping like B1/B2 from e4 to e6 at fixed three-body space (-0.022 to -0.033 MeV, F-Q3-006, established, pilot); dE_N7 still moves 0.2-0.4 MeV from emax_3body 4 to 6, so no comparison at a converged truncation exists yet; per steering of 2026-12-17 the answer rests on IMSRG(3)-N7 only, not on perturbative triples. Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q3-006 | pilot e_big 8, (4,12): e4->e6 step of dE_N7 is -0.021..-0.033 MeV in B1x8/B2x8/B4x8/B5x8; B4/B5 do not change less (pilot, G2 open) | B1x8 -0.028, B2x8 -0.021, B4x8 -0.033, B5x8 -0.022 MeV | yes (2026-12-18; narrowed: fixed three-body space) |
| F-Q3-005 | at (4,12) B2 dE_N7 steps <= 0.016 MeV per +2 e_small, B0 0.08-0.18 MeV; not converged in emax_3body; not evidence for H3b until the frozen-HF14 control exists | B0 -0.121/+0.060/+0.137, B2 -0.115/-0.131/-0.131 MeV (e4/e6/e8) | yes (2026-12-17) |
| F-Q3-001 | dE_N7 at (2,6): B1/B2 change < 0.01 MeV per +2 in e_small, B0 0.03-0.09 MeV; not evidence for H3b (fixed NAT orbitals, different limits, comparable steps at (4,8)) | B0 +0.329/+0.238/+0.198/+0.172, B2 +0.435/+0.445/+0.449 MeV | yes (2026-12-17) |
| F-Q3-002 | dE_N7 not converged in e3max_imsrg at E6/E8 (established) | B0 e4 (4,6)/(4,8)/(4,10)/(4,12): +0.84/+0.51/-0.02/-0.12 MeV | yes (2026-12-17) |
| F-Q3-004 (triples, not used: steering) | no-split triples -3.4 to -4.6 MeV in 16O scale with ||Omega||^2 (artifact likely); no consistent B0/NAT difference in e_small steps; no-split E(IMSRG2) shifted 0.29-0.45 MeV | steps e4->6/e6->8: B0 -0.84/-0.24, B2 -1.02/-0.21 MeV | yes (2026-12-17) |
| F-Q3-003 (triples, not used: steering) | printed perturbative triples use only the last Magnus Omega piece (established) | value = -(0.9-1.5) x ||Omega_last||^2 in all 24 runs | yes (2026-12-17) |

Numbers: measured energies, derived differences; tables data/n7_correction_cycle6.csv (cycle 5 table kept), data/triples_cycle3.csv, data/triples_nosplit_cycle4.csv.

## What is still open

- emax_3body_imsrg convergence: (6,12) at e6 running (q3-n7t3-xl); e8 (6,12), e10 (6,9), e10 (4,10)/(4,12) queued (q3-n7t4-*).
- Level 3 (pilot, G2/T4 open): e_big-10 series B1x10/B2x10/B4x10/B5x10 at e4/6/8 (4,12) (q3-l3p3-*, cycle 6, from Q1's emax-10 HF-basis density). Earlier: at e_big 8, dE_N7 (4,12) e4: B4x8 -0.034, B5x8 -0.103, B2x8 -0.118, B1x8 -0.099 MeV; e6 (4,12)/(6,9) queued (q3-l3p2-*). B4/B5 at e_big 14 blocked on D1's transform.
- Control for F-Q3-005: B0 orbitals from emax-14 HF, truncated to e_small 4/6/8, N7 at (4,12) (q3-hf14-n7/i2).
- Triples: removed from Q3's comparison by steering (2026-12-17); parked (PARKED.md P2).

## For the new production code

- IMSRGSolver::GetPerturbativeTriples should accumulate over all Omega pieces or the run must force one piece (F-Q3-003).
- N7 time per step depends on the three-body truncation only; a NAT basis adds only its setup (products/Q3/N7_COSTS.md).

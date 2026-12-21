Likely: the correction does not converge faster in a way that is independent of the Omega splitting, but with NNLOsat the density bases lower the total energy at small e_small: (a) with default Omega splitting the IMSRG(3)-N7 correction does not converge faster in e_small with orbitals from the IMSRG(2) density than with MP2 orbitals for EM1.8/2.0 (16O, also at (6,12); F-Q3-021); without splitting B4 and B5 change 0.026 and 0.023 MeV less from e_small 4 to 6 but not (B4) from 6 to 8, so the reading depends on the scheme; for 16O NNLOsat B4 against B1 is not separable from the scheme in either step, and B5 against B2 is open until the last unsplit runs end (F-Q3-020). (b) In the total energy E(N7) the scheme hardly matters (0.008 MeV): for EM1.8/2.0 the gain is at most about 0.06 MeV; for 16O NNLOsat B4 lies 1.2 MeV below B1 at e_small 6 and only 0.04 MeV at e_small 8; for 40Ca NNLOsat it is 8.0 MeV at e_small 6 and still 2.1 MeV at e_small 8 (F-Q3-023, default splitting, not checked). Truncation steps in the three-body space are at most about 6% smaller for EM1.8/2.0 (F-Q3-014, F-Q3-016, F-Q3-019), and no truncation is converged (F-Q3-017). The answer rests on IMSRG(3)-N7 only. Confidence: likely; running or pending: the last unsplit runs, (6,15) pairs, 16O NNLOsat (6,12) e6, 40Ca set 2, e_small 10, NN-only emax-4 test.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q3-023 | 40Ca NNLOsat (4,9): density bases lower E(N7) by 7.5 to 8 MeV at e6; B4 still 2.1 MeV below B1 at e8; dE_N7 of B4 does not change less | step e6 -> e8 of dE_N7: -0.124/-0.158/-0.065 (B1/B4/B2); B5, B3 e8 running | no (waits for B5/B3 e8) |
| F-Q3-022 | emax 4, full three-body space: the offset of pure against hybrid orbitals doubles in N7 instead of shrinking; cause open | B1 - B2: -58 -> -136 keV (default), -64 -> -133 keV (no splitting) | no (waits for the NN-only test) |
| F-Q3-021 | EM1.8/2.0: no gain at (6,12), e6 -> e8; at e4 -> e6 the reading depends on the splitting | (6,12): -0.010/-0.013/-0.005/-0.004 MeV (B1/B4x14/B2/B5x14); (4,12) e4 -> e6 no split: +0.040/+0.014/+0.046/+0.024 | no (waits for the last runs) |
| F-Q3-020 | 16O NNLOsat: E(N7) gain of B4 over B1 1.2 MeV at e6 (both schemes), 0.045 MeV at e8; B5 above B2 by 0.146 at e8; e_small criterion not separable from the scheme yet | e6->e8 step of dE_N7 (4,12): +0.035/-0.041/+0.149/+0.017/+0.008 (B1/B4/B2/B5/B3, default); B1 +0.103 without splitting | yes (2026-12-21: numbers confirmed, first headline not; restated) |
| F-Q3-019 | (6,12) finished at e_big 14, e6: steps 5% smaller in B4/B5, as at e_big 10; no evidence for faster convergence | (6,9)->(6,12): -0.540/-0.512/-0.538/-0.511 MeV (B1/B4x14/B2/B5x14) | yes (2026-12-20: numbers confirmed, first headline not; restated) |
| F-Q3-018 | e_big 8, (4,8): the order of B5 and B2 in the e_small criterion reverses with the Omega splitting; which scheme is closer to exact is not known | size of the step e4 -> e6 of dE_N7: 0.038/0.024 (B5/B2, default), 0.007/0.044 MeV (none) | yes (2026-12-20: confirmed; wording corrected) |
| F-Q3-017 | B2 e6: (6,12) not converged in e3max_imsrg; the step to (6,15) is 6.5 times smaller than the step before | (6,9)->(6,12) -0.538, (6,12)->(6,15) -0.083 MeV (equal s, flow not converged) | yes (2026-12-20: confirmed; secondary numbers corrected) |
| F-Q3-016 | (6,12) pairs finished at e_big 10, e6: steps 5 to 6% smaller in B4/B5; B4 changes more than B1 in all 9 e_small steps at fixed three-body space | (6,9)->(6,12): -0.540/-0.512/-0.538/-0.512 MeV (B1x10/B4x10/B2x10/B5x10) | yes (2026-12-20: numbers confirmed; verdict for B5 and settings corrected) |
| F-Q3-014 | e_big 8, 10, 14: no gain in e_small at fixed three-body space; truncation steps 1 to 6% smaller in B4/B5, provisional at (6,12) | (6,9)->(6,12), e6: -0.540/-0.511/-0.538/-0.511 MeV (B1x10/B4x10/B2x10/B5x10) | yes (2026-12-20: numbers confirmed, first headline not; restated) |
| F-Q3-015 | n(1-n) cut misses 0.01 MeV down to eps 1e-8; at equal stored elements B4/B5 better at 3 and 9 million elements at (4,12), undecided above 10 million and at (6,12) | eps 1e-8: (4,12) +0.032/+0.020/+0.033/+0.020, (6,12) +0.193/+0.114/+0.192/+0.114 MeV (B1/B4/B2/B5) | yes (2026-12-20: numbers confirmed, first headline not; restated) |
| F-Q3-013 | e_big 8, e6: only (4,8) -> (4,9) differs by more than 0.01 MeV (6 to 7% smaller in B4/B5); new (6,12) at e8 | (4,9)->(6,9): +0.102/+0.101/+0.104/+0.099 MeV (B1x8/B4x8/B2x8/B5x8); dE_N7 (6,12) e8: B0 +0.165, B2 -0.419 MeV | yes (2026-12-19: numbers confirmed, first headline not; restated) |
| F-Q3-012 | Omega splitting: 0.25 and 0.125 agree; no split shifts dE_N7 by 0.3 MeV; the step (4,8) -> (4,12) changes by 3% | (4,8): B2x8 +0.423/+0.423/+0.736, B5x8 +0.405/+0.404/+0.683 MeV (0.25/0.125/none) | yes (2026-12-19; narrowed) |
| F-Q3-011 | e6: B0 moves by -0.479 MeV from (6,9) to (6,12), by +0.020 from (4,12) to (6,12); at (6,12) dE_N7 is +0.081 (B0), -0.414 MeV (B2) | see claim | yes (2026-12-18; signs not established as physics: Omega splitting) |
| F-Q3-010 | control: HF orbitals frozen at emax 14 do not give a flat dE_N7 at (4,12) | +0.046/+0.120/+0.167 MeV (e4/e6/e8); B2 -0.115/-0.131/-0.131 | yes (2026-12-18; narrowed: freezing alone not sufficient) |
| F-Q3-009 | at (6,9) B2 dE_N7 steps <= 0.003 MeV per +2 e_small (6 to 10), B0 -0.027 and -0.017 MeV; fixed, unconverged three-body space | B0 +0.560/+0.533/+0.516, B2 +0.124/+0.122/+0.125 MeV (e6/e8/e10) | yes (2026-12-18; B0 drift direction depends on the truncation) |
| F-Q3-008 | B2 e6: (6,9) not converged in e3max_imsrg, (4,12) not converged in emax_3body_imsrg | (6,9)->(6,12) -0.538, (4,12)->(6,12) -0.283 MeV; dE_N7 at (6,12) -0.414 MeV | yes (2026-12-18) |
| F-Q3-007 | pilot e_big 8, e6: truncation steps of dE_N7 from (4,8) on are 4 to 13% smaller in B4/B5 than in B1/B2; (2,6)->(4,8) does not follow; nothing converged | (4,8)->(4,10): B1x8 -0.517, B4x8 -0.486, B2x8 -0.518, B5x8 -0.491 MeV; (6,9) values: +0.123, +0.172, +0.113, +0.115 MeV (B1x8, B4x8, B2x8, B5x8) | yes (2026-12-18; narrowed) |
| F-Q3-006 | pilot e_big 8, (4,12): e4->e6 step of dE_N7 is -0.021..-0.033 MeV in B1x8/B2x8/B4x8/B5x8; B4/B5 do not change less (pilot, G2 open) | B1x8 -0.028, B2x8 -0.021, B4x8 -0.033, B5x8 -0.022 MeV | yes (2026-12-18; narrowed: fixed three-body space) |
| F-Q3-005 | at (4,12) B2 dE_N7 steps <= 0.016 MeV per +2 e_small, B0 0.08-0.18 MeV; not converged in emax_3body; not evidence for H3b (control: F-Q3-010) | B0 -0.121/+0.060/+0.137, B2 -0.115/-0.131/-0.131 MeV (e4/e6/e8) | yes (2026-12-17) |
| F-Q3-001 | dE_N7 at (2,6): B1/B2 change < 0.01 MeV per +2 in e_small, B0 0.03-0.09 MeV; not evidence for H3b (fixed NAT orbitals, different limits, comparable steps at (4,8)) | B0 +0.329/+0.238/+0.198/+0.172, B2 +0.435/+0.445/+0.449 MeV | yes (2026-12-17) |
| F-Q3-002 | dE_N7 not converged in e3max_imsrg at E6/E8 (established) | B0 e4 (4,6)/(4,8)/(4,10)/(4,12): +0.84/+0.51/-0.02/-0.12 MeV | yes (2026-12-17) |
| F-Q3-004 (triples, not used: steering) | no-split triples -3.4 to -4.6 MeV in 16O scale with ||Omega||^2 (artifact likely); no consistent B0/NAT difference in e_small steps; no-split E(IMSRG2) shifted 0.29-0.45 MeV | steps e4->6/e6->8: B0 -0.84/-0.24, B2 -1.02/-0.21 MeV | yes (2026-12-17) |
| F-Q3-003 (triples, not used: steering) | printed perturbative triples use only the last Magnus Omega piece (established) | value = -(0.9-1.5) x ||Omega_last||^2 in all 24 runs | yes (2026-12-17) |

Numbers: measured energies, derived differences; tables data/total_ca_cycle23.csv, data/nnlo_dE_cycle23.csv, data/e4test_cycle23.csv, data/em_ns_cycle23.csv, data/step_612_e8_cycle23.csv, data/total_nnlo_cycle22.csv, data/total_em_cycle21.csv, data/splitting_cycle21.csv, data/cut_equal_cycle21.csv, data/n7_correction_cycle20.csv, data/steps_6_12_x14_cycle20.csv, data/nnlo_steps_cycle20.csv, data/steps_cycle17.csv, and data/steps_esmall_x14_cycle19.csv (earlier tables kept), data/triples_cycle3.csv, data/triples_nosplit_cycle4.csv.

## What is still open

- 16O NNLOsat without splitting (q3-nnlo-ns, limit 2026-12-21T16:14Z): B2 e8, B5 e6/e8; decides (a) for B5 against B2 by the rule of cycle 18.
- EM1.8/2.0 without splitting (q3-em-ns, limit 2026-12-21T17:19Z): B2 e8, B5 e8. Verdict by hour 132.
- EM1.8/2.0 (6,15) pairs (q3-l5-xl15, limit 2026-12-22T05:43Z, read at equal s).
- 16O NNLOsat (6,12) e6 in B1/B4/B3/B5 (q3-nnlo-612, limit 2026-12-23T00:18Z).
- 40Ca NNLOsat (4,9) e8 in B5 and B3 (q3-ca-nnlo2, running); (4,12) and the no-split control (q3-ca-nnlo3, submitted).
- Is the normal ordering the cause of the pure/hybrid offset? NN-only runs at emax 4 (q3-e4nn, submitted).
- e_small 10 = e_big for 40Ca (4,9) and 16O (4,12), NNLOsat (q3-nnlo-e10, card Q3-23-E): third e_small step and the truncation error inside each basis.
- No B3 runs exist for EM1.8/2.0; the B3 column is filled only for NNLOsat.

## For the new production code

- Reading a density: the trace check must stop with an error code, not rc 0, and its limit (1e-8 absolute) is tighter than the accuracy of IMSRG(2) densities (trace errors up to 2e-8 in products/Q1/densities); normalise the density when it is read.
- IMSRGSolver::GetPerturbativeTriples should accumulate over all Omega pieces or the run must force one piece (F-Q3-003).
- N7 time per step depends on the three-body truncation only; a NAT basis adds only its setup (products/Q3/N7_COSTS.md).

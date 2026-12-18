Open: whether IMSRG(2)-density orbitals (B4/B5) make the IMSRG(3)-N7 correction converge faster than MP2 orbitals is not decided, because no three-body truncation is converged yet (from (6,9) to (6,12) the 16O correction at e_small 6 moves by -0.48 MeV in B0 and -0.54 MeV in B2, F-Q3-008, F-Q3-011) and the e_big-10 B4/B5 runs had to be resubmitted; at e_big 8, B4/B5 give the same e_small steps as MP2 orbitals (F-Q3-006) and 4 to 13% smaller steps in the three-body truncation from (4,8) on, which does not show faster convergence (F-Q3-007). At fixed three-body space the correction is flat in e_small up to 10 with MP2 orbitals (B2) and not with HF orbitals (F-Q3-005, F-Q3-009), and freezing HF orbitals at emax 14 does not make it flat (F-Q3-010). The answer rests on IMSRG(3)-N7 only (steering of 2026-12-17). Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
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

Numbers: measured energies, derived differences; tables data/n7_correction_cycle11.csv (earlier tables kept), data/triples_cycle3.csv, data/triples_nosplit_cycle4.csv.

## What is still open

- e_big dependence with MP2 orbitals (cycle 11; measured energies, derived differences; not checked by a second agent): dE_N7 at e4 (4,12) is -0.099/-0.099/-0.099 MeV in B1 and -0.118/-0.115/-0.115 MeV in B2 at e_big 8/10/14 (q3-l3p-m, q3-l3p3-m, q3-n7t2-nat; data/n7_correction_cycle11.csv). Whether B4/B5 are as insensitive waits for q3-l3n3-m.
- Three-body cut by natural occupations, prod n(1-n) >= eps (D2 build c63d4c3): the predicted kept share at e6 (6,12) is 3.7% (B2x8) and 6.7% (B5x8) at eps 1e-7, 21% and 31% at 1e-8 (derived with D2's count3b.py, data/cut_counts_cycle11.csv). Its error in dE_N7 is not known yet; q3-cut1 measures it in B1x8/B2x8/B4x8/B5x8 against uncut runs. If it is small, (6,15) and (6,18) become affordable.
- Convergence at emax_3body_imsrg 6: one (6,15) run (q3-n7t6-xl, B2 e6) tests whether (6,12) is enough.
- Omega splitting: dropping the split moves E(IMSRG(2)) by -0.29 to -0.45 MeV in 16O (F-Q3-004), as large as dE_N7. Whether dE_N7 and its steps are stable against it is untested; q3-spl-n7/i2 tests it at e_big 8 (B2x8, B5x8) with omega_norm_max 0.125 and without splitting (default 0.25).
- e_small 10 at (4,12): B0 +0.170 MeV (step +0.033 from e8), B2 -0.130 MeV (step +0.001) (F-Q3-005 addendum, checked).
- Running: (6,12) at e8 in B0/B2 (q3-n7t4-xl). Pending: clean step (4,9) -> (6,9) (q3-n7t5-p/b).
- Level 3 (pilot because e_big < 14; gate G2 is met, F-Q2-001): the e_big-10 runs B4x10/B5x10 stopped without a flow (density trace off by 1.05e-8, limit 1e-8; rc 0). They are resubmitted (63408427-32, 63408434, 63408436) with a density multiplied by 16/trace (q3-l3n3-s/m, q3-l3p3-l, q3-l3p4-*, q3-l3p5-m). B4/B5 at e_big 14 is blocked on D1's transform for e_big > e_dens (test xform3 queued).
- Triples: removed from Q3's comparison by steering (2026-12-17); parked (PARKED.md P2).

## For the new production code

- Reading a density: the trace check must stop with an error code, not rc 0, and its limit (1e-8 absolute) is tighter than the accuracy of IMSRG(2) densities (trace errors up to 2e-8 in products/Q1/densities); normalise the density when it is read.
- IMSRGSolver::GetPerturbativeTriples should accumulate over all Omega pieces or the run must force one piece (F-Q3-003).
- N7 time per step depends on the three-body truncation only; a NAT basis adds only its setup (products/Q3/N7_COSTS.md).

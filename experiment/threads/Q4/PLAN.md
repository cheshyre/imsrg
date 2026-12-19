# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 12: hard10 and h5sgn are in. The stack setting works: all 12 runs at e_small 10 converged and the three repeats give the old digits. The NNLOsat gap between B1 and B2/B3 stays at 1.5 MeV at e_small 10 (F-Q4-014), and signed ordering does not repair B2 (F-Q4-015). B4/B5 at e_big 14 are queued (b45). The rest of the gap queue is pending.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2(/B3), es 6/8/10, eb 14, vs HF reference; hw spread | errors of B1 and B2 similar, both << B0 | soft: supported (F-Q4-004). DN2LOGO394: within 80 keV. NNLOsat: not shown, B1 and B2 differ by 1.5 to 2 MeV (F-Q4-007); at hw 12 to 16 alike, with similar hw spreads (F-Q4-012) |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | soft: supported (<= 4.1e-4); DN2LOGO394 1.3e-3; NNLOsat: not supported, 2.9e-2 (F-Q4-009) |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10, incl. hard interaction | B2 shift smaller | soft: F-Q4-002; hard at es 10: B2-B1 -71 keV (DN2LOGO394), +1477 keV (NNLOsat), F-Q4-014; reference for NNLOsat open |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | < 500 keV, 0.002 fm, 0.0015 fm | supported (F-Q4-005) |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2, and signed occupation | occupation as good or better | soft: supported (F-Q4-001, F-Q4-003); hard: energy ordering worse, mp2 without a consistent advantage (F-Q4-011); signed occupation not better at es 8 (F-Q4-015) |
| B3 | frozen NAT is at least as good as B2 | B3 in the H1 table | B3 errors <= B2 | es 8: yes in energy; es 6: not in Ca, by up to 15 keV (F-Q4-008); equal to B2 in equal spaces at emax 8 (F-Q4-013); es 10: within 26 keV of B2 (F-Q4-014) |

## Next cycles

Always submit with `export OMP_STACKSIZE=1G` in the shell. After any finished job: `tools/collect.sh` (rebuilds level1.csv, tables.md, same_space.md), then read:

1. (done, cycle 12: the crash workaround works, F-Q4-014.) Still check flow step 1 of the first emax 12 and 14 runs (same12, nat12, ref14h, ref14c).
2. (done, cycle 12: the *_stk repeats are identical, F-Q4-014)
3. (done, cycle 12: refuted, F-Q4-015)
4. (done, cycle 11: F-Q4-012)
5. same12 and same12h (12 -> 12; data/same_space.md fills itself). Does B2-B1 for NNLOsat stay near +1.05 MeV (16O) and +3.9 MeV (40Ca)? If yes, e_small convergence cannot decide between B1 and B2/B3, and the H1/H3 verdict for NNLOsat says so. Does B3-B2 stay below 30 keV? If yes, the lower B3 energies at es 8 are a smaller truncation error (F-Q4-008).
6. B0 e12/e14 (same12, ref14h) against hard10: H1 and H3 verdicts for the hard interactions.
7. ref14c and nat12: H1 errors in Ca against emax 14, and whether B1/B2 converge at es 12.
8. Level 2: b45. First check both ReadDensityMatrix lines in every out.txt (skipped 0, trace = A) and D1's gates 63454394 and 63426646; if a gate failed, do not use the set. Then compare B4 with B1, B5h with B2, B5f with B3 (e_dens 10 against MP2 at e_big 14), and for NNLOsat with the controls B1d/B2d/B3d (MP2 at e_dens 10), which isolate the density type. Compare with Q2's p8b, p10h, p12s.
9. After hard10, same12, ref14h: hwhard + hwhard10 + hwhardr (hw spread with HF reference, 16O); hard12 and eb16h (each basis against itself at larger e_small and e_big); ca40h with ca40hr and ca40hr14 (second nucleus); ca48b3 (B3 in the H4 grid against h4, h4e12).

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| ref12 | HF emax 12 refs, B0 es 10, 48Ca B2 12->12 | 7 | cpu-8x16 | 5 | done |
| ref14 | 16O HF emax 14 | 1 | cpu-1x128 | 8 | done |
| b0small | B0 es 6, 8 | 6 | cpu-16x8 | 1.5 | done |
| h1nat | B1, B2 eb14 es 6/8/10, 16O 40Ca | 12 | cpu-4x32 | 10.5 | done |
| h5ord | B2 NAT_order energy/mp2 | 8 | cpu-4x32 | 7 | done |
| h4 | 48Ca B2 eb12/14/16 x es6/8/10; B1 eb14 | 12 | cpu-4x32 | 15 | done |
| h4e12 | 48Ca B2 eb14/16 es12 | 2 | cpu-2x64 | 7 | done |
| hwb0 | 16O HF e6-12, hw 12/20 | 8 | cpu-8x16 | 5 | done |
| hwnat | 16O B1/B2 eb14, hw 12/20 | 12 | cpu-4x32 | 10.5 | done |
| intb0 | 16O HF e6-12, DN2LOGO394 + NNLOsat | 8 | cpu-8x16 | 5 | done; e10/e12 rc 139 |
| intnat | 16O B1/B2 eb14 es6/8/10, hard | 12 | cpu-4x32 | 10.5 | done; es10 all rc 139 |
| intref14 | 16O HF e14, hard | 2 | cpu-1x128 | 16 | both rc 139 |
| crash10 | diagnose rc 139 at emax 10 (dsmax 0.25, ds_0 0.01, NSmagnus, NN only) | 8 | cpu-8x16 | 2 | done: all rc 139 |
| crash11 | NN-only e10: EM control, method=flow, imaginary-time, atan, no ops, e9 | 8 | cpu-8x16 | 1 | done: all rc 139; crash handed to D1 |
| h1e12 | B1/B2 eb14 es12, 16O 40Ca | 4 | cpu-4x32 | 4.5 | all rc 139, replaced by nat12 |
| ref14ca | HF emax 14, 40Ca 48Ca | 2 | cpu-1x128 | 24 | both crashed (rc 134/139), replaced by ref14c |
| b3h2 | B3 eb14 + B2 _gs (H2 print), build e0f6d48 | 20 | cpu-4x32 | 12.5 | done; 3 es10 runs rc 139 |
| h5hard | H5 hard: B2 energy/mp2, es 6/8, baseline | 8 | cpu-4x32 | 5 | done (F-Q4-011) |
| h5sgn | B1/B2 NAT_order=occupation_signed, build 68e15ec | 8 | cpu-4x32 | 5 | done, 8 of 8 (F-Q4-015) |
| hwhard | B1/B2/B3 hard, hw 12/14 (NNLOsat), 12/20 (DN2LOGO394), es 6/8, build e0f6d48 | 24 | cpu-4x32 | 15 | done, 24 of 24 (F-Q4-012) |
| same8 | B1/B2/B3 8 -> 8: EM1.8/2.0 (16O, 40Ca, 48Ca), DN2LOGO394 and NNLOsat (16O, 40Ca), EM2.0/2.0 and EM2.2/2.0 (16O); 6 -> 6: 16O NNLOsat B1/B2/B3, EM1.8/2.0 B1/B2; build e0f6d48 | 32 | cpu-32x4 | 1.5 | done, 32 of 32 (F-Q4-013) |
| hard10 | B1/B2/B3 eb14 es10 for DN2LOGO394 and NNLOsat (16O), B3 es10 EM1.8/2.0 (16O, 40Ca, 48Ca), 3 repeats of B2 es10 (_stk); e0f6d48, OMP_STACKSIZE=1G | 12 | cpu-4x32 | 9 | done, 12 of 12 (F-Q4-014) |
| same12 | B1/B2/B3 12 -> 12 (16O, 40Ca), 16O HF e12 for the hard interactions; as hard10 | 8 | cpu-8x16 | 5 | pending (63408269) |
| same12h | 12 -> 12: B1/B2/B3 NNLOsat (16O, 40Ca), B1/B2 DN2LOGO394 (16O); as hard10 | 8 | cpu-8x16 | 5 | pending (63431278) |
| nat12 | eb14 es12: 16O B1, 40Ca B1/B2, 48Ca B1; as hard10 | 4 | cpu-4x32 | 5 | pending (63408271) |
| ref14h | 16O HF e14, NNLOsat and DN2LOGO394; as hard10 | 2 | cpu-1x128 | 16 | pending (63408272, 63408273) |
| ref14c | 40Ca and 48Ca HF e14; as hard10 | 2 | cpu-1x128 | 24 | pending (63408275, 63408276) |
| hwhardr | 16O HF e6/8/10/12, NNLOsat hw 12/14, DN2LOGO394 hw 12/20 | 16 | cpu-8x16 | 8 | pending (63423937, 63423938) |
| hwhard10 | B1/B2/B3 es10 at the same frequencies | 12 | cpu-4x32 | 9 | pending (63423946, 63423947, 63423949) |
| ca40hr | 40Ca HF e6/8/10/12, hard | 8 | cpu-8x16 | 4 | pending (63423951) |
| hard12 | eb14 es12: B1/B2/B3 hard (16O, 40Ca), B3 EM1.8/2.0 (16O, 40Ca); 48Ca B1/B3 12 -> 12 | 16 | cpu-4x32 | 20 | pending (63423954, 63423956, 63423957, 63423959) |
| ca40h | 40Ca B1/B2/B3 eb14 es6/8/10, hard; B2 mp2 ordering NNLOsat es6/8 | 20 | cpu-4x32 | 15 | pending (63423963, 63423965, 63423967, 63423968, 63423970) |
| eb16h | 16O B1/B2/B3 eb16 es8/10, hard | 12 | cpu-4x32 | 13.5 | pending (63423972, 63423974, 63423976) |
| ca48b3 | 48Ca B3 eb16 es8/10/12, eb14 es12 | 4 | cpu-4x32 | 6 | pending (63423979) |
| ca40hr14 | 40Ca HF e14, hard | 2 | cpu-1x128 | 24 | pending (63423981, 63423983) |
| b45 | B4/B5h/B5f from Q1's IMSRG(2) densities (e_dens 10) at eb14, es 6/8: 16O and 40Ca NNLOsat and EM1.8/2.0, 16O DN2LOGO394, 48Ca EM1.8/2.0; MP2 controls B1d/B2d/B3d for NNLOsat; build 43f9269, OMP_STACKSIZE=1G | 48 | cpu-4x32 | 30 | pending (63457919 to 63457936, 12 jobs) |

(The cycle 9 sets use build e0f6d48 and OMP_STACKSIZE=1G.)

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

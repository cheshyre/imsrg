# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 14: the whole gap queue is in (14 sets, all converged) and read (F-Q4-016 to F-Q4-019, data/cycle14.md). H1 to H5 have verdicts, and B3 is the basis to carry. One control job is left: b45c.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2(/B3), es 6/8/10, eb 14, vs HF reference; hw spread | errors of B1 and B2 similar, both << B0 | soft: supported (F-Q4-004). DN2LOGO394: within 80 keV. hard interactions: supported against the own value at es 12; the NNLOsat gap is there without truncation (F-Q4-016) |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | soft: supported (<= 4.1e-4); DN2LOGO394 1.3e-3; NNLOsat: not supported, 2.9e-2 (F-Q4-009) |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10, incl. hard interaction | B2 shift smaller | soft: F-Q4-002; hard at es 10: B2-B1 -71 keV (DN2LOGO394), +1477 keV (NNLOsat), F-Q4-014; supported, reference shift 2.6 and 7.0 MeV for NNLOsat (F-Q4-016) |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | < 500 keV, 0.002 fm, 0.0015 fm | supported with B2 (F-Q4-005) and B3 (F-Q4-017) |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2, and signed occupation | occupation as good or better | soft: supported (F-Q4-001, F-Q4-003); hard: energy ordering worse, mp2 without a consistent advantage (F-Q4-011); signed occupation not better at es 8 (F-Q4-015); 40Ca NNLOsat mp2 also inconclusive (F-Q4-019) |
| B3 | frozen NAT is at least as good as B2 | B3 in the H1 table | B3 errors <= B2 | es 8: yes in energy; es 6: not in Ca, by up to 15 keV (F-Q4-008); equal to B2 in equal spaces at emax 8 (F-Q4-013); es 10: within 26 keV of B2 (F-Q4-014); all seven cases to es 12: F-Q4-017 |

## Next cycles

1. b45c (63517689): run `tools/collect.sh`, check both ReadDensityMatrix lines (322 read, 0 skipped, trace 40 or 48). Compare B2d - B2, B3d - B3 (density space) and B5h - B2d, B5f - B3d (density type) at 14 -> 8 for 40Ca and 48Ca, EM1.8/2.0. If B3d - B2d is as large as B5f - B5h (+100 and +338 keV), e_dens 10 causes the loss of the frozen basis, and not the IMSRG(2) density. Put the result into F-Q4-018 and ANSWER.md.
2. Then write `done`. No further run sets.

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
| same12 | B1/B2/B3 12 -> 12 (16O, 40Ca), 16O HF e12 for the hard interactions; as hard10 | 8 | cpu-8x16 | 5 | done (63408269) |
| same12h | 12 -> 12: B1/B2/B3 NNLOsat (16O, 40Ca), B1/B2 DN2LOGO394 (16O); as hard10 | 8 | cpu-8x16 | 5 | done (63431278) |
| nat12 | eb14 es12: 16O B1, 40Ca B1/B2, 48Ca B1; as hard10 | 4 | cpu-4x32 | 5 | done (63408271) |
| ref14h | 16O HF e14, NNLOsat and DN2LOGO394; as hard10 | 2 | cpu-1x128 | 16 | done (63408272, 63408273) |
| ref14c | 40Ca and 48Ca HF e14; as hard10 | 2 | cpu-1x128 | 24 | done (63408275, 63408276) |
| hwhardr | 16O HF e6/8/10/12, NNLOsat hw 12/14, DN2LOGO394 hw 12/20 | 16 | cpu-8x16 | 8 | done (63423937, 63423938) |
| hwhard10 | B1/B2/B3 es10 at the same frequencies | 12 | cpu-4x32 | 9 | done (63423946, 63423947, 63423949) |
| ca40hr | 40Ca HF e6/8/10/12, hard | 8 | cpu-8x16 | 4 | done (63423951) |
| hard12 | eb14 es12: B1/B2/B3 hard (16O, 40Ca), B3 EM1.8/2.0 (16O, 40Ca); 48Ca B1/B3 12 -> 12 | 16 | cpu-4x32 | 20 | done (63423954, 63423956, 63423957, 63423959) |
| ca40h | 40Ca B1/B2/B3 eb14 es6/8/10, hard; B2 mp2 ordering NNLOsat es6/8 | 20 | cpu-4x32 | 15 | done (63423963, 63423965, 63423967, 63423968, 63423970) |
| eb16h | 16O B1/B2/B3 eb16 es8/10, hard | 12 | cpu-4x32 | 13.5 | done (63423972, 63423974, 63423976) |
| ca48b3 | 48Ca B3 eb16 es8/10/12, eb14 es12 | 4 | cpu-4x32 | 6 | done (63423979) |
| ca40hr14 | 40Ca HF e14, hard | 2 | cpu-1x128 | 24 | done (63423981, 63423983) |
| b45 | B4/B5h/B5f from Q1's IMSRG(2) densities (e_dens 10) at eb14, es 6/8: 16O and 40Ca NNLOsat and EM1.8/2.0, 16O DN2LOGO394, 48Ca EM1.8/2.0; MP2 controls B1d/B2d/B3d for NNLOsat; build 43f9269, OMP_STACKSIZE=1G | 48 | cpu-4x32 | 30 | done (63457919 to 63457936, 12 jobs) |
| b45c | MP2 control B2d/B3d at e_dens 10, 40Ca and 48Ca EM1.8/2.0, eb14 es 8; build 43f9269, OMP_STACKSIZE=1G | 4 | cpu-4x32 | 2.5 | pending (63517689) |

(The cycle 9 sets use build e0f6d48 and OMP_STACKSIZE=1G.)

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

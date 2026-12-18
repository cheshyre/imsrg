# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 7: no new results. The only finished job (b3h2-004) was read in cycle 6. h5hard, hwhard, and the build 68e15ec are still pending. New set same8: B1, B2, B3 without truncation (8 -> 8), to separate the basis and reference dependence of IMSRG(2) from truncation. es >= 10 still waits for D1 (its crash tests are pending).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2(/B3), es 6/8/10, eb 14, vs HF reference; hw spread | errors of B1 and B2 similar, both << B0 | soft: supported (F-Q4-004). DN2LOGO394: within 80 keV. NNLOsat: not shown, B1 and B2 differ by 1.5 to 2 MeV (F-Q4-007); hwhard gives the hw spread |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | soft: supported (<= 4.1e-4); DN2LOGO394 1.3e-3; NNLOsat: not supported, 2.9e-2 (F-Q4-009) |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10, incl. hard interaction | B2 shift smaller | soft: F-Q4-002; hard at es 10: blocked by the crash; at es 8 vs B0 e10: F-Q4-008 |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | < 500 keV, 0.002 fm, 0.0015 fm | supported (F-Q4-005) |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2, and signed occupation | occupation as good or better | soft: supported (F-Q4-001, F-Q4-003); hard: h5hard, h5sgn |
| B3 | frozen NAT is at least as good as B2 | B3 in the H1 table | B3 errors <= B2 | es 8: yes in energy; es 6: not in Ca, by up to 15 keV (F-Q4-008); es 10 blocked |

## Next cycles

1. When the build 68e15ec has passed its CHECK: submit runsets/h5sgn.txt (8 runs, cpu-4x32, 02:30:00, set name h5sgn). Expected if the kept negative-occupation orbitals cause the B2 offset: B2 NNLOsat es 6 moves from -118.67 toward B3 (-120.64); EM1.8/2.0 changes by a few keV at most.
2. Read h5hard: H5 verdict for the hard interactions (tables.py already has the rows).
3. Read hwhard: hw spread of B1/B2/B3 for both hard interactions; H1 verdict at es <= 8.
4. Read same8: `python3 experiment/threads/Q4/tools/same_space.py > experiment/threads/Q4/data/same_space.md`. If B2-B1 for 16O NNLOsat is about +1.5 MeV at 8 -> 8 too, the gap at es 8 (F-Q4-007) is a reference effect of IMSRG(2) and not a truncation effect; if it is near zero, it is truncation. The same for B3-B2 (F-Q4-008) and for NAT-HF in 16O (F-Q4-006).
5. When D1 reports the crash fix: hard es 10 (intnat, intb0 e10/e12, intref14), B3 es 10, h1e12, ref14ca, 16O/40Ca B1/B2 12->12.
6. Level 2: B4/B5 once D1 announces the transform; Q2 runs B4/B5 at e_big = e_dens (p8b, p10h), read those first.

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
| h1e12 | B1/B2 eb14 es12, 16O 40Ca | 4 | cpu-4x32 | 4.5 | all rc 139, waits for D1 |
| ref14ca | HF emax 14, 40Ca 48Ca | 2 | cpu-1x128 | 24 | both crashed (rc 134/139), waits for D1 |
| b3h2 | B3 eb14 + B2 _gs (H2 print), build e0f6d48 | 20 | cpu-4x32 | 12.5 | done; 3 es10 runs rc 139 |
| h5hard | H5 hard: B2 energy/mp2, es 6/8, baseline | 8 | cpu-4x32 | 5 | pending (63398944, 63398947) |
| h5sgn | B1/B2 NAT_order=occupation_signed, build 68e15ec | 8 | cpu-4x32 | 5 | not submitted, waits for the build (63398940) |
| hwhard | B1/B2/B3 hard, hw 12/14 (NNLOsat), 12/20 (DN2LOGO394), es 6/8, build e0f6d48 | 24 | cpu-4x32 | 15 | pending (63399659-63399664) |
| same8 | B1/B2/B3 8 -> 8: EM1.8/2.0 (16O, 40Ca, 48Ca), DN2LOGO394 and NNLOsat (16O, 40Ca), EM2.0/2.0 and EM2.2/2.0 (16O); 6 -> 6: 16O NNLOsat B1/B2/B3, EM1.8/2.0 B1/B2; build e0f6d48 | 32 | cpu-32x4 | 1.5 | pending (63402212) |

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

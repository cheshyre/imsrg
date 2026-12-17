# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 5: all EM1.8/2.0 Level-1 runs are back except those killed by the emax>=10/12 crash (h1e12, ref14ca, all hard es>=10), which D1 owns (director). Established: F-Q4-001..004. Drafted and checking: F-Q4-005 (H4 supported), F-Q4-006 (NAT-vs-HF gap at es10 = IMSRG(2) basis dependence), F-Q4-007 (NNLOsat: B1 and B2 differ by 1.5-2 MeV at es 6/8). b3h2 (B3 + H2 print, build e0f6d48) is queued.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2, es 6/8/10, eb 14, vs HF emax 12/14; hw 12/16/20 | errors of B1 and B2 similar, both << B0 | soft: supported (F-Q4-004); NAT-vs-HF gap at es10 is basis dependence (F-Q4-006); DN2LOGO394 like soft, NNLOsat B1/B2 differ 1.5-2 MeV at es<=8 (F-Q4-007); es10 hard blocked by crash |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | b3h2 _gs runs (e0f6d48); D1 saw <= 2.6e-4 in 16O |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10, incl. hard interaction | B2 shift smaller | soft: F-Q4-002; hard: blocked by the crash |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | < 500 keV, 0.002 fm, 0.0015 fm | supported (F-Q4-005, checking): eb16 es10->12 -258 keV, +0.0008, -0.0009 fm |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2 | occupation as good or better | soft: supported (F-Q4-001, F-Q4-003); hard untested |

## Next cycles

1. Cycle 6 (jobs): read b3h2: B3 in the H1 table next to B1/B2 (finding), H2 removed norms per orbital for 3 nuclei and 2 hard interactions (finding), _gs vs baseline (must agree to printed digits).
2. When D1 reports the crash fix: resubmit hard es10 (intnat es10, intb0 e10/e12, intref14), h1e12, ref14ca, and 16O/40Ca B1/B2 12->12; then hard H1/H3 verdicts.
3. Level 2: B4/B5 comparison once D1's density transform is announced (products/D1/USAGE.md).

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
| b3h2 | B3 eb14 + B2 _gs (H2 print), build e0f6d48 | 20 | cpu-4x32 | 12.5 | pending (63382180-63382185) |

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

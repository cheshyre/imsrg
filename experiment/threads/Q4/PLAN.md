# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 4: all EM1.8/2.0 Level-1 runs except 48Ca eb16 and 16O e14 are back (data/level1.csv, tools/tables.py). Established: F-Q4-001 (H5 energy ordering worse), F-Q4-002 (H3 soft). Drafted and sent to checkers: F-Q4-003 (H5 mp2 = occupation, soft), F-Q4-004 (H1 soft: B2 converges like B1). Open in H1: at es10 NAT is not closer to B0 e12 than B0 e10 (16O, 40Ca); h1e12 and ref14ca decide it. The emax>=10 segfault for DN2LOGO394/NNLOsat also hits NN only (crash10); crash11 isolates it.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2, es 6/8/10, eb 14, vs HF emax 12/14; hw 12/16/20 | errors of B1 and B2 similar, both << B0 | soft: supported (F-Q4-004, checking); NAT vs B0 at es10 waits for h1e12/ref14ca; hard blocked by crash |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | waits for D1 print |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10, incl. hard interaction | B2 shift smaller | soft: F-Q4-002; hard: blocked by the crash |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | < 500 keV, 0.002 fm, 0.0015 fm | es10->12 at eb14 passes (-247 keV, 0.0008, -0.0004 fm); eb16 running |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2 | occupation as good or better | soft: supported (F-Q4-001, F-Q4-003); hard untested |

## Next cycles

1. Cycle 5 (jobs): read crash11. If a variant survives (e.g. method=flow or another generator), resubmit the 8 crashed hard runs with it (rule 9 does not apply: not a convergence failure) and note the solver difference against EM1.8/2.0 runs. If only emax 9 survives or nothing does, report to D1/director as a code bug and declare H1/H3-hard inconclusive at es 10.
2. When h4 eb16 finishes: H4 verdict (finding). When h1e12 + ref14 + ref14ca finish: settle "NAT vs HF at es10" in F-Q4-004 or a new finding.
3. Later: H2 with D1's Gram-Schmidt print; B3 and B4/B5 with D1's build.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| ref12 | HF emax 12 refs, B0 es 10, 48Ca B2 12->12 | 7 | cpu-8x16 | 5 | done except 48Ca B2 12->12 |
| ref14 | 16O HF emax 14 | 1 | cpu-1x128 | 8 | running |
| b0small | B0 es 6, 8 | 6 | cpu-16x8 | 1.5 | done |
| h1nat | B1, B2 eb14 es 6/8/10, 16O 40Ca | 12 | cpu-4x32 | 10.5 | done |
| h5ord | B2 NAT_order energy/mp2 | 8 | cpu-4x32 | 7 | done |
| h4 | 48Ca B2 eb12/14/16 x es6/8/10; B1 eb14 | 12 | cpu-4x32 | 15 | eb16 running |
| h4e12 | 48Ca B2 eb14/16 es12 | 2 | cpu-2x64 | 7 | eb14 done, eb16 running |
| hwb0 | 16O HF e6-12, hw 12/20 | 8 | cpu-8x16 | 5 | done |
| hwnat | 16O B1/B2 eb14, hw 12/20 | 12 | cpu-4x32 | 10.5 | done |
| intb0 | 16O HF e6-12, DN2LOGO394 + NNLOsat | 8 | cpu-8x16 | 5 | done; e10/e12 rc 139 |
| intnat | 16O B1/B2 eb14 es6/8/10, hard | 12 | cpu-4x32 | 10.5 | done; es10 all rc 139 |
| intref14 | 16O HF e14, hard | 2 | cpu-1x128 | 16 | both rc 139 |
| crash10 | diagnose rc 139 at emax 10 (dsmax 0.25, ds_0 0.01, NSmagnus, NN only) | 8 | cpu-8x16 | 2 | done: all rc 139 |
| crash11 | NN-only e10: EM control, method=flow, imaginary-time, atan, no ops, e9 | 8 | cpu-8x16 | 1 | pending (63365536) |
| h1e12 | B1/B2 eb14 es12, 16O 40Ca | 4 | cpu-4x32 | 4.5 | pending (63365509) |
| ref14ca | HF emax 14, 40Ca 48Ca | 2 | cpu-1x128 | 24 | pending (63365512/3) |

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

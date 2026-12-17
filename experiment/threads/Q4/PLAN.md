# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 3: most EM1.8/2.0 Level-1 runs are back (data/level1.csv). The tables come from `tools/tables.py`. F-Q4-001 (H5, energy ordering is worse) and F-Q4-002 (H3 soft) are established. Every hard-interaction run at emax >= 10 segfaulted, and crash10 is diagnosing it.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2, es 6/8/10, eb 14, vs HF emax 12/14; hw 12/16/20 | errors of B1 and B2 similar, both << B0 | waits for ref12/ref14 |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | waits for D1 print |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10, incl. hard interaction | B2 shift smaller | soft: F-Q4-002; hard: blocked by the crash |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | < 500 keV, 0.002 fm, 0.0015 fm | eb16/es12 running |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2 | occupation as good or better | energy: F-Q4-001; mp2 running |

## Next cycles

1. Cycle 4 (jobs): rerun extract.py + tables.py; H1 verdict from ref12/ref14; H4 and H5 (mp2) verdicts. Read crash10: if a variant survives, resubmit the 8 crashed runs with it (intb0 e10/e12, intnat es10, intref14). If none survives, the crash is an emax-10 code problem with bare interactions; report it in STATUS for D1/director and use emax <= 8 for the hard-interaction H3 (es 8, ref = B0 e8 is not enough, so H3-hard stays inconclusive).
2. Later: H2 with D1's print, B3 and B4/B5 with D1's build.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| ref12 | HF emax 12 refs, B0 es 10, 48Ca B2 12->12 | 7 | cpu-8x16 | 5 | running (e10 done) |
| ref14 | 16O HF emax 14 | 1 | cpu-1x128 | 8 | running |
| b0small | B0 es 6, 8 | 6 | cpu-16x8 | 1.5 | done |
| h1nat | B1, B2 eb14 es 6/8/10, 16O 40Ca | 12 | cpu-4x32 | 10.5 | done except 1 job |
| h5ord | B2 NAT_order energy/mp2 | 8 | cpu-4x32 | 7 | energy done, mp2 running |
| h4 | 48Ca B2 eb12/14/16 x es6/8/10; B1 eb14 | 12 | cpu-4x32 | 15 | 1 of 3 jobs done |
| h4e12 | 48Ca B2 eb14/16 es12 | 2 | cpu-2x64 | 7 | running |
| hwb0 | 16O HF e6-12, hw 12/20 | 8 | cpu-8x16 | 5 | e12 running |
| hwnat | 16O B1/B2 eb14, hw 12/20 | 12 | cpu-4x32 | 10.5 | 11/12 done |
| intb0 | 16O HF e6-12, DN2LOGO394 + NNLOsat | 8 | cpu-8x16 | 5 | done; e10/e12 rc 139 |
| intnat | 16O B1/B2 eb14 es6/8/10, hard | 12 | cpu-4x32 | 10.5 | es10 all rc 139; es8 partly running |
| intref14 | 16O HF e14, hard | 2 | cpu-1x128 | 16 | both rc 139 |
| crash10 | diagnose rc 139 at emax 10 (dsmax 0.25, ds_0 0.01, NSmagnus, NN only) | 8 | cpu-8x16 | 2 | pending (63362133) |

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

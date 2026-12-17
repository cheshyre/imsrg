# Plan of thread Q4

## Question

Which natural-orbital construction (B1 pure NAT, B2 2024 hybrid HF+NAT, B3 frozen NAT) gives the best truncated basis, and do the 2024 paper's claims H1 to H5 hold?

## Where we are

Cycle 2: only b0small is back (B0 es 6/8, 16O/40Ca/48Ca, data/b0small.csv); all other Level-1 sets run. DN2LOGO394 and NNLOsat 16O repeats (intb0, intnat, intref14) submitted cycle 2. Working hypothesis: B1 and B2 converge alike in energy (H1), B2 removes the reference-energy shift (H3).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | B2 converges like B1 | B0/B1/B2, es 6/8/10, eb 14, 16O+40Ca(+48Ca B1/B2 at eb 14) vs HF emax 12 (14) | |E(B2)-Eref| ~ |E(B1)-Eref| , both << B0 | runs submitted |
| H2 | Gram-Schmidt changes NAT little | removed norm per orbital | small norms | waits for D1 print |
| H3 | HF reference avoids NAT-reference shifts | E(B2)-E(B0) vs E(B1)-E(B0) at es 10; E_ref - EHF per basis | B2 shift smaller/smoother | runs submitted |
| H4 | eb 16, E3max 24 -> es 10 converged | 48Ca B2 eb 12/14/16 x es 6/8/10/12 | changes < 500 keV, 0.002 fm (Rch), 0.0015 fm (skin) | runs submitted |
| H5 | occupation ordering is right | NAT_order occupation/energy/mp2, B2, es 6/8 | occupation as good or better | runs submitted |

## Next cycles

1. Cycle 1 (done): submitted ref12, ref14, b0small, h1nat, h5ord, h4, h4e12, hwb0, hwnat; wrote `tools/extract.py`.
2. Cycle 2 (done): b0small extracted, extract.py fixed for production logs; submitted intb0, intnat, intref14.
3. Cycle 3 (jobs done): extract to `data/level1.csv`, first verdicts for H1, H3, H5; findings to the checker. Submit DN2LOGO394 and NNLOsat repeats of H1/H3 for 16O once Q1's ME_INVENTORY.md lists them; add hw 12/20 for 16O (EM1.8/2.0 has arrived) if H1 needs the hw spread.
4. Later: H4 verdict (48Ca), H2 with D1's print, B3 and B4/B5 with D1's build.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours (limit) | State |
|---|---|---|---|---|---|
| ref12 | HF emax 12 refs, B0 es 10, 48Ca B2 12->12 | 7 | cpu-8x16 | 5 | running |
| ref14 | 16O HF emax 14 | 1 | cpu-1x128 | 8 | running |
| b0small | B0 es 6, 8 for 3 nuclei | 6 | cpu-16x8 | 1.5 | done, 6/6 rc 0, data/b0small.csv |
| h1nat | B1, B2 eb14 es 6/8/10, 16O 40Ca | 12 | cpu-4x32 | 10.5 | running |
| h5ord | B2 NAT_order energy/mp2, es 6/8 | 8 | cpu-4x32 | 7 | running |
| h4 | 48Ca B2 eb12/14/16 x es6/8/10; B1 eb14 | 12 | cpu-4x32 | 15 | running |
| h4e12 | 48Ca B2 eb14/16 es12 | 2 | cpu-2x64 | 7 | running |
| hwb0 | 16O HF emax 6-12 at hw 12, 20 | 8 | cpu-8x16 | 5 | running |
| hwnat | 16O B1/B2 eb14 es6/8/10 at hw 12, 20 | 12 | cpu-4x32 | 10.5 | running |
| intb0 | 16O HF e6-12, DN2LOGO394 + NNLOsat | 8 | cpu-8x16 | 5 | pending |
| intnat | 16O B1/B2 eb14 es6/8/10, DN2LOGO394 + NNLOsat | 12 | cpu-4x32 | 10.5 | pending |
| intref14 | 16O HF e14, DN2LOGO394 + NNLOsat | 2 | cpu-1x128 | 16 | pending |

## Stop rule

`done` when H1, H3, H4, H5 have verdicts with numbers (by hour 120), H2 and B3 by hour 192, and ANSWER.md names the basis for Q3 and Q5 with its evidence.

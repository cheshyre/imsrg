# Plan of thread Q3

## Question

Do the IMSRG(3)-N7 and perturbative-triples corrections converge faster in e_small (and in the three-body truncations) with IMSRG(2)-density orbitals than with MP2 orbitals?

## Where we are

Cycle 1, hour 0. Nothing measured by Q3 yet. Prep-e8 showed N7 runs without crash at emax 4, 6 (HF) and NAT12->8. First tier: triples for B0/B1/B2, N7 cost map for B0 and B2.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H3a | Triples correction changes less between successive e_small in B2 than in B0 | q3-tri-*, 16O and 40Ca, e_small 4-10 | smaller |dE_T(e)-dE_T(e-2)| for B2 | running (cycle 1) |
| H3b | N7 correction E(N7)-E(IMSRG2) converges faster in e_small in NAT bases than HF | q3-n7c-* then a production set | smaller differences for B2 | cost map first |
| H3c | Bases from the IMSRG(2) density (B4/B5) beat B1/B2 on H3a/H3b | level 3, needs D1 build and Q2/Q4 basis | smaller differences for B4/B5 | waiting for D1 |

## Next cycles

1. Cycle 1 (done): 11 jobs submitted (38 runs, 55 node-hours reserved); collector `tools/collect.py` reproduces prep Part E numbers.
2. Cycle 2: collect; write `products/Q3/N7_COSTS.md`; size the N7 production set (B0, B1, B2 at e_small 4, 6, 8 with truncation convergence) from the measured cost; queue 48 h of work.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| q3-tri-b0 | IMSRG(2)+triples, B0, 16O/40Ca, e 4-10 | 8 | cpu-8x16, 03:00:00 | <= 3 | submitted 12:43Z, pending |
| q3-tri-nat | IMSRG(2)+triples, B1/B2 (NAT14), 16O/40Ca, e 4-10 | 16 | cpu-4x32, 03:00:00 | <= 12 | submitted 12:43Z, pending |
| q3-n7c-s | N7 cost map, B0, e 4/6/8, truncations up to (4,8) | 8 | cpu-4x32, 08:00:00 | <= 16 | submitted 12:43Z, pending |
| q3-n7c-l | N7 cost map, B0, e4 (4,12), e6 (6,9) | 2 | cpu-1x128, 08:00:00 | <= 16 | submitted 12:43Z, pending |
| q3-n7c-nat | N7 cost map, B2 NAT14 -> 4/6/8 | 4 | cpu-2x64, 04:00:00 | <= 8 | submitted 12:43Z, pending |

## Stop rule

`done` when (1) `products/Q3/N7_COSTS.md` exists (due hour 48) and (2) by hour 192 a table of the N7 and triples corrections vs e_small for MP2-based (B1, B2) and IMSRG-density-based (B4/B5) bases exists with a verdict on "corrections change less between successive e_small than with B1 or B2".

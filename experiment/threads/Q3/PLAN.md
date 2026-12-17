# Plan of thread Q3

## Question

Do the IMSRG(3)-N7 and perturbative-triples corrections converge faster in e_small (and in the three-body truncations) with IMSRG(2)-density orbitals than with MP2 orbitals?

## Where we are

Cycle 4, hour ~2.5. N7 cost map has B0/B1/B2 rows up to (4,10) and (6,9). dE_N7 in B0 still moves by 0.1-0.5 MeV per +2 in e3max_imsrg at e4-e8 (B0 e4: E6..E12 +0.84/+0.51/-0.02/-0.12; full space at e4 is (4,12)). No-split triples are -3.4 to -4.6 MeV and shift E(IMSRG2) by 0.3-0.45 MeV (F-Q3-004, likely): triples not usable for the verdict as printed. Level-3 pilot (B4/B5 from Q1's IMSRG(2) density, e_big 8) prepared.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H3a | Triples correction changes less between successive e_small in B2 than in B0 | q3-tri-ns-* (no Omega split), 16O and 40Ca, e_small 4-10 | smaller |dE_T(e)-dE_T(e-2)| for B2 | no-split steps equal in B0 and B1/B2 (e6->e8 -0.24 vs -0.21), but values doubtful (F-Q3-004); not usable without a code fix (P1) |
| H3b | N7 correction E(N7)-E(IMSRG2) converges faster in e_small in NAT bases than HF | q3-n7p-*, q3-n7t2-nat | smaller differences for B2 at converged truncation | fixed-cut comparison not meaningful (F-Q3-001); e3max curve needed (F-Q3-002); open |
| H3c | Bases from the IMSRG(2) density (B4/B5) beat B1/B2 on H3a/H3b | q3-l3p-s/m (e_big 8, e_small 4/6, equal-binary B1/B2 partners) | smaller differences for B4/B5 | pilot submitted cycle 4 (format and signs checked, Q3-4-B) |

## Next cycles

1. Cycle 1 (done): 11 jobs submitted (38 runs, 55 node-hours reserved); collector `tools/collect.py` reproduces prep Part E numbers.
2. Cycle 2 (done): preliminary products/Q3/N7_COSTS.md; q3-n7p-b0 and q3-n7p-nat submitted (28 runs).
3. Cycle 3 (done): collected 66 runs, full N7_COSTS.md, findings F-Q3-001..003, queued q3-tri-ns-b0/nat and q3-n7t2-nat.
4. Cycle 4 (done): collected 99 runs, F-Q3-004; queued tier 3 (q3-n7t3-m/l/xl) and level-3 pilot (q3-l3p-s/m).
5. Cycle 5+: collect NAT (4,10)/(4,12), tier 3, pilot; e3max/emax_3body curve per basis and e_small; decide whether B4/B5 go to e_big 14 (needs D1 `transform` or a Q1 HF-basis density at e_big 14).
6. Later: verdict table N7 vs e_small for B0/B2/B4/B5 at the largest converged truncation; 40Ca N7 if 16O shows a difference.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| q3-tri-b0 | IMSRG(2)+triples, B0, 16O/40Ca, e 4-10 | 8 | cpu-8x16, 03:00:00 | <= 3 | e4-e8 done, e10 running |
| q3-tri-nat | IMSRG(2)+triples, B1/B2 (NAT14), 16O/40Ca, e 4-10 | 16 | cpu-4x32, 03:00:00 | <= 12 | submitted 12:43Z, running |
| q3-n7c-s | N7 cost map, B0, e 4/6/8, truncations up to (4,8) | 8 | cpu-4x32, 08:00:00 | <= 16 | 6 done, 2 running |
| q3-n7c-l | N7 cost map, B0, e4 (4,12), e6 (6,9) | 2 | cpu-1x128, 08:00:00 | <= 16 | submitted 12:43Z, running |
| q3-n7c-nat | N7 cost map, B2 NAT14 -> 4/6/8 | 4 | cpu-2x64, 04:00:00 | <= 8 | running |
| q3-n7p-b0 | N7 production B0 (e4-10, t2E6..t4E10) | 8 | cpu-4x32, 06:00:00 | <= 12 | submitted cycle 2 (63358817/18) |
| q3-n7p-nat | N7 production B1 + B2 (e4-10, t2E6/t4E6/t4E8) | 20 | cpu-4x32, 07:00:00 | <= 35 | submitted cycle 2 (63358820-24) |
| q3-tri-ns-b0 | triples, no Omega split, B0 16O/40Ca e4-10 | 8 | cpu-8x16, 01:30:00 | <= 1.5 | submitted cycle 3 (63362121) |
| q3-tri-ns-nat | triples, no Omega split, B1/B2 16O/40Ca e4-10 | 16 | cpu-4x32, 03:00:00 | <= 12 | submitted cycle 3 (63362122-25) |
| q3-n7t2-nat | N7 e3max convergence B1/B2: e4 (4,10),(4,12), e6/e8 (4,10) | 8 | cpu-4x32, 07:00:00 | <= 14 | submitted cycle 3 (63362126/27) |
| q3-n7t3-m | N7 B0/B2 e6, e8 at (4,12) | 4 | cpu-4x32, 11:00:00 | <= 11 | submitted cycle 4 (63365589-603) |
| q3-n7t3-l | N7 B2 e6 (6,9), B0/B2 e8 (6,9) | 3 | cpu-1x128, 10:00:00 | <= 30 | submitted cycle 4 (63365589-603) |
| q3-n7t3-xl | N7 B0/B2 e6 (6,12) | 2 | cpu-1x128, 24:00:00 | <= 48 | submitted cycle 4 (63365589-603) |
| q3-l3p-s | B1/B2/B4/B5 at e_big 8: IMSRG2+triples e4/6, N7 (2,6),(4,8) | 24 | cpu-4x32, 01:30:00 | <= 9 | submitted cycle 4 (63365620-28), density check passed 20/20 signs |
| q3-l3p-m | same bases: N7 e4 (4,12), e6 (4,10) | 8 | cpu-4x32, 05:00:00 | <= 10 | submitted cycle 4 (63365620-28), density check passed 20/20 signs |

## Stop rule

`done` when (1) `products/Q3/N7_COSTS.md` exists (due hour 48) and (2) by hour 192 a table of the N7 and triples corrections vs e_small for MP2-based (B1, B2) and IMSRG-density-based (B4/B5) bases exists with a verdict on "corrections change less between successive e_small than with B1 or B2".

# Plan of thread Q3

## Question

Do the IMSRG(3)-N7 and perturbative-triples corrections converge faster in e_small (and in the three-body truncations) with IMSRG(2)-density orbitals than with MP2 orbitals?

## Where we are

Cycle 2, hour 0.5. B0 N7 cost points e4-e8 up to (4,8) finished (memory <9 GB, 3-90 s/step at 32 threads); B0 triples e4-e8 finished. N7 production grid for B0/B1/B2 at e4-10 x {t2E6,t4E6,t4E8} (+B0 t4E10) submitted.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H3a | Triples correction changes less between successive e_small in B2 than in B0 | q3-tri-*, 16O and 40Ca, e_small 4-10 | smaller |dE_T(e)-dE_T(e-2)| for B2 | running (cycle 1) |
| H3b | N7 correction E(N7)-E(IMSRG2) converges faster in e_small in NAT bases than HF | q3-n7c-* then a production set | smaller differences for B2 | cost map first |
| H3c | Bases from the IMSRG(2) density (B4/B5) beat B1/B2 on H3a/H3b | level 3, needs D1 build and Q2/Q4 basis | smaller differences for B4/B5 | waiting for D1 |

## Next cycles

1. Cycle 1 (done): 11 jobs submitted (38 runs, 55 node-hours reserved); collector `tools/collect.py` reproduces prep Part E numbers.
2. Cycle 2 (done): preliminary products/Q3/N7_COSTS.md; q3-n7p-b0 and q3-n7p-nat submitted (28 runs).
3. Cycle 3: collect triples B1/B2 (16O, 40Ca) and B2 cost rows; first B0-vs-B1/B2 triples table and a finding with checker; complete N7_COSTS.md; queue tier 2 (t4E10, t4E12, t6E9 in B1/B2; B0 t6 at e8) for 48 h.
4. Later: verdict table N7 + triples vs e_small; level 3 with B4/B5 when D1's build exists.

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

## Stop rule

`done` when (1) `products/Q3/N7_COSTS.md` exists (due hour 48) and (2) by hour 192 a table of the N7 and triples corrections vs e_small for MP2-based (B1, B2) and IMSRG-density-based (B4/B5) bases exists with a verdict on "corrections change less between successive e_small than with B1 or B2".

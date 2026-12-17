# Plan of thread Q2

## Question

At fixed small e_small, do bases from the IMSRG(2) density (B4 pure, B5 with HF occupied orbitals) give energies and charge radii closer to the large-space reference than MP2 natural orbitals (B1, B2)?

## Where we are

Cycle 2 (hour 10). Nothing measured yet. Gate G2 lacks T4 (perturbative limit); Q2 owns it. The T4 build b6b96cc failed at compile; fixed (47d593f), rebuild 63386901 pending; t4 is submitted when the binary exists (nat.py refuses earlier). Analysis tools ready: tools/t4_analyze.py, tools/table.py. D1's density transform fails, so B4/B5 use HF-basis densities with e_big = e_dens (8 now; 10 for 16O now, 40Ca/48Ca when Q1's d10 ends). B1/B2 are rerun at the same e_big with the same build (e8c2cef) for equal settings.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| T4 | IMSRG(2) density -> MP2 density as lambda -> 0 (hh, pp blocks) | runsets/t4 (16O, emax 4, lambda 1..1/16), tools/t4_analyze.py | r_hhpp falls ~ linearly with lambda | rebuild 47d593f pending |
| PH | HF-basis densities from the GPU build are readable by the CPU build (same HF signs) | Q2-1-B on Q1 hard8cpu vs hard8gpu | identical elements | open |
| G1 | B4 or B5 cut |E - E_ref| and |Rch - Rch_ref| by >= 30% vs B1 at equal e_big, e_small | p8, p10o, later p10ca | ratio <= 0.7 | open |
| G2h | the gain grows with interaction hardness | p8 hardness rows (e_big 8 -> 6) | ratio falls EM1820 -> EM2020 -> EM2220 -> NNLOsat | open |

## Next cycles

1. Cycle 3 (when a job ends): submit t4 on build 47d593f (after CHECK); extract finished sets with tools/extract.py into data/, run tools/table.py; phase test d8own vs Q1 GPU e8 densities (tools/cmp_obdm.py).
2. Then: T4 verdict (tools/t4_analyze.py on runs/Q2/t4); first B1/B2/B4/B5 table at e_small 6, 8 for 16O and 40Ca; findings and checker.
3. Later: e_small 10 (needs D1 crash fix and Q1 d12 or D1 transform), e_dens 8 vs 10 (needs D1 transform), hardness at e_small 8 (needs D1 crash fix).

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| t4 | T4 perturbative limit | 10 | cpu-16x8, 0.5 h | 0.5 | waits for build 63386901 (47d593f); submit when CHECK passes |
| d8own | own-build B0 e8 densities (6 systems) + phase test vs Q1 | 6 | cpu-8x16, 2.5 h | 2.5 | job 63382344 |
| p8 | B1/B2/B4/B5, e_big 8, es 4/6, 6 systems | 32 | cpu-32x4, 1 h | 1 | job 63382353 (after d8own) |
| d8ca394 + p8ca394 | 40Ca DN2LOGO394 e8 density, B1/B2/B4/B5 8->6 | 1 + 4 | cpu-1x128 1.5 h; cpu-4x32 1 h | 2.5 | jobs 63382451, 63382454 |
| p10o | 16O B1/B2/B4/B5, e_big 10, es 6/8 | 8 | cpu-8x16, 1.5 h | 1.5 | job 63382354 |
| p10ca | 40Ca and 48Ca e_big 10, es 6/8 | 16 | cpu-8x16, 2.5 h | 5 | jobs 63387159, 63387160 |

## Stop rule

By hour 132: table of B1, B2, B4, B5 against the reference at e_small 6, 8, 10 for 16O and 40Ca, and a verdict: gain (B4 or B5 error <= 0.7 x B1 error in E and Rch), no effect (within 10%), or in between.

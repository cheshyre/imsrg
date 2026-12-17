# Plan of thread Q2

## Question

At fixed small e_small, do bases from the IMSRG(2) density (B4 pure, B5 with HF occupied orbitals) give energies and charge radii closer to the large-space reference than MP2 natural orbitals (B1, B2)?

## Where we are

Cycle 1 (hour 8). Nothing measured yet. Gate G2 lacks T4 (perturbative limit); Q2 owns it. D1's density transform fails, so B4/B5 use HF-basis densities with e_big = e_dens (8 now; 10 for 16O now, 40Ca/48Ca when Q1's d10 ends). B1/B2 are rerun at the same e_big with the same build (e8c2cef) for equal settings.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| T4 | IMSRG(2) density -> MP2 density as lambda -> 0 (hh, pp blocks) | runsets/t4 (16O, emax 4, lambda 1..1/16) | relative distance falls ~ linearly with lambda | build in progress |
| PH | HF-basis densities from the GPU build are readable by the CPU build (same HF signs) | Q2-1-B on Q1 hard8cpu vs hard8gpu | identical elements | open |
| G1 | B4 or B5 cut |E - E_ref| and |Rch - Rch_ref| by >= 30% vs B1 at equal e_big, e_small | p8, p10o, later p10ca | ratio <= 0.7 | open |
| G2h | the gain grows with interaction hardness | p8 hardness rows (e_big 8 -> 6) | ratio falls EM1820 -> EM2020 -> EM2220 -> NNLOsat | open |

## Next cycles

1. Cycle 1: Q2-1-A (scale_interaction build, t4 run list), Q2-1-B (phase check), Q2-1-D (reuse Q4 numbers), Q2-1-C (submit p8, p10o; only if B shows equal phases, else write own-build densities first).
2. Cycle 2: submit t4 (card Q2-1-F again); compare d8own with Q1's GPU e8 densities (tools/cmp_obdm.py) = phase test; extract p8/p10o; first B4/B5 vs B1/B2 table; run lists for 40Ca/48Ca e_big 10 (wait for Q1 d10).
3. Later: hardness series at e_small 8 (needs e_big 10 densities for the hard interactions or D1's transform), e_dens 8 vs 10 (needs D1's transform), 48Ca.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| t4 | T4 perturbative limit | 10 | cpu-16x8, 0.5 h | 0.5 | waits for build 63382202 (submit next cycle, card Q2-1-F) |
| d8own | own-build B0 e8 densities (6 systems) + phase test vs Q1 | 6 | cpu-8x16, 2.5 h | 2.5 | job 63382344 |
| p8 | B1/B2/B4/B5, e_big 8, es 4/6, 6 systems | 32 | cpu-32x4, 1 h | 1 | job 63382353 (after d8own) |
| d8ca394 + p8ca394 | 40Ca DN2LOGO394 e8 density, B1/B2/B4/B5 8->6 | 1 + 4 | cpu-1x128 1.5 h; cpu-4x32 1 h | 2.5 | jobs 63382451, 63382454 |
| p10o | 16O B1/B2/B4/B5, e_big 10, es 6/8 | 8 | cpu-8x16, 1.5 h | 1.5 | job 63382354 |
| p10ca | 40Ca (and 48Ca) e_big 10, es 6/8 | 8-16 | cpu-8x16 | 1.5-3 | waits for Q1 d10 |

## Stop rule

By hour 132: table of B1, B2, B4, B5 against the reference at e_small 6, 8, 10 for 16O and 40Ca, and a verdict: gain (B4 or B5 error <= 0.7 x B1 error in E and Rch), no effect (within 10%), or in between.

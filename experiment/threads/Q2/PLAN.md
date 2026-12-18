# Plan of thread Q2

## Question

At fixed small e_small, do bases from the IMSRG(2) density (B4 pure, B5 with HF occupied orbitals) give energies and charge radii closer to the large-space reference than MP2 natural orbitals (B1, B2)?

## Where we are

Cycle 3 (hour 13). No B1/B2/B4/B5 run has finished. Gate G2 still lacks T4: build 47d593f gave wrong numbers (scale factor read as 0), and the test was redesigned (scale_residual, DECISIONS cycle 3); rebuild a2e0edd is job 63393870. GPU- and CPU-written densities agree to 1e-15 with no sign flips, so all sets read Q1's densities directly. D1's density transform is untested, so e_big = e_dens everywhere.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| T4 | IMSRG(2) density -> MP2 density as lambda -> 0 (hh, pp blocks), H = E_HF + F + lambda*Gamma | runsets/t4 (16O, emax 4, lambda 1..1/16), tools/t4_analyze.py | r_hhpp falls ~ linearly with lambda | rebuild a2e0edd pending |
| PH | HF-basis densities from the GPU build are readable by the CPU build (same HF signs) | Q1 b0e8sb vs d8gpu, hard8gpu_O16; d10 vs hard10gpu | identical elements | confirmed: 0 flips, max diff 1e-15 (16O) |
| G1 | B4 or B5 cut |E - E_ref| and |Rch - Rch_ref| by >= 30% vs B1 at equal e_big, e_small | p8b, p10o, p10ca, later p12 | ratio <= 0.7 | open |
| G2h | the gain grows with interaction hardness | p8b (e_big 8 -> 6) and p10h (10 -> 6, 8) | ratio falls EM1820 -> EM2020 -> EM2220 -> NNLOsat | open |

## Next cycles

1. When build a2e0edd passes CHECK: bundle t4; then tools/t4_analyze.py on runs/Q2/t4 and the T4 verdict (finding, checker).
2. When p8b, p10o, p10ca, p10h finish: tools/extract.py into data/, tools/table.py against data/b0_refs.csv and Q4's references; first B1/B2/B4/B5 table; findings, checker.
3. When Q1's d12 density files exist: p12 (e_big 12, e_small 6, 8, 10; 16O and 40Ca; B1, B2, B4, B5; cpu-6x21). This gives the e_small 10 column of the done criterion. Reuse Q4's 48Ca B2 12 -> 6, 8, 10 (runs/Q4/h4).
4. When D1 announces the transform: e_dens 8 against 10 for 16O at e_big 14.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| t4 | T4 perturbative limit | 10 | cpu-16x8, 0.5 h | 0.5 | waits for build a2e0edd |
| p8b | B1/B2/B4/B5, e_big 8, 16O/40Ca/48Ca, 5 interactions, 16O also at hw 12, 20 (NNLOsat 12, 14) | 96 | cpu-32x4, 1 h | 3 | jobs 63393992, 63393993, 63393996; replaces d8own, p8, d8ca394, p8ca394 (cancelled) |
| p10o | 16O EM1.8/2.0, e_big 10, es 6/8 | 8 | cpu-8x16, 1.5 h | 1.5 | job 63382354 |
| p10ca | 40Ca and 48Ca EM1.8/2.0, e_big 10, es 6/8 | 16 | cpu-8x16, 2.5 h | 5 | jobs 63387159, 63387160 |
| p10h, p10hca | 16O four hard interactions, 40Ca DN2LOGO394, e_big 10, es 6/8 | 32 + 8 | cpu-8x16, 1.5 h and 2.5 h | 8.5 | jobs 63393994, 63393995, 63394001, 63394002; 63394003 (p10hca) |
| p12 | 16O, 40Ca EM1.8/2.0, e_big 12, es 6/8/10 | 24 | cpu-6x21 | about 12 (assumed) | waits for Q1 d12 |

## Stop rule

By hour 132: table of B1, B2, B4, B5 against the reference at e_small 6, 8, 10 for 16O and 40Ca, and a verdict: gain (B4 or B5 error <= 0.7 x B1 error in E and Rch), no effect (within 10%), or in between.

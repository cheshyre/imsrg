# Plan of thread Q2

## Question

At fixed small e_small, do bases from the IMSRG(2) density (B4 pure, B5 with HF occupied orbitals) give energies and charge radii closer to the large-space reference than MP2 natural orbitals (B1, B2)?

## Where we are

Cycle 11 (hour 39): all runs at e_big 8 and 10 with e_small < e_big are done for B1, B2, B4, B5 (frozen sets queued). Q4's first 12 -> 12 runs show that the B1 and B2 errors of 16O EM1.8/2.0 at e_small 10 are almost all offset (F-Q2-005). NNLOsat is the one case with a shorter step 6 -> 8 (F-Q2-006). The offsets of B4 and B5 (s8im, s10, s12im) decide both.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| T4 | IMSRG(2) density -> MP2 density as lambda -> 0 (hh, pp blocks), H = E_HF + F + lambda*Gamma | runsets/t4 (16O, emax 4, lambda 1..1/16), tools/t4_analyze.py | r_hhpp falls ~ linearly with lambda | confirmed: F-Q2-001, last ratio 2.07 |
| PH | HF-basis densities from the GPU build are readable by the CPU build (same HF signs) | Q1 b0e8sb vs d8gpu, hard8gpu_O16; d10 vs hard10gpu | identical elements | confirmed: 0 flips, max diff 1e-15 (16O) |
| G1 | B4 or B5 cut |E - E_ref| and |Rch - Rch_ref| by >= 30% vs B1 at equal e_big, e_small | p8b, p10o, p10ca, later p12 | ratio <= 0.7 | Ca, e_big 10: not met (F-Q2-002); 16O EM1.8/2.0: met only at 12 -> 8 (F-Q2-003); offset open |
| G2h | the gain grows with interaction hardness | p8b (e_big 8 -> 6) and p10h (10 -> 6, 8) | ratio falls EM1820 -> EM2020 -> EM2220 -> NNLOsat | energy: not supported within the EM series (F-Q2-004); NNLOsat: step 6 -> 8 shorter by 36 to 39%, radius mixed (F-Q2-006), offsets of B4/B5 open |
| G3 | B4/B5 have a smaller truncation error than B1/B2, not only another offset | T(B) = E(B, e_small) - E(B, e_small = e_big): 8 -> 6 (s8im + Q4 same8), 10 -> 6, 8 (s10), 12 -> 6, 8, 10 (s12im + Q4 same12) | T(B4)/T(B1) and T(B5)/T(B2) <= 0.7 | open; 16O EM1.8/2.0 at e_big 12: prediction O(B5) <= 109 keV, O(B4) <= 126 keV (F-Q2-005) |
| G5 | the 16O gain at 10 -> 8 does not come from the splitting of Omega | ns10 against p10o, p10f | same error ratios within 0.1 | open |
| G4 | e_dens 8 is enough | p14o, p14ca, p14c48: e_dens 8, 10, 12 | change far below the B4/B1 difference | open |

## Next cycles

0. First command of every cycle: `python3 tools/trunc.py`. It rereads all sets and writes data/collected.csv and data/trunc.md (offset O, truncation T, per e_dens, with and without splitting). Pure offset in NNLOsat 16O at 8 -> 6 would need O(B4) = -1726 and O(B5) = -857 keV.

1. ns10 (Magnus-scheme control, in job 63462775): compare the B1, B2, B4, B5 errors at 10 -> 8 against B0 e 10, all without splitting of Omega, with the default ones (p10o, p10f, B0 in runs/Q4/ref12), and T(B) with s10. If B5/B1 or B4/B1 in energy moves to within 10% of 1, the gain belongs to the splitting scheme.
2. Read in this order: (a) fr8 control: em1820_o16_B3file_eb8_es6 must equal em1820_o16_B3_eb8_es6; (b) s8im with p8b, p8f: T(B) for 8 -> 6, all interactions; (c) s10 with p10o, p10h, p10f, p10ca: T(B) for 10 -> 6, 8; (d) p12s im_ca40: 40Ca at e_small 10; (e) p14o, p14ca: e_dens; (f) p14ho, p14hca; (g) fr8, fr10; (h) p12s ca48.
3. In every transform run check the two ReadDensityMatrix lines (skipped 0, trace A), and the gates of D1 (63454394, 63426646): if one fails, do not use p14*, and the NNLOsat runs of s12im.
4. B1/B2/B3 partners at e_big 14: runs/Q4/{h1nat,h4,intnat,hard10,ca40h}; 8 -> 8: runs/Q4/same8; 12 -> 12: runs/Q4/{same12,same12h}. Arguments compared, equal (tools/gen_gap.py).
5. tools/extract.py reads B3 and BF with the Q4 parser's frozen label; check the basis column before use.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| t4 | T4 perturbative limit | 10 | shared, 32 CPUs, 25 min | 0.05 | done, build a2e0edd |
| p8b | B1/B2/B4/B5, e_big 8, 16O/40Ca/48Ca, 5 interactions, 16O also at hw 12, 20 (NNLOsat 12, 14) | 96 | cpu-32x4, 1 h | 3 | jobs 63393992, 63393993, 63393996; replaces d8own, p8, d8ca394, p8ca394 (cancelled) |
| p10o | 16O EM1.8/2.0, e_big 10, es 6/8 | 8 | cpu-8x16, 1.5 h | 1.5 | done; B1/B2 valid, B4/B5 stopped (trace limit) |
| p10ca | 40Ca and 48Ca EM1.8/2.0, e_big 10, es 6/8 | 16 | cpu-8x16, 2.5 h | 5 | done, 16 of 16 valid (F-Q2-002) |
| p10h, p10hca | 16O four hard interactions, 40Ca DN2LOGO394, e_big 10, es 6/8 | 32 + 8 | cpu-8x16, 1.5 h and 2.5 h | 8.5 | jobs 63393994, 63393995, 63394001, 63394002; 63394003 (p10hca) |
| p12s | EM1.8/2.0, e_big 12, es 6/8/10: 16O and 40Ca B1/B2 (build e8c2cef) and B4/B5 (1e46cfc); 48Ca B1/B4/B5 (1e46cfc) | 12 + 12 + 9 | shared, half node, 3 x 21 threads, OMP_STACKSIZE=1G | 8.4 | jobs 63408285 (16O B1/B2), 63408287 (40Ca B1/B2), 63408288 (16O B4/B5), 63410727 (40Ca B4/B5, after 63357525), 63410728 (48Ca, after 63398877) |
| p10f | reruns of the B4/B5 runs at e_big 10 that stop at the 1e-8 trace limit, 1 control | 25 | shared, 4 x 16 | 2.9 | done |
| p8f | same at e_big 8, 2 controls | 24 | shared, 16 x 4 | 0.75 | done |
| d12ca48 | 48Ca EM1.8/2.0 B0 density, emax 12 | 1 | 2 GPU slots, 24 h | 12 gpu | job 63398877, OMP_STACKSIZE=1G added before the start |
| fr8, fr10 | frozen orbitals from the MP2 (B3) and IMSRG(2) (BF) density, 8 -> 6, 10 -> 6, 8; EM1.8/2.0, NNLOsat; 16O, 40Ca | 9 + 16 | shared 16x4, 4x16 | 1.4 | 63457945, 63457950 |
| s8im | 8 -> 8, B4/B5/BF, partners of Q4 same8 | 27 | shared 16x4 | 0.75 | 63457951 |
| ns10 | omega_norm_max=50000: 16O EM1.8/2.0, B0 at e 8, 10; B1/B2/B4/B5 10 -> 8, 10 -> 10, build 43f9269 | 10 | shared 4x16 | about 1 (estimate) | in s10-all, 63462775 |
| s10 (+ r12) | 10 -> 10, B1/B2/B4/B5, 16O five interactions, 40Ca, 48Ca; then 16O B0 e 12 for EM2.0, EM2.2 | 32 + 2 | shared 4x16, 2x32 | 6 | s10-all 63462775, limit 14 h |
| s12im | 12 -> 12, B4/B5, 16O and 40Ca, EM1.8/2.0 (e_dens 12), NNLOsat (e_dens 10) | 8 | shared 4x16 | 4 | 63458002 |
| p14o | 16O EM1.8/2.0, e_big 14, e_dens 8/10/12 -> 6, 8, 10 | 18 | shared 3x21 | 6.1 | 63457952, 63457956 |
| p14ca | same, 40Ca | 18 | shared 3x21 | 8.3 | 63457959, 63457963 |
| p14c48 | same, 48Ca, e_dens 8/10 | 12 | shared 3x21 | 6 | 63457974, 63457976 |
| p14ho | 16O hard, e_big 14: B4/B5 (e_dens 10; NNLOsat also 8), B1/B2 for EM2.0, EM2.2 | 40 | shared 3x21 | 14.5 | 63457965, 63457968, 63457979, 63457998 |
| p14hca | 40Ca NNLOsat, DN2LOGO394, e_big 14, e_dens 10, B4/B5 | 12 | shared 3x21 | 5.5 | 63457970 |

## Stop rule

By hour 132: table of B1, B2, B4, B5 against the reference at e_small 6, 8, 10 for 16O and 40Ca, and a verdict: gain (B4 or B5 error <= 0.7 x B1 error in E and Rch), no effect (within 10%), or in between.

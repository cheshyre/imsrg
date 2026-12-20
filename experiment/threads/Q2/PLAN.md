# Plan of thread Q2

## Question

At fixed small e_small, do bases from the IMSRG(2) density (B4 pure, B5 with HF occupied orbitals) give energies and charge radii closer to the large-space reference than MP2 natural orbitals (B1, B2)?

## Where we are

Cycle 17 (hour 73): cx10 and c48 are complete and read (F-Q2-015, 016, F-Q2-013 extended). For EM1.8/2.0 in calcium the verdict at e_small 6 and 8 does not depend on the splitting of Omega; 40Ca NNLOsat has a gain in T of 14 to 27%. Open: the 12 -> 10 gain in 40Ca without splitting (cx12), the hybrid and frozen NNLOsat pairs in 40Ca without splitting (cn10), NNLOsat at e_big 12 with e_dens 12 (d12o, d12ca).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| T4 | IMSRG(2) density -> MP2 density as lambda -> 0 (hh, pp blocks), H = E_HF + F + lambda*Gamma | runsets/t4 (16O, emax 4, lambda 1..1/16), tools/t4_analyze.py | r_hhpp falls ~ linearly with lambda | confirmed: F-Q2-001, last ratio 2.07 |
| PH | HF-basis densities from the GPU build are readable by the CPU build (same HF signs) | Q1 b0e8sb vs d8gpu, hard8gpu_O16; d10 vs hard10gpu | identical elements | confirmed: 0 flips, max diff 1e-15 (16O) |
| G1 | B4 or B5 cut |E - E_ref| and |Rch - Rch_ref| by >= 30% vs B1 at equal e_big, e_small | p8b, p10o, p10ca, p12s | ratio <= 0.7 | EM1.8/2.0: met only for 16O at 12 -> 8, at least two thirds of the energy gain is offset (F-Q2-003, 005); calcium not met; NNLOsat not met in the radius (F-Q2-006) |
| G2h | the gain grows with interaction hardness | T at 8 -> 6 | ratio falls EM1820 -> EM2020 -> EM2220 -> NNLOsat | supported in 16O: B4/B1 0.99, 0.97, 0.95, 0.52 (F-Q2-006, 007) |
| G3 | B4/B5 have a smaller truncation error than B1/B2, not only another offset | T(B) = E(B, e_small) - E(B, e_small = e_big) | T(B4)/T(B1) and T(B5)/T(B2) <= 0.7 | 8 -> 6: refuted for EM1.8/2.0, confirmed for NNLOsat 16O. EM1.8/2.0 at larger e_small: 16O met at 8 and 10, 40Ca not met at 8 (1.00, 0.99) nor at 10 (0.80, 0.74) (F-Q2-011). NNLOsat 16O at 10 -> 6, 8: B4/B1 met, B5/B2 met at 6 only |
| G5 | the 16O gain at 10 -> 8 does not come from the splitting of Omega | ns10 against p10o, p10f | same error ratios within 0.1 | hypothesis supported in 16O, prediction failed as written: the error ratio B5/B1 moves from 0.65 to 0.42, because the offset vanishes; the T ratios stay (0.57, 0.50 against 0.54, 0.47) (F-Q2-010); 40Ca and 48Ca at e_small 6, 8: T ratios unchanged (F-Q2-015) |
| G6 | the NNLOsat gain in T does not come from the splitting of Omega | ns10s against s10, p10h, p10f, fr10 | T(B4)/T(B1) at e_small 6 and 8 within 0.1 of 0.60 and 0.44 | confirmed in 16O: 0.62 and 0.50 (F-Q2-010); same in 40Ca: 0.86 and 0.75 against 0.85 and 0.73 (F-Q2-016) |
| G4 | e_dens 8 is enough | p14o, p14ca, p14c48: e_dens 8, 10, 12 | change far below the B4/B1 difference | refuted for EM1.8/2.0 and 16O NNLOsat: B5 from e_dens 8 is above B2 in every case measured (F-Q2-012) |

## Next cycles

0. First commands of every cycle: `python3 tools/trunc.py; python3 tools/ratios.py; python3 tools/edens.py; python3 tools/conv.py Q2/<new sets>`.
1. cx12 (63540099), 40Ca EM1.8/2.0, 12 -> 12, 10, 8 unsplit: expected T(10) ratios near the split ones (B4/B1 0.80, B5/B2 0.74) and O(B2), O(B5) near 0. If the ratios go to 1, the 20 to 26% in F-Q2-011 came from the splitting: correct F-Q2-011 and ANSWER.
2. cn10 (63540100), 40Ca unsplit at e_big 10: NNLOsat expected T(B5)/T(B2) 0.86, 0.77 and T(BF)/T(B3) 0.96, 0.89 at 6, 8 within 0.05; DN2LOGO394 expected 0.84 (B4/B1) and 0.82 (B5/B2) at 8.
3. cx10, c48, eb12b: done.
4. d12o (63537295, starts after Q1's 63517547) and d12ca (63537296, after 63517552): NNLOsat 12 -> 12, 10, 8, 6 with e_dens 12. They test whether the gain at e_small 8 survives at e_big 12; expected for 16O as at e_big 10: T(B4)/T(B1) 0.60 and 0.44, T(B5)/T(B2) 0.64 and 0.75 at 6 and 8, and no loss at e_small 10. Before use: compare the HF phases of the density with the transform of mp2e12 (tools/cmp_obdm.py; EHF agrees, phases at e 12 are not tested).
   The dependency waits for both runs of 63517547. If runs/Q1/hard12cpu/O16_NNLOsat_B0_ebig12_edens12/rc is 0 and its partner Ca40_EM2220 still runs: cancel 63537295 with nat.py, then submit runs/Q2/full/d12o.sh without --after. The same resubmission is needed if a dependency fails.
5. After items 1, 2, 4: correct findings, final table, ANSWER checked as a whole by nat-checker, then `done`. If Q1's densities are later than hour 120, close without item 4.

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

Replaced in cycle 12 (shared jobs never started; run directories and arguments kept):

| Job | Contents | Runs | Layout | Limit | Job id |
|---|---|---|---|---|---|
| eq12 | s12im | 8 | 8x16 | 4.5 h | 63517664 |
| eq10b | ns10, s10, and B3, BF NNLOsat 10 -> 10 | 44 | 8x16 | 7.5 h | 63517719 |
| p14a | p14o, p14ca: B5 all e_dens, B4 e_dens 8 at e_small 10 | 16 | 4x32 | 6 h | 63517720 |
| eb12b | p12n (NNLOsat 12 -> 6, 8, 10), p12s 48Ca, r12 | 44 | 8x16 | 8 h | 63517721 |
| p14b | p14ho, p14hca, p14c48: what is left | 13 | 4x32 | 6 h | 63517722 |
| ns10s | ns10 for NNLOsat: B1 to B5 10 -> 10, 8, 6, and B0 e 10, without splitting | 16 | 8x16 | 5 h | 63521264 |
| cx10 | 40Ca EM1.8/2.0 unsplit; 40Ca NNLOsat e_big 10; 16O rest unsplit (tools/gen_cx10.py) | 40 | 8x16 | 6.5 h | 63529005 |
| c48 | 48Ca: B4, B5 12 -> 12; B0, B1, B2, B4, B5 at e_big 10 unsplit (tools/gen_c48.py) | 15 | 8x16 | 4.5 h | 63532985 |
| d12o, d12ca | NNLOsat 16O, 40Ca: B4, B5, BF 12 -> 12, 10, 8, 6 with e_dens 12 (tools/gen_d12n.py) | 12 + 12 | 8x16 | 3.25 h, 4 h | 63537295, 63537296 |
| cx12, cn10 | 40Ca unsplit: EM1.8/2.0 at e_big 12; NNLOsat and DN2LOGO394 at e_big 10 (tools/gen_c17.py) | 13 + 21 | 8x16 | 9 h, 4.5 h | 63540099, 63540100 |

## Stop rule

By hour 132: table of B1, B2, B4, B5 against the reference at e_small 6, 8, 10 for 16O and 40Ca, and a verdict: gain (B4 or B5 error <= 0.7 x B1 error in E and Rch), no effect (within 10%), or in between.

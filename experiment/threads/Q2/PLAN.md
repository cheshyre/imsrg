# Plan of thread Q2

## Question

At fixed small e_small, do bases from the IMSRG(2) density (B4 pure, B5 with HF occupied orbitals) give energies and charge radii closer to the large-space reference than MP2 natural orbitals (B1, B2)?

## Where we are

Cycle 8 (hour 20). No new results: only build 1e46cfc finished, and it passed its check. The results so far are 40Ca and 48Ca EM1.8/2.0, e_big 10, e_small 6 and 8 (F-Q2-002): energy error within 10% of B1, charge-radius error 22 to 40% smaller at e_small 6 and 10 to 17% at e_small 8. The e_small 10 rows come from e_big 12; all of these runs are now queued for 16O, 40Ca and 48Ca, the last two behind their density jobs. e_big = e_dens everywhere until D1 announces the transform.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| T4 | IMSRG(2) density -> MP2 density as lambda -> 0 (hh, pp blocks), H = E_HF + F + lambda*Gamma | runsets/t4 (16O, emax 4, lambda 1..1/16), tools/t4_analyze.py | r_hhpp falls ~ linearly with lambda | confirmed: F-Q2-001, last ratio 2.07 |
| PH | HF-basis densities from the GPU build are readable by the CPU build (same HF signs) | Q1 b0e8sb vs d8gpu, hard8gpu_O16; d10 vs hard10gpu | identical elements | confirmed: 0 flips, max diff 1e-15 (16O) |
| G1 | B4 or B5 cut |E - E_ref| and |Rch - Rch_ref| by >= 30% vs B1 at equal e_big, e_small | p8b, p10o, p10ca, later p12 | ratio <= 0.7 | Ca, e_big 10: not met in E, 0.60 to 0.90 in Rch (F-Q2-002); 16O and e_big 12 open |
| G2h | the gain grows with interaction hardness | p8b (e_big 8 -> 6) and p10h (10 -> 6, 8) | ratio falls EM1820 -> EM2020 -> EM2220 -> NNLOsat | open |

## Next cycles

1. (done) T4 verdict: F-Q2-001.
2. (done) Build 1e46cfc passed its check.
3. Extract p12s, p10f, p8f, p8b, p10h, p10hca (tools/extract.py; rows "0-noE" in p8b, p10h, p10hca are expected and replaced by p8f and p10f). First compare the controls: p10f/em1820_ca40_B4_eb10_es6 with p10ca, p8f/em1820_o16_{B4,B5}_eb8_es6 with p8b.
4. If 63410727 (40Ca B4/B5) or 63410728 (48Ca) was cancelled because its density job failed, or if runs in p12s have no rc ("density not finished" in slurm-*.out), submit runs/Q2/p12s/im_ca40.sh or ca48.sh again once the density has rc 0.
   Reference for e_big 12: B0 at e 12 (runs/Q1/d12, runs/Q4/ref12). 48Ca B2 at 12 -> 6, 8, 10: runs/Q4/h4.
5. When D1 announces the transform (xform3, build 916139d): e_dens 8 against 10 for 16O at e_big 14.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| t4 | T4 perturbative limit | 10 | shared, 32 CPUs, 25 min | 0.05 | done, build a2e0edd |
| p8b | B1/B2/B4/B5, e_big 8, 16O/40Ca/48Ca, 5 interactions, 16O also at hw 12, 20 (NNLOsat 12, 14) | 96 | cpu-32x4, 1 h | 3 | jobs 63393992, 63393993, 63393996; replaces d8own, p8, d8ca394, p8ca394 (cancelled) |
| p10o | 16O EM1.8/2.0, e_big 10, es 6/8 | 8 | cpu-8x16, 1.5 h | 1.5 | done; B1/B2 valid, B4/B5 stopped (trace limit) |
| p10ca | 40Ca and 48Ca EM1.8/2.0, e_big 10, es 6/8 | 16 | cpu-8x16, 2.5 h | 5 | done, 16 of 16 valid (F-Q2-002) |
| p10h, p10hca | 16O four hard interactions, 40Ca DN2LOGO394, e_big 10, es 6/8 | 32 + 8 | cpu-8x16, 1.5 h and 2.5 h | 8.5 | jobs 63393994, 63393995, 63394001, 63394002; 63394003 (p10hca) |
| p12s | EM1.8/2.0, e_big 12, es 6/8/10: 16O and 40Ca B1/B2 (build e8c2cef) and B4/B5 (1e46cfc); 48Ca B1/B4/B5 (1e46cfc) | 12 + 12 + 9 | shared, half node, 3 x 21 threads, OMP_STACKSIZE=1G | 8.4 | jobs 63408285 (16O B1/B2), 63408287 (40Ca B1/B2), 63408288 (16O B4/B5), 63410727 (40Ca B4/B5, after 63357525), 63410728 (48Ca, after 63398877) |
| p10f | reruns of the B4/B5 runs at e_big 10 that stop at the 1e-8 trace limit, 1 control | 25 | shared, 4 x 16 | 2.9 | jobs 63408289 to 63408291 |
| p8f | same at e_big 8, 2 controls | 24 | shared, 16 x 4 | 0.75 | job 63408292 |
| d12ca48 | 48Ca EM1.8/2.0 B0 density, emax 12 | 1 | 2 GPU slots, 24 h | 12 gpu | job 63398877, OMP_STACKSIZE=1G added before the start |

## Stop rule

By hour 132: table of B1, B2, B4, B5 against the reference at e_small 6, 8, 10 for 16O and 40Ca, and a verdict: gain (B4 or B5 error <= 0.7 x B1 error in E and Rch), no effect (within 10%), or in between.

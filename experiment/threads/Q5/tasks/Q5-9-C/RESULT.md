Done: truncns table has 16 runs, the new em1820_ca40_B2_eb14_es10_ns gives E = -345.112350 MeV and Rch = 3.31280 fm, and both e_dens 10 matrix gates pass.

Task Q5-9-C. Done check: pass (truncns row, two gates, and 16O table are below).

| What | Value | Kind | Source file |
|---|---|---|---|
| truncns runs in table | 16 (17 lines incl. header) | measured | L/data/truncns.csv |
| ca40 B2 e_small 10 (ns) E | -345.112350 MeV | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q5/truncns/em1820_ca40_B2_eb14_es10_ns (via L/data/truncns.csv) |
| ca40 B2 e_small 10 (ns) Rch | 3.31280 fm | measured | same |
| Gate o16 ed10: trace p, n | 7.999999993 each (A=8, dev 7e-9) | measured | H/d_nnlosat_o16_B2_eb14_ed10 (OBDM) with H/w_nnlosat_o16_B2_eb14/..._Rank0C.mat |
| Gate o16 ed10: r^2 sum, orientation rho = C gamma C^T, p / n | 54.198616385 / 53.269988799 fm^2 vs R2_p1 54.198616431 / R2_n1 53.269988860 (rel. diff 8e-10 / 1e-9) | measured / derived | H/d_nnlosat_o16_B2_eb14_ed10/out.txt |
| Gate ca40 ed10: trace p, n | 19.999999990 each (A=20, dev 1e-8) | measured | H/d_nnlosat_ca40_B2_eb14_ed10 with ..._Rank0C.mat |
| Gate ca40 ed10: r^2 sum, orientation rho = C gamma C^T, p / n | 231.323400388 / 225.014322148 fm^2 vs R2_p1 231.323400535 / R2_n1 225.014322298 (rel. diff 6e-10 / 7e-10) | measured / derived | H/d_nnlosat_ca40_B2_eb14_ed10/out.txt |

Gate verdict: both PASS in orientation 1 (rho = C gamma C^T); orientation 2 (C^T gamma C) does not match (o16 46.3/49.5, ca40 171.8/129.1 fm^2). The trace is a per-species sum; A = 8 and 20 per species for the OBDM check at the printed precision.

Step 3: trunc_comp.py rewrote L/data/trunc_comp.csv/.md: 176 rows, 5 rejected (not looked into). 40Ca runs at tb10 lacking E: none (all 40Ca tb10 rows have E).

Step 4: 16O nnlosat, E in MeV (measured, from L/data/trunc_comp.csv); step = E(8) - E(6) in keV (derived). T rows at e_dens 10 (tb10); B rows at e_dens 14. Run dirs under /pscratch/sd/h/heinzm/nat-study/runs/Q5/trunc/ (T rows) and the dirs below.

| Variant | E(6) | E(8) | step keV | run dir es6 / es8 |
|---|---|---|---|---|
| T4 tb10 | -123.061225 | -125.245535 | -2184.3 | nnlosat_o16_B4_eb14_tb10_es6 / _es8 |
| T5 tb10 | -120.778973 | -123.590911 | -2811.9 | nnlosat_o16_B5h_eb14_tb10_es6 / _es8 |
| T5f tb10 | -120.859495 | -123.660542 | -2801.0 | nnlosat_o16_B5f_eb14_tb10_es6 / _es8 |
| B1 | -120.745094 | -124.975973 | -4230.9 | nnlosat_o16_B1_eb14_es6 / _es8 |
| B2 | -118.671837 | -123.469570 | -4797.7 | nnlosat_o16_B2_eb14_es6 / _es8 |
| B3 | -120.636431 | -123.588325 | -2951.9 | nnlosat_o16_B3_eb14_es6 / _es8 |

(The csv labels the T5 rows variant "T5" with run dir name B5h_..._tb10; I copied them as listed.)

Jobs submitted: none.
Files written: L/data/truncns.csv, L/data/truncns.md, L/data/trunc_comp.csv, L/data/trunc_comp.md, L/tasks/Q5-9-C/RESULT.md.

Not done or not verified: the 5 rejected rows of trunc_comp.py; no independent check of the numbers beyond reading the files.

Notes: none beyond the 5 rejected rows.

Next: add the ca40 B2 es10 ns row to the truncns comparison (pairs vs B5/T5 at es10 now exist in L/data/truncns.md).

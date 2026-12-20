# Result Q3-20-A

At e_big 14 and e_small 6 the (6,9)->(6,12) step of dE_N7 is -0.539803 (B1), -0.511709 (B4x14), -0.537757 (B2), -0.511405 (B5x14) MeV, i.e. the density basis is 5.2 % (B4x14 vs B1) and 4.9 % (B5x14 vs B2) smaller in absolute value, and at e_big 10 it is 5.3 % and 5.0 % (all derived from measured dE_N7).

Done check: pass. `diff n7_correction_cycle19.csv n7_correction_cycle20.csv` shows 2 added lines and no changed or removed line. T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. Energies MeV.

## Step 1 (T/data/runs_cycle20.csv, 425 data rows; T/data/n7_correction_cycle20.csv, 170 data rows)
New rows (measured E_N7; dE_N7 derived against the same partner):
- n7-O16-B1-e6-t6-E12: E_N7 -126.973323, E_IMSRG2 -126.563532, dE_N7 -0.409791 (R/q3-l4-xl6/n7-O16-B1-e6-t6-E12; partner R/q3-tri-nat/tri-O16-B1-e6)
- n7-O16-B4x14-e6-t6-E12: E_N7 -126.937954, E_IMSRG2 -126.603009, dE_N7 -0.334945 (R/q3-l4-xl6/n7-O16-B4x14-e6-t6-E12; partner R/q3-l4/i2-O16-B4x14-e6)
B5x14 (6,12) and B2 (6,12) were already in cycle 19. n7table.py did not produce a row for c1e-8-n7-O16-B2-e6-t6-E12 (cut run, not a table row; not looked into).

## Step 2: e_big 14, e_small 6 (T/data/steps_6_12_x14_cycle20.csv, script T/tools/cycle20_tables.py)
Columns: reference basis | density basis | density minus reference in |.| (MeV) | in percent of |reference|.
| quantity | B1 | B4x14 | B4x14-B1 | % | B2 | B5x14 | B5x14-B2 | % |
|---|---|---|---|---|---|---|---|---|
| E_N7 (4,9) | -126.539532 | -126.531270 | -0.008262 | -0.007 | -126.530251 | -126.561381 | +0.031130 | +0.025 |
| E_N7 (4,12) | -126.685256 | -126.668526 | -0.016730 | -0.013 | -126.677118 | -126.700603 | +0.023485 | +0.019 |
| E_N7 (6,9) | -126.433520 | -126.426245 | -0.007275 | -0.006 | -126.422325 | -126.457703 | +0.035378 | +0.028 |
| E_N7 (6,12) | -126.973323 | -126.937954 | -0.035369 | -0.028 | -126.960082 | -126.969108 | +0.009026 | +0.007 |
| dE_N7 (4,9) | 0.024000 | 0.071739 | +0.047739 | +198.9 | 0.016284 | 0.023029 | +0.006745 | +41.4 |
| dE_N7 (4,12) | -0.121724 | -0.065517 | -0.056207 | -46.2 | -0.130583 | -0.116193 | -0.014390 | -11.0 |
| dE_N7 (6,9) | 0.130012 | 0.176764 | +0.046752 | +36.0 | 0.124210 | 0.126707 | +0.002497 | +2.0 |
| dE_N7 (6,12) | -0.409791 | -0.334945 | -0.074846 | -18.3 | -0.413547 | -0.384698 | -0.028849 | -7.0 |
| step (4,9)->(4,12) | -0.145724 | -0.137256 | -0.008468 | -5.8 | -0.146867 | -0.139222 | -0.007645 | -5.2 |
| step (4,9)->(6,9) | +0.106012 | +0.105025 | -0.000987 | -0.9 | +0.107926 | +0.103678 | -0.004248 | -3.9 |
| step (6,9)->(6,12) | -0.539803 | -0.511709 | -0.028094 | -5.2 | -0.537757 | -0.511405 | -0.026352 | -4.9 |
| step (4,12)->(6,12) | -0.288067 | -0.269428 | -0.018639 | -6.5 | -0.282964 | -0.268505 | -0.014459 | -5.1 |
| dE_N7(e4,(4,12)) -> dE_N7(e6,(6,12)) | -0.310746 | -0.296282 | -0.014464 | -4.7 | -0.298775 | -0.283887 | -0.014888 | -5.0 |
| ratio (6,9)->(6,12) / (4,9)->(4,12) | 3.7043 | 3.7281 | +0.0239 | +0.6 | 3.6615 | 3.6733 | +0.0118 | +0.3 |
(The E_N7 rows use |E|; negative means the density basis is less bound.) Run directories of all N7 runs and partners are in the last column of the CSV (e_small 6 runs from R/q3-l4-xl6 for (6,12) B1/B4x14/B5x14, R/q3-n7t3-xl for B2 (6,12); others from the sets listed in n7_correction_cycle20.csv; e4 (4,12) runs likewise).

## Step 3: e_big 10 (same file, rows with e_big 10; bases B1x10, B4x10, B2x10, B5x10)
| quantity | B1x10 | B4x10 | B4x10-B1x10 | % | B2x10 | B5x10 | B5x10-B2x10 | % |
|---|---|---|---|---|---|---|---|---|
| dE_N7 (4,9) | 0.023200 | 0.072202 | +0.049002 | +211.2 | 0.015336 | 0.022755 | +0.007419 | +48.4 |
| dE_N7 (4,12) | -0.122755 | -0.065099 | -0.057656 | -47.0 | -0.131806 | -0.116609 | -0.015197 | -11.5 |
| dE_N7 (6,9) | 0.129426 | 0.177097 | +0.047671 | +36.8 | 0.123387 | 0.126147 | +0.002760 | +2.2 |
| dE_N7 (6,12) | -0.410804 | -0.334519 | -0.076285 | -18.6 | -0.414908 | -0.385465 | -0.029443 | -7.1 |
| step (4,9)->(4,12) | -0.145955 | -0.137301 | -0.008654 | -5.9 | -0.147142 | -0.139364 | -0.007778 | -5.3 |
| step (4,9)->(6,9) | +0.106226 | +0.104895 | -0.001331 | -1.3 | +0.108051 | +0.103392 | -0.004659 | -4.3 |
| step (6,9)->(6,12) | -0.540230 | -0.511616 | -0.028614 | -5.3 | -0.538295 | -0.511612 | -0.026683 | -5.0 |
| step (4,12)->(6,12) | -0.288049 | -0.269420 | -0.018629 | -6.5 | -0.283102 | -0.268856 | -0.014246 | -5.0 |
| e4(4,12) -> e6(6,12) | -0.311372 | -0.296785 | -0.014587 | -4.7 | -0.299543 | -0.284918 | -0.014625 | -4.9 |
| ratio | 3.7013 | 3.7262 | +0.0249 | +0.7 | 3.6583 | 3.6710 | +0.0127 | +0.3 |
E_N7 rows at e_big 10 are in the CSV (e_big column 10).

## Step 4: checks of the four (6,12) runs at e_big 14 (printed by cycle20_tables.py; rc all 0)
| run | last Core Energy = CSV | last flow step, s | ||eta_1||, ||eta_2||, ||eta_3|| (norm of the three) | Omega splits | binary |
|---|---|---|---|---|---|
| B1 (q3-l4-xl6) | -126.973323 = -126.973323, pass | 44, 20.00687 | 5.999e-3, 2.47e-4, 9.40e-4 (6.08e-3) | 6 | imsrg_stack_d1c.sh (build 43f9269, per header of that script) |
| B4x14 (q3-l4-xl6) | -126.937954 = -126.937954, pass | 42, 18.93924 | 3.446e-3, 2.56e-4, 9.60e-4 (3.59e-3) | 6 | same |
| B5x14 (q3-l4-xl6) | -126.969108 = -126.969108, pass | 41, 18.45183 | 4.075e-3, 2.64e-4, 9.23e-4 (4.19e-3) | 6 | same |
| B2 (q3-n7t3-xl) | -126.960082 = -126.960082, pass | 43, 19.51315 | 5.980e-3, 2.57e-4, 9.23e-4 (6.06e-3) | 6 | not recorded: no exe.txt in the run directory; out.txt build line is "N/A_N/A" |
- Against eta_criterion 1e-3: eta_2 and eta_3 are below 1e-3 in all four; eta_1 is above (3.4e-3 to 6.0e-3), so the criterion is met only if it applies to eta_2 and eta_3, not if it applies to the norm of all three. I did not find which definition the code uses; not verified. The flow ends with E changing by about 1.6e-5 per step (B4x14 steps 41 -> 42: -126.937938 -> -126.937954).
- Omega splits counted as lines "Omega written to file" in out.txt (6 in every N7 run, of the four).
- Density read, B4x14 and B5x14 (both): "read 504 entries ... O16_EM1820_B0_ebig12_edens12_Rank0_OBDM.dat, skipped 0 not in modelspace"; "trace sum_i rho_ii (2j_i+1) = 16.0000000". Transform file O16_EM1820_MP2_e12_Rank0_C_HO2HF.mat, NAT_density_emax 12 (B4x14 args.txt). B1 and B2 have no density line (HF-type basis).

## Notes
- Scripts: T/tools/cycle20_tables.py. Nothing committed.
- Relative percents of dE_N7 rows are large where dE_N7 is near zero; use the step rows.
- B1 at e_big 14 is the run label "B1" (no x14 suffix); at e_big 10 the label is "B1x10".

## Correction by the lead (cycle 20)

The eta columns in step 4 were read one column too far left (||Omega_3||, ||Eta_1||, ||Eta_2||). The correct norms are 9.75e-4 (B1), 9.96e-4 (B4x14), 9.62e-4 (B5x14), 9.61e-4 (B2): all four flows meet eta_criterion 1e-3. The script is corrected; the CSV does not change.

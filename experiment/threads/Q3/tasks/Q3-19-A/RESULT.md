# Result Q3-19-A

At equal storage the cut error ratio is B4/B1 = 0.99 and B5/B2 = 0.991 at 2.32e7 elements (eps 2.07e-8; 0.94 and 0.944 at 8.89e6, eps 1.99e-7), the e_small steps at e_big 14 differ by at most 0.0042 MeV in absolute value between density and reference basis, and the e4 -> e6 step of dE_N7 at (4,8) gives |B5| - |B2| = +0.0139 (default splitting) vs -0.0370 (no splitting) (all derived).

Done check: pass. `diff n7_correction_cycle18.csv n7_correction_cycle19.csv` shows only 4 added rows (no changed old row); the two old cut rows are identical to cycle 18. T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. Energies MeV.

## Step 1
- T/data/runs_cycle19.csv: 401 data rows (measured); T/data/n7_correction_cycle19.csv. New rows (dE_N7, measured/derived): n7-O16-B1-e10-t4-E12 -0.124521; n7-O16-B4x14-e10-t4-E12 -0.069829; n7-O16-B5x14-e10-t4-E12 -0.114945; n7-O16-B5x14-e6-t6-E12 -0.384698.

## Step 2 (T/data/cut_equal_cycle19.csv; runs R/q3-cut3-s/cm{1,2}-n7-O16-B{4,5}x8-e6-t4-E12, all rc 0; (4,12), e_small 6)
| basis | eps | stored | target | E_cut | E_uncut | error | partner error at target | ratio |
|---|---|---|---|---|---|---|---|---|
| B4 | 1.99e-7 | 8892542 | 8885687 | -126.216799 | -126.502679 | 0.28588 | B1 0.304142 | 0.94 |
| B5 | 1.99e-7 | 8892542 | 8885687 | -126.254964 | -126.542875 | 0.287911 | B2 0.30501 | 0.944 |
| B4 | 2.07e-8 | 23186653 | 23233564 | -126.470553 | -126.502679 | 0.032126 | B1 0.032436 | 0.99 |
| B5 | 2.07e-8 | 23186653 | 23233564 | -126.510622 | -126.542875 | 0.032253 | B2 0.03255 | 0.991 |
Stored counts differ from the target by -0.20% (new rows). Uncut from R/q3-l3p2-m; partner errors from cut_error_cycle17.csv.

## Step 3 (T/data/steps_esmall_x14_cycle19.csv; step = dE_N7 at larger e_small minus smaller; no missing cell)
| step | space | B1 | B4x14 | B2 | B5x14 | abs(B4x14)-abs(B1) | abs(B5x14)-abs(B2) |
|---|---|---|---|---|---|---|---|
| e4->e6 | (4,12) | -0.022679 | -0.026854 | -0.015811 | -0.015382 | +0.004175 | -0.000429 |
| e6->e8 | (4,12) | -0.003147 | -0.003693 | -0.000671 | +0.001666 | +0.000546 | +0.000995 |
| e8->e10 | (4,12) | +0.000350 | -0.000619 | +0.001368 | -0.000418 | +0.000269 | -0.000950 |
| e6->e8 | (4,9) | -0.001628 | -0.002616 | +0.001167 | +0.002930 | +0.000988 | +0.001763 |
| e6->e8 | (6,9) | -0.006644 | -0.009860 | -0.001930 | -0.001401 | +0.003216 | -0.000529 |

E(N7) at e6 (6,12): B5x14 -126.969108 (R/q3-l4-xl6/n7-O16-B5x14-e6-t6-E12), step (6,9)->(6,12) = -0.511405; B2 -126.960082 (R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12), step -0.537757.

## Step 4 (T/data/splitting_esmall_cycle19.csv; (4,8); step = dE(e6) - dE(e4))
| basis | scheme | dE e4 | dE e6 | step |
|---|---|---|---|---|
| B2x8 | default | 0.447463 | 0.423111 | -0.024352 |
| B2x8 | none | 0.691501 | 0.735927 | +0.044426 |
| B5x8 | default | 0.442753 | 0.404543 | -0.038210 |
| B5x8 | none | 0.675774 | 0.683244 | +0.007470 |
|B5| - |B2|: default +0.013858; none -0.036956. Default runs: R/q3-l3p-s/n7-O16-B{2,5}x8-e{4,6}-t4-E8 with partners tri-*; none: dirs named on the card.

## Step 5 (Core Energy last line = CSV value, all passed)
cut: -126.216799, -126.254964, -126.470553, -126.510622. e4 none (4,8) N7: B2x8 -121.880657, B5x8 -121.951944. Also read: (6,12) B5x14 -126.969108, B2 -126.960082.

## Notes
- Script: T/tools/cycle19_tables.py. Nothing committed. Default-scheme dE values are taken from n7_correction_cycle19.csv, not re-read from out.txt.

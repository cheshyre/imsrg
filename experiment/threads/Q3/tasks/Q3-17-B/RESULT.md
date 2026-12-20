# Result Q3-17-B

The old rows of n7_correction are unchanged (0 of 153 differ), 11 new rows were added including the four x10 bases at (6,12), and the (6,12) provisional dE is -0.33 to -0.41 MeV at both e_small, about 0.27 to 0.29 MeV below the (4,12) value and 0.51 to 0.54 MeV below the (6,9) value (derived).

Done check: pass (old rows unchanged; four (6,12) x10 rows present; tables below). All paths: T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. dE_N7 = E(N7) - E(IMSRG(2)), MeV. Pair column in step tables: |step B_dens| - |step B_ref|.

## Step 1 (collect)
- `collect.py R/*/` -> T/data/runs_cycle17.csv (319 rows; cycle 15 had 311); `n7table.py` -> T/data/n7_correction_cycle17.csv (164 rows vs 153 in cycle 15). Old rows: identical (measured, script comparison).
- New rows (E_N7, E_IMSRG2, dE_N7; measured/derived):

| run | E_N7 | E_IMSRG2 | dE_N7 |
|---|---|---|---|
| B1-e8-t4-E9 | -126.965280 | -126.987652 | 0.022372 |
| B1x10-e6-t6-E12 | -126.968471 | -126.557667 | -0.410804 |
| B2x10-e6-t6-E12 | -126.959560 | -126.544652 | -0.414908 |
| B4x10-e6-t6-E12 | -126.933466 | -126.598947 | -0.334519 |
| B5x10-e6-t6-E12 | -126.966339 | -126.580874 | -0.385465 |
| B4x14-e8-t4-E10 | -127.077076 | -127.046374 | -0.030702 |
| B4x14-e8-t4-E9 | -126.977251 | -127.046374 | 0.069123 |
| B4x14-e8-t6-E9 | -126.879470 | -127.046374 | 0.166904 |
| B5x14-e8-t4-E10 | -127.139110 | -127.063219 | -0.075891 |
| B5x14-e8-t4-E9 | -127.037260 | -127.063219 | 0.025959 |
| B5x14-e8-t6-E9 | -126.937913 | -127.063219 | 0.125306 |

## Step 2 (steps ending at (6,12))
Script T/tools/cycle17_steps.py -> T/data/steps_cycle17.csv (90 rows), T/data/steps_pairs_cycle17.csv (42 rows). Rows that end at (6,12) (derived), e_big 10, e_small 6:

| from -> to | pair | step dens | step ref | abs diff |
|---|---|---|---|---|
| (4,12)->(6,12) | B4-B1 | -0.2694 | -0.2880 | -0.0186 |
| (4,12)->(6,12) | B5-B2 | -0.2689 | -0.2831 | -0.0142 |
| (6,9)->(6,12) | B4-B1 | -0.5116 | -0.5402 | -0.0286 |
| (6,9)->(6,12) | B5-B2 | -0.5116 | -0.5383 | -0.0267 |

Single-basis steps at e_big 14 (only finished B2, no pairs): e_small 6: (6,9)->(6,12) -0.5378, (4,12)->(6,12) -0.2830; e_small 8: -0.5409, -0.2874.
Beyond the request: the new e8 N7 rows add 8 more pair rows at e_big 14 for e8 steps at (4,9)/(6,9)/(4,12) (see steps_pairs_cycle17.csv); old pair rows are unchanged.

## Step 3 (growing space, e_big 10, e6 (6,12) minus e4 (4,12))
| basis | dE e4(4,12) | dE e6(6,12) | step |
|---|---|---|---|
| B1x10 | -0.099432 | -0.410804 | -0.3114 |
| B4x10 | -0.037734 | -0.334519 | -0.2968 |
| B2x10 | -0.115365 | -0.414908 | -0.2995 |
| B5x10 | -0.100547 | -0.385465 | -0.2849 |

|B4|-|B1| = -0.0146; |B5|-|B2| = -0.0146 (derived). Source: T/data/n7_correction_cycle17.csv.

## Step 4 (provisional, running flows, e_big 14)
File T/data/prov_6_12_x14_cycle17.csv. E_IMSRG2 = O16 partner from q3-tri-nat (finished). All flows unconverged except the finished B2. Every s is within 0.6 of S (column s_within_0.6 all True; largest gap 0.40, B2 e8). Steps are dE_prov minus the final dE at (6,9) / (4,12), same basis and e_small.

| basis | e_small | s | E(s) | E_IMSRG2 | dE_prov | step from (6,9) | step from (4,12) |
|---|---|---|---|---|---|---|---|
| B1 | 6 | 15.007 | -126.972734 | -126.563532 | -0.4092 | -0.5392 | -0.2875 |
| B4x14 | 6 | 14.939 | -126.937636 | -126.603009 | -0.3346 | -0.5114 | -0.2691 |
| B5x14 | 6 | 14.952 | -126.968828 | -126.584410 | -0.3844 | -0.5111 | -0.2682 |
| B2 (finished) | 6 | 15.013 | -126.959538 | -126.546535 | -0.4130 | -0.5372 | -0.2824 |
| B1 | 8 | 10.996 | -127.399585 | -126.987652 | -0.4119 | -0.5353 | -0.2871 |
| B4x14 | 8 | 10.929 | -127.389175 | -127.046374 | -0.3428 | -0.5097 | -0.2736 |
| B5x14 | 8 | 10.941 | -127.446838 | -127.063219 | -0.3836 | -0.5089 | -0.2691 |
| B2 (finished) | 8 | 10.502 | -127.408475 | -126.999592 | -0.4089 | -0.5312 | -0.2776 |

Tail E(s at S) - E(final), finished runs (measured): B2 e6 (6,12) at s=15.013: +0.00054; B2 e8 at s=10.502 (not 10.9): +0.00978. q3-l3p5-m at S=15: B1x10 +0.00060 (s=15.006), B2x10 +0.00055 (15.012), B4x10 +0.00034 (14.939), B5x10 +0.00028 (14.951).

(6,15) minus (6,12), B2 e6, equal s (the (6,15) run R/q3-n7t6-xl is unfinished): S=18 (s 18.012 vs 18.013): -0.0828 MeV; S=15 (15.012 vs 15.013): -0.0827 MeV (derived, equal_s.py).

## Step 5 (check against Core Energy lines)
R/q3-l3p5-m/n7-O16-<basis>-e6-t6-E12/out.txt last Core Energy: B1x10 -126.968471, B4x10 -126.933466, B2x10 -126.959560, B5x10 -126.966339. Equal to the E_N7 in n7_correction_cycle17.csv in all four: pass (measured).

## Files
T/tools/cycle17_steps.py, T/data/runs_cycle17.csv, n7_correction_cycle17.csv, steps_cycle17.csv, steps_pairs_cycle17.csv, prov_6_12_x14_cycle17.csv.

## Notes
- The B2 e8 flow row nearest S=10.9 is s=10.50 (no row up to 11.0 closer), so its tail value +0.0098 is for s=10.5, not 10.9.
- Ca40 runs share the label key in n7table-style lookup (nucleus group); partners for step 4 were taken with the O16 key explicitly (a first attempt picking Ca40 partners was discarded).

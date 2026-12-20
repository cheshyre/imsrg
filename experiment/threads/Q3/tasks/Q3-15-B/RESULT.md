The two step files and the provisional (6,12) table are written; all three value checks pass, the largest estimated tail beyond s = 15 is +0.0005 MeV, and the provisional (6,12) dE is -0.33 to -0.41 MeV, far from the (4,12) and (6,9) values.

Task Q3-15-B. Done check: pass (script ran without error; steps_cycle15.csv has 67 rows and steps_pairs_cycle15.csv 30 rows, none with an empty step).

All steps are step = dE(to) - dE(from) in MeV, dE = E(N7) - E(IMSRG(2)). Pair column: negative last value = density basis changes less. For kind e_small, the "e_small" column holds the range (e.g. 4-6) and from/to carry (emax_3body_imsrg, e3max_imsrg). Steps e4 -> e6 at (4,9) and (6,9) and e8 -> e10 at (4,12)/(6,9) have no partner values for e_big 8/14 and were left out (no e4 run at (4,9)/(6,9)).

Pair table (derived, from /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/steps_pairs_cycle15.csv):

| e_big | kind | from -> to | e_small | pair | step dens | step ref | abs(dens)-abs(ref) |
|---|---|---|---|---|---|---|---|
| 8 | e_small | e4(4,12) -> e6(4,12) | 4-6 | B4-B1 | -0.0331 | -0.0277 | 0.0054 |
| 8 | e_small | e4(4,12) -> e6(4,12) | 4-6 | B5-B2 | -0.0219 | -0.0210 | 0.0009 |
| 8 | truncation | (4,9) -> (4,12) | 6 | B4-B1 | -0.1381 | -0.1469 | -0.0088 |
| 8 | truncation | (4,9) -> (4,12) | 6 | B5-B2 | -0.1403 | -0.1482 | -0.0079 |
| 8 | truncation | (4,9) -> (6,9) | 6 | B4-B1 | 0.1013 | 0.1024 | -0.0011 |
| 8 | truncation | (4,9) -> (6,9) | 6 | B5-B2 | 0.0993 | 0.1039 | -0.0046 |
| 10 | e_small | e4(4,12) -> e6(4,12) | 4-6 | B4-B1 | -0.0274 | -0.0233 | 0.0040 |
| 10 | e_small | e4(4,12) -> e6(4,12) | 4-6 | B5-B2 | -0.0161 | -0.0164 | -0.0004 |
| 10 | e_small | e6(4,12) -> e8(4,12) | 6-8 | B4-B1 | -0.0047 | -0.0039 | 0.0007 |
| 10 | e_small | e6(4,12) -> e8(4,12) | 6-8 | B5-B2 | 0.0004 | -0.0017 | -0.0014 |
| 10 | e_small | e6(4,9) -> e8(4,9) | 6-8 | B4-B1 | -0.0036 | -0.0024 | 0.0012 |
| 10 | e_small | e6(4,9) -> e8(4,9) | 6-8 | B5-B2 | 0.0016 | 0.0001 | 0.0016 |
| 10 | e_small | e6(6,9) -> e8(6,9) | 6-8 | B4-B1 | -0.0108 | -0.0073 | 0.0034 |
| 10 | e_small | e6(6,9) -> e8(6,9) | 6-8 | B5-B2 | -0.0027 | -0.0031 | -0.0004 |
| 10 | truncation | (4,9) -> (4,12) | 6 | B4-B1 | -0.1373 | -0.1460 | -0.0087 |
| 10 | truncation | (4,9) -> (4,12) | 6 | B5-B2 | -0.1394 | -0.1471 | -0.0078 |
| 10 | truncation | (4,9) -> (6,9) | 6 | B4-B1 | 0.1049 | 0.1062 | -0.0013 |
| 10 | truncation | (4,9) -> (6,9) | 6 | B5-B2 | 0.1034 | 0.1081 | -0.0047 |
| 10 | truncation | (4,9) -> (4,12) | 8 | B4-B1 | -0.1384 | -0.1475 | -0.0091 |
| 10 | truncation | (4,9) -> (4,12) | 8 | B5-B2 | -0.1406 | -0.1489 | -0.0083 |
| 10 | truncation | (4,9) -> (6,9) | 8 | B4-B1 | 0.0977 | 0.1013 | -0.0036 |
| 10 | truncation | (4,9) -> (6,9) | 8 | B5-B2 | 0.0990 | 0.1049 | -0.0058 |
| 14 | e_small | e4(4,12) -> e6(4,12) | 4-6 | B4-B1 | -0.0269 | -0.0227 | 0.0042 |
| 14 | e_small | e4(4,12) -> e6(4,12) | 4-6 | B5-B2 | -0.0154 | -0.0158 | -0.0004 |
| 14 | e_small | e6(4,12) -> e8(4,12) | 6-8 | B4-B1 | -0.0037 | -0.0031 | 0.0005 |
| 14 | e_small | e6(4,12) -> e8(4,12) | 6-8 | B5-B2 | 0.0017 | -0.0007 | 0.0010 |
| 14 | truncation | (4,9) -> (4,12) | 6 | B4-B1 | -0.1373 | -0.1457 | -0.0085 |
| 14 | truncation | (4,9) -> (4,12) | 6 | B5-B2 | -0.1392 | -0.1469 | -0.0076 |
| 14 | truncation | (4,9) -> (6,9) | 6 | B4-B1 | 0.1050 | 0.1060 | -0.0010 |
| 14 | truncation | (4,9) -> (6,9) | 6 | B5-B2 | 0.1037 | 0.1079 | -0.0042 |

Summary (derived): truncation steps, 16 of 16 pair rows negative (-0.0010 to -0.0091; density basis changes less). e_small steps, 10 of 14 positive (+0.0005 to +0.0054), 4 negative (-0.0004 to -0.0014); all e_small differences are at most 0.0054 MeV.

Provisional (6,12) at e_small 6, last flow row with s <= 15.1 (measured from /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p5-m/n7-O16-<basis>-e6-t6-E12/out.txt; E IMSRG(2) and the (4,12), (6,9) dE from n7_correction_cycle15.csv). All rows unconverged; the runs were still running. Data: data/prov_6_12_x10_cycle15.csv.

| basis | s | E (MeV) | E IMSRG(2) | dE prov | minus dE(4,12) | minus dE(6,9) | status |
|---|---|---|---|---|---|---|---|
| B1x10 | 15.00627 | -126.967874555 | -126.557667 | -0.4102 | -0.2875 | -0.5396 | unconverged |
| B2x10 | 15.01237 | -126.959012835 | -126.544652 | -0.4144 | -0.2826 | -0.5377 | unconverged |
| B4x10 | 14.93909 | -126.933128111 | -126.598947 | -0.3342 | -0.2691 | -0.5113 | unconverged |
| B5x10 | 14.95146 | -126.966056448 | -126.580874 | -0.3852 | -0.2686 | -0.5113 | unconverged |

Tail estimate (measured, E(s~15) - E(last row)) in the finished runs, each at the row nearest s = 15 (rows at s = 15.011 to 14.943; all five s values map to the same row per run):

| Run | E(s~15) - E(last) (MeV) | last s |
|---|---|---|
| q3-l3p4-m/n7-O16-B1x10-e6-t6-E9 | +0.000490 | 21.01 |
| q3-l3p4-m/n7-O16-B2x10-e6-t6-E9 | +0.000411 | 20.02 |
| q3-l3p4-m/n7-O16-B4x10-e6-t6-E9 | +0.000316 | 19.94 |
| q3-l3p4-m/n7-O16-B5x10-e6-t6-E9 | +0.000246 | 18.96 |
| q3-n7t3-xl/n7-O16-B2-e6-t6-E12 | +0.000544 | 19.51 |

Largest tail 0.000544 MeV (B2, E12 run, the only finished (6,12) run); largest difference between bases 0.000298 MeV (0.000544 - 0.000246), or 0.000244 MeV among the four x10 E9 runs. The finished B2 (6,12) dE is -0.4135 (CSV) against the provisional B2x10 -0.4144, consistent. The tail is positive and at most 0.0005 MeV, far below the 0.27 MeV gap to (4,12).

Check of three CSV values against Core Energy lines (measured): all three pass, N7 and IMSRG(2) partner both equal to 6 decimals.

| Value | N7 Core Energy | IMSRG(2) Core Energy | Source |
|---|---|---|---|
| B4x14 e8 (4,12) | -127.115584 | -127.046374 | runs/Q3/q3-l4/n7-O16-B4x14-e8-t4-E12, q3-l4/i2-O16-B4x14-e8 |
| B5x10 e8 (6,9) | -126.916309 | -127.039715 | q3-l3p4-l/n7-O16-B5x10-e8-t6-E9, q3-l3n3-s/i2-O16-B5x10-e8 |
| B1 e8 (6,9) | -126.864284 | -126.987652 | q3-l4/n7-O16-B1-e8-t6-E9, q3-tri-nat/tri-O16-B1-e8 |

Jobs submitted: none.
Files written: T/tools/cycle15_steps.py, T/data/steps_cycle15.csv, T/data/steps_pairs_cycle15.csv, T/data/prov_6_12_x10_cycle15.csv, this file (T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3).

Not done or not verified: the flow parsing of steps 3 and 4 was done by an ad hoc script in /tmp (not saved in tools). The provisional values are not converged final values.

Notes: In the provisional table, "last s in file" is up to 15.95 for B4x10 and B5x10 (rows beyond 15.1 exist but were excluded as specified). The (6,12) dE is about -0.4 MeV against about -0.12 (4,12) and +0.12 (6,9), as the finished B2 (6,12) run also shows.

Next: Lead decides how to treat the large (6,12) deviation; the tail is too small to explain it.

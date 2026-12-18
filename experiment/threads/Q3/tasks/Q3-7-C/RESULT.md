Done: 7 cycle-7 rows (4 of q3-l3p2-l, 3 of q3-n7t4-m) appended to N7_COSTS.md, and 3 spot-checked rows match their time.txt.

Task Q3-7-C. Done check: pass (grep -c gives 7).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| B1x8 e6 (6,9) wall / peak | 13122 s (3:38:42 in time.txt) / 8.29 GB (8697420 kB) | measured | runs/Q3/q3-l3p2-l/n7-O16-B1x8-e6-t6-E9/time.txt |
| B0 HF e10 (4,10) wall / peak | 10672 s (2:57:52) / 27.86 GB (29208760 kB) | measured | runs/Q3/q3-n7t4-m/n7-O16-B0-e10-t4-E10/time.txt |
| B2 NAT14 e10 (4,10) wall / peak | 14618 s (4:03:38) / 76.82 GB (80548448 kB) | measured | runs/Q3/q3-n7t4-m/n7-O16-B2-e10-t4-E10/time.txt |
| s/step, (6,9) B1x8..B5x8 | 276-291 | measured | data/runs_cycle7.csv |
| s/step, e10 (4,10): B0 / B2 | 293.48 / 253.96 | measured | data/runs_cycle7.csv |
| s/step, B0 e10 (4,12) | 342.75 | measured | data/runs_cycle7.csv |

kB to GB uses /1048576 (derived). All three time.txt values agree with the CSV; no "(check)" marks.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md (appended), this file.

Not done or not verified: the 4th q3-n7t4-m run (B2 e10 (4,12), rc empty) is not finished and was not added; 4 of 7 rows not compared to time.txt (only one per basis type).

Notes: none.

Next: append B2 e10 (4,12) once it finishes.

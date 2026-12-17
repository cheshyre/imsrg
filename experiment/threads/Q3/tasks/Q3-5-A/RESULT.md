# Result Q3-5-A

Submitted the three N7 tier-4 run sets as 5 jobs (8 runs), all PENDING at 2026-12-17T21:10Z.

## Numbers (source: nat.py jobs --thread Q3 output, measured)
- 63382109 nat-Q3-q3-n7t4-m-000, PENDING, 10 h, 4 runs (cpu-4x32)
- 63382112 nat-Q3-q3-n7t4-l-000, PENDING, 14 h
- 63382113 nat-Q3-q3-n7t4-l-001, PENDING, 14 h
- 63382114 nat-Q3-q3-n7t4-xl-000, PENDING, 40 h
- 63382115 nat-Q3-q3-n7t4-xl-001, PENDING, 40 h
- Run files: wc -l gave 4, 2, 2; every line has the required flags (grep counts equal line counts); no existing n7t4 run dirs before submit (measured).
- Done check: `ls .../runs/Q3/q3-n7t4-{m,l,xl}/*/args.txt | wc -l` = 8 (measured). Done criterion met.

## Notes
None.

Done: a section "Cycle 12 rows" with 18 table rows (each naming its run) was appended to N7_COSTS.md; the Omega-splitting factor at (4,8) is 3.21 (B2x8) and 3.42 (B5x8).

Task Q3-12-C. Done check: pass (18 table rows counted after the section header, each with its run path).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Table rows added | 18 | measured | /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md |
| wall s, peak GB of all 18 rows vs time.txt | all agree with csv (e.g. 56257 s = 15:37:37, 52.83 GB for B0 e8 E12) | measured | runs/Q3/<set>/<run>/time.txt |
| Threads vs OMP_NUM_THREADS | 128 for q3-n7t4-xl, 32 for the other four sets, all agree | measured | runs/Q3/<set>/job_*.sh |
| wns- cut runs B2x8 / B5x8 E12 | 33 steps, 422.28 / 421.46 s per step, rc 124 | measured | threads/Q3/data/runs_cycle12.csv |
| wns/w0125 s per step at (4,8), B2x8 | 114.47 / 35.64 = 3.21 | derived | data/runs_cycle12.csv |
| wns/w0125 s per step at (4,8), B5x8 | 116.04 / 33.95 = 3.42 | derived | data/runs_cycle12.csv |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md (appended), this file.

Not done or not verified: s/step and step counts were taken from the csv, not recomputed from the .flow files.

Notes: The two cut wns- E12 runs (rc 124) have no time.txt, so they are in line (a) and not in the table (the card counts the 6 spl rows with rc 0). No csv value differed from time.txt.

Next: Add the cycle 12 rows to the cost-per-node-hour comparison if the lead needs it.

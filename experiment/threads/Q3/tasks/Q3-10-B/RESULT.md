Done: the "Cycle 10 rows" table with 6 rows (wall, peak memory, steps, threads checked against raw files) is appended to N7_COSTS.md.

Task Q3-10-B. Done check: pass (grep -c "Cycle 10 rows" gives 1; table has 6 rows).

| What | Value | Kind | Source file |
|---|---|---|---|
| wall s of the six runs | 17448, 20637, 52027, 4649, 7093, 9796 | measured | time.txt of each run (h:mm:ss converted) |
| steps | 39, 49, 44, 25, 43, 46 | measured | last step in each .flow_Rank0 |
| threads | 128 (first three), 32 (B0x14) | measured | OMP_NUM_THREADS in job_*.sh of the sets |
| peak GB | 27.94, 76.86, 48.24, 76.81, 76.81, 76.82 | derived (time.txt kB / 1048576) | time.txt |
| s/step | 440.90, 394.98, 1181.24, 119.05, 126.05, 176.36 | measured (csv value, not recomputed) | /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/runs_cycle10.csv |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md (appended), this file.

Not done or not verified: s/step was taken from the csv, not recomputed from the flow files.

Notes: no CSV value disagreed with the raw files.

Next: use the B0 e6 (6,12) and e10 (6,9) rows as the measured costs for planning further N7 runs.

Done: the "Cycle 8 rows" table (7 rows) is appended to N7_COSTS.md; the new finished run B2 e10 (4,12) took 301.88 s per step, 48 steps, 16917 s, 76.82 GB.

Task Q3-8-B. Done check: pass (grep -c "Cycle 8 rows" gives 1; table has 7 rows).

| What | Value | Kind | Source file |
|---|---|---|---|
| q3-n7t4-m B2 e10 t4 E12: s/step, steps, wall, peak | 301.88, 48, 16917 s (4:41:57), 76.82 GB | measured | runs/Q3/q3-n7t4-m/n7-O16-B2-e10-t4-E12/{flow_Rank0,time.txt,rc}; agrees with the CSV |
| q3-n7t3-xl B2 e6 (6,12): finished during this cycle | 1031.90 s/step, 43 steps, 45693 s, 76.86 GB, rc 0 | measured | runs/Q3/q3-n7t3-xl/n7-O16-B2-e6-t6-E12/{flow_Rank0,time.txt,rc} |
| q3-n7t3-xl B0 e6 (6,12) | 1181.27 s/step, 38 steps so far | measured (running) | .../n7-O16-B0-e6-t6-E12/flow_Rank0 |
| q3-n7t4-l B0 / B2 e10 (6,9) | 441.62 (38 steps) / 411.81 (39 steps) s/step | measured (running) | runs/Q3/q3-n7t4-l/*/flow_Rank0 |
| q3-n7t4-xl B0 / B2 e8 (6,12) | 1461.67 (9 steps) / 1454.69 (7 steps) s/step | measured (running) | runs/Q3/q3-n7t4-xl/*/flow_Rank0 |
| s/step ratio 32 thr (B2x8, 279.14) over 128 thr (B2 NAT14, 160.88), e6 (6,9) | 1.74 | derived | products/Q3/N7_COSTS.md cycle-7 and cycle-5 rows |
| runs per node-hour: 1 run at 128 thr / 4 runs at 32 thr | 0.43 / 1.13 (about 2.6x) | derived | wall 8326 s and 12707 s from the same rows |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md (appended), this file.

Not done or not verified: thread counts of the running t6 rows are assumed 128 (marked "128?" in the table); running s/step values are provisional. Whether 4 side-by-side runs slow each other was not tested.

Notes: q3-n7t3-xl B2 had finished (rc 0) when read, so it is a finished row, not "running". The 2.6x is an upper bound because the 32-thread runs use e_big 8, the 128-thread runs e_big 14.

Next: use the 4-runs-per-node layout for the remaining (6,9) and (4,12) runs; check the running t6 runs' threads from run.info if the layout matters.

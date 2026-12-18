# Task Q3-8-B: Append the cycle-8 rows to the IMSRG(3)-N7 cost map

Do this now: open the last table of /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md.

Thread Q3, cycle 8, task 2 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.

## Steps

1. From /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/runs_cycle8.csv take the run q3-n7t4-m/n7-O16-B2-e10-t4-E12 (finished, rc 0). Check its wall time and peak memory against time.txt, and its step count against the .flow_Rank0 file, in the run directory.
2. From the flow files of the still running runs q3-n7t3-xl (2 runs, e6 (6,12)), q3-n7t4-l (2 runs, e10 (6,9)), q3-n7t4-xl (2 runs, e8 (6,12)), all under /pscratch/sd/h/heinzm/nat-study/runs/Q3/, read the last step number, and derive seconds per step from the wall-time column (last value minus first value, divided by the number of steps between them). If a run has an rc file by then, treat it as finished.
3. Append one table "Cycle 8 rows" in the form of the cycle-7 table. Unfinished rows say "running, <n> steps so far" in the steps column and "-" for wall time and peak memory.
4. Below it add one derived line: the ratio of seconds per step between 32 threads (q3-l3p2-l, e6 (6,9), cycle-7 rows) and 128 threads (B2 NAT14 e6 (6,9), cycle-5 rows), and what it means for runs per node-hour with 4 runs on a node against 1. Say that the large spaces differ (e_big 8 against 14).

## Done when

`grep -c "Cycle 8 rows" /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` gives 1 and the table has 7 rows.

## Write

The appended table in /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md (append only, change no existing line) and /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-8-B/RESULT.md, in the form of experiment/framework/templates/RESULT.md. Do not commit.

## If something is off

- A CSV value disagrees with the raw file -> use the raw file and note it in RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

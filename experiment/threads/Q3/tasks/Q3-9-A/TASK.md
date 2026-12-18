# Task Q3-9-A: Append the cycle-9 rows to the IMSRG(3)-N7 cost map

Do this now: open the last table of /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md.

Thread Q3, cycle 9, task 1 of 1 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.

## Steps

1. From /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/runs_cycle9.csv take the three finished runs q3-n7t4-l/n7-O16-B0-e10-t6-E9, q3-n7t4-l/n7-O16-B2-e10-t6-E9, q3-hf14-n7/n7-O16-B0x14-e4-t4-E12. Check wall time, peak memory, step count, and threads against time.txt, the .flow_Rank0 file, and run.info in each run directory under /pscratch/sd/h/heinzm/nat-study/runs/Q3/.
2. Append one table "Cycle 9 rows" in the form of the cycle-8 table, with these three rows. Basis label of the last one: "B0x14 (HF at emax 14, truncated)".
3. Below it write one line: these rows replace the provisional "running" rows of cycle 8 for e10 (6,9).

## Done when

`grep -c "Cycle 9 rows" /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` gives 1 and the table has 3 rows.

## Write

The appended table (append only, change no existing line) and /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-9-A/RESULT.md, in the form of experiment/framework/templates/RESULT.md. Do not commit.

## If something is off

- A CSV value disagrees with the raw file -> use the raw file and note it in RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-10-B: Append the cycle-9 and cycle-10 rows to the IMSRG(3)-N7 cost map

Do this now: open the last table of /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md.

Thread Q3, cycle 10, task 2 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: 0. (Replaces Q3-9-A, which did not run.)

## Steps

1. From /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/runs_cycle10.csv take six finished runs: q3-n7t4-l/n7-O16-B0-e10-t6-E9, q3-n7t4-l/n7-O16-B2-e10-t6-E9, q3-n7t3-xl/n7-O16-B0-e6-t6-E12, q3-hf14-n7/n7-O16-B0x14-e4-t4-E12, q3-hf14-n7/n7-O16-B0x14-e6-t4-E12, q3-hf14-n7/n7-O16-B0x14-e8-t4-E12. Check wall time, peak memory, step count, and threads against time.txt, out.txt (or the .flow_Rank0 file), and the job_*.sh script of the set under /pscratch/sd/h/heinzm/nat-study/runs/Q3/.
2. Append one table "Cycle 10 rows" in the form of the cycle-8 table, with these six rows. Basis label of the last three: "B0x14 (HF at emax 14, truncated)".
3. Below it write one line: these rows replace the provisional "running" rows of cycle 8 for B0 e6 (6,12) and for e10 (6,9).

## Done when

`grep -c "Cycle 10 rows" /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` gives 1 and the table has 6 rows.

## Write

The appended table (append only, change no existing line) and /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-10-B/RESULT.md, in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Do not commit.

## If something is off

- A CSV value disagrees with the raw file -> use the raw file and note it in RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

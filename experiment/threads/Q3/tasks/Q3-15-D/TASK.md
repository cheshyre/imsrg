# Task Q3-15-D: Append the runs finished since cycle 12 to the IMSRG(3)-N7 cost map

Do this now: run `grep -n "^## " /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` and read the last table.

Thread Q3, cycle 15, task 4 of 4 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. With a script, take from T/data/runs_cycle15.csv every run with imsrg3 = n7, rc = 0, and an E_final whose (set, run_id) is not finished in T/data/runs_cycle12.csv. For the sets q3-l4, q3-l4-xl6, and q3-cut2 the thread count is 32 (4 slots of 32 threads, R/<set>/chain.sh); the CSV leaves it empty.
2. Append one table "Cycle 15 rows" to N7_COSTS.md in the form of the last table, with the stored fraction or eps of the cut in the basis column for runs whose id starts with `c1e-`.
3. Compare three rows with time.txt and out.txt of the run (wall time, peak memory, number of flow steps).
4. Below the table write one line on packing, marked as derived: seconds per step of (6,12) at e_small 6 for one run per node with 128 threads (R/q3-n7t3-xl, B2) against four runs per node with 32 threads each (R/q3-l3p5-m, B2x10, unfinished), and the resulting node-hours per flow step and run.

## Done when

`grep -c "Cycle 15 rows" /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` gives 1.

## Write

the appended table in N7_COSTS.md (change no existing line) and T/tasks/Q3-15-D/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

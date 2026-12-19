# Task Q3-12-C: Add the cycle 12 rows to the cost map

Do this now: open /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md and read its last section.

Thread Q3, cycle 12, task 3 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.

## Steps

1. From /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/runs_cycle12.csv take these finished runs (rc 0): q3-n7t4-xl (2 runs), q3-n7t5-b (4), q3-n7t5-p (4), q3-spl-n7 (the 6 with rc 0), and `n7-O16-B1x10-e6-t4-E12`, `n7-O16-B2x10-e6-t4-E12` of q3-l3p3-m.
2. Check wall time and peak memory of each row against time.txt in its run directory. Check the thread count against OMP_NUM_THREADS in the job_*.sh of its set directory.
3. Append a section "Cycle 12 rows (measured, data/runs_cycle12.csv)" to N7_COSTS.md, with the same columns as the cycle 10 section. Below the table add two lines: (a) the two runs wns-n7-O16-B2x8-e6-t4-E12 and wns-n7-O16-B5x8-e6-t4-E12 were cut at 4 h after 33 steps (422 and 421 s per step); (b) derived: the factor in seconds per step without Omega splitting (wns-) against omega_norm_max 0.125 (w0125-) at (4,8), for B2x8 and B5x8.

## Done when

The new section has 18 table rows and each row names its run.

## Write

N7_COSTS.md (append only) and /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-12-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A number in the CSV differs from time.txt -> use time.txt and note it.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

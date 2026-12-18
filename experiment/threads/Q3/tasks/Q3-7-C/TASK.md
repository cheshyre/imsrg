# Task Q3-7-C: Append the cycle-7 rows to the N7 cost map

Do this now: open `/pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` and read its last section (cycle 6 rows), to copy its table form.

Thread Q3, cycle 7, task 3 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.

## Steps

1. From `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/runs_cycle7.csv` take the finished rows (rc 0): set q3-l3p2-l (4 runs) and set q3-n7t4-m (3 runs: B0 e10 (4,10), B0 e10 (4,12), B2 e10 (4,10)).
2. Append a section "Cycle 7 rows (measured, data/runs_cycle7.csv)" with one table in the column form of the cycle-6 table: basis, e_small, emax_3body, e3max, threads, s/step, steps, wall s, -, peak GB, run. Label the q3-n7t4-m bases as `B0 HF` and `B2 NAT14`. Do not change existing lines.
3. Compare three of the new rows (one of each basis type) against `wall` and peak memory in the run's own `time.txt` under `/pscratch/sd/h/heinzm/nat-study/runs/Q3/`.

## Done when

`grep -c -E 'q3-l3p2-l/|q3-n7t4-m/' /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md` gives 7.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-7-C/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`, and the appended section of N7_COSTS.md. Nothing else. Do not commit.

## If something is off

- A number in time.txt disagrees with the CSV -> keep the CSV value, mark the row with "(check)", and say so in RESULT.md.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

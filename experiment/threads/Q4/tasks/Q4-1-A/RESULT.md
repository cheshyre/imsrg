All three bundles (ref12, ref14, b0small) were submitted and are PENDING as 3 jobs, so the done check passes.

Task Q4-1-A. Done check: pass (`nat.py jobs --thread Q4` lists 63357406 ref12, 63357410 ref14 and 63357413 b0small, all PENDING).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| ref12 runs / job / time | 7 runs, job 63357406, 05:00:00, cpu-8x16, 5.0 node-h | measured | nat.py bundle output, nat.py jobs |
| ref14 runs / job / time | 1 run, job 63357410, 08:00:00, cpu-1x128, 8.0 node-h | measured | nat.py bundle output, nat.py jobs |
| b0small runs / job / time | 6 runs, job 63357413, 01:30:00, cpu-16x8, 1.5 node-h | measured | nat.py bundle output, nat.py jobs |
| Line checks | All 14 run lines have method=magnus, e3max=24, file2e1max=18; all 2bme and 3bme files exist | measured | experiment/threads/Q4/runsets/{ref12,ref14,b0small}.txt |
| Q4 cpu node-hours after submit | 54.0 of 500 (includes other tasks' jobs) | measured | nat.py jobs |

Jobs submitted: 63357406 (nat-Q4-ref12-000), 63357410 (nat-Q4-ref14-000), 63357413 (nat-Q4-b0small-000).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q4/lead/experiment/threads/Q4/tasks/Q4-1-A/RESULT.md. Run directories: /pscratch/sd/h/heinzm/nat-study/runs/Q4/{ref12,ref14,b0small}.

Not done or not verified: None. The runs have not started, so no outputs exist yet.

Notes: The jobs list also shows other Q4 jobs (h4, h4e12, h1nat, h5ord) submitted by other tasks at the same time.

Next: Wait for the jobs to finish, then collect energies and radii into data/.

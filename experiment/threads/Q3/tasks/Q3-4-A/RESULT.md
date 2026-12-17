Done: 9 runs in 6 jobs (q3-n7t3-m, -l, -xl) submitted, all PENDING, and 9 args.txt files exist.

Task Q3-4-A. Done check: pass (nat.py jobs lists the 6 new jobs PENDING; `ls .../q3-n7t3-{m,l,xl}/*/args.txt | wc -l` gave 9).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Run-file line counts m, l, xl | 4, 3, 2 | measured | runsets/q3-n7t3-{m,l,xl}.runs |
| Lines with IMSRG3=true imsrg3_n7=true, scratch=AUTO, eta_criterion=1e-3 ds_0=0.01 | all lines in each file | measured | same |
| Pre-existing run dirs for these run ids | none | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q3/ |
| Node-hours requested | 11 + 3x10 + 2x24 = 89 | derived | task card |

Jobs submitted (all PENDING): 63365589 nat-Q3-q3-n7t3-m-000 (11 h); 63365592, 63365595, 63365597 nat-Q3-q3-n7t3-l-000..002 (10 h each); 63365601, 63365603 nat-Q3-q3-n7t3-xl-000..001 (24 h each).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-4-A/RESULT.md (run dirs by nat.py under /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7t3-{m,l,xl}).

Not done or not verified: job outcomes (not yet run).

Notes: nat.py jobs reports thread Q3 at 147.9 of 1300 cpu node-hours (before these jobs' use).

Next: wait for the jobs, then collect with the tier-3 analysis task.

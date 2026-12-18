Done: crashF (4 runs, OMP_STACKSIZE=1G exported before bundle) was submitted as job 63406398 and is pending; it has not run, so the stack-size test has no outcome yet.

Task D1-6-C. Done check: pass (`nat.py jobs --thread D1` lists nat-D1-crashF-000; `nat.py runs --thread D1 --name crashF` lists 4 runs, all pending).

| What | Value | Kind | Source file |
|---|---|---|---|
| runs in crashF | 4 | measured | nat.py runs output |
| OMP_STACKSIZE count in job_000.sh | 0 (expected 0) | measured | /pscratch/sd/h/heinzm/nat-study/runs/D1/crashF/job_000.sh |
| job node-hours requested | 2.5 | measured | nat.py jobs output |

Jobs submitted: 63406398 (nat-D1-crashF-000).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-6-C/crashF.runs, this RESULT.md, run directory /pscratch/sd/h/heinzm/nat-study/runs/D1/crashF.

Not done or not verified: whether the exported OMP_STACKSIZE reaches the job environment (the script does not contain it; propagation is by sbatch environment export, not verified); no run outcome.

Notes: runs files built from the four named args.txt with intfile= and flowfile= removed (checked 0 occurrences).

Next: once job 63406398 finishes, compare the four runs with the earlier crashed and finished runs.

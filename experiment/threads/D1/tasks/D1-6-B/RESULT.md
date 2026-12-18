Done: crashE (8 runs, stack-size scan) submitted as job 63406296, state PENDING at submission; no run output exists yet.

Task D1-6-B. Done check: pass (`nat.py jobs --thread D1` lists nat-D1-crashE, 63406296, PENDING, 0.25 node-hours).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Job id | 63406296 | measured | nat.py jobs output |
| Run lines in crashE.sh | 8, settings match the table (ulimit/OMP_STACKSIZE checked by grep) | measured | C/crashE.sh |
| bash -n | ok | measured | C/crashE.sh |

Jobs submitted: 63406296 nat-D1-crashE (shared, 128 cpus, 00:30:00, run dir /pscratch/sd/h/heinzm/nat-study/runs/D1/crashE).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-6-B/crashE.sh, this RESULT.md.

Not done or not verified: outcomes of the 8 runs (not yet run).

Notes: EM12 is built from EM10 by replacing the trailing "emax=10" with "emax=12" (checked on a stand-in string only). run.info is written after ulimit/OMP_STACKSIZE are set.

Next: after the job ends, read rc, out.txt and run.info of each R/crashE/<run> and check which passed flow step 1.

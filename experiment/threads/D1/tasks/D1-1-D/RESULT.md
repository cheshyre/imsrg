Done: both T5 bundles are submitted, write job 63357597 (nat-D1-t5-write-000) and read job 63357601 (nat-D1-t5-read-000, dependent on the write job), both PENDING.

Task D1-1-D. Done check: pass (`nat.py jobs --thread D1` lists both jobs as PENDING; `nat.py runs --thread D1 --name t5-read` lists 4 runs, all pending).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Build check EHF | -104.7160805 | measured | /pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/CHECK |
| Build check Core Energy | -142.649636 | measured | /pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/CHECK |
| Write job id | 63357597 | measured | nat.py jobs output |
| Read job id | 63357601 | measured | nat.py jobs output |

Jobs submitted: 63357597 nat-D1-t5-write-000 (4 runs, cpu-4x32, 01:30:00); 63357601 nat-D1-t5-read-000 (4 runs, cpu-4x32, 01:30:00, --after 63357597).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-D/t5-write.runs, t5-read.runs, RESULT.md. Run dirs: /pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write, /pscratch/sd/h/heinzm/nat-study/runs/D1/t5-read.

Not done or not verified: job outcomes (pending, not run yet).

Notes: none.

Next: when both jobs finish, compare R_* against the B-series reference runs and check the W_* MP2_OBDM.dat files exist.

Done: the 4 baseline B1/B2 reference runs (e8/s6 and e14/s8) were submitted as one bundled job, 63357412, pending.

Task D1-1-B. Done check: pass (`nat.py runs --thread D1 --name ref-b12` lists 4 runs, all pending; `nat.py jobs --thread D1` shows one job for ref-b12, PENDING).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Job id | 63357412 (nat-D1-ref-b12-000) | measured | nat.py bundle / jobs output |
| Runs listed | 4 (B1_e8_s6, B2_e8_s6, B1_e14_s8, B2_e14_s8), all pending | measured | nat.py runs output |
| Node-hours requested | 1.5 (cpu-4x32, 01:30:00) | measured | nat.py jobs output |

Jobs submitted: 63357412 (nat-D1-ref-b12-000).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs, and this RESULT.md. Run directories: /pscratch/sd/h/heinzm/nat-study/runs/D1/ref-b12.

Not done or not verified: the runs have not started, so no outputs have been read.

Notes: none.

Next: check `nat.py runs --thread D1 --name ref-b12` after the job finishes, then compare B1 and B2 at equal emax/emax_imsrg.

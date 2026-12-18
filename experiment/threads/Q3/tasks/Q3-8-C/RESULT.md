Done: both splitting sets passed the parent checks and were submitted, 16 runs in 3 jobs (8.75 node-hours requested in total).

Task Q3-8-C. Done check: pass (`ls .../runs/Q3/{q3-spl-n7,q3-spl-i2}/*/args.txt | wc -l` gave 16; job list shows the new jobs, all PENDING at submit time).

| What | Value | Kind | Source file |
|---|---|---|---|
| q3-spl-n7 lines matching parent plus only omega_norm_max (0.125 / 50000) | 8 of 8 | measured | runsets/q3-spl-n7.runs vs q3-l3p-s.runs, q3-l3p2-m.runs |
| q3-spl-i2 lines matching parent (tri-O16-<basis>-e<n>) with only omega_norm_max added and perturbative_triples=true removed | 8 of 8 | measured | runsets/q3-spl-i2.runs vs q3-l3p-s.runs |
| Unique run ids | 16 of 16 | measured | both .runs files |
| Run directories existed before submit | no | measured | runs/Q3/ |
| Jobs q3-spl-n7 (cpu-4x32, 04:00:00) | 63399060, 63399061 (4.0 node-h each) | measured | nat.py jobs --thread Q3 |
| Job q3-spl-i2 (cpu-8x16, 00:45:00) | 63399063 (0.75 node-h) | measured | nat.py jobs --thread Q3 |
| Thread Q3 cpu node-hours | 355.2 of 1300 | measured | nat.py jobs --thread Q3 |

Jobs submitted: 63399060, 63399061 (nat-Q3-q3-spl-n7-000/001), 63399063 (nat-Q3-q3-spl-i2-000).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-8-C/RESULT.md. Run directories created by nat.py: /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-spl-n7 and /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-spl-i2.

Not done or not verified: no run has started, so no outputs read.

Notes: None. The check script was in /tmp, not in the repo.

Next: collect the 16 runs when the jobs finish and compare w0125 against wns against the parents.

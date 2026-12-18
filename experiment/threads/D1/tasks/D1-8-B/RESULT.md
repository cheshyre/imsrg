Partly done: the gset bundle was refused after 5 jobs were queued (limit of 90 pending jobs), crashG was refused and not submitted, and the done check fails.

Task D1-8-B. Done check: fail (nat.py runs --name gset lists 6 run rows, not 9; nat.py jobs lists 5 gset jobs 63426833, 63426839, 63426842, 63426865, 63426866 and no nat-D1-crashG).

| What | Value | Kind | Source file |
|---|---|---|---|
| gset.runs lines written | 9 (intfile/flowfile removed; scratch=AUTO on the 3 D1 runs) | measured | tasks/D1-8-B/gset.runs |
| gset jobs pending | 5 (0.125 node-h each) | measured | nat.py jobs --thread D1 |
| gset runs listed | 6 (G_D1_e8_s4, G_H_B1_e8_s6, G_P_B1_e10_s6, G_S_nnlosat_B1_e8_s4, G_T_B1_e10_s6, G_Y_B1_e10_s6) | measured | nat.py runs --thread D1 --name gset |
| Missing from the runs list | G_D1r_e8_s4, G_D1hr_e8_s4, G_X_B1_e10_s6 | derived | same |
| Refusal text (bundle and crashG submit) | "REFUSED: 90 jobs are already pending (limit 90)" | measured | stdout of nat.py |
| bash -n crashG.sh | syntax ok | measured | tasks/D1-8-B/crashG.sh |

Jobs submitted: gset-000 to gset-004 = 63426833, 63426839, 63426842, 63426865, 63426866 (partial). crashG: none.
Files written: tasks/D1-8-B/gset.runs, tasks/D1-8-B/crashG.sh (run dir /pscratch/sd/h/heinzm/nat-study/runs/D1/crashG created), tasks/D1-8-B/RESULT.md.

Not done or not verified: the 3 missing gset runs; crashG submission; whether the other 2 gset runs per job were packed (not checked).

Notes: pending-job limit of 90 is hit by the cycle's other bundles; I did not retry or cancel anything.

Next: once pending jobs fall below 90, rerun the same bundle command (finished runs are skipped) and the crashG submit.

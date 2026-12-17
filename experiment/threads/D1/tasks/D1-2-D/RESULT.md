Done: both bundles submitted with build a5f1544, xform as job 63365457 and dset as job 63365461, 4 runs each, both pending at submission.

Task D1-2-D. Done check: pass (NAT runs lists 4 runs for xform and 4 for dset; NAT jobs shows nat-D1-xform-000 and nat-D1-dset-000).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| EHF in build check | -104.7160805 | measured | /pscratch/sd/h/heinzm/nat-study/builds/a5f1544/CHECK |
| Core Energy in build check | -142.649636 | measured | /pscratch/sd/h/heinzm/nat-study/builds/a5f1544/CHECK |
| xform job | 63365457 (nat-D1-xform-000), 1.0 node-h each requested | measured | NAT jobs --thread D1 |
| dset job | 63365461 (nat-D1-dset-000), 1.0 node-h each requested | measured | NAT jobs --thread D1 |

Jobs submitted: 63365457 nat-D1-xform-000 (O_B1_e8_s6, X_B1_e8_s6, X_B2_e8_s6, X_B1_e10_s6); 63365461 nat-D1-dset-000 (D0_e8_s4, D1_e8_s4, D2_e8_s4, D3_e8_s4).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-D/xform.runs, dset.runs, RESULT.md.

Not done or not verified: job outcomes (all runs pending). dset.runs COMMON built by script from the first line of ref-b12.runs (text before " emax=", Operators token removed); not diffed otherwise.

Notes: none.

Next: wait for both jobs, then read the results of the xform and dset runs.

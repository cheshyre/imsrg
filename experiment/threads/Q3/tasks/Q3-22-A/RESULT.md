Done: the 40Ca NNLOsat set was resubmitted with A=40 as job 63573562 (q3-ca-nnlo2, 20 runs, 48:00:00, state PENDING at check time).

Task Q3-22-A. Done check: pass (nat.py jobs lists q3-ca-nnlo2; chain.list has 20 lines).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| gen_ca_nnlo2.py checks | 13 PASS, 0 FAIL, ALL OK (incl. A=40 once per line, 10 keys equal to Q1 Ca40 args.txt, differs from q3-ca-nnlo.runs only by A=16 -> A=40) | measured | T/tools/gen_ca_nnlo2.py (stdout) |
| args.txt with A=40 / with A=16 | 20 / 0 | measured | R/q3-ca-nnlo2/*/args.txt |
| chain.list lines | 20 | measured | R/q3-ca-nnlo2/chain.list |
| Job 63573562 | PENDING, 48.0 h, one node | measured | nat.py jobs --thread Q3 |
| Node-hours requested | at most 48 | derived (1 node x 48 h) | job line |

Jobs submitted: 63573562 q3-ca-nnlo2.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/gen_ca_nnlo2.py, .../runsets/q3-ca-nnlo2.runs, /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo2/, .../tasks/Q3-22-A/RESULT.md.

Not done or not verified: job not waited on; whether the runs now pass the Mass != Tr(rho) check is not verified.

Notes: none.

Next: when the job starts, check the first run log for the Tr(rho) warning.

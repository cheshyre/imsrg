Done: the 40Ca NNLOsat chain job q3-ca-nnlo (20 runs, 48:00:00, one node) was submitted as job 63569014 and is PENDING.

Task Q3-21-E. Done check: pass (nat.py jobs lists q3-ca-nnlo as 63569014 PENDING; chain.list has 20 lines).

| What | Value | Kind | Source file |
|---|---|---|---|
| Run lines | 20 (10 i2, 5 N7 e6, 5 N7 e8) | measured | /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-ca-nnlo.runs |
| Script checks | all 10 PASS, ALL OK | measured | output of gen_ca_nnlo.py |
| chain.list lines | 20 | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo/chain.list |
| Job | 63569014, 48.0 node-h requested | measured | nat.py jobs --thread Q3 |

Jobs submitted: 63569014 nat-Q3-q3-ca-nnlo.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/gen_ca_nnlo.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-ca-nnlo.runs, /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo/ (chain.sh, chain.list), this file.

Not done or not verified: no run has started; no 40Ca N7 cost is known yet.

Notes: gen_nnlo.py was imported unchanged; the N7 lines use the same flags as gen_nnlo.n7 (IMSRG3=true imsrg3_mp4=false discard_residual_input3N=true).

Next: collect the job when it finishes; chain.py cuts at the time limit (rc 124), so the list order sets what is measured.

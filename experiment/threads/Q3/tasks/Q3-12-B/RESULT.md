Failed: nat.py submit refused with "REFUSED: 90 jobs are already pending (limit 90)", so no job nat-Q3-q3-cut2 was submitted.

Task Q3-12-B. Done check: fail (jobs shows no nat-Q3-q3-cut2; runs lists 8 runs, all "pending" only because chain.py created the run list, no job exists).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| lines in q3-cut2.runs | 8, 8 distinct ids | measured | T/runsets/q3-cut2.runs |
| emax=10, emax_imsrg=6, emax_3body_imsrg=6, e3max_imsrg=12, eta_criterion=1e-3, ds_0=0.01 | present in 8 of 8 lines | measured | T/runsets/q3-cut2.runs |
| NAT_density_file | only in the 4 B4x10/B5x10 lines | measured | T/runsets/q3-cut2.runs |
| chain.py | "8 runs in .../q3-cut2/chain.sh" | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut2/chain.sh |
| nat.py submit | REFUSED: 90 jobs pending (limit 90) | measured | nat.py output |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-cut2.runs; /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut2/ (chain.sh and run dirs from chain.py).

Not done or not verified: the submit step (step 5). Jobs were not otherwise inspected.

Notes: steps 1-4 completed and checks passed. Pending queue is full at 90 (many q3-l3p* and q3-cut1 jobs); resubmit step 5 after some pending jobs start or are cancelled.

Next: rerun the step-5 submit command once the pending count is below 90.

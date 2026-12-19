Failed to submit: all step-4 checks passed and 3 chain sets were prepared (37, 4, 4 runs), but nat.py refused all three submits with "REFUSED: 90 jobs are already pending (limit 90)", so no job was submitted.

Task Q3-12-A. Done check: fail (no new jobs; the runs listing shows the 37 q3-l4 run directories as pending, none finished, but no job backs them).

| What | Value | Kind | Source file |
|---|---|---|---|
| line counts q3-l4 / xl6 / xl8 | 37 / 4 / 4 | measured | /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/gen_l4.py output |
| ids distinct, density/eta/ds checks, D files exist | pass | measured | gen_l4.py output |
| word-set equality vs n7-O16-B2-e6-t4-E12, n7-O16-B2-e10-t6-E9, n7-O16-B0-e10-t6-E9 | pass (3 of 3) | measured | gen_l4.py output |
| submit result | REFUSED, 90 pending (limit 90), x3 | measured | nat.py submit output |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/gen_l4.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l4.runs, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l4-xl6.runs, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l4-xl8.runs, run directories (with chain.sh, chain.list) /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l4, q3-l4-xl6, q3-l4-xl8.

Not done or not verified: the three submits.

Notes: Queue limit of 90 pending jobs reached (q3-cut1 jobs among them); not investigated.

Next: Resubmit the three chain.sh files (same nat.py submit commands, times 40:00:00, 40:00:00, 48:00:00) once pending jobs drop by 3; chain.py skips rc-0 runs, directories are ready.

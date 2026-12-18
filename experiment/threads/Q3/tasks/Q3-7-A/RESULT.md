# Result Q3-7-A

Both bundles passed all checks and were submitted: q3-n7t5-p as job 63396278 (4 runs, 01:45:00) and q3-n7t5-b as job 63396282 (4 runs, 03:00:00); both PENDING at 2026-12-18T03:09Z.

## Numbers
- Step 1 (measured, python diff of the run files): in q3-n7t5-p each line differs from the same-basis line of q3-l3p2-l.runs only in run id and emax_3body_imsrg (4 vs 6). In q3-n7t5-b each line differs from the same basis/e_small line of q3-n7t3-m.runs only in run id and e3max_imsrg (9 vs 12). All 8 lines have hw=16, e3max=24, no perturbative_triples, no OccNat3Cut.
- Step 2 (measured): neither set directory existed under /pscratch/sd/h/heinzm/nat-study/runs/Q3/ before submission.
- Jobs (measured, nat.py jobs --thread Q3): 63396278 nat-Q3-q3-n7t5-p-000 PENDING 1.75 nh; 63396282 nat-Q3-q3-n7t5-b-000 PENDING 3.0 nh.
- Done check (measured): `ls .../runs/Q3/{q3-n7t5-p,q3-n7t5-b}/*/args.txt | wc -l` = 8.
- Thread cpu node-hours after submission, as printed by nat.py: 267.7 of 1300.

## Notes
- Other jobs now pending in the thread (not from this task): 63396277 q3-l3p4-m, 63396281 q3-l3p4-l.

# Result Q3-8-A

Both checks passed and both sets were submitted: job 63398871 (q3-l3p5-m, 4 runs, cpu-4x32, 36:00:00) and job 63398872 (q3-n7t6-xl, 1 run, cpu-1x128, 48:00:00), both PENDING at 2026-12-18T04:09Z.

## Numbers
- Step 1 (measured, diff of runset files): q3-l3p5-m differs from q3-l3p4-m.runs only in run id (E9 to E12) and e3max_imsrg (9 to 12). q3-n7t6-xl differs from the B2 line of q3-n7t3-xl.runs only in run id (E12 to E15) and e3max_imsrg (12 to 15). Run ids match emax_3body_imsrg=6 (t6) and e3max_imsrg (E). No perturbative_triples or OccNat3Cut in any line.
- Step 2 (measured): neither run directory existed before submission.
- Jobs (measured, nat.py jobs --thread Q3): 63398871 nat-Q3-q3-l3p5-m-000 PENDING 36.0 h; 63398872 nat-Q3-q3-n7t6-xl-000 PENDING 48.0 h. Directories /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p5-m and /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7t6-xl.
- Done check (measured): the args.txt count is 5.
- Thread cpu node-hours after submission (measured, nat.py jobs): 346.4 of 1300.

## Notes
- The line-by-line check of the other settings (hw, e3max, etc.) was done by reading the runset lines, not by a script.

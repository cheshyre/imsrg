# Result Q3-5-B

Both level-3 pilot extension bundles were submitted and are PENDING: q3-l3p2-m (job 63382100, 4 runs, 04:00:00) and q3-l3p2-l (job 63382105, 4 runs, 10:00:00), cpu-4x32, build imsrg_stack_d1.sh.

## Numbers
- Run-file checks (measured, `runsets/q3-l3p2-{m,l}.runs`): 4 and 4 lines; all pattern checks matched in every line; density file exists; no prior l3p2 run dirs.
- `nat.py jobs --thread Q3` (measured): 63382100 nat-Q3-q3-l3p2-m-000 PENDING 4.0 h; 63382105 nat-Q3-q3-l3p2-l-000 PENDING 10.0 h.
- `ls runs/Q3/q3-l3p2-{m,l}/*/args.txt | wc -l` = 8 (measured).
- Thread cpu node-hours after submit: 111.3 of 1300 (measured, nat.py jobs).

## Notes
none

# Result Q3-1-B

All three cost-map bundles (q3-n7c-s, q3-n7c-l, q3-n7c-nat) were submitted: 6 jobs, 14 runs, all PENDING at 2026-12-17T12:43Z.

## Numbers
- Run-file checks (measured, grep): 8, 2, 4 lines; all have IMSRG3=true imsrg3_n7=true, scratch=AUTO, emax_3body_imsrg=, e3max_imsrg=, eta_criterion=1e-3 ds_0=0.01; none lacks imsrg3_n7=true.
- Jobs (measured, nat.py jobs --thread Q3): q3-n7c-s-000 63357418, -001 63357419 (8 nh each); q3-n7c-l-000 63357421, -001 63357423 (8 nh each); q3-n7c-nat-000 63357426, -001 63357428 (4 nh each). All PENDING.
- 14 args.txt files exist under /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7c-*/ (measured, ls | wc).
- Example args.txt q3-n7c-s/n7-O16-B0-e4-t2-E6/args.txt has scratch=/pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7c-s/n7-O16-B0-e4-t2-E6/scr (own scr dir).
- Thread Q3 cpu node-hours now 55.0 of 1300 (includes other queued q3-tri jobs).

## Notes
None.

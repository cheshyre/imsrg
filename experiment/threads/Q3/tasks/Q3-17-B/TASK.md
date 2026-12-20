# Task Q3-17-B: Collect all finished runs and tabulate the steps that end at (6,12)

Do this now: open T/tools/collect.py, T/tools/n7table.py, and T/tools/cycle15_steps.py.

Thread Q3, cycle 17, task 2 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)).

## Steps

1. Run T/tools/collect.py the way T/tasks/Q3-15-*/RESULT.md or its header describes, to T/data/runs_cycle17.csv, and T/tools/n7table.py on it to T/data/n7_correction_cycle17.csv. Compare with T/data/n7_correction_cycle15.csv: every old row must be unchanged; list the new rows.
2. Copy cycle15_steps.py to T/tools/cycle17_steps.py with input and outputs renamed to cycle17 (steps_cycle17.csv, steps_pairs_cycle17.csv), and add the truncation steps (6,9) -> (6,12) and (4,12) -> (6,12) at e_small 6 and 8. Use finished runs only. Run it.
3. Growing-space step, e_big 10: dE_N7 at e6 (6,12) minus dE_N7 at e4 (4,12), for B1x10, B4x10, B2x10, B5x10, with |B4|-|B1| and |B5|-|B2|. Finished runs only.
4. Provisional table T/data/prov_6_12_x14_cycle17.csv for running flows, with T/tools/equal_s.py (last row with s <= S + 0.1; the script fails silently on nothing, so check that each s is within 0.6 of S):
   - e_small 6, (6,12), S = 15: B1, B4x14, B5x14 in R/q3-l4-xl6, B2 = R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12.
   - e_small 8, (6,12), S = 10.9: B1, B4x14, B5x14 in R/q3-l4-xl8, B2 = R/q3-n7t4-xl/n7-O16-B2-e8-t6-E12.
   - Columns basis, e_small, s, E(s), E_IMSRG2 (final partner energy), dE_prov, step from (6,9) (final value), step from (4,12) (final value), status unconverged. The tail after S is not corrected; instead report E(s at S) - E(final) for the finished B2 run at both e_small and, at S = 15, for the four finished runs in R/q3-l3p5-m.
   - (6,15): E of R/q3-n7t6-xl/n7-O16-B2-e6-t6-E15 minus E of B2 e6 (6,12), both at the same S = 18 and S = 15.
5. Check four values of step 2 against the Core Energy lines in out.txt of both runs: B1x10, B4x10, B2x10, B5x10 at e6 (6,12).

## Done when

the old rows are unchanged, the (6,12) rows of the four x10 bases are in n7_correction_cycle17.csv, and RESULT.md shows: all pair differences of step 2 that end at (6,12), the table of step 3, and the tables of step 4.

## Write

T/tools/cycle17_steps.py, the five CSV files named above, and T/tasks/Q3-17-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

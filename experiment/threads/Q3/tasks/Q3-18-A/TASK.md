# Task Q3-18-A: Collect all finished runs and tabulate the (6,15) step, the splitting test, and the cut at equal storage

Do this now: open T/tools/collect.py, T/tools/n7table.py, T/tools/equal_s.py, and T/tasks/Q3-17-B/RESULT.md.

Thread Q3, cycle 18, task 1 of 2 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)). All energies in MeV.

## Steps

1. Run collect.py on R/*/ to T/data/runs_cycle18.csv and n7table.py on it to T/data/n7_correction_cycle18.csv, as in Q3-17-B. Every row of T/data/n7_correction_cycle17.csv must be unchanged; list the new rows. The run R/q3-n7t6-xl/n7-O16-B2-e6-t6-E15 has rc 124 and must not get a row. n7table.py may not know the NNLOsat ids (n7-O16sat-*, i2-O16sat-*); do not change it, only check that they produce no wrong row (an NNLOsat energy paired with an EM1.8/2.0 one).
2. T/data/step_6_15_cycle18.csv, B2 at e_small 6: E at (6,12) (R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12) and at (6,15) (run of step 1), at s = 12, 15, 17, 18 and 18.5, with equal_s.py. Columns S, s_12, E_12, s_15, E_15, step. The s values of the pair must agree within 0.02. Add the change of E per flow step in the last three rows of the (6,15) flow, and E(s=18.5) - E(final) of the finished (6,12) flow.
3. T/data/splitting_cycle18.csv: columns as T/data/splitting_cycle12.csv. The rows for 0.25 and 0.125 are copied; the rows `none` use the finished (4,12) runs R/q3-spl2-n7/wns-n7-O16-B2x8-e6-t4-E12 and wns-n7-O16-B5x8-e6-t4-E12. Report B5 - B2 of the step (4,8) -> (4,12) for 0.25 and none. The (6,9) runs of that set are still running: leave them out.
4. T/data/cut_equal_cycle18.csv: for every run of R/q3-cut3-s with rc 0: basis, eps, stored elements (THREEBODY_STORAGE line in out.txt), E_cut, E_uncut and error as in T/data/cut_error_cycle17.csv, the error of the MP2 partner (B4 with B1, B5 with B2) at the target count in T/data/cut_match_cycle17.csv, and the ratio of the errors.
5. Check four energies used in steps 3 and 4 against the Core Energy lines in out.txt.

## Done when

the old rows are unchanged, and RESULT.md shows the tables of steps 2, 3, and 4.

## Write

The five CSV files named above, one script T/tools/cycle18_tables.py that writes the last three, and T/tasks/Q3-18-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

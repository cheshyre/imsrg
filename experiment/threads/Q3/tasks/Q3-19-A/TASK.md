# Task Q3-19-A: Collect the finished EM1.8/2.0 runs and tabulate the cut at equal storage, the e_small steps at e_big 14, and the splitting test of the e_small step

Do this now: open T/tools/cycle18_tables.py, T/tools/n7table.py, T/data/steps_cycle17.csv, and T/tasks/Q3-18-A/RESULT.md.

Thread Q3, cycle 19, task 1 of 2 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Use only runs with rc 0.

## Steps

1. Run T/tools/collect.py on R/*/ to T/data/runs_cycle19.csv and T/tools/n7table.py on it to T/data/n7_correction_cycle19.csv. Every row of T/data/n7_correction_cycle18.csv must be unchanged; list the new rows.
2. T/data/cut_equal_cycle19.csv, columns as T/data/cut_equal_cycle18.csv: all four runs of R/q3-cut3-s. Pair each run with the target whose eps in T/data/cut_match_cycle17.csv equals the run's threebody_cut_eps. The two old rows must not change.
3. T/data/steps_esmall_x14_cycle19.csv: steps of dE_N7 e4 -> e6, e6 -> e8, e8 -> e10 at (4,12), and e6 -> e8 at (4,9) and (6,9), for B1, B4x14, B2, B5x14, with the differences |step(B4x14)| - |step(B1)| and |step(B5x14)| - |step(B2)|. Leave a cell empty if a run or partner is missing, and list it. Add one line for E(N7) at e6 (6,12) of B5x14 (R/q3-l4-xl6) and B2 (R/q3-n7t3-xl) with the step (6,9) -> (6,12) of each.
4. T/data/splitting_esmall_cycle19.csv: the step e4 -> e6 of dE_N7 at (4,8) for B2x8 and B5x8, with the default splitting (runs in R/q3-l3p-s) and without (N7: R/q3-l4/wns-n7-O16-{B2x8,B5x8}-e4-t4-E8 and R/q3-spl-n7/wns-n7-O16-{B2x8,B5x8}-e6-t4-E8; partners: R/q3-spl-i2/wns-i2-O16-{B2x8,B5x8}-e{4,6}). Report |step(B5)| - |step(B2)| in both schemes.
5. Check the four cut energies and the four energies at e_small 4 of step 4 against the last Core Energy line in out.txt.

## Done when

`diff` shows no changed old row in n7_correction, and RESULT.md shows the tables of steps 2, 3, and 4.

## Write

The five CSV files named above, one script T/tools/cycle19_tables.py that writes the last three, and T/tasks/Q3-19-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change any existing script.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

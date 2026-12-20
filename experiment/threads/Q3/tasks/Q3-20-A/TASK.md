# Task Q3-20-A: Collect the finished EM1.8/2.0 runs and tabulate the (6,12) pairs at e_big 14

Do this now: open T/tools/cycle19_tables.py, T/tools/n7table.py, and T/data/steps_cycle17.csv.

Thread Q3, cycle 20, task 1 of 2 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Jobs are running: use only runs whose file rc holds 0.

## Steps

1. Run T/tools/collect.py on R/*/ to T/data/runs_cycle20.csv and T/tools/n7table.py on it to T/data/n7_correction_cycle20.csv (usage as in T/tasks/Q3-19-A/RESULT.md). Every row of T/data/n7_correction_cycle19.csv must be unchanged; list the new rows.
2. Write T/data/steps_6_12_x14_cycle20.csv for e_big 14, e_small 6, bases B1, B4x14, B2, B5x14: E(N7) and dE_N7 at (4,9), (4,12), (6,9), (6,12); the steps (4,9)->(4,12), (4,9)->(6,9), (6,9)->(6,12), (4,12)->(6,12), and dE_N7(e4,(4,12)) -> dE_N7(e6,(6,12)); the ratio of (6,9)->(6,12) to (4,9)->(4,12); for each step |B4x14| - |B1| and |B5x14| - |B2| in MeV and in percent. One column with the run directory of every N7 run and partner.
3. Put the same steps at e_big 10 (B1x10, B4x10, B2x10, B5x10; from the same n7_correction file) below them, in the same columns, with an e_big column.
4. Checks for the four (6,12) runs at e_big 14 (three in R/q3-l4-xl6, B2 in R/q3-n7t3-xl): last Core Energy in out.txt equals the CSV; last ||eta|| of the flow against eta_criterion 1e-3; last s; number of Omega splits of each N7 run; binary used; for B4x14/B5x14 the density-read line (entries, skipped, trace).

## Done when

`diff` shows no changed old row in n7_correction, and RESULT.md shows the tables of steps 2 and 3 and the result of each check.

## Write

The three CSV files named above, one script T/tools/cycle20_tables.py that writes the last one, and T/tasks/Q3-20-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change any existing script.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

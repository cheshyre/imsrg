# Task Q3-21-D: Tabulate 16O NNLOsat and EM1.8/2.0 total energies beside the N7 correction, with B3

Do this now: run `python3 T/tools/nnlo_table.py cycle21`.

Thread Q3, cycle 21, task 4 of 4 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Jobs are running: use only runs whose file rc holds 0.
Why: director directive Q3.1 asks for (a) does dE_N7 converge faster in e_small, and (b) does the gain of the IMSRG(2)-density bases in the truncated space survive in the total energy E(N7).

## Steps

1. Run the command above (writes T/data/nnlo_{runs,dE,steps}_cycle21.csv). Rows of the cycle20 files must be unchanged; list the new runs (q3-nnlo-b is new).
2. NNLOsat, default splitting: table per space ((4,12) at e4/6/8, (4,9) at e6/e8, (6,9) at e6/e8) and basis B1, B4, B2, B5, B3: E(IMSRG2), E(N7), dE_N7; then E(N7)(B4) - E(N7)(B1), E(N7)(B5) - E(N7)(B2), E(N7)(B3) - E(N7)(B5), and the same differences in E(IMSRG2). Then the steps e4->e6 and e6->e8 of E(N7) and of dE_N7 per basis. Write T/data/total_nnlo_cycle21.csv.
3. EM1.8/2.0: the same table from the existing collected data (latest T/data/n7_correction_cycle*.csv, and T/data/steps_*_x14_*.csv) for e_big 10 (B1x10, B4x10, B2x10, B5x10) and e_big 14 (B1, B4x14, B2, B5x14) at (4,12) e4/6/8, (4,9), (6,9), (6,12) where they exist; say which B3 runs exist for EM1.8/2.0 (likely none). Write T/data/total_em_cycle21.csv with the run directory in every row.
4. Checks: (a) last ||eta|| of the new q3-nnlo-b runs against 1e-3; (b) for three rows of each new CSV, the last Core Energy line in out.txt against the CSV.

## Done when

RESULT.md shows the tables of steps 2 and 3 and the check results.

## Write

The CSV files named above, a script T/tools/cycle21_total.py if you need one, and T/tasks/Q3-21-D/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts.

## If something is off

- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

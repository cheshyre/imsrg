# Task Q3-22-B: Tabulate the finished 16O NNLOsat runs, with (6,9) at e_small 6 in B3 and B5, and the emax-4 offsets

Do this now: run `python3 T/tools/nnlo_table.py cycle22`.

Thread Q3, cycle 22, task 2 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.
Jobs are running: use only runs whose file rc holds 0. All 40 runs of R/q3-nnlo-a have rc 0 now.

## Steps

1. Run the command above (writes T/data/nnlo_{runs,dE,steps}_cycle22.csv). Every row of the cycle21 files must be unchanged; list the new runs.
2. Default splitting: write T/data/total_nnlo_cycle22.csv in the format of T/data/total_nnlo_cycle21.csv (copy T/tools/cycle21_total.py to T/tools/cycle22_total_nnlo.py, NNLOsat part only). In RESULT.md show for (6,9) at e6 and e8 all five bases: E(IMSRG2), E(N7), dE_N7; the differences B4-B1, B5-B2, B3-B5 in each; the steps e6->e8 of E(N7) and dE_N7; |B4|-|B1|, |B5|-|B2|, |B3|-|B5| of the dE_N7 step at (4,9), (6,9), (4,12); and the truncation steps (4,9)->(4,12) and (4,9)->(6,9) at e6 and e8 for five bases.
3. No splitting (scheme "none"), (4,12): show what is finished for B1, B4, B2, B5: E(N7), dE_N7, steps e4->e6 and e6->e8, each beside the default value. Count "BCH_Transform not converged" lines in each unsplit N7 out.txt used.
4. emax-4 test, IMSRG(2) runs of R/q3-e4test (i2-* default, wns-i2-* no splitting): write T/data/e4test_i2_cycle22.csv (basis, scheme, EHF, Core Energy, run_dir) and show the offsets B0-B2, B1-B2, B3-B2 in keV in both schemes. Its N7 runs are not finished; leave them out.
5. Checks: last ||eta|| of the two new (6,9) runs against 1e-3; Core Energy of three rows of each new CSV against out.txt.

## Done when

RESULT.md shows the tables of steps 2 to 4 and the check results, each with its run directories or CSV.

## Write

The CSV files and script named above and T/tasks/Q3-22-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts.

## If something is off

- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

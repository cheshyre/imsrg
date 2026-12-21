# Task Q3-25-D: Update the unsplit tables and tabulate 40Ca at (4,12), e_small 6

Do this now: run `python3 T/tools/nnlo_table.py cycle25` (with T written out).

Thread Q3, cycle 25, task 4 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. (t,E) = (emax_3body_imsrg, e3max_imsrg). Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings, and splitting scheme.
Jobs are still running: only runs whose file rc holds 0 give energies.

## Steps

1. 16O NNLOsat, (4,12), no splitting: from the new CSVs, dE_N7 and its steps e4 -> e6 and e6 -> e8 for B1, B4, B2, B5 beside the default values; |B4|-|B1| and |B5|-|B2| of the steps; B4-B1 and B5-B2 in E(N7). B5 e8 is still running: give its last flow s, ||eta||, and the difference to B2 e8 at equal s, marked provisional.
2. 16O EM1.8/2.0: copy T/tools/cycle23_em.py to T/tools/cycle25_em.py, change the output names from cycle23 to cycle25, run it. New since cycle 23 may be B2 e8 and B5 e8 of q3-em-ns. Give the same quantities as in step 1; B5 e8, if running, provisional in the same way.
3. 40Ca NNLOsat: write T/tools/cycle25_ca.py for R/q3-ca-nnlo3 (n7-Ca40sat-*-t4-E12 default; wns-* no splitting), the IMSRG(2) partners and (4,9) runs in R/q3-ca-nnlo2. For all runs with rc 0: E(N7), dE_N7 at (4,12) e6 in the finished bases, the step (4,9) -> (4,12) of dE_N7, B4-B1, B5-B2, B3-B2 in E(N7) at (4,9) and (4,12). Write T/data/ca_cycle25.csv, one row per value, with the run directories.
4. Check for every run used: final ||eta|| < 1e-3, no "Mass != Tr(rho)" line, count of "BCH_Transform not converged" lines, EHF -94.5768920 for 40Ca.

## Done when

T/data/nnlo_dE_cycle25.csv, T/data/em_ns_cycle25.csv, and T/data/ca_cycle25.csv exist, and RESULT.md holds the three small tables and pass or fail of the checks.

## Write

T/tools/cycle25_em.py, T/tools/cycle25_ca.py, the cycle25 CSVs in T/data/, T/tasks/Q3-25-D/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Leave earlier CSVs unchanged.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and leave it out of the tables.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

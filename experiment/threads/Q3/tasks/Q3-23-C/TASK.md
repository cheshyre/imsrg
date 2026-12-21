# Task Q3-23-C: Tabulate the emax-4 test, and refresh the 16O tables with the runs finished since cycle 22

Do this now: run `python3 T/tools/nnlo_table.py cycle23`.

Thread Q3, cycle 23, task 3 of 4 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.
Jobs are running: use only runs whose file rc holds 0.

## Steps

1. emax-4 test, R/q3-e4test (16 runs, rc 0; 16O NNLOsat, emax = emax_imsrg = 4, (4,12), the full three-body space): write T/data/e4test_cycle23.csv (scheme, basis, E_IMSRG2, E_N7, dE_N7, run directories). In RESULT.md: offsets B0-B2, B1-B2, B3-B2 in keV in IMSRG(2) and N7, both schemes, and the ratio N7/IMSRG(2) of B1-B2. Also: EHF of all runs, final ||eta|| = sqrt(eta1^2+eta2^2+eta3^2) of all runs against 1e-3, and the count of "BCH_Transform not converged" lines.
2. 16O NNLOsat: the command above writes nnlo_{runs,dE,steps}_cycle23.csv; every cycle22 row must be unchanged; list the new runs. Show for (4,12) without splitting, beside default: E(N7), dE_N7 for B1, B4, B2, B5 at e4/e6/e8 as far as finished; the steps e4->e6, e6->e8; |B4|-|B1| and |B5|-|B2|; E(N7)(B4)-E(N7)(B1) and E(N7)(B5)-E(N7)(B2).
3. EM1.8/2.0: copy T/tools/cycle22_em.py to T/tools/cycle23_em.py, change only the output names to em_ns_cycle23.csv and step_612_e8_cycle23.csv (also where the script reads them back) and the provisional flags that no longer apply (B1 e8 at (6,12) in R/q3-l4-xl8 now has rc 0). Run it; show the same tables as T/tasks/Q3-22-C/RESULT.md, and the change of the B1 e8 value against the provisional one.
4. Apply the rule of cycle 18 wherever all four numbers exist, in steps 2 and 3: "not separable from the scheme" if the difference of the step sizes changes by more than 0.01 MeV between the schemes and also changes its sign.
5. Check three Core Energies of each new CSV against out.txt.

## Done when

RESULT.md shows the tables of steps 1 to 3, the outcome of the rule, and the checks, each with its CSV.

## Write

The CSV files and script named above and T/tasks/Q3-23-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

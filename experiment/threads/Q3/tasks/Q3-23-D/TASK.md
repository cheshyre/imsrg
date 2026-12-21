# Task Q3-23-D: Tabulate the 40Ca NNLOsat runs at (4,9)

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-ca-nnlo2`.

Thread Q3, cycle 23, task 4 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.
The job is running (B5 and B3 at e_small 8 were not finished at 06:10Z): use only runs whose file rc holds 0, and check rc again just before you write.

## Steps

1. Write T/tools/cycle23_ca.py, which writes T/data/total_ca_cycle23.csv (basis, e_small, E_IMSRG2, E_N7, dE_N7, run directories) for B1, B4, B2, B5, B3 (x10) at e_small 6 and 8 from R/q3-ca-nnlo2. It must run again unchanged when the last runs are done.
2. From it: the steps e6->e8 of E(IMSRG2), E(N7), dE_N7 per basis; |B4|-|B1| and |B5|-|B2| and |B3|-|B5| of the dE_N7 step; the differences B4-B1, B5-B2, B3-B2, B3-B5 in E(IMSRG2) and E(N7) at e6 and e8; the part of the B5-B2 gain that B3 keeps, in IMSRG(2) and N7.
3. Beside them the same quantities for 16O NNLOsat at (4,9) from T/data/total_nnlo_cycle22.csv.
4. Checks: EHF = -94.5768920 in all runs; no "Mass != Tr(rho)" line; count of "BCH_Transform not converged" lines; final ||eta|| = sqrt(eta1^2+eta2^2+eta3^2) against 1e-3; three Core Energies against out.txt; the s of each Omega split in the N7 runs (the rows of .flow_Rank0 where the norm of Omega drops), to see whether one basis splits differently.
5. Cost: wall time, flow steps, seconds per flow step of each N7 run, for the cost map.

## Done when

RESULT.md shows the tables of steps 2, 3, 5 and the check results.

## Write

T/tools/cycle23_ca.py, T/data/total_ca_cycle23.csv, and T/tasks/Q3-23-D/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-26-A: Tabulate 40Ca NNLOsat at e_small 6, 8, 10 in five bases

Do this now: open T/tools/cycle25_ca.py (its functions done() and scan() can be reused).

Thread Q3, cycle 26, task 1 of 1 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Bases B1, B4, B2, B5, B3 (x10). Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting. Default splitting, (emax_3body_imsrg, e3max_imsrg) = (4,9). Jobs are still running: only runs whose file rc holds 0 give energies.

## Steps

1. Write T/tools/cycle26_ca10.py. Sources: R/q3-ca-nnlo2/{i2-Ca40sat-B?x10-e{6,8}, n7-Ca40sat-B?x10-e{6,8}-t4-E9} and R/q3-nnlo-e10/{i2-Ca40sat-B?x10-e10, n7-Ca40sat-B?x10-e10-t4-E9}. It writes T/data/ca_e10_cycle26.csv, one row per value, with the run directories.
2. Tabulate per basis: E(IMSRG(2)), E(N7), dE_N7 at e6, e8, e10; the steps 6 -> 8, 8 -> 10, 6 -> 10 of dE_N7; T(B, e) = E(B, e) - E(B, 10) in IMSRG(2) and in N7 for e = 6, 8.
3. Tabulate |B4|-|B1| and |B5|-|B2| of the steps 6 -> 8 and 8 -> 10; B4-B1, B5-B2, B3-B5 in E(N7) and in dE_N7 at e6, e8, e10; the ratios T(B4)/T(B1) and T(B5)/T(B2) in IMSRG(2) and N7 at e6 and e8.
4. Check every run used: final ||eta|| < 1e-3 (sqrt of the squares of columns 8, 9, 10, counted from 0, of the last flow row), no "Mass != Tr(rho)" line, count of "BCH_Transform not converged" lines, EHF -94.5768920. Check from args.txt that the e8 and the e10 run of one basis differ only in emax_imsrg, scratch, intfile, flowfile.
5. If n7-Ca40sat-B3x10-e10-t4-E9 has no rc, write "running" in its cells. Do not extrapolate.

## Done when

T/data/ca_e10_cycle26.csv exists and RESULT.md holds the tables of steps 2 and 3 and pass or fail of step 4.

## Write

T/tools/cycle26_ca10.py, T/data/ca_e10_cycle26.csv, T/tasks/Q3-26-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and leave it out of the tables.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

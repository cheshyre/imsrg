# Task Q3-27-C: e_big 14 recipe test in N7 (q3-eb14)

Do this now: `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-eb14`.

Thread Q3, cycle 27, task 3 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting. Default splitting. The job q3-eb14 (63601150) is complete: all 18 runs have rc 0. BFx14 = frozen orbitals from Q5's 40Ca density (NAT_density_basis=transform); B3x14 = frozen MP2 orbitals at e_big 14. Reader functions to reuse: T/tools/cycle26_ca10.py and T/tools/cycle26_em.py.

## Steps

1. Write T/tools/cycle27_eb14.py; output T/data/eb14_cycle27.csv, one row per value with the run directory. Energy = last "Core Energy =" of out.txt.
2. 40Ca NNLOsat (4,9): for B3x14 and BFx14, E(I2), E(N7), dE_N7 at e6/e8/e10; steps 6->8, 8->10, 6->10 of dE_N7; T(B,e) = E(B,e) - E(B,10) in I2 and N7; BF - B3 in E(I2), E(N7), dE_N7 at each e; route miss(e) = dE_N7(B,e) - dE_N7(B,10) for e = 6, 8. Beside them, from T/data/ca_e10_cycle26.csv, the e_big 10 rows of B3x10 (e6, e8) and B5x10 (e6/8/10): give B3x14 - B3x10 and BFx14 - B5x10 in E(N7) and dE_N7 (different e_big: label as such).
3. 16O EM1.8/2.0, B3x14 at e6 and e8, (4,12) and (6,9): E(I2), E(N7), dE_N7, step e6 -> e8 of dE_N7 in each space, truncation step (4,12) -> (6,9) at e6 and e8. Partners at e_big 14 with the same settings: B5x14 and B4x14 in R/q3-l4 (i2-O16-B5x14-e{6,8}, n7-O16-B5x14-e{6,8}-t4-E12, -t6-E9) and B2, B1 as used in T/tools/cycle26_em.py or T/tools/cycle19_tables.py (find their run directories there, default splitting). Give B3x14 - B5x14 and B3x14 - B2 in E(N7) and dE_N7, and |step(B3x14)| - |step(B5x14)|, |step(B3x14)| - |step(B2)| of the e6 -> e8 step. Before comparing, diff args.txt of n7-O16-B3x14-e6-t4-E12 against its B5x14 partner and list every differing key.
4. Checks for all 18 runs: final ||eta|| < 1e-3 (sqrt of the squares of the three Eta columns of the last flow row; see the reader in cycle26_ca10.py), no "Mass != Tr(rho)" line, count of "BCH_Transform not converged" lines, EHF of each 40Ca run (equal between B3x14 and BFx14? Q5's run gives -95.5456413 at e_big 14).

## Done when

T/data/eb14_cycle27.csv exists and RESULT.md holds the tables of steps 2 and 3 and pass or fail of step 4.

## Write

T/tools/cycle27_eb14.py, T/data/eb14_cycle27.csv, T/tasks/Q3-27-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and leave it out of the tables.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

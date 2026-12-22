# Task Q3-27-B: NNLOsat at e_small 10: 40Ca B3 and 16O (4,12) in five bases

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle26_ca10.py.

Thread Q3, cycle 27, task 2 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Bases B1, B4, B2, B5, B3 (x10). Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting. Default splitting. The job q3-nnlo-e10 (63586990) is complete: all 20 runs have rc 0.

## Steps

1. Copy tools/cycle26_ca10.py to T/tools/cycle27_e10.py. Rerun the 40Ca part (now with B3 e10) into T/data/ca_e10_cycle27.csv. Report the B3 rows: E(I2), E(N7), dE_N7 at e6/e8/e10, steps 6->8, 8->10, 6->10, T(B3,e) in I2 and N7. The director read dE_N7(B3) = 3.792 / 3.691 / 3.646 at e6/e8/e10: say whether your numbers agree to 0.001 MeV.
2. Route test (40Ca, (4,9)), for every basis: miss(e) = [E_I2(B,10) + dE_N7(B,e)] - E_N7(B,10) for e = 6, 8. (This equals dE_N7(B,e) - dE_N7(B,10).)
3. 16O (4,12): add the same for 16O. Sources: R/q3-nnlo-e10/{i2-O16sat-B?x10-e10, n7-O16sat-B?x10-e10-t4-E12}; e4/e6/e8 from R/q3-nnlo-a ({i2-O16sat-B?x10-e{4,6,8}, n7-O16sat-B?x10-e{4,6,8}-t4-E12}; if a run name differs, look it up in T/data/nnlo_dE_cycle25.csv, default scheme rows). Write T/data/o16_e10_cycle27.csv. Tables as for 40Ca: E(I2), E(N7), dE_N7 at e4..e10; steps 4->6, 6->8, 8->10 of dE_N7; T(B,e) = E(B,e) - E(B,10) in I2 and N7; |B4|-|B1|, |B5|-|B2| of each step; B4-B1, B5-B2, B3-B5 in E(N7) and dE_N7 at each e; route miss for e = 6, 8.
4. Checks for every e10 run: final ||eta|| < 1e-3, no "Mass != Tr(rho)" line, count of "BCH_Transform not converged" lines, EHF (40Ca: -94.5768920; 16O: report the value, equal across the five bases within 1e-6?). From args.txt: the e8 and e10 run of one basis differ only in emax_imsrg, scratch, intfile, flowfile (and names).

## Done when

Both CSVs exist and RESULT.md holds the tables of steps 1 to 3 and pass or fail of step 4.

## Write

T/tools/cycle27_e10.py, T/data/ca_e10_cycle27.csv, T/data/o16_e10_cycle27.csv, T/tasks/Q3-27-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and leave it out of the tables.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

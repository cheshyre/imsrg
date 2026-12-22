# Task Q3-27-A: Final 16O NNLOsat table without Omega splitting, rule of cycle 18

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/nnlo_table.py cycle27`.

Thread Q3, cycle 27, task 1 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting. The job q3-nnlo-ns (63537298) is complete: all 24 runs have rc 0.

## Steps

1. Run the command above. It writes T/data/nnlo_runs_cycle27.csv, nnlo_dE_cycle27.csv, nnlo_steps_cycle27.csv. Confirm that wns-n7-O16sat-B5x10-e8-t4-E12 now appears with rc 0.
2. Table, (4,12), step of dE_N7 for e4 -> e6 and e6 -> e8, default / no splitting, for B1, B4, B2, B5 (and B3, default only). Also |B4| - |B1| and |B5| - |B2| (|step(B4)| - |step(B1)|) for both steps and both schemes.
3. Apply the rule of DECISIONS.md, cycle 18, to B5 against B2 and to B4 against B1, in both steps: "not separable from the scheme" if the size difference changes by more than 0.01 MeV between the schemes AND changes its sign; otherwise give the reading (faster / not faster, difference below 0.01 MeV = no difference). Show the numbers used.
4. Total energy: B4 - B1 and B5 - B2 in E(N7) at e4, e6, e8, both schemes. Steps of E(IMSRG(2)) e6 -> e8 for all four bases, both schemes.
5. Checks for wns-n7-O16sat-B5x10-e8-t4-E12 and wns-n7-O16sat-B2x10-e8-t4-E12: final ||eta|| < 1e-3, count of "BCH_Transform not converged" lines, no "Mass != Tr(rho)" line.

## Done when

The three CSVs exist and RESULT.md holds the tables of steps 2 to 4, the verdict lines of step 3, and pass or fail of step 5.

## Write

T/data/nnlo_*_cycle27.csv, T/tasks/Q3-27-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and still give its numbers, marked.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

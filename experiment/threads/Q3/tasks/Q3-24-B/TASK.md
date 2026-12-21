# Task Q3-24-B: Check the finished IMSRG(2) runs of the three jobs of cycle 23 and tabulate them

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-ca-nnlo3`.

Thread Q3, cycle 24, task 2 of 2 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
The jobs are running: use only runs whose file rc holds 0 for energies; for running runs only the header of out.txt and the flow rows. Energies in MeV.

## Steps

1. For every run with rc 0 in R/q3-ca-nnlo3 (wns-*-e6, wns-*-e8: IMSRG(2) without Omega splitting), R/q3-e4nn (i2-*, wns-i2-*: NN-only, emax 4), and R/q3-nnlo-e10 (i2-*): EHF, Core Energy, final ||eta|| = sqrt(eta1^2+eta2^2+eta3^2) of the last flow row against 1e-3, count of "Mass != Tr(rho)" and "BCH_Transform not converged" lines. Expected EHF for 40Ca: -94.5768920; 16O at e_big 10 must agree with the runs in R/q3-nnlo-a.
2. For the started N7 runs of the three jobs: the same EHF and trace-warning check, the current s, energy, ||eta||, and minutes per flow step.
3. Differences B4-B1, B5-B2, B3-B2 (B1-B2 for q3-e4nn) of E(IMSRG(2)): 40Ca without splitting at e6 and e8 beside the default values in T/data/total_ca_cycle23.csv and R/q3-ca-nnlo2; 40Ca and 16O at e10; NN-only emax 4 beside the NN+3N values in T/data/e4test_cycle23.csv.
4. For q3-e4nn: B1-B2 of the N7 energy at equal s from the .flow_Rank0 files, interpolated linearly in s, at s = 4, 6, 8, and the last s both runs have reached. Mark it as provisional.
5. Write all of it with a small script T/tools/cycle24_early.py into T/data/early_cycle24.csv (one row per run, with the run directory).

## Done when

T/data/early_cycle24.csv has one row for each run with rc 0 of the three sets, and RESULT.md states pass or fail of each check.

## Write

T/tools/cycle24_early.py, T/data/early_cycle24.csv, T/tasks/Q3-24-B/RESULT.md in the form of T/../../framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- EHF or the trace check fails: name the run in the first line of RESULT.md and stop. Cancel nothing.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

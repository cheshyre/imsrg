# Task Q3-25-A: Read the NN-only emax-4 runs (q3-e4nn) at equal s

Do this now: read T/tools/cycle24_early.py (functions scan, eta, interp) and T/data/e4test_cycle23.csv.

Thread Q3, cycle 25, task 1 of 4 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV, offsets in keV.

## Steps

1. Write T/tools/cycle25_e4nn.py. For the 12 runs in R/q3-e4nn (NN-only, emax 4): rc, EHF, last Core Energy (rc 0 only), last flow row (s, E, ||eta|| = sqrt(eta1^2+eta2^2+eta3^2)). n7-*-B2 and n7-*-B3 have rc 124 (cut by the time limit): for them only flow rows count, marked "not converged".
2. N7 offsets B0-B2, B1-B2, B3-B2 at equal s, linear interpolation in s of the flow energies: s = 4, 8, 12, 16, 20, and the last s common to each pair; with ||eta|| of both runs nearest to that s. Also the change of each offset over the last 2 units of s, and for B0 and B1 (finished) how far E moved from that common s to their end.
3. IMSRG(2) offsets of the same pairs, both schemes, from the finished i2 and wns-i2 runs; dE_N7 = E(N7) - E(IMSRG(2)) for B0 and B1 (default scheme).
4. Print beside them the NN+3N offsets of T/data/e4test_cycle23.csv (default and none). Compute the ratio |B1-B2|(NN-only, last common s) / |B1-B2|(NN+3N, N7, default).
5. Write all rows to T/data/e4nn_cycle25.csv with the run directory in each row.

## Done when

T/data/e4nn_cycle25.csv has the 12 runs and the offsets, and RESULT.md gives B1-B2 at the last common s, that s, both ||eta||, and the ratio.

## Write

T/tools/cycle25_e4nn.py, T/data/e4nn_cycle25.csv, T/tasks/Q3-25-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it. No verdict on the cause of the offset; only numbers.

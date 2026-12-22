# Task Q3-29-A: Add the finished 40Ca B3 (6,9) e6 run of q3-ca-69 to the 40Ca (6,9) table

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-ca-69`.

Thread Q3, cycle 29, task 1 of 3 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting. Job q3-ca-69 (63601149) is COMPLETED; in cycle 28 its run n7-Ca40sat-B3x10-e6-t6-E9 was still running and is marked unfinished in T/data/ca69_cycle28.csv. Its result is in T/tasks/Q3-28-B/RESULT.md (read it first).

## Steps

1. Run `python3 -I T/tools/cycle28_ca69.py` unchanged, but make it write T/data/ca69_cycle29.csv (copy the script to T/tools/cycle29_ca69.py and change only the output name). Keep T/data/ca69_cycle28.csv as it is.
2. Checks for R/q3-ca-69/n7-Ca40sat-B3x10-e6-t6-E9: rc 0, final ||eta|| < 1e-3, count of "BCH_Transform not converged", no "Mass != Tr(rho)" line, EHF -94.5768920.
3. B3 row: dE_N7 at (6,9) e6 and e8, step e6 -> e8, steps of E(IMSRG(2)) and E(N7) beside it; truncation step (4,9) -> (6,9) of dE_N7 at e6 and e8 (ratio to B2's step).
4. Repeat the table of step 2 of T/tasks/Q3-28-B/RESULT.md with the B3 row filled; state whether any other row changed (it must not).

## Done when

T/data/ca69_cycle29.csv has 14 q3-ca-69 runs marked finished = yes (check with grep), and RESULT.md holds the B3 row and pass/fail of step 2.

## Write

T/tools/cycle29_ca69.py, T/data/ca69_cycle29.csv, T/tasks/Q3-29-A/RESULT.md (form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md). Nothing else. Do not commit.

## If something is off

- The run has no rc 0 or fails a check: say so in the first line of RESULT.md, still give its last numbers, marked.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

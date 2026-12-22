# Task Q3-28-A: 40Ca NNLOsat without Omega splitting at (4,9), and (4,12) at e_small 8, from q3-ca-nnlo3

Do this now: copy /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle25_ca.py to T/tools/cycle28_ca.py and read it.

Thread Q3, cycle 28, task 1 of 4 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting; energies are the last "Core Energy" line of out.txt, as in T/tools/cycle25_ca.py. Only runs with rc 0 count; a run without rc 0 is listed as unfinished with its last flow row (s, E). The job q3-ca-nnlo3 (63586761) is complete: all 26 runs rc 0. Unsplit runs are R/q3-ca-nnlo3/wns-Ca40sat-<B>x10-e<6|8> (IMSRG(2)) and wns-Ca40sat-<B>x10-e<6|8>-t4-E9 (N7). Unsplit B3 is in R/q3-ca-69/wns-Ca40sat-B3x10-e<6|8>[-t4-E9]. Default-splitting (4,9) and IMSRG(2) partners are in R/q3-ca-nnlo2; default (4,12) N7 in R/q3-ca-nnlo3/n7-Ca40sat-<B>x10-e<6|8>-t4-E12.

## Steps

1. Extend T/tools/cycle28_ca.py so it also reads the unsplit runs and the B3 unsplit runs of q3-ca-69; run it with python3 -I; it writes T/data/ca_cycle28.csv (one row per run: run dir, space, basis, e_small, scheme, E, dE_N7, s, eta, bch, mass lines, EHF).
2. Table (4,9): dE_N7 at e6, e8 and the step e6 -> e8, default and no splitting, for B1, B4, B2, B5, B3. Also |step(B4)| - |step(B1)| and |step(B5)| - |step(B2)| in both schemes; steps of E(IMSRG(2)) and E(N7) e6 -> e8 beside them.
3. Rule of DECISIONS.md, cycle 18 (fixed for 40Ca in cycle 24): a comparison is "not separable from the scheme" if the size difference changes by more than 0.01 MeV between the schemes AND changes its sign; otherwise give the reading (faster / not faster; |difference| below 0.01 MeV = no difference). One verdict line each for B4 against B1 and B5 against B2, with the numbers.
4. Table (4,12), default: dE_N7 at e6, e8, step e6 -> e8 for the five bases; size differences as in step 2; B4 - B1 and B5 - B2 in E(N7) at e6 and e8.
5. Checks for every N7 run used: final ||eta|| < 1e-3 (as computed in T/tools/cycle25_ca.py), count of "BCH_Transform not converged" lines, no "Mass != Tr(rho)" line; EHF must be -94.5768920 in every run.

## Done when

T/data/ca_cycle28.csv exists with 46 rows or more, and RESULT.md holds the tables of steps 2 and 4, the two verdict lines of step 3, and pass/fail of step 5.

## Write

T/tools/cycle28_ca.py, T/data/ca_cycle28.csv, T/tasks/Q3-28-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and still give its numbers, marked.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

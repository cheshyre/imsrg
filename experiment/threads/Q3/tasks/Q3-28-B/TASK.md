# Task Q3-28-B: 40Ca NNLOsat at (6,9), e_small 6 and 8, five bases, from q3-ca-69

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-ca-69`.

Thread Q3, cycle 28, task 2 of 4 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting; energies are the last "Core Energy" line of out.txt, as in T/tools/cycle25_ca.py. Only runs with rc 0 count; a run without rc 0 is listed as unfinished with its last flow row (s, E). The job q3-ca-69 (63601149) is running; at 03:10Z 13 of 14 runs had rc 0 and n7-Ca40sat-B3x10-e6-t6-E9 was running (limit about 2026-12-22T10:22Z). N7 (6,9) runs: R/q3-ca-69/n7-Ca40sat-<B>x10-e<6|8>-t6-E9. IMSRG(2) partners (default splitting) and the (4,9) N7 runs: R/q3-ca-nnlo2/i2-Ca40sat-<B>x10-e<6|8> and n7-Ca40sat-<B>x10-e<6|8>-t4-E9. Default splitting only in this card.

## Steps

1. Write T/tools/cycle28_ca69.py (start from a copy of T/tools/cycle25_ca.py); run it with python3 -I; it writes T/data/ca69_cycle28.csv (one row per run: run dir, space, basis, e_small, E, dE_N7, s, eta, bch, mass lines, EHF, finished yes/no). For B3 e6 (6,9), if still running, give its last flow row and mark it unfinished; do not use it in a verdict.
2. Table (6,9): dE_N7 at e6, e8 and the step e6 -> e8 for B1, B4, B2, B5, B3; |step(B4)| - |step(B1)| and |step(B5)| - |step(B2)|; steps of E(IMSRG(2)) and E(N7) beside them.
3. Truncation step (4,9) -> (6,9) of dE_N7 at e6 and at e8 for each basis, and the ratio B4/B1 and B5/B2 of these steps.
4. B4 - B1 and B5 - B2 in E(N7) at (6,9), e6 and e8, beside the same differences at (4,9).
5. Checks for every N7 run used: final ||eta|| < 1e-3 (as computed in T/tools/cycle25_ca.py), count of "BCH_Transform not converged" lines, no "Mass != Tr(rho)" line; EHF must be -94.5768920 in every run.

## Done when

T/data/ca69_cycle28.csv exists and RESULT.md holds the tables of steps 2 to 4 and pass/fail of step 5.

## Write

T/tools/cycle28_ca69.py, T/data/ca69_cycle28.csv, T/tasks/Q3-28-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and still give its numbers, marked.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

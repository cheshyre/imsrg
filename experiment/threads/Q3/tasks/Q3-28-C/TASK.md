# Task Q3-28-C: 16O NNLOsat (8,9) at e_small 8 against (6,9) at e_small 6, from q3-nnlo-89

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-nnlo-89`.

Thread Q3, cycle 28, task 3 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting; energies are the last "Core Energy" line of out.txt, as in T/tools/cycle25_ca.py. Only runs with rc 0 count; a run without rc 0 is listed as unfinished with its last flow row (s, E). The job q3-nnlo-89 (63601148) is complete, 4 of 4 rc 0: R/q3-nnlo-89/n7-O16sat-<B>x10-e8-t8-E9 for B1, B4, B3, B5 (no B2, by decision). Partners, all default splitting, e_big 10: IMSRG(2) R/q3-nnlo-a/i2-O16sat-<B>x10-e<6|8>; N7 (6,9) e6 R/q3-nnlo-a/n7-O16sat-<B>x10-e6-t6-E9; N7 (6,9) e8 R/q3-nnlo-b/n7-O16sat-<B>x10-e8-t6-E9.

## Steps

1. Write T/tools/cycle28_89.py (from a copy of T/tools/cycle25_ca.py with the paths changed); run it with python3 -I; it writes T/data/nnlo89_cycle28.csv, one row per N7 and IMSRG(2) run used (run dir, basis, e_small, space, E, dE_N7, s, eta, bch, mass lines).
2. Main number, per basis B1, B4, B3, B5 (and B2 where it exists): D = dE_N7(8,9; e8) - dE_N7(6,9; e6). Rule of DECISIONS.md, cycle 26: dE_N7 counts as flat with a growing three-body space if |D| < 0.3 MeV in B3. Give the verdict line for B3.
3. Also per basis: step in e_small at fixed (6,9), dE_N7(6,9; e8) - dE_N7(6,9; e6), and step in emax_3body at e8, dE_N7(8,9; e8) - dE_N7(6,9; e8). |D(B4)| - |D(B1)| and |D(B5)| - |D(B3)|, marked "B5 against B3, not the charter pair".
4. E(N7) at (8,9) e8 for each basis; B4 - B1 and B5 - B3.
5. Checks for every N7 run used: final ||eta|| < 1e-3 (as computed in T/tools/cycle25_ca.py), count of "BCH_Transform not converged" lines, no "Mass != Tr(rho)" line. Wall time per flow step of the four (8,9) runs (wall_s / number of steps).

## Done when

T/data/nnlo89_cycle28.csv exists and RESULT.md holds the tables of steps 2 to 4, the verdict line of step 2, and pass/fail of step 5.

## Write

T/tools/cycle28_89.py, T/data/nnlo89_cycle28.csv, T/tasks/Q3-28-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and still give its numbers, marked.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

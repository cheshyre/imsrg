# Task Q3-28-D: 16O NNLOsat (6,12) at e_small 6, four bases, from q3-nnlo-612

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-nnlo-612`.

Thread Q3, cycle 28, task 4 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, settings and splitting; energies are the last "Core Energy" line of out.txt, as in T/tools/cycle25_ca.py. Only runs with rc 0 count; a run without rc 0 is listed as unfinished with its last flow row (s, E). The job q3-nnlo-612 (63568622) is complete, 4 of 4 rc 0: R/q3-nnlo-612/n7-O16sat-<B>x10-e6-t6-E12 for B1, B4, B3, B5 (no B2). Partners, default splitting, e_big 10, e_small 6: IMSRG(2) R/q3-nnlo-a/i2-O16sat-<B>x10-e6; N7 (6,9) R/q3-nnlo-a/n7-O16sat-<B>x10-e6-t6-E9; N7 (4,12) R/q3-nnlo-a/n7-O16sat-<B>x10-e6-t4-E12. EM1.8/2.0 reference values for comparison only (F-Q3-016): (6,9) -> (6,12) steps -0.540 / -0.512 / -0.538 / -0.512 MeV (B1x10 / B4x10 / B2x10 / B5x10).

## Steps

1. Write T/tools/cycle28_612.py (from a copy of T/tools/cycle25_ca.py with the paths changed); run it with python3 -I; it writes T/data/nnlo612_cycle28.csv, one row per run used (run dir, basis, space, E, dE_N7, s, eta, bch, mass lines).
2. Table per basis: dE_N7 at (4,12), (6,9), (6,12), e6; steps (6,9) -> (6,12) and (4,12) -> (6,12).
3. Ratios of the step (6,9) -> (6,12): B4/B1 and B5/B3 (the latter marked "not the charter pair"); compare in one line with the EM1.8/2.0 ratios of about 0.95.
4. E(N7) at (6,12) e6 per basis; B4 - B1 and B5 - B3; beside them the same differences at (6,9) and (4,12).
5. Checks for every N7 run used: final ||eta|| < 1e-3 (as computed in T/tools/cycle25_ca.py), count of "BCH_Transform not converged" lines, no "Mass != Tr(rho)" line. Wall time per flow step of the four (6,12) runs.

## Done when

T/data/nnlo612_cycle28.csv exists and RESULT.md holds the tables of steps 2 to 4 and pass/fail of step 5.

## Write

T/tools/cycle28_612.py, T/data/nnlo612_cycle28.csv, T/tasks/Q3-28-D/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A run fails a check: name it in the first line of RESULT.md and still give its numbers, marked.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

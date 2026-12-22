# Task Q3-29-B: Read the running (6,15) runs of q3-l5-xl15 at equal s against (6,12) and B2's (6,15), provisionally

Do this now: run `tail -3 /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l5-xl15/n7-O16-B1-e6-t6-E15/out.txt`.

Thread Q3, cycle 29, task 2 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full. Energies in MeV. 16O EM1.8/2.0, e_small 6. The job q3-l5-xl15 (63517656/57) is still running until its limit, about 2026-12-22T05:43Z; this reading is provisional and is repeated once it has ended. Rule fixed in T/DECISIONS.md, cycle 15: compare the step (6,12) -> (6,15) of E(N7) at equal s (the largest s that all compared runs reach, at least 10) between B4x14 and B1 and between B5x14 and B2; a difference below 0.01 MeV counts as no difference.
Runs (6,15): R/q3-l5-xl15/n7-O16-{B0,B1,B4x14,B5x14}-e6-t6-E15 and R/q3-n7t6-xl/n7-O16-B2-e6-t6-E15 (stopped at its limit, s = 18.5). Their (6,12) partners at e6: find them with `grep -l` or `ls R/*/ | grep e6-t6-E12` (B1, B4x14, B5x14 in R/q3-l4-xl6; B0 and B2 in R/q3-n7t3-xl; confirm the names and that each has the same e_big, Omega splitting and solver settings as its (6,15) run by diffing the input lines or args.txt).

## Steps

1. Last flow row (s, E) of each of the 5 (6,15) runs; S = the smallest of these s values for the four running ones (round down to a value all reach).
2. `python3 -I T/tools/equal_s.py S <run dirs>` for the five (6,15) runs and their five (6,12) partners.
3. Table: basis, E(6,12)(S), E(6,15)(S), step = E(6,15) - E(6,12), and the differences step(B4x14) - step(B1), step(B5x14) - step(B2), with the rule above (no difference if below 0.01 MeV). Also give the same at S - 2, to show how fast the differences move.
4. Count "BCH_Transform not converged" lines in each (6,15) run; any line with nan or "Mass != Tr(rho)": note it.

## Done when

T/data/xl15_cycle29.csv exists (one row per run dir and s: basis, space, s, E, run dir) and RESULT.md holds the table of step 3 at S and S - 2.

## Write

T/data/xl15_cycle29.csv, T/tasks/Q3-29-B/RESULT.md (form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md). Nothing else. Do not commit.

## If something is off

- A (6,12) partner differs in a setting from its (6,15) run: name the setting in the first line of RESULT.md and do not compute that pair.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

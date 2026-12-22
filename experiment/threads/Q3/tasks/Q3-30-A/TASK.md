# Task Q3-30-A: Read the finished (cut at limit) (6,15) runs of q3-l5-xl15 at the largest common s against (6,12) and B2's (6,15)

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-29-B/RESULT.md (the provisional reading of last cycle; repeat it with the final rows).

Thread Q3, cycle 30, task 1 of 1 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.

T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full. Energies in MeV. 16O EM1.8/2.0, e_small 6. q3-l5-xl15 (63517656/57) ended at its 48 h limit, all 4 runs rc 124; they are read at equal s and marked as not converged. Rule (T/DECISIONS.md, cycle 15): compare the step (6,12) -> (6,15) of E(N7) at equal s between B4x14 and B1 and between B5x14 and B2; a difference below 0.01 MeV counts as no difference.
Runs: R/q3-l5-xl15/n7-O16-{B0,B1,B4x14,B5x14}-e6-t6-E15, R/q3-n7t6-xl/n7-O16-B2-e6-t6-E15; (6,12) partners: B1, B4x14, B5x14 in R/q3-l4-xl6, B0 and B2 in R/q3-n7t3-xl (settings were confirmed equal in Q3-29-B; do not repeat that check).

## Steps

1. Last flow row (s, E) of each (6,15) run. S = the largest s at which B1, B4x14, B5x14 and B2 all have a grid point within 0.1 of each other (expected about 13.4; equal_s.py takes the last row with s <= S + 0.1). S0 = the same for B0 alone (expected about 11.9).
2. `python3 -I T/tools/equal_s.py <S> <run dirs>` for the four (6,15) runs B1, B4x14, B5x14, B2 and their (6,12) partners; repeat at S - 2. B0 and its partner at S0.
3. Table as in Q3-29-B: basis, actual s of each row, E(6,12), E(6,15), step, and step(B4x14) - step(B1), step(B5x14) - step(B2) at S and S - 2, with the rule. Also the last column of the flow row (the norm of the generator or eta, whichever the 5th column is) at the last row of each (6,15) run.
4. Count "BCH_Transform not converged", "nan", "Mass != Tr(rho)" lines in each (6,15) out.txt.

## Done when

T/data/xl15_cycle30.csv exists (one row per run dir and s: basis, space, s, E, run dir) and T/tasks/Q3-30-A/RESULT.md holds the table of step 3 at S and S - 2, its first line giving both differences at S.

## Write

T/data/xl15_cycle30.csv and T/tasks/Q3-30-A/RESULT.md (form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md). Nothing else. Do not commit.

## If something is off

- A run's last row is below s = 10: report it, do not compute that pair.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

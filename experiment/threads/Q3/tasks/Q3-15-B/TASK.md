# Task Q3-15-B: Tabulate the steps of dE_N7 for the matched pairs at e_big 8, 10, and 14

Do this now: open T/data/n7_correction_cycle15.csv.

Thread Q3, cycle 15, task 2 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/cycle15_steps.py (standard library, Python 3.6). Input: T/data/n7_correction_cycle15.csv, only run ids that start with `n7-`. Output: T/data/steps_cycle15.csv, columns basis, e_big, kind, from, to, e_small, dE_from, dE_to, step (MeV, 4 decimals). Basis families: e_big 8 = B1x8, B4x8, B2x8, B5x8; e_big 10 = B1x10, B4x10, B2x10, B5x10; e_big 14 = B1, B4x14, B2, B5x14. Kind `e_small`: e4 -> e6 and e6 -> e8 (and e8 -> e10) at fixed (4,9), (4,12), (6,9). Kind `truncation`: (4,9) -> (4,12) and (4,9) -> (6,9) at fixed e_small 6 and 8. Leave out steps without both values.
2. Also write T/data/steps_pairs_cycle15.csv: for each step with both partners, |step(B4)| - |step(B1)| and |step(B5)| - |step(B2)|. A negative number means that the density basis changes less.
3. The (6,12) runs in R/q3-l3p5-m (B1x10, B2x10, B4x10, B5x10; e_small 6) are still running. The flow table in out.txt has the columns step, s, E. For each run take the last row with s <= 15.1, and write basis, s, E, E - E(IMSRG(2)) (partner energies as in the CSV of step 1) and the difference to the (4,12) and (6,9) values to T/data/prov_6_12_x10_cycle15.csv. Mark every row `unconverged`.
4. Estimate the missing tail. In the four finished runs R/q3-l3p4-m/n7-O16-{B1x10,B2x10,B4x10,B5x10}-e6-t6-E9 and in R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12, compute E(s) - E(last row) at the row closest to each s of step 3. Report the largest value and the largest difference between bases.
5. Check three values of the CSV of step 1 against the `Core Energy` lines of both runs (N7 and IMSRG(2) partner) in out.txt: B4x14 e8 (4,12), B5x10 e8 (6,9), B1 e8 (6,9).

## Done when

the script runs without an error, the two step files have no empty step, and RESULT.md shows the pair table and the provisional (6,12) table.

## Write

T/tools/cycle15_steps.py, the three CSV files named above, and T/tasks/Q3-15-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

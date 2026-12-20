# Task Q3-15-C: Measure the error of the n(1-n) three-body cut against stored elements

Do this now: run `grep -h THREEBODY_STORAGE R/q3-cut1/*/out.txt`.

Thread Q3, cycle 15, task 3 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/cycle15_cut.py (standard library, Python 3.6). For each finished run (rc 0 and a `Core Energy` line) in R/q3-cut1, R/q3-cut2, and R/q3-l4-xl6/c1e-8-n7-O16-B2-e6-t6-E12, read the final energy and the `elements=` of its THREEBODY_STORAGE lines. If a run prints more than one such line with different counts, report all and use the line of the three-body operator that is stored with the cut.
2. Compute error = E(cut) - E(uncut) and write T/data/cut_error_cycle15.csv (run, basis, e_big, emax_3body_imsrg, e3max_imsrg, eps, elements, E_cut, E_uncut, error, note). Uncut partners, read from their out.txt: (4,12) e_big 8: R/q3-l3p2-m/n7-O16-<basis>-e6-t4-E12; (4,8) controls c0-*: R/q3-l3p-s/n7-O16-<basis>-e6-t4-E8; (6,12) e_big 14, B2: R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12; (6,12) e_big 10: R/q3-l3p5-m/n7-O16-<basis>-e6-t6-E12 is still running, so use the last flow row (third column, energy) and write `uncut partner unconverged, s=<s>` in the note.
3. Controls: c0-* must agree with the uncut partners within 1e-5 MeV. The elements at (4,12) must equal T/data/cut_counts_cycle11.csv.
4. At (4,12), compare the bases at equal stored elements: for B4x8 against B1x8 and B5x8 against B2x8, interpolate the error of the MP2 basis to each element count of the density basis, once with log(error) against log(elements) and once linear in both. No extrapolation. Print error(density basis) / error(MP2 basis) for both interpolations.
5. State in RESULT.md whether any eps has |error| <= 0.01 MeV in all four bases at (4,12) (limit fixed before the runs), and whether the sign of the comparison in step 4 depends on the interpolation or on the element count.

## Done when

the script runs without an error, the CSV has one row per finished cut run, and RESULT.md gives the two controls as passed or failed.

## Write

T/tools/cycle15_cut.py, T/data/cut_error_cycle15.csv, and T/tasks/Q3-15-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

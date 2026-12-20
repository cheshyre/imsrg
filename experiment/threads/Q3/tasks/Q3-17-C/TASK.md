# Task Q3-17-C: Tabulate the error of the n(1-n) three-body cut against stored elements, with finished (6,12) partners

Do this now: open T/findings/F-Q3-015.md and T/tools/cycle15_cut.py.

Thread Q3, cycle 17, task 3 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Collect from out.txt (Core Energy line and the THREEBODY_STORAGE element count; cycle15_cut.py shows how) for 16O EM1.8/2.0, e_small 6: (a) (4,12) at e_big 8, the cut runs in R/q3-cut1 at eps 1e-6, 1e-7, 1e-8 and their uncut partners (named in the script); (b) (6,12) at e_big 10, the cut runs in R/q3-cut2 at eps 1e-7, 1e-8 and the now finished uncut partners in R/q3-l3p5-m. Four bases each: B1, B2, B4, B5.
2. Write T/data/cut_error_cycle17.csv: space, e_big, basis, eps, elements, elements of the uncut space, E_cut, E_uncut, error = E_cut - E_uncut, both run directories. Uncut elements: from out.txt of the uncut run if printed, else from a control run with the cut switched off, else write "not found".
3. Compare at equal stored elements, for the pairs B4/B1 and B5/B2 in each space. Interpolate the MP2-basis error to the element count of each density-basis point, inside the measured range only, in two ways: linear in (log elements, log error), and linear in (elements, error). Compare also the other way round: the density-basis error interpolated to the element count of each MP2-basis point. Write the ratios error(density basis)/error(MP2 basis) to T/data/cut_ratio_cycle17.csv with the method, and mark the cases where the two methods disagree about which basis is better. In (a), include the uncut end (error 0 at all elements) for the linear method only, and mark these rows.

## Done when

cut_error_cycle17.csv has 20 rows (12 + 8), the eight errors of (4,12) at eps 1e-6 and 1e-8 equal those in F-Q3-015 to 0.001 MeV, and RESULT.md shows both tables.

## Write

T/tools/cycle17_cut.py, the two CSV files, and T/tasks/Q3-17-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

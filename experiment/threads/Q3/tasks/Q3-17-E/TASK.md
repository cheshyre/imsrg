# Task Q3-17-E: Submit cut runs in B4 and B5 that store as many elements as the B1/B2 cut runs

Do this now: open T/tools/cutcount.py and T/runsets/q3-cut1.runs.

Thread Q3, cycle 17, task 5 of 5 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 17 (2 h + 15 h, cpu-4x32).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Check the counter: T/tools/cutcount.py on the out.txt of R/q3-cut1/c1e-7-n7-O16-B4x8-e6-t4-E12 with `4 12 1e-7` must give 13383491 elements, and on R/q3-l3p5-m/n7-O16-B4x10-e6-t6-E12 with `6 12 1e-8` 147209230 within 0.1% (that number is the measured storage; the counter gives 147264844, and this passes).
2. Find, by bisection in log(eps), the eps (3 significant digits) at which the element count of B4x8 at (4,12) is closest to 8885687 and to 23233564, and the count of B4x10 at (6,12) is closest to 17530526 and to 100530270. Do the same for B5x8 and B5x10; if their tables give the same counts, use the same eps. Counts move in jumps; report the relative mismatch. Run the counter under `timeout 600`, and at most 12 counts per target.
3. Write T/runsets/q3-cut3-s.runs: 4 lines, the B4x8 and B5x8 `c1e-7-...-e6-t4-E12` lines of T/runsets/q3-cut1.runs with threebody_cut_eps replaced, ids `cm1-n7-O16-<basis>-e6-t4-E12` (target 8885687) and `cm2-...` (target 23233564). Write T/runsets/q3-cut3-l.runs in the same way from the B4x10 and B5x10 `c1e-7-...-e6-t6-E12` lines of T/runsets/q3-cut2.runs, without their wrapper column: `cm1-...` (17530526), `cm2-...` (100530270). Check that each new line differs from its source only in the id and eps.
4. If every mismatch is below 5%: `export OMP_STACKSIZE=1G`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-cut3-s --layout cpu-4x32 --build T/tools/imsrg_stack_d2.sh --runs T/runsets/q3-cut3-s.runs --time 02:00:00` and the same for q3-cut3-l with --time 15:00:00.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-cut3-s and q3-cut3-l, one job each with 4 runs.

## Write

T/data/cut_match_cycle17.csv (space, basis, target, eps, elements, mismatch), the two run files, the run directories made by nat.py, and T/tasks/Q3-17-E/RESULT.md (with job ids) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check of step 1 fails -> submit nothing.
- A mismatch of 5% or more -> leave that set out, submit the other.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

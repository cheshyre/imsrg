# Task Q3-15-A: Submit IMSRG(3)-N7 at (6,15), e_small 6, in B0, B1, B4x14, B5x14

Do this now: open T/runsets/q3-l4-xl6.runs.

Thread Q3, cycle 15, task 1 of 4 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 96 (2 jobs, cpu-2x64, 48:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/runsets/q3-l5-xl15.runs with 4 lines `<run_id> <imsrg++ arguments>` (no wrapper column), in this order: n7-O16-B1-e6-t6-E15, n7-O16-B4x14-e6-t6-E15, n7-O16-B5x14-e6-t6-E15, n7-O16-B0-e6-t6-E15. The first three are the lines of the same basis in T/runsets/q3-l4-xl6.runs without the wrapper column and with e3max_imsrg=15. The B0 line is the B1 line with `basis=HF emax=6` instead of `basis=NAT emax=14 emax_imsrg=6`.
2. Check with a script: (a) the B1 line plus `use_HF_reference_in_NAT=true` equals, as a set of words, the line of T/runsets/q3-n7t6-xl.runs (B2, (6,15)) apart from the run id; (b) B4x14 and B5x14 hold NAT_density_file, NAT_density_transform, and NAT_density_emax=12, and B0 and B1 do not; (c) both files named there exist.
3. Run `export OMP_STACKSIZE=1G`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l5-xl15 --layout cpu-2x64 --build T/tools/imsrg_stack_d1c.sh --runs T/runsets/q3-l5-xl15.runs --time 48:00:00`.
4. Read the generated job scripts in R/q3-l5-xl15: 2 jobs with 2 runs each, OMP_NUM_THREADS=64, and the binary is the d1c wrapper.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 2 new jobs q3-l5-xl15, and the checks of step 2 pass.

## Write

T/runsets/q3-l5-xl15.runs, the run directories made by nat.py, and T/tasks/Q3-15-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

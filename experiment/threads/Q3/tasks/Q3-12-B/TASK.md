# Task Q3-12-B: Submit the (6,12) runs with the three-body cut at e_big 10 as one job

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p5-m.runs. Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3; write it out in full in every file and command.

Thread Q3, cycle 12, task 2 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 36 (1 CPU node, 36 h).

Background: q3-l3p5-m holds the uncut (6,12) runs at e_big 10 (queued). These runs repeat them with the n(1-n) three-body cut, so the error of the cut is measured at (6,12). T/tools/chain.py (tested) packs an ordered run list into one node with 4 slots; its run line is `<run_id> <wrapper> <imsrg++ arguments>`.

## Steps

1. Write T/runsets/q3-cut2.runs, 8 lines. Lines 1-4: the 4 lines of q3-l3p5-m.runs (B1x10, B2x10, B4x10, B5x10), id prefixed with `c1e-7-`, the wrapper T/tools/imsrg_stack_d2.sh inserted after the id, ` threebody_cut=occnat threebody_cut_eps=1e-7 threebody_cut_write=kept.txt` appended. Change nothing else.
2. Lines 5-8: the same with 1e-8 in the id and in threebody_cut_eps.
3. Check: 8 lines, distinct ids; every line has emax=10 emax_imsrg=6 emax_3body_imsrg=6 e3max_imsrg=12 eta_criterion=1e-3 ds_0=0.01; NAT_density_file in the 4 lines of B4x10 and B5x10 only.
4. `mkdir /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut2`, then `python3 T/tools/chain.py T/runsets/q3-cut2.runs /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut2 36:00:00`.
5. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-cut2 --time 36:00:00 /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut2/chain.sh`

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` shows 1 new job nat-Q3-q3-cut2, and `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-cut2` lists 8 runs, none finished.

## Write

T/runsets/q3-cut2.runs, the run directory, and T/tasks/Q3-12-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md, with the job id. Nothing else. Do not commit.

## If something is off

- nat.py refuses -> record its reason and stop.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-11-A: Submit the calibration runs of the n(1-n) three-body cut at e_big 8

Do this now: open $T/runsets/q3-l3p2-m.runs, with T=/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3.

Thread Q3, cycle 11, task 1 of 1 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 11 (4 nodes, cpu-4x32, 02:45:00).

Background: build c63d4c3 stores only three-body states with prod n(1-n) >= eps (`/pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md`). The uncut energies of the same spaces are known, so these runs measure the error of the cut in four bases.

## Steps

1. Write T/runsets/q3-cut1.runs (one line per run: id, then arguments; 16 lines). Lines 1-12: for each eps in 1e-6, 1e-7, 1e-8 and each basis B in B1x8, B2x8, B4x8, B5x8, take the line `n7-O16-<B>-e6-t4-E12` of T/runsets/q3-l3p2-m.runs, set the id to `c<eps>-n7-O16-<B>-e6-t4-E12` (example c1e-7-n7-O16-B2x8-e6-t4-E12), and append ` threebody_cut=occnat threebody_cut_eps=<eps> threebody_cut_write=kept.txt`. Change nothing else.
2. Lines 13-14: for B2x8 and B5x8, the same arguments as uncut line `n7-O16-<B>-e6-t4-E12` but e3max_imsrg=8 and no threebody_cut, id `c0-n7-O16-<B>-e6-t4-E8` (control of the new build).
3. Lines 15-16: for B2x8 and B5x8, the line `n7-O16-<B>-e6-t6-E9` of T/runsets/q3-l3p2-l.runs, id `c1e-7-n7-O16-<B>-e6-t6-E9`, with the cut arguments of step 1 and eps 1e-7.
4. Check the file: 16 lines, 16 different ids, 14 lines with threebody_cut=occnat, all with eta_criterion=1e-3 ds_0=0.01 emax=8 emax_imsrg=6, 8 lines with NAT_density_file (B4x8: 3, B5x8: 5).
5. Submit: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --build $T/tools/imsrg_stack_d2.sh --runs $T/runsets/q3-cut1.runs --name q3-cut1 --layout cpu-4x32 --time 02:45:00`

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-cut1` lists 16 runs, and `nat.py jobs --thread Q3` shows 4 new jobs.

## Write

T/runsets/q3-cut1.runs and T/tasks/Q3-11-A/RESULT.md, in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md, with the job ids. Nothing else. Do not commit.

## If something is off

- nat.py refuses -> record its reason in RESULT.md and stop.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

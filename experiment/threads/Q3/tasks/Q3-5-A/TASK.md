# Task Q3-5-A: Submit the N7 tier-4 run sets q3-n7t4-m, q3-n7t4-l and q3-n7t4-xl (e_small 10 at (4,10)/(4,12)/(6,9), e_small 8 at (6,12), B0 and B2).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t4-m.runs`.

Thread Q3, cycle 5, task 1 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 118 (q3-n7t4-m: 1 node cpu-4x32, 10:00:00; q3-n7t4-l: 2 nodes cpu-1x128, 14:00:00; q3-n7t4-xl: 2 nodes cpu-1x128, 40:00:00).

## Steps

1. Check the run files: `wc -l /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t4-{m,l,xl}.runs` gives 4, 2, 2; every line contains `IMSRG3=true imsrg3_n7=true`, `scratch=AUTO` and `eta_criterion=1e-3 ds_0=0.01`; no run id already exists under /pscratch/sd/h/heinzm/nat-study/runs/Q3/ with rc 0.
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t4-m --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t4-m.runs --time 10:00:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t4-l --layout cpu-1x128 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t4-l.runs --time 14:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t4-xl --layout cpu-1x128 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t4-xl.runs --time 40:00:00`
5. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states in RESULT.md.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 5 new jobs (q3-n7t4-m-000, q3-n7t4-l-000..001, q3-n7t4-xl-000..001), pending or running, and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7t4-{m,l,xl}/*/args.txt | wc -l` gives 8.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-5-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-5-A/` (run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

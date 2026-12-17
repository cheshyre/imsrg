# Task Q3-4-A: Submit the N7 tier-3 run sets q3-n7t3-m, q3-n7t3-l and q3-n7t3-xl (e3max_imsrg 12 and emax_3body_imsrg 6 in B0 and B2).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-m.runs`.

Thread Q3, cycle 4, task 1 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 89 (q3-n7t3-m: 1 node cpu-4x32, 11:00:00; q3-n7t3-l: 3 nodes cpu-1x128, 10:00:00; q3-n7t3-xl: 2 nodes cpu-1x128, 24:00:00).

## Steps

1. Check the run files: `wc -l /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-{m,l,xl}.runs` gives 4, 3, 2; every line contains `IMSRG3=true imsrg3_n7=true`, `scratch=AUTO` and `eta_criterion=1e-3 ds_0=0.01`; no run id already exists under /pscratch/sd/h/heinzm/nat-study/runs/Q3/ with rc 0.
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t3-m --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-m.runs --time 11:00:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t3-l --layout cpu-1x128 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-l.runs --time 10:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t3-xl --layout cpu-1x128 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-xl.runs --time 24:00:00`
5. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states in RESULT.md.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 6 new jobs (q3-n7t3-m-000, q3-n7t3-l-000..002, q3-n7t3-xl-000..001), pending or running, and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7t3-{m,l,xl}/*/args.txt | wc -l` gives 9.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-4-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-4-A/` (run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

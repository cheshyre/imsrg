# Task Q3-1-B: Submit the IMSRG(3)-N7 cost-map run sets q3-n7c-s, q3-n7c-l, and q3-n7c-nat.

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7c-s.runs`.

Thread Q3, cycle 1, task 2 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 40 (q3-n7c-s: 2 nodes cpu-4x32, 08:00:00; q3-n7c-l: 2 nodes cpu-1x128, 08:00:00; q3-n7c-nat: 2 nodes cpu-2x64, 04:00:00).

## Steps

1. Check the three run files: 8, 2, 4 lines; every line has `IMSRG3=true imsrg3_n7=true`, `scratch=AUTO`, `emax_3body_imsrg=`, `e3max_imsrg=`, `eta_criterion=1e-3 ds_0=0.01`. No line may lack `imsrg3_n7=true` (the full IMSRG(3) is forbidden).
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7c-s --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7c-s.runs --time 08:00:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7c-l --layout cpu-1x128 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7c-l.runs --time 08:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7c-nat --layout cpu-2x64 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7c-nat.runs --time 04:00:00`
5. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` and record job ids and states; check one generated `args.txt` has `scratch=` pointing to its own `scr` directory.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 6 jobs named q3-n7c-s-000..001, q3-n7c-l-000..001, q3-n7c-nat-000..001 (pending or running), and 14 `args.txt` files exist under `/pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7c-*/`.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-B/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-B/`.

## If something is off

- nat.py refuses (for example budget) → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

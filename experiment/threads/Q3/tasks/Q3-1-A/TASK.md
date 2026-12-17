# Task Q3-1-A: Submit the IMSRG(2)+perturbative-triples run sets q3-tri-b0 and q3-tri-nat.

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-b0.runs`.

Thread Q3, cycle 1, task 1 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 15 (q3-tri-b0: 1 node cpu-8x16, 03:00:00; q3-tri-nat: 4 nodes cpu-4x32, 03:00:00).

## Steps

1. Check both run files: 8 and 16 lines, every line has `perturbative_triples=true eta_criterion=1e-3 ds_0=0.01`, and `ls -l` of the two ME paths in the lines succeeds. Check that `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh` is executable.
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-tri-b0 --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-b0.runs --time 03:00:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-tri-nat --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-nat.runs --time 03:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` and record job ids and states.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 5 jobs named q3-tri-b0-000 and q3-tri-nat-000..003 (pending or running), and one `args.txt` exists per run under `/pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-tri-*/` (24 total).

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-A/` (the run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-3-A: Submit the run sets q3-tri-ns-b0, q3-tri-ns-nat (no-split triples) and q3-n7t2-nat (N7 e3max convergence in B1/B2).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-ns-b0.runs`.

Thread Q3, cycle 3, task 1 of 1 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 27 (q3-tri-ns-b0: 1 node cpu-8x16, 01:30:00; q3-tri-ns-nat: 4 nodes cpu-4x32, 03:00:00; q3-n7t2-nat: 2 nodes cpu-4x32, 07:00:00).

## Steps

1. Check the run files: `wc -l /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-ns-b0.runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-ns-nat.runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t2-nat.runs` gives 8, 16, 8; every line of the two q3-tri-ns files contains `perturbative_triples=true` and `omega_norm_max=50000`; every line of q3-n7t2-nat contains `IMSRG3=true imsrg3_n7=true` and `scratch=AUTO`; all lines contain `eta_criterion=1e-3 ds_0=0.01`. `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh` is executable.
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-tri-ns-b0 --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-ns-b0.runs --time 01:30:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-tri-ns-nat --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-tri-ns-nat.runs --time 03:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t2-nat --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t2-nat.runs --time 07:00:00`
5. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states in RESULT.md.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 7 new jobs (q3-tri-ns-b0-000, q3-tri-ns-nat-000..003, q3-n7t2-nat-000..001), pending or running, and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/{q3-tri-ns-b0,q3-tri-ns-nat,q3-n7t2-nat}/*/args.txt | wc -l` gives 32.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-3-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-3-A/` (run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

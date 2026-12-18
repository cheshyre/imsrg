# Task Q3-8-C: Check and submit the Omega splitting test (q3-spl-n7 and q3-spl-i2)

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-spl-n7.runs and /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-spl-i2.runs.

Thread Q3, cycle 8, task 3 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 8.75.

## Steps

1. With a short python script, compare each line with its parent, the run whose id is left after removing the prefix w0125- or wns-. q3-spl-n7 (8 lines): the parent is in /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p-s.runs (t4-E8) or /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p2-m.runs (t4-E12), and the only difference is the added omega_norm_max. q3-spl-i2 (8 lines): the parent is the tri-O16-<basis>-e<n> line of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p-s.runs, and the only differences are the added omega_norm_max and the missing perturbative_triples=true. omega_norm_max is 0.125 for w0125- and 50000 for wns-. All 16 run ids are different.
2. Confirm that /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-spl-n7 and /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-spl-i2 do not exist.
3. Only if steps 1 and 2 pass, submit:
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-spl-n7 --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-spl-n7.runs --time 04:00:00`
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-spl-i2 --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-spl-i2.runs --time 00:45:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids, states, and the thread's node-hours.

## Done when

`ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/{q3-spl-n7,q3-spl-i2}/*/args.txt | wc -l` gives 16, and the job list shows the new jobs.

## Write

/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-8-C/RESULT.md, in the form of experiment/framework/templates/RESULT.md. Nothing else outside that directory (nat.py creates the run directories). Do not commit.

## If something is off

- A check fails -> submit nothing from that set, write which line and field, stop.
- nat.py refuses -> copy its reason into RESULT.md, do not work around it, stop.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

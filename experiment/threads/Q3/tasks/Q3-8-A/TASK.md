# Task Q3-8-A: Check and submit the (6,12) runs of the e_big-10 pilot (q3-l3p5-m) and the (6,15) convergence run (q3-n7t6-xl)

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p5-m.runs and /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t6-xl.runs.

Thread Q3, cycle 8, task 1 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 84 (cpu-4x32 36:00:00, cpu-1x128 48:00:00).

## Steps

1. Every line has the EM1.8/2.0 two-body and 3N files, hw=16, e3max=24, eta_criterion=1e-3 ds_0=0.01, A=16, IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO, no perturbative_triples, no OccNat3Cut. emax_3body_imsrg and e3max_imsrg equal the numbers after t and E in the run id. Diff against the parents: q3-l3p5-m (4 lines) differs from /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-m.runs only in run id and e3max_imsrg (12 against 9); q3-n7t6-xl (1 line) differs from the B2 line of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-xl.runs only in run id and e3max_imsrg (15 against 12).
2. Confirm that /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p5-m and /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-n7t6-xl do not exist.
3. Only if steps 1 and 2 pass, submit:
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p5-m --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p5-m.runs --time 36:00:00`
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t6-xl --layout cpu-1x128 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t6-xl.runs --time 48:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states.

## Done when

`ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/{q3-l3p5-m,q3-n7t6-xl}/*/args.txt | wc -l` gives 5, and the job list shows both new jobs.

## Write

/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-8-A/RESULT.md, in the form of experiment/framework/templates/RESULT.md. Nothing else outside that directory (nat.py creates the run directories). Do not commit.

## If something is off

- A check fails -> submit nothing from that set, write which line and field, stop.
- nat.py refuses -> copy its reason into RESULT.md, do not work around it, stop.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-7-A: Check and submit the (4,9) truncation runs q3-n7t5-p (e_big 8 pilot) and q3-n7t5-b (B0/B2), which isolate the emax_3body_imsrg 4 to 6 step at fixed e3max_imsrg 9

Do this now: open the run files `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t5-p.runs`, `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t5-b.runs`.

Thread Q3, cycle 7, task 1 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 4.75 (cpu-4x32).

## Steps

1. Every line has `hw=16`, the EM1.8/2.0 two-body and 3N files, `e3max=24`, `eta_criterion=1e-3 ds_0=0.01`, `A=16`, `IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO`, no `perturbative_triples`, no `OccNat3Cut`, and `emax_3body_imsrg`/`e3max_imsrg` equal to the numbers after `t` and `E` in the run id. In q3-n7t5-p each line, apart from the run id and `emax_3body_imsrg`, equals the line of the same basis in `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p2-l.runs` (diff them). In q3-n7t5-b, apart from the run id and `e3max_imsrg`, each line equals the line of the same basis and e_small in `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-m.runs`.
2. Confirm that none of these run ids exists in these set directories under `/pscratch/sd/h/heinzm/nat-study/runs/Q3/`.
3. Only if steps 1 and 2 pass, submit:
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t5-p --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t5-p.runs --time 01:45:00` (4 runs)
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-n7t5-b --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t5-b.runs --time 03:00:00` (4 runs)
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states.

## Done when

`ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/{q3-n7t5-p,q3-n7t5-b}/*/args.txt | wc -l` gives 8, and `nat.py jobs --thread Q3` lists the new jobs.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-7-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside that directory (nat.py creates the run directories). Do not commit.

## If something is off

- A check fails -> submit nothing from that set, write which line and which field, stop.
- nat.py refuses -> copy its reason into RESULT.md, do not work around it, stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

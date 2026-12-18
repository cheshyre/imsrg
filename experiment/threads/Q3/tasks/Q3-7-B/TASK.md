# Task Q3-7-B: Check and submit the e_big-10 pilot truncation runs q3-l3p4-s/m/l (B1x10, B2x10, B4x10, B5x10 at e_small 6 and 8, truncations (4,9) and (6,9))

Do this now: open the run files `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-s.runs`, `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-m.runs`, `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-l.runs`.

Thread Q3, cycle 7, task 2 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 21.75 (cpu-4x32).

## Steps

1. Every line has `hw=16`, the EM1.8/2.0 two-body and 3N files, `e3max=24`, `eta_criterion=1e-3 ds_0=0.01`, `A=16`, `IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO`, no `perturbative_triples`, no `OccNat3Cut`, and `emax_3body_imsrg`/`e3max_imsrg` equal to the numbers after `t` and `E` in the run id. Apart from the run id and the two three-body truncations, each line equals the line of the same basis and e_small in `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p3-m.runs` (e_small 6) or `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p3-l.runs` (e_small 8) (diff them). B4x10/B5x10 lines have `NAT_density_file` pointing to an existing file with `edens10` and `NAT_density_basis=HF`.
2. Confirm that none of these run ids exists in these set directories under `/pscratch/sd/h/heinzm/nat-study/runs/Q3/`.
3. Only if steps 1 and 2 pass, submit:
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p4-s --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-s.runs --time 02:45:00` (8 runs)
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p4-m --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-m.runs --time 06:15:00` (4 runs)
   - `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p4-l --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p4-l.runs --time 10:00:00` (4 runs)
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states.

## Done when

`ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/{q3-l3p4-s,q3-l3p4-m,q3-l3p4-l}/*/args.txt | wc -l` gives 16, and `nat.py jobs --thread Q3` lists the new jobs.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-7-B/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside that directory (nat.py creates the run directories). Do not commit.

## If something is off

- A check fails -> submit nothing from that set, write which line and which field, stop.
- nat.py refuses -> copy its reason into RESULT.md, do not work around it, stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

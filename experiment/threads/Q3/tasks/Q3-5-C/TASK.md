# Task Q3-5-C: Submit the frozen-HF-orbital control q3-hf14-n7 and q3-hf14-i2 (B0 orbitals from an emax-14 HF, truncated to e_small 4/6/8; N7 at (4,12) and IMSRG(2) partners).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-hf14-n7.runs`.

Thread Q3, cycle 5, task 3 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 6.5 (q3-hf14-n7: 1 node cpu-4x32, 05:00:00; q3-hf14-i2: 1 node cpu-4x32, 01:30:00).

## Steps

1. Check the run files: `wc -l /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-hf14-{n7,i2}.runs` gives 4, 2; every line contains `basis=HF emax=14 emax_imsrg=` and `eta_criterion=1e-3 ds_0=0.01`; the three n7-* lines contain `IMSRG3=true imsrg3_n7=true`, `emax_3body_imsrg=4 e3max_imsrg=12` and `scratch=AUTO`; the i2-* lines contain no `IMSRG3` and no `perturbative_triples`; no run id already exists under /pscratch/sd/h/heinzm/nat-study/runs/Q3/ with rc 0.
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-hf14-n7 --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-hf14-n7.runs --time 05:00:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-hf14-i2 --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-hf14-i2.runs --time 01:30:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states in RESULT.md.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 2 new jobs (q3-hf14-n7-000, q3-hf14-i2-000), pending or running, and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-hf14-{n7,i2}/*/args.txt | wc -l` gives 6.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-5-C/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-5-C/` (run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

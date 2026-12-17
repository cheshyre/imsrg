# Task Q3-5-B: Submit the level-3 pilot extension q3-l3p2-m and q3-l3p2-l (B1/B2/B4/B5 at e_big 8, e_small 6, N7 at (4,12) and (6,9)).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p2-m.runs`.

Thread Q3, cycle 5, task 2 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: at most 14 (q3-l3p2-m: 1 node cpu-4x32, 04:00:00; q3-l3p2-l: 1 node cpu-4x32, 10:00:00).

## Steps

1. Check the run files: `wc -l /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p2-{m,l}.runs` gives 4, 4; every line contains `IMSRG3=true imsrg3_n7=true`, `scratch=AUTO`, `eta_criterion=1e-3 ds_0=0.01`, `emax=8 emax_imsrg=6`; the B4x8 and B5x8 lines contain `NAT_density_file=/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig8_edens8/O16_EM1820_B0_ebig8_edens8_Rank0_OBDM.dat NAT_density_basis=HF` and that file exists; no run id already exists under /pscratch/sd/h/heinzm/nat-study/runs/Q3/ with rc 0.
2. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p2-m --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p2-m.runs --time 04:00:00`
3. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p2-l --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p2-l.runs --time 10:00:00`
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record the new job ids and states in RESULT.md.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 2 new jobs (q3-l3p2-m-000, q3-l3p2-l-000), pending or running, and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p2-{m,l}/*/args.txt | wc -l` gives 8.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-5-B/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-5-B/` (run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

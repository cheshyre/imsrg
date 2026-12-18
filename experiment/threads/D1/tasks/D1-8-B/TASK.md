# Task D1-8-B: Submit the GPU test set gset and the crash control crashG

Do this now: open `tasks/D1-8-A/jobs.json` and the scripts `tasks/D1-8-A/msets_*.sh` (paths are relative to `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1`).

Thread D1, cycle 8, task 2 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: about 1.1 GPU (gpu-shared-1x16, 9 runs, 00:30:00) and 0.03 CPU.

`NAT` below is `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`.

## Steps

1. Write `tasks/D1-8-B/gset.runs`, one line per run: `<run_id> <imsrg++ arguments>`. Take the arguments from the `args.txt` text in the `tasks/D1-8-A/msets_*.sh` scripts, remove `intfile=` and `flowfile=`, and replace the value of `scratch=` by `AUTO`. Run ids: `G_H_B1_e8_s6`, `G_Y_B1_e10_s6`, `G_P_B1_e10_s6`, `G_T_B1_e10_s6`, `G_S_nnlosat_B1_e8_s4`, `G_D1_e8_s4`, `G_D1r_e8_s4`, `G_D1hr_e8_s4` (each from the msets script of the same name without `G_`), and `G_X_B1_e10_s6` from `tasks/D1-8-A/xform3s_X_B1_e10_s6.sh`.
2. With `export OMP_STACKSIZE=1G` in the shell: `NAT bundle --thread D1 --name gset --layout gpu-shared-1x16 --build /pscratch/sd/h/heinzm/nat-study/builds/43f9269-gpu/imsrg++ --runs tasks/D1-8-B/gset.runs --time 00:30:00`.
3. Write `tasks/D1-8-B/crashG.sh` in the style of `tasks/D1-6-B/crashE.sh` (same binary, same input variables, run directories under `/pscratch/sd/h/heinzm/nat-study/runs/D1/crashG/`), with two runs side by side, 8 threads each, `timeout 420`: `E8_dn9_8192_2M` (the DN2LOGO394 emax 9 input, `ulimit -s 8192`, `OMP_STACKSIZE=2M`) and `E9_em12_unlim_unset` (the emax 12 input, `ulimit -s unlimited`, OMP_STACKSIZE unset). Check it with `bash -n`.
4. `NAT submit --thread D1 --name crashG --qos shared --cpus 32 --mem 40G --time 00:10:00 --run-dir /pscratch/sd/h/heinzm/nat-study/runs/D1/crashG tasks/D1-8-B/crashG.sh` (create the run directory first).

## Done when

`NAT jobs --thread D1` lists the gset jobs and nat-D1-crashG, and `NAT runs --thread D1 --name gset` lists 9 runs.

## Write

`tasks/D1-8-B/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`, with the job ids; the files named above. Nothing else. Do not commit. Do not wait for the jobs.

## If something is off

- `REFUSED`: write the full message into RESULT.md, go on with the next step.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

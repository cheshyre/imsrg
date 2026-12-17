# Task D1-4-B: Submit crashD, a backtrace (gdb) and stack-size test of the crash after flow step 0

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/runs/Q4/crash11/job_*.sh | grep -E "em1820_o16_B0_e10_nnonly|dn2lo394_o16_B0_e9_nn "` (the two source command lines).

Thread D1, cycle 4, task 2 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.34 CPU (one cpu node, 00:20:00).

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`, R = `/pscratch/sd/h/heinzm/nat-study/runs/D1/crashD`, BIN = `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++` (the binary of all 22 crashes; do not use another build).
Background: `L/experiment/threads/D1/tasks/D1-3-B/RESULT.md` (22 runs crash with SIGSEGV, one with "stack smashing detected", 3 to 15 s after flow step 0; no backtrace exists).

## Steps

1. Write `L/experiment/threads/D1/tasks/D1-4-B/crashD.sh`, modelled on `/pscratch/sd/h/heinzm/nat-study/runs/Q4/crash11/job_*.sh` (same `( cd ... ) &` per run, `OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1`, taskset with cores 0-15,128-143 / 16-31,144-159 / 32-47,160-175 / 48-63,176-191, `timeout 1000`, `echo $? > rc`, final `wait`), four runs, each in its own directory under R (mkdir -p it in the script), with the imsrg++ arguments copied unchanged from the source line except intfile/flowfile = run name:
   - `G_em1820_e10_nnonly`: args of em1820_o16_B0_e10_nnonly, run as `gdb -batch -ex run -ex bt -ex "info threads" -ex "thread apply all bt 15" --args BIN <args>` (no /usr/bin/time).
   - `S_em1820_e10_nnonly`: same args, plain `/usr/bin/time -v -o time.txt BIN <args>`, preceded by `ulimit -s unlimited; export OMP_STACKSIZE=1G;` inside the subshell.
   - `G_dn2lo394_e9_nn`: args of dn2lo394_o16_B0_e9_nn under gdb as above.
   - `S_dn2lo394_e9_nn`: those args with the stack settings as above.
2. Check the binary for symbols and write the output into RESULT.md: `file BIN; nm BIN 2>/dev/null | wc -l`.
3. Submit: `N submit --thread D1 --name crashD --time 00:20:00 --run-dir R L/experiment/threads/D1/tasks/D1-4-B/crashD.sh`.
4. `N jobs --thread D1` and record the job id.

## Done when

`N jobs --thread D1` lists nat-D1-crashD (or RESULT.md quotes the refusal line).

## Write

`L/experiment/threads/D1/tasks/D1-4-B/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`) and `crashD.sh`. Nothing else outside L/experiment/threads/D1/tasks/D1-4-B and R.

## If something is off

- `--run-dir` refused or R not allowed: submit without `--run-dir`, keep R as the directory used inside the script, say so.
- gdb not on the compute node path: use `/usr/bin/gdb` explicitly (it exists on the login node).
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task D1-6-C: Submit crashF, which tests OMP_STACKSIZE=1G on NN+3N runs at emax 10 and 12

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/runs/Q4/ref12/em1820_o16_B0_e10/args.txt`.

Thread D1, cycle 6, task 3 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: 2.5 (one cpu node, cpu-4x32, 02:30:00).

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, C = `L/experiment/threads/D1/tasks/D1-6-C`, Q = `/pscratch/sd/h/heinzm/nat-study/runs/Q4` (read only), N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`, BIN = `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++`.
Purpose: the first two runs crashed without the setting; the last two finished without it, and the repeat shows whether their digits hold.

## Steps

1. Write `C/crashF.runs`, one line per run, `<run name> <arguments>` (form: `L/experiment/threads/D1/tasks/D1-3-D/xform2.runs`). Arguments are those of the named args.txt, unchanged except that `intfile=...` and `flowfile=...` are removed (bundle adds them):
   - `F_em1820_o16_B2_eb14_es12` from `Q/h1e12/em1820_o16_B2_eb14_es12/args.txt`
   - `F_dn2lo394_o16_B0_e10_ds025` from `Q/crash10/dn2lo394_o16_B0_e10_ds025/args.txt`
   - `F_em1820_o16_B0_e10` from `Q/ref12/em1820_o16_B0_e10/args.txt`
   - `F_em1820_o16_B0_e12` from `Q/ref12/em1820_o16_B0_e12/args.txt`
2. In one shell command: `export OMP_STACKSIZE=1G; N bundle --thread D1 --name crashF --layout cpu-4x32 --build BIN --runs C/crashF.runs --time 02:30:00`. The export before the submission is the point of the test; do not edit the generated job script.
3. `N jobs --thread D1`, and `grep -c OMP_STACKSIZE /pscratch/sd/h/heinzm/nat-study/runs/D1/crashF/job_000.sh` (expected 0).

## Done when

`N jobs --thread D1` lists nat-D1-crashF-000, and `N runs --thread D1 --name crashF` lists 4 runs.

## Write

`C/crashF.runs` and `C/RESULT.md`, in the form of `L/experiment/framework/templates/RESULT.md`. Nothing else outside C and what bundle creates. Do not commit; the lead does.

## If something is off

- `bundle` refuses: quote the refusal in RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.

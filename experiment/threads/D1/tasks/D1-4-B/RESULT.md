# Result D1-4-B

crashD was submitted as job 63384240 (nat-D1-crashD, PENDING at 2026-12-17T22:09Z, 0.333 node-hours, 00:20:00, run dir /pscratch/sd/h/heinzm/nat-study/runs/D1/crashD); no output exists yet.

## Numbers
- Job id 63384240, state PENDING (measured, `nat.py jobs --thread D1`).
- Binary `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++`: ELF 64-bit, "with debug_info, not stripped"; `nm | wc -l` = 5952 symbols (measured). A gdb backtrace will have names.
- `/usr/bin/gdb` exists on the login node (measured). I used plain `gdb` in the script (not checked on the compute node).
- Script: `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-4-B/crashD.sh` (passes `bash -n`). Four runs: G_/S_em1820_e10_nnonly, G_/S_dn2lo394_e9_nn, args copied from the crash11 source lines.

## Notes
- intfile and flowfile are both the run name, as the card said (no ".flow" suffix on flowfile; the source lines had one).
- The S_ runs have `ulimit -s unlimited; export OMP_STACKSIZE=1G` set in the subshell.

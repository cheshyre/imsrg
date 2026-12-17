Done: crash11 run set (8 NN-only variants) written and submitted as job 63365536 (nat-Q4-crash11-000, PENDING).

Task Q4-4-A. Done check: pass (nat.py jobs lists 63365536 nat-Q4-crash11-000 PENDING; crash11.txt has 8 run lines).

| What | Value | Kind | Source file |
|---|---|---|---|
| Generator option name in code | `core_generator` (not `generator`); values `atan`, `imaginary-time` valid; `method=flow` valid; `Operators` valid | measured | src/Parameters.hh l.69,80,171; src/Generator.cc l.50-51; src/imsrg++.cc l.99, 1068 |
| crash11 run lines | 8 (none dropped) | measured | experiment/threads/Q4/runsets/crash11.txt |
| crash10 nnonly rc | 139 | measured | runs/Q4/crash10/dn2lo394_o16_B0_e10_nnonly/rc |
| Last flow line before crash | i=0, E0=-146.868007202, ||H||=16902.25, ||Eta_2||=1.442, Walltime 32.98 s, Memory 3680.8 MB | measured | .../dn2lo394_o16_B0_e10_nnonly/out.txt |
| slurm-63362133.out | 0 bytes (empty) | measured | runs/Q4/crash10/slurm-63362133.out |

Run directory files (size bytes): args.txt 352; dn2lo394_o16_B0_e10_nnonly.flow_Rank0 227; out.txt 16716; rc 4; run.info 75; time.txt 1205.

Last 5 lines of time.txt (the file's tail; "Command terminated by signal 11" is at line 1 of the file):
```
	Socket messages sent: 0
	Socket messages received: 0
	Signals delivered: 0
	Page size (bytes): 4096
	Exit status: 0
```
Last 5 lines of slurm-63362133.out: none, the file is empty. No message besides the signal; the only message is "Command terminated by signal 11" (top of time.txt, after the i=0 flow line in out.txt).

Edits to crash10 lines: em1820 line from ref12.txt `em1820_o16_B0_e10` with 3bme..., 3bme_type... file3e* e3max no2b_precision removed and `3bme=none`; the other lines are the crash10 `_nnonly` lines with only the named change. `core_generator=` was appended for imtime and atan variants. noops has `Operators=` removed.

Jobs submitted: 63365536 (nat-Q4-crash11-000), run dir /pscratch/sd/h/heinzm/nat-study/runs/Q4/crash11.
Files written: experiment/threads/Q4/runsets/crash11.txt; experiment/threads/Q4/tasks/Q4-4-A/RESULT.md.

Not done or not verified: crash11 results (job pending).

Notes: time.txt reports "Exit status: 0" although the process died with signal 11 (the rc file says 139). Card name `generator=` replaced by `core_generator=` as the code spells it.

Next: when 63365536 finishes, read rc of the 8 runs and compare which variants survive.

# Task Q3-18-B: Submit the 16O NNLOsat control without Omega splitting

Do this now: open T/tools/gen_nnlo.py and T/tools/chain.py (its header explains the run line).

Thread Q3, cycle 18, task 2 of 2 in this cycle. Time: about 15 minutes of your work. Node-hours: at most 28 (one node for 28 h).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/gen_nnlo_ns.py. It reads T/runsets/q3-nnlo-a.runs, takes 24 lines, puts `wns-` before the run id, adds ` omega_norm_max=50000` at the end of the line, and writes T/runsets/q3-nnlo-ns.runs. Nothing else in a line changes. Order, each group over B1x10, B4x10, B2x10, B5x10: i2 e6; i2 e4; i2 e8; (4,12) e6; (4,12) e4; (4,12) e8. No B3x10.
2. The script checks and prints PASS or FAIL: 24 lines; ids distinct; every line differs from its source only in the id prefix and the added key; no source line contains omega_norm_max already; all 12 N7 lines contain imsrg3_n7=true and scratch=AUTO.
3. If all pass: `mkdir R/q3-nnlo-ns`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-nnlo-ns.runs R/q3-nnlo-ns 28:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-nnlo-ns --time 28:00:00 R/q3-nnlo-ns/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-nnlo-ns, and R/q3-nnlo-ns/chain.list has 24 lines.

## Write

T/tools/gen_nnlo_ns.py, the run file, the run directory, and T/tasks/Q3-18-B/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check of step 2 fails, or nat.py refuses -> submit nothing more, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

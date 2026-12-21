# Task Q3-23-E: Submit NNLOsat at e_small 10 = e_big: 40Ca at (4,9) and 16O at (4,12), five bases

Do this now: read T/tools/gen_ca_nnlo3.py, T/runsets/q3-ca-nnlo2.runs and T/runsets/q3-nnlo-a.runs.

Thread Q3, cycle 23, task 5 of 5 in this cycle. Time: about 15 minutes of your work. Node-hours: at most 16 (one node, chain.py 4x32, 16:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/gen_nnlo_e10.py, which builds T/runsets/q3-nnlo-e10.runs only by editing existing lines (B = B1x10, B4x10, B2x10, B5x10, B3x10): from q3-ca-nnlo2.runs the i2-Ca40sat-B-e8 and n7-Ca40sat-B-e8-t4-E9 lines; from q3-nnlo-a.runs the i2-O16sat-B-e8 and n7-O16sat-B-e8-t4-E12 lines. In each: -e8 -> -e10 in the id, emax_imsrg=8 -> emax_imsrg=10. Order: 10 i2 lines, 5 40Ca N7, 5 16O N7; 20 lines.
2. Checks in the script, PASS/FAIL: 20 lines; ids distinct and not in any other runset; emax=10 and emax_imsrg=10 once per line; A=40 with reference=Ca40 and A=16 with reference=O16; no omega_norm_max; each line differs from its source only in the id and emax_imsrg; all paths exist.
3. If all pass: `mkdir R/q3-nnlo-e10`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-nnlo-e10.runs R/q3-nnlo-e10 16:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-nnlo-e10 --time 16:00:00 R/q3-nnlo-e10/chain.sh`.
4. Check whether OMP_STACKSIZE reaches the runs: look for it in R/q3-nnlo-e10/chain.sh and in the wrapper named in exe.txt; if it is in neither, write that under Notes with the line where a job would inherit it.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-nnlo-e10, and its chain.list has 20 lines.

## Write

The script, the run file, R/q3-nnlo-e10/, and T/tasks/Q3-23-E/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts. Do not wait for the job.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

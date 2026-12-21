# Task Q3-23-B: Submit the NN-only version of the emax-4 test

Do this now: read T/tools/gen_e4test.py and T/runsets/q3-e4test.runs.

Thread Q3, cycle 23, task 2 of 4 in this cycle. Time: about 15 minutes of your work. Node-hours: at most 3 (one node, chain.py 4x32, 03:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.

## Steps

1. Write T/tools/gen_e4nn.py, which builds T/runsets/q3-e4nn.runs only by editing lines of T/runsets/q3-e4test.runs: the 8 i2 lines (i2-* and wns-i2-*), then the 4 lines n7-O16sat-B{0,1,2,3}e4-e4-t4-E12 (default splitting only). In each: O16sat -> O16satNN in the id; replace the words from 3bme= to no2b_precision= that belong to the 3N input (3bme=, 3bme_type=, file3e1max=, file3e2max=, file3e3max=, e3max=, no2b_precision=) by the one word 3bme=none. Leave e3max_imsrg and discard_residual_input3N as they are.
2. Checks in the script, PASS/FAIL: 12 lines; ids distinct and not in any other runset; 3bme=none once per line and none of the removed words; 2bme unchanged; each line otherwise equal to its source; all paths exist.
3. Read how the code handles 3bme=none (grep in the checkout's src and ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/../*/ for an earlier NN-only args.txt): confirm that "3bme=none" is the accepted spelling, and give file and line.
4. If all pass: `mkdir R/q3-e4nn`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-e4nn.runs R/q3-e4nn 03:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-e4nn --time 03:00:00 R/q3-e4nn/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-e4nn, and its chain.list has 12 lines.

## Write

The script, the run file, R/q3-e4nn/, and T/tasks/Q3-23-B/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts. Do not wait for the job.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

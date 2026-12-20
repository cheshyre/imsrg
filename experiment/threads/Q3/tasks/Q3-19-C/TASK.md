# Task Q3-19-C: Submit the 16O EM1.8/2.0 control without Omega splitting

Do this now: open T/tools/gen_nnlo_ns.py and T/tools/chain.py (its header explains the run line).

Thread Q3, cycle 19, task 3 of 3 in this cycle. Time: about 15 minutes of your work. Node-hours: at most 28 (one node for 28 h).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/gen_em_ns.py. It builds 24 lines from finished runs (rc 0) at the default splitting: i2-O16-<B>-e<n> and n7-O16-<B>-e<n>-t4-E12 for B in B1x10, B4x10, B2x10, B5x10 and n in 4, 6, 8. Source directories: i2 of B1x10/B2x10 in R/q3-l3p3-s, i2 of B4x10/B5x10 in R/q3-l3n3-s; N7 at e4, e6 of B1x10/B2x10 in R/q3-l3p3-m, of B4x10/B5x10 in R/q3-l3n3-m; N7 at e8 in R/q3-l3p3-l. Take the wrapper and the arguments of each source run from the files in its run directory (exe.txt, args.txt, or run.info and time.txt).
2. Each new line: `wns-<id> <wrapper> <arguments> omega_norm_max=50000`. From the arguments remove intfile=... and flowfile=..., and replace the value of scratch by AUTO where the key exists. Nothing else changes. Order, per basis B1x10, B4x10, B2x10, B5x10: i2 e6, i2 e4, i2 e8, n7 e6, n7 e4, n7 e8. Write T/runsets/q3-em-ns.runs.
3. The script checks and prints PASS or FAIL: 24 lines; ids distinct; every source has rc 0; no source has omega_norm_max; compared as key=value sets, each line differs from its source only in omega_norm_max, intfile, flowfile, and scratch; all 12 N7 lines contain imsrg3_n7=true and scratch=AUTO; all 12 B4x10/B5x10 lines name the density file O16_EM1820_B0_ebig10_edens10_norm_Rank0_OBDM.dat, the other 12 name none. Print the list of distinct wrappers.
4. If all pass: `mkdir R/q3-em-ns`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-em-ns.runs R/q3-em-ns 28:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-em-ns --time 28:00:00 R/q3-em-ns/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-em-ns, and R/q3-em-ns/chain.list has 24 lines.

## Write

T/tools/gen_em_ns.py, the run file, the run directory, and T/tasks/Q3-19-C/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check of step 3 fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

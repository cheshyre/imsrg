# Task Q3-23-A: Submit the 40Ca NNLOsat set 2: (4,12) with default splitting, and the control without splitting at (4,9)

Do this now: read T/tools/gen_ca_nnlo2.py and T/runsets/q3-ca-nnlo2.runs.

Thread Q3, cycle 23, task 1 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 24 (one node, chain.py 4x32, 24:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.

## Steps

1. Write T/tools/gen_ca_nnlo3.py, which builds T/runsets/q3-ca-nnlo3.runs only by editing lines of T/runsets/q3-ca-nnlo2.runs (B = B1x10, B4x10, B2x10, B5x10, B3x10):
   (a) unsplit IMSRG(2): i2 lines of B1, B4, B2, B5 at e6 and e8, id prefix wns-, " omega_norm_max=50000" appended (8 lines);
   (b) n7 lines at e6, all five bases, with -t4-E9 -> -t4-E12 in the id and e3max_imsrg=9 -> e3max_imsrg=12 (5 lines);
   (c) unsplit N7 at (4,9): n7 lines of B1, B4, B2, B5 at e6, prefix and key as in (a) (4 lines);
   (d) as (b) at e8 (5 lines); (e) as (c) at e8 (4 lines). Order (a) (b) (c) (d) (e), 26 lines.
2. Checks in the script, PASS/FAIL: 26 lines; ids distinct and not in any other runset; every line has A=40 once and no A=16; omega_norm_max exactly in the wns- lines; e3max_imsrg=12 exactly in the E12 lines; each line differs from its source only in the id, omega_norm_max, e3max_imsrg; all paths exist.
3. If all pass: `mkdir R/q3-ca-nnlo3`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-ca-nnlo3.runs R/q3-ca-nnlo3 24:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-ca-nnlo3 --time 24:00:00 R/q3-ca-nnlo3/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-ca-nnlo3, and its chain.list has 26 lines.

## Write

The script, the run file, R/q3-ca-nnlo3/, and T/tasks/Q3-23-A/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts. Do not wait for the job.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-22-A: Resubmit the 40Ca NNLOsat IMSRG(3)-N7 set with A=40

Do this now: copy T/tools/gen_ca_nnlo.py to T/tools/gen_ca_nnlo2.py.

Thread Q3, cycle 22, task 1 of 3 in this cycle. Time: about 15 minutes of your work. Node-hours: at most 48 (one node, chain.py 4x32, 48:00:00); the director's limit is 60 and the failed job used about 0.6.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.

Cause of the failure (read by the lead): all 20 runs of R/q3-ca-nnlo stopped with rc 1 at "Warning: Mass != Tr(rho)   16 != 40", because the run lines have A=16 with reference=Ca40. gen_ca_nnlo.py replaced reference and valence_space but not A. Leave gen_ca_nnlo.py, runsets/q3-ca-nnlo.runs and R/q3-ca-nnlo as they are.

## Steps

1. In gen_ca_nnlo2.py only: check that the word A=16 occurs exactly once in COMMON (split on blanks), replace it by A=40; write to T/runsets/q3-ca-nnlo2.runs; exclude q3-ca-nnlo.runs as well from the "ids new" check (same ids, new directory). Order and everything else unchanged.
2. Add these checks to the script (PASS/FAIL like the others): every line has the word A=40 exactly once and no A=16; every line has in common with /pscratch/sd/h/heinzm/nat-study/runs/Q1/hard10gpuCa/Ca40_NNLOsat_B0_ebig10_edens10/args.txt the words for A, reference, valence_space, hw, e3max, file3e1max, file3e2max, file3e3max, no2b_precision, emax; the new file and q3-ca-nnlo.runs differ only by A=16 -> A=40.
3. If all checks pass: `mkdir R/q3-ca-nnlo2`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-ca-nnlo2.runs R/q3-ca-nnlo2 48:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-ca-nnlo2 --time 48:00:00 R/q3-ca-nnlo2/chain.sh`.
4. Check that R/q3-ca-nnlo2/*/args.txt (20 files) all hold A=40.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-ca-nnlo2, and its chain.list has 20 lines.

## Write

T/tools/gen_ca_nnlo2.py, T/runsets/q3-ca-nnlo2.runs, R/q3-ca-nnlo2/, and T/tasks/Q3-22-A/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not wait for the job.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

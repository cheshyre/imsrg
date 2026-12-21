# Task Q3-21-A: Submit 16O NNLOsat (6,12) at e_small 6 in B1/B4/B3/B5

Do this now: open T/runsets/q3-nnlo-a.runs and T/tools/chain.py (its header explains the run line).

Thread Q3, cycle 21, task 1 of 4 in this cycle. Time: about 15 minutes of your work. Node-hours: at most 48 (one node, chain.py 4x32, 48:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Jobs are running: use only runs whose file rc holds 0.

## Steps

1. Write T/tools/gen_nnlo_612.py. It takes from T/runsets/q3-nnlo-a.runs the four lines with ids n7-O16sat-B1x10-e6-t6-E9, -B4x10-, -B3x10-, -B5x10- (in this order), replaces emax_3body_imsrg=6 e3max_imsrg=9 by emax_3body_imsrg=6 e3max_imsrg=12, renames the id to ...-e6-t6-E12, and writes T/runsets/q3-nnlo-612.runs. Nothing else in a line changes.
2. The script checks and prints PASS or FAIL: 4 lines; ids distinct and not present in any file T/runsets/*.runs other than the new one; each line differs from its source only in the id and e3max_imsrg; every line contains imsrg3_n7=true, scratch=AUTO, eta_criterion=1e-3, ds_0=0.01; no line contains omega_norm_max; the B4/B5 lines contain NAT_density_file= and that file exists; the B3 line contains NAT_frozen=true.
3. If all pass: `mkdir /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-612`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-nnlo-612.runs /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-612 48:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-nnlo-612 --time 48:00:00 /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-612/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-nnlo-612, and its chain.list has 4 lines.

## Write

T/tools/gen_nnlo_612.py, the run file, the run directory, and T/tasks/Q3-21-A/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check of step 2 fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-21-B: Submit the emax-4 test of 16O NNLOsat (B0/B1/B2/B3, IMSRG(2) and N7 (4,12), with and without Omega splitting)

Do this now: open T/tools/gen_nnlo.py (functions basis, n7, i2) and T/tools/gen_nnlo_ns.py.

Thread Q3, cycle 21, task 2 of 4 in this cycle. Time: about 25 minutes of your work. Node-hours: at most 10 (one node, chain.py 4x32, 10:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Jobs are running: use only runs whose file rc holds 0.
Purpose (director, directive Q3.3): in a space emax = emax_imsrg = 4 the three-body space (4,12) is complete, so a basis dependence of E(N7) there is not a three-body truncation error.

## Steps

1. Write T/tools/gen_e4test.py, importing COMMON, W, and the NNLOsat paths from gen_nnlo.py (do not change gen_nnlo.py). Bases, all with emax=4 emax_imsrg=4 and no density file: B0 = the basis keys of a B0 line in T/runsets/q3-n7t3-m.runs (HF basis); B1 = basis=NAT; B2 = basis=NAT use_HF_reference_in_NAT=true; B3 = basis=NAT NAT_frozen=true. For each basis: i2 line (id i2-O16sat-B?e4-e4) and N7 line at emax_3body_imsrg=4 e3max_imsrg=12 with the same N7 keys as gen_nnlo.n7 (id n7-O16sat-B?e4-e4-t4-E12); and the same 8 lines with prefix wns- and omega_norm_max=50000 appended. 16 lines in T/runsets/q3-e4test.runs, in this order: the 8 i2 lines, then the 4 wns- N7 lines, then the 4 N7 lines.
2. The script checks and prints PASS or FAIL: 16 lines, ids distinct and new in T/runsets; every line has emax=4 and emax_imsrg=4 exactly once, eta_criterion=1e-3, ds_0=0.01, the NNLOsat 2bme and 3bme paths, no NAT_density_file; omega_norm_max only in wns- lines; N7 lines have imsrg3_n7=true and scratch=AUTO; all paths exist.
3. Time check, write into RESULT.md: wall time of the finished runs R/q3-nnlo-ns/wns-n7-O16sat-*-e4-t4-E12 and R/q3-nnlo-a/n7-O16sat-*x10-e4-t4-E12 (time.txt). Estimate the time of the busiest slot (4 slots of 32 threads, list order). If it exceeds 9 h, drop the N7 lines with splitting (keep all i2 and the wns- N7), and record that.
4. If all pass: `mkdir /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-e4test`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-e4test.runs /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-e4test 10:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-e4test --time 10:00:00 /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-e4test/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-e4test, and its chain.list has as many lines as the run file.

## Write

T/tools/gen_e4test.py, the run file, the run directory, and T/tasks/Q3-21-B/RESULT.md (job id, the time estimate) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- The B0 basis keys cannot be identified unambiguously from q3-n7t3-m.runs -> submit nothing, write what you found.
- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

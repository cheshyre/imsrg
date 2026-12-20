# Task Q3-17-A: Submit the 16O NNLOsat IMSRG(3)-N7 series in five bases as two jobs

Do this now: open T/tools/gen_l4.py (the pattern for this task) and T/tools/chain.py (its header explains the run line).

Thread Q3, cycle 17, task 1 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 40 (one node for 24 h, one node for 16 h).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/gen_nnlo.py, which writes two run files. Every line is `<run_id> T/tools/imsrg_stack_d1c.sh COMMON <basis part> [N7 part]`.
   - COMMON: the COMMON of gen_l4.py (it contains eta_criterion=1e-3 ds_0=0.01) with only the two paths changed: 2bme=/pscratch/sd/h/heinzm/MEs/NNLOsat/TwBME-HO_NN-only_N2LO_sat_bare_hw16.0_emax18_e2max36.me2j.gz and 3bme=/pscratch/sd/h/heinzm/MEs/NNLOsat/NO2B_ThBME_N2LOsat_3NFJmax15_IS_hw16_ms18_36_24.stream.bin
   - Basis part: B1x10 = `basis=NAT emax=10 emax_imsrg=<e>`; B2x10 = B1x10 + `use_HF_reference_in_NAT=true`; B3x10 = B1x10 + `NAT_frozen=true`; B4x10 = B1x10 + D; B5x10 = B2x10 + D. D = `NAT_density_file=/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_NNLOsat_B0_ebig10_edens10/O16_NNLOsat_B0_ebig10_edens10_Rank0_OBDM.dat NAT_density_basis=HF`
   - N7 part for (t,E): `emax_3body_imsrg=<t> e3max_imsrg=<E> IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO`
   - Run ids: `i2-O16sat-<basis>-e<e>` and `n7-O16sat-<basis>-e<e>-t<t>-E<E>`.
2. T/runsets/q3-nnlo-a.runs, 40 lines in this order, each group over B1x10, B4x10, B2x10, B5x10, B3x10: i2 e6; (4,9) e6; i2 e4; i2 e8; (4,12) e4; (4,12) e6; (4,12) e8; (6,9) e6. T/runsets/q3-nnlo-b.runs, 10 lines, same basis order: (6,9) e8; (4,9) e8.
3. Check with the script, and print PASS or FAIL for each: 40 and 10 lines; ids distinct; the density keys are in all B4x10/B5x10 lines and in no other; NAT_frozen is in B3x10 only; use_HF_reference_in_NAT is in B2x10/B5x10 only; eta_criterion=1e-3 and ds_0=0.01 are in every line; no 1820_EM_magic path is left; all input files exist; the density was made with the same 2bme and 3bme files (input.txt or README.md next to the density file); the basis words of B3x10 e6 and B5x10 e6 agree with /pscratch/sd/h/heinzm/nat-study/runs/Q2/ns10s/nnlosat_o16_B3_eb10_es6_ns/args.txt and nnlosat_o16_B5_eb10_es6_ns/args.txt (there the density path is Q1's run directory; compare the two density files with cmp).
4. If all checks pass: `export OMP_STACKSIZE=1G`. For q3-nnlo-a with 24:00:00, and after it q3-nnlo-b with 16:00:00: `mkdir R/<set>`, `python3 T/tools/chain.py T/runsets/<set>.runs R/<set> <time>`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name <set> --time <time> R/<set>/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-nnlo-a and q3-nnlo-b, and R/q3-nnlo-a/chain.list has 40 lines, R/q3-nnlo-b/chain.list 10.

## Write

T/tools/gen_nnlo.py, the two run files, the two run directories, and T/tasks/Q3-17-A/RESULT.md (with the job ids) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.
- A check of step 3 fails -> submit nothing.
- nat.py refuses a job -> write its reason into RESULT.md, go on with the other job.

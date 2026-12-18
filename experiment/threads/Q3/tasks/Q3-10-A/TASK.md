# Task Q3-10-A: Resubmit the e_big-10 runs with a density normalised to trace 16

Do this now: open /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p3-s/i2-O16-B4x10-e6/out.txt (last 3 lines).

Thread Q3, cycle 10, task 1 of 2 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 60 requested (5 sets, below).

Background: the binary stops (rc 0, no flow) when |sum_i rho_ii (2j_i+1) - A| > 1e-8. Q1's e_big-10 density has -1.054e-8. All runs B4x10/B5x10 stop there. The lead has cancelled the 7 pending jobs with such runs. One common factor 16/trace leaves the natural orbitals unchanged.

Paths: T=/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, P=/pscratch/sd/h/heinzm/nat-study/products, N=/pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py

## Steps

1. Write T/tools/normalise_obdm.py (input file, output file, A): multiply column 8 (gamma) of every data line by A/trace, trace = sum over lines with i=j of gamma*(j2+1); print 15 digits after the point in the mantissa; keep columns 1-7 and the header; add one header line starting with '#' that names source file and factor. Run it for `O16_EM1820_B0_ebig10_edens10` and `O16_EM1820_B0_ebig8_edens8` (source P/Q1/densities/<name>/<name>_Rank0_OBDM.dat, output P/Q3/densities/<name>_norm/<name>_norm_Rank0_OBDM.dat, plus a README.md of 4 lines).
2. Check both outputs: |trace - 16| < 1e-11 recomputed from the written file; same number of data lines (322 and 190); columns 1-7 identical; largest |gamma_new/gamma_old - factor| below 1e-12 for |gamma| > 1e-6 (the source has 13 digits, so compare against the parsed source values).
3. In T/runsets, replace the e_big-10 density path by the new path in q3-l3p3-l.runs, q3-l3p4-s.runs, q3-l3p4-m.runs, q3-l3p4-l.runs, q3-l3p5-m.runs (nothing else changes; show it with git diff --stat). Make q3-l3n3-m.runs from the 4 B4x10/B5x10 lines of q3-l3p3-m.runs, and q3-l3n3-s.runs from the 6 B4x10/B5x10 lines of q3-l3p3-s.runs, both with the new path. Add 2 control lines to q3-l3n3-s.runs: ids i2-O16-B4x8norm-e6 and i2-O16-B5x8norm-e6, arguments of tri-O16-B4x8-e6 and tri-O16-B5x8-e6 in q3-l3p-s.runs without perturbative_triples and with the new e_big-8 path.
4. Confirm with `python3 $N jobs --thread Q3` that jobs 63388891 63388892 63396273 63396276 63396277 63396281 63398871 are not PENDING or RUNNING (the listing can lag by some minutes; if one is still PENDING, check run.info is absent in its run directories and go on).
5. Submit, each with `python3 $N bundle --thread Q3 --build $T/tools/imsrg_stack_d1.sh --runs $T/runsets/<set>.runs --name <set> --layout <layout> --time <limit>`: q3-l3n3-s cpu-8x16 01:30:00; q3-l3n3-m cpu-4x32 03:00:00; q3-l3p3-l cpu-4x32 05:00:00; q3-l3p4-s cpu-4x32 02:45:00; q3-l3p4-m cpu-4x32 06:15:00; q3-l3p4-l cpu-4x32 10:00:00; q3-l3p5-m cpu-4x32 36:00:00. Never use --force. Do not touch set q3-l3p3-m (job 63388890 is running in it).

## Done when

`grep -l "ebig10_edens10/O16" /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-{l3n3-s,l3n3-m,l3p3-l,l3p4-s,l3p4-m,l3p4-l,l3p5-m}/*/args.txt` lists nothing, and nat.py jobs lists 8 new jobs.

## Write

T/tasks/Q3-10-A/RESULT.md, in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md, with the job ids. Files named above, nothing else. Do not commit.

## If something is off

- A check in step 2 fails -> do not submit; write RESULT.md.
- nat.py refuses -> record its reason; submit the other sets.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

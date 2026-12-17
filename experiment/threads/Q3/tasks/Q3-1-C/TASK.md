# Task Q3-1-C: Write the Q3 collector script that turns run directories into one CSV row per run.

Do this now: list `/pscratch/sd/h/heinzm/nat-prep/e8/runs/e/` and read one `out`/log file of an IMSRG(3)-N7 run there, and one IMSRG(2) run in `/pscratch/sd/h/heinzm/nat-prep/e8/runs/c2/`.

Thread Q3, cycle 1, task 3 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.

## Steps

1. Read the output format of imsrg++ (stdout of the prep runs, and `experiment/prep/e8/tools/collect.py` for how prep parsed it). Find the printed lines for: EHF, the IMSRG(2) or IMSRG(3) ground-state energy (Core Energy / final E), the perturbative-triples energy (search the source `src/imsrg++.cc` in `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead` for `perturbative_triples` to see what is printed), number of flow steps and final s (flow file), wall time and peak RSS (`time.txt`, `/usr/bin/time -v` format), exit code (`rc`).
2. Write `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/collect.py` (Python 3.6, standard library): argument = one or more set directories under `/pscratch/sd/h/heinzm/nat-study/runs/Q3/`; for each run directory (contains `args.txt`) print a CSV row with: set, run_id, rc, nucleus (A), basis (HF/NAT, use_HF_reference_in_NAT), emax, emax_imsrg, emax_3body_imsrg, e3max_imsrg, imsrg3 (n7 or no), threads (OMP from the job script if available, else empty), EHF, E_final, E_triples (empty if absent), n_flow_steps, s_final, seconds_per_flow_step (flow time / steps; from timestamps or flow file if printed), t_setup_s, wall_s, peak_rss_gb, last_line of out.txt, run_dir. Missing values stay empty; a run cut by the time limit (rc 124) still yields its steps and per-step time if they can be read.
3. Test it on the prep runs: `python3 /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/collect.py /pscratch/sd/h/heinzm/nat-prep/e8/runs/e /pscratch/sd/h/heinzm/nat-prep/e8/runs/c2` (adapt if prep run dirs lack `args.txt`: fall back to the `args` column semantics, or note it). Compare its EHF/E_final with `experiment/prep/e8/REPORT.md` Part E (EHF -89.6051528, Core -118.899391 for HF emax 4; EHF -90.0183214, Core -124.752850 for HF emax 6).
4. Save the test output to `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-C/test_output.csv`.

## Done when

The test output reproduces the Part E numbers (EHF and Core Energy of the two HF N7 runs, to all printed digits) and the steps count 111 and 109.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/collect.py`, `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-C/test_output.csv`, `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-C/RESULT.md` (form of `experiment/framework/templates/RESULT.md`). Nothing else.

## If something is off

- The prep run directories have a different layout than nat.py bundles (no args.txt, out instead of out.txt) → make the script accept both, and say so in RESULT.md.
- The triples energy line cannot be identified from the source → leave E_triples empty and write the source line you looked at in Notes.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop.

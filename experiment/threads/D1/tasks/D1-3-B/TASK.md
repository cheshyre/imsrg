# Task D1-3-B: Find what separates the runs that crash after flow step 0 (rc 139/134) from those that run, from existing outputs and source only

Do this now: `ls /pscratch/sd/h/heinzm/nat-study/runs/Q4/crash10 /pscratch/sd/h/heinzm/nat-study/runs/Q4/crash11`.

Thread D1, cycle 3, task 2 of 3. Time: about 30 minutes of your work. Node-hours: 0 (read only; submit nothing, edit no code).

R = `/pscratch/sd/h/heinzm/nat-study/runs/Q4`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Background (director): crash right after flow step 0, rc 139 (segfault) or 134 ('stack smashing detected'). Failing: R/crash10, R/crash11 (also NN-only EM1.8/2.0 at emax 10, DN2LOGO394 NN-only emax 9), R/h1e12 (B1/B2 es 12), R/ref14ca (B0 e14 40Ca/48Ca). Working: R/ref12 (B0 e12), R/ref14/em1820_o16_B0_e14. A stack buffer overflow is suspected.

## Steps

1. For every run directory in R/crash10, R/crash11, R/h1e12, R/ref14ca, R/ref12, R/ref14: collect into one table `L/experiment/threads/D1/data/crash_runs.csv` (one row per run): dir, rc, binary (from the job script `R/<set>/job_*.sh` or run.info), OMP_NUM_THREADS and any OMP_STACKSIZE/ulimit in the job script, layout/node type, nucleus, emax, emax_imsrg, e3max, basis, method, Operators, 2bme/3bme files, last flow step printed, wall time, maxrss if listed (`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q4` has rc/wall/maxrss), and the last 3 lines of out.txt and of the slurm-*.out for that job (grep the run name; look for 'stack smashing', 'Segmentation', backtraces).
2. Find the smallest difference between a crashing and a working run (same nucleus/emax if possible). State which variables differ.
3. In the baseline source (the build's source checkout named in `/pscratch/sd/h/heinzm/nat-study/builds/<build>/build.sh`, or `/pscratch/sd/h/heinzm/nat-study/main/src` if baseline): look at what runs between flow step 0 and step 1 for method=magnus (IMSRGSolver::Solve_magnus_euler, the first commutator evaluation, the first Omega write/split, `pushing back another Omega`, any fixed-size C arrays or `char buf[...]`/sprintf near output of step 1). List candidate lines with file:line, ranked, with one sentence each on why.
4. Propose one cheap discriminating run (or at most 3) for the lead: exact input difference vs a crashing run, layout, expected outcome under each hypothesis. Do not submit it.

## Done when

`L/experiment/threads/D1/data/crash_runs.csv` exists with one row per run of the six sets, and RESULT.md names the smallest crash/no-crash difference and at most 3 proposed runs.

## Write

`L/experiment/threads/D1/tasks/D1-3-B/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`) and `L/experiment/threads/D1/data/crash_runs.csv`. Nothing else.

## If something is off

- A set directory is missing: say so in RESULT.md and continue with the others.
- Anything unexpected: write one line under "Notes" in RESULT.md and continue; do not run anything.

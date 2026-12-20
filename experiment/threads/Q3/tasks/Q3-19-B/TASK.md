# Task Q3-19-B: Write the reader for the 16O NNLOsat N7 runs and apply it to what has finished

Do this now: open T/tools/collect.py, T/tools/n7table.py, and T/tools/gen_nnlo.py.

Thread Q3, cycle 19, task 2 of 2 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)). All energies in MeV. The jobs are running: use only runs with a file rc that holds 0.

## Steps

1. Write T/tools/nnlo_table.py. Input: the sets R/q3-nnlo-a, R/q3-nnlo-b (default splitting, ids i2-O16sat-*, n7-O16sat-*) and R/q3-nnlo-ns (no splitting, same ids with the prefix wns-). It must be usable again unchanged when more runs finish. Output 1, T/data/nnlo_runs_<tag>.csv: one row per finished run: id, scheme (default, none), basis, e_small, t, E, Core Energy (last line in out.txt), number of flow steps, last s, last ||eta||, wall time, run directory. <tag> is a command-line argument; use cycle19.
2. Output 2, T/data/nnlo_dE_<tag>.csv: one row per finished N7 run with its partner of the same scheme, basis, and e_small: E(N7), E(IMSRG(2)), dE_N7, both directories. A run without a finished partner gets no row and is printed.
3. Output 3, T/data/nnlo_steps_<tag>.csv: for each scheme and basis, the steps of dE_N7 in e_small (4 -> 6, 6 -> 8) at fixed (t,E), and in the truncation ((4,9) -> (4,12), (4,9) -> (6,9)) at fixed e_small, where both ends exist; then |step(B4)| - |step(B1)|, |step(B5)| - |step(B2)|, |step(B3)| - |step(B5)|. It may be empty now.
4. Tabulate in RESULT.md: E(IMSRG(2)) for the five bases at e_small 4, 6, 8 in the default scheme and, where finished, without splitting; and E(N7), dE_N7 at (4,9), e_small 6.
5. Checks: (a) last ||eta|| of every finished run against eta_criterion 1e-3, list those above; (b) B4 and B5 runs: the density-read line in out.txt reports skipped 0 and trace 16; (c) in two N7 runs and two partners, compare the Core Energy with the CSV by eye.

## Done when

`python3 T/tools/nnlo_table.py cycle19` runs without an error, and RESULT.md shows the tables of step 4 and the result of each check.

## Write

T/tools/nnlo_table.py, the three CSV files, and T/tasks/Q3-19-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change any existing script.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

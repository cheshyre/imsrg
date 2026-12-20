# Task Q3-20-B: Tabulate the finished 16O NNLOsat N7 runs

Do this now: run `python3 T/tools/nnlo_table.py cycle20`.

Thread Q3, cycle 20, task 2 of 2 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Jobs are running: use only runs whose file rc holds 0.

## Steps

1. Run the command above. It writes T/data/nnlo_{runs,dE,steps}_cycle20.csv. Every row of the cycle19 files must be unchanged; list the new runs.
2. Tabulate in RESULT.md, default splitting: E(IMSRG(2)), E(N7), and dE_N7 for every finished basis, e_small, and space; then every step in the steps file, with |B4| - |B1|, |B5| - |B2|, |B3| - |B5| where both exist.
3. Tabulate the step of the total energies E(N7) and E(IMSRG(2)) from e_small 4 to 6 (and 6 to 8) at (4,12) for each basis where both ends exist.
4. Checks: (a) last ||eta|| of every finished run against eta_criterion 1e-3, list those above; (b) the number of Omega splits of each finished N7 run at (4,12) and of its IMSRG(2) partner; (c) for three N7 runs and three partners, the last Core Energy line in out.txt against the CSV.

## Done when

RESULT.md shows the tables of steps 2 and 3 and the result of each check.

## Write

The three CSV files, and T/tasks/Q3-20-B/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change any script.

## If something is off

- A check fails -> record it in RESULT.md with the numbers; do not adjust data to make it pass.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-21-C: Read q3-spl2-n7 and q3-cut3-l by their fixed rules

Do this now: read the rule items of T/DECISIONS.md, cycle 15 (q3-spl2-n7) and cycle 17 (q3-cut3-s / -l, "10% at both counts of (6,12)").

Thread Q3, cycle 21, task 3 of 4 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. All energies in MeV. Jobs are running: use only runs whose file rc holds 0.

## Steps

1. Splitting: write T/tools/cycle21_tables.py (standard library). From R/q3-spl2-n7 (no splitting, wns-) and the default-split runs at equal settings (e_big 8, e6, B2x8/B5x8, (4,12) and (6,9); find them via T/data/splitting_cycle18.csv or T/tools/cycle18_tables.py), and their IMSRG(2) partners in both schemes (R/q3-spl-i2 and the default partners), tabulate E(IMSRG2), E(N7), dE_N7, and the step (4,12) -> (6,9) of dE_N7 per basis and scheme, then B5 - B2 of that step in each scheme and its change between the schemes. Write T/data/splitting_cycle21.csv with the run directory in every row.
2. Apply the cycle-15 rule: if B5 - B2 of the step moves by more than 0.01 MeV between the schemes, state "the (6,12) gain is not separable from the scheme". Also count "BCH_Transform not converged" lines in each out.txt of q3-spl2-n7.
3. Cut: extend cycle21_tables.py to read R/q3-cut3-l (4 runs, (6,12) e6 x10, B4/B5 at the element counts of B1/B2), with the uncut and B1/B2 cut references as in T/tools/cycle19_tables.py (cut_equal_cycle19.csv). Write T/data/cut_equal_cycle21.csv: basis, stored elements (printed), E(cut), E(uncut), error, partner error, ratio, run dirs.
4. Apply the cycle-17 rule at both (6,12) counts: "density basis better at equal storage" only if its error is smaller by more than 10% at both counts, else "no consistent advantage".

## Done when

RESULT.md gives both tables, both rule outcomes in one sentence each, and the BCH count.

## Write

T/tools/cycle21_tables.py, T/data/splitting_cycle21.csv, T/data/cut_equal_cycle21.csv, T/tasks/Q3-21-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts.

## If something is off

- A reference run is missing or rc != 0 -> leave the cell empty and say so; do not substitute another run.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.

# Task Q3-24-A: Complete the 40Ca NNLOsat (4,9) table with B5 and B3 at e_small 8

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-ca-nnlo2` (expected: 20 runs, rc 0).

Thread Q3, cycle 24, task 1 of 2 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(4,9) means emax_3body_imsrg=4, e3max_imsrg=9. dE_N7 = E(N7) - E(IMSRG(2)). Energies in MeV.

## Steps

1. Copy T/tools/cycle23_ca.py to T/tools/cycle24_ca.py; change only the output name to T/data/total_ca_cycle24.csv. Run it with `python3 -I`.
2. Compare its 8 cells of cycle 23 with T/data/total_ca_cycle23.csv: they must be equal.
3. Tabulate for all five bases: E(IMSRG2), E(N7), dE_N7 at e6 and e8; the step e6 -> e8 of each; the differences B4-B1, B5-B2, B3-B2, B3-B5 at e6 and e8; |B4|-|B1|, |B5|-|B2|, |B3|-|B5| of the dE_N7 step; the part of the B5-B2 gain that B3 keeps. Put the 16O NNLOsat (4,9) numbers from T/tasks/Q3-23-D/RESULT.md, table 3, beside them.
4. Report the checks the script prints for the new runs (EHF -94.5768920, trace warnings, BCH warnings, final eta norm below 1e-3, Omega splits), and wall time, flow steps, and seconds per step of all 10 N7 runs.

## Done when

`grep -c '^value' T/data/total_ca_cycle24.csv` gives 10, and RESULT.md shows the tables.

## Write

T/tools/cycle24_ca.py, T/data/total_ca_cycle24.csv, T/tasks/Q3-24-A/RESULT.md in the form of T/../../framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails or a cell of cycle 23 differs: write it into RESULT.md and stop.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

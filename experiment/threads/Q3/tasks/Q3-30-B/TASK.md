# Task Q3-30-B: Complete the charter table with the 9 missing EM1.8/2.0 cases, the cycle-29 labels, and build and Omega-split columns

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/findings/F-Q3-024.check-cycle30.md (items 1 to 5 are what this card fixes).

Thread Q3, cycle 30, task 2 of 2 in this cycle. Time: about 30 minutes of your work. Node-hours: 0.

T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full. Energies in MeV. dE_N7 = Core Energy of the N7 run - Core Energy of its IMSRG(2) partner (last "Core Energy" line of out.txt; skip any run with rc 0 but no Core Energy). D = |step(B_density)| - |step(B_MP2)| for one e_small step. Rule: T/DECISIONS.md cycle 18 and cycle 29 (|D| < 0.01 no difference; <= -0.01 faster; >= +0.01 not faster; both schemes with a sign change and a change above 0.01: not separable from the splitting; both schemes, one below 0.01, no sign change: "<verdict> in one scheme only").

## Steps

1. Copy T/tools/charter_table.py to T/tools/charter_table2.py (keep the original). Add the 9 missing EM1.8/2.0 cases: e_big 10 (4,9) e6->e8 (R/q3-l3p4-s with R/q3-l3p3-s, R/q3-l3n3-s), e_big 10 (6,9) e6->e8 (R/q3-l3p4-m, R/q3-l3p4-l), e_big 14 (4,12) e4->e6 (R/q3-n7t2-nat, R/q3-l4, R/q3-tri-nat), e_big 14 (4,12) e8->e10 (R/q3-l4, R/q3-n7t4-m), e_big 14 (6,9) e8->e10 B5-B2 (R/q3-n7t4-l, R/q3-l4). Read the energies from out.txt (or from existing T/data tables if they hold the same run dirs; say which).
2. Replace "mixed (rule silent)" by the cycle-29 label.
3. Add columns: builds_equal (yes/no: compare exe.txt or job_*.sh build of the four runs of a case: N7 and IMSRG(2) of both bases), omega_splits (the counts of "pushing back another Omega" in the N7 and IMSRG(2) runs at both e_small, both bases, as one string), borderline (yes if 0.009 <= |D| <= 0.011 in any scheme).
4. Run it with `python3 -I`; write T/data/charter_verdicts_cycle30.csv (one row per case, with the run dirs of the four runs per basis pair) and T/data/charter_table_cycle30.csv (one row per run).
5. Counts of verdicts over all cases, and the same with only builds_equal = yes.

## Done when

T/data/charter_verdicts_cycle30.csv has 39 rows and T/tasks/Q3-30-B/RESULT.md gives the counts of step 5 and a table of the 9 new cases with D; the 30 old D values are unchanged (state the largest change).

## Write

T/tools/charter_table2.py, T/data/charter_verdicts_cycle30.csv, T/data/charter_table_cycle30.csv, T/tasks/Q3-30-B/RESULT.md (form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md). Nothing else. Do not commit.

## If something is off

- A missing case has a run without Core Energy or rc != 0: leave the case out, list it.
- An old D value changes by more than 2e-6: report it in the first line, do not fix it.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.

Done: data/charter_verdicts_cycle30.csv has 39 rows (30 old plus the 9 new EM1.8/2.0 cases, all "no difference", |D| <= 0.0042); the 30 old D values are unchanged (largest change 0, measured).

Task Q3-30-B. Done check: pass (39 rows; old D values equal to data/charter_verdicts.csv to the printed 6 decimals, max change 0; no case skipped).

Counts of verdicts over all 39 cases (derived from data/charter_verdicts_cycle30.csv, column "label"; "default only" cases take the class of their default D):

| What | All 39 | builds_equal = yes (26) | Kind | Source file |
|---|---|---|---|---|
| no difference | 21 | 8 | derived | data/charter_verdicts_cycle30.csv |
| faster | 5 | 5 | derived | same |
| not faster | 6 | 6 | derived | same |
| not separable from the splitting | 5 | 5 | derived | same |
| one scheme only (faster without splitting only 1; not faster by default only 1) | 2 | 2 | derived | same |
| mixed (rule silent) | 0 | 0 | derived | same |

The 13 builds_equal = no cases are all EM1.8/2.0 e_big 14 (all 8 old ones and 5 new): the IMSRG(2) references of B1 and B2 run with the baseline build (/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++, wrapper imsrg_stack.sh), the others with build 43f9269. All 13 are "no difference (default only)". builds_equal compares, over all runs of the case (N7 and IMSRG(2), both e_small, both bases, both schemes), the imsrg++ binary named by exe.txt or by the job_*.sh wrapper (measured).

The 9 new cases (D = |step(B_density)| - |step(B_MP2)|, default scheme only, no no-splitting run exists; measured from out.txt, derived D):

| Case | pair | D (MeV) | builds_equal | Run dirs |
|---|---|---|---|---|
| e_big 10 (4,9) e6->e8 | B4-B1 | +0.001193 | yes (e8c2cef) | q3-l3p4-s N7; q3-l3p3-s (B1,B2), q3-l3n3-s (B4,B5) I2 |
| e_big 10 (4,9) e6->e8 | B5-B2 | +0.001550 | yes | same |
| e_big 10 (6,9) e6->e8 | B4-B1 | +0.003425 | yes | q3-l3p4-m, q3-l3p4-l N7; same I2 |
| e_big 10 (6,9) e6->e8 | B5-B2 | -0.000362 | yes | same |
| e_big 14 (4,12) e4->e6 | B4-B1 | +0.004175 | no | q3-n7t2-nat, q3-n7t3-m, q3-l4 N7; q3-tri-nat, q3-l4 I2 |
| e_big 14 (4,12) e4->e6 | B5-B2 | -0.000429 | no | same |
| e_big 14 (4,12) e8->e10 | B4-B1 | +0.000269 | no | q3-l4, q3-n7t3-m, q3-n7t4-m N7; same I2 |
| e_big 14 (4,12) e8->e10 | B5-B2 | -0.000950 | no | same |
| e_big 14 (6,9) e8->e10 | B5-B2 | -0.002366 | no | q3-n7t3-l, q3-n7t4-l, q3-l4 N7; q3-tri-nat, q3-l4 I2 |

Other changes in the table (derived): the two former "mixed (rule silent)" cases now read "faster without splitting only" (EM1.8/2.0 e_big 10 (4,12) e4->e6 B5-B2, D default -0.000379, none -0.022611) and "not faster by default only" (NNLOsat 40Ca e_big 10 (4,9) e6->e8 B5-B2, D default +0.041671, none +0.005177). No other verdict changed. Borderline (0.009 <= |D| <= 0.011 in any scheme): 2 cases, NNLOsat 40Ca (4,9) e6->e8 B4-B1 (D none -0.009743) and NNLOsat 16O (4,12) e8->e10 B5-B2 (D default -0.009926). The 16O NNLOsat (4,9) e6->e8 B4-B1 D of +0.011049 lies just outside the stated band and is flagged "no".

Omega splits: column omega_splits of the verdicts CSV gives, per scheme and basis, the count of "pushing back another Omega" in the N7 and IMSRG(2) runs at both e_small (measured). Example, EM e_big 14 (4,12) e4->e6 B4-B1: B1 N7 5/6, I2 5/6; B4 N7 5/6, I2 5/5.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/charter_table2.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/charter_verdicts_cycle30.csv, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/charter_table_cycle30.csv (250 run rows), this file.

Not done or not verified: the E values of the 9 new cases were read from out.txt (last Core Energy line), not from existing tables, except the IMSRG(2) references at e_big 10 and the e_big 14 N7 runs already in the old tables, which keep their table values (no conflict warning above 2e-6). q3-l3p3-s B4/B5 IMSRG(2) runs (rc 0, no Core Energy, Q1 density) were not used. For the 9 new cases the N7 B2 e6/e8 (4,12) e_big 14 and B2 e8 (6,9) runs come from q3-n7t3-m and q3-n7t3-l, which the card did not list; they are the only dirs holding them.

Notes: "label" column added to the verdicts CSV (default-only cases take their default class). builds_equal is stricter than "four runs": all runs of the case, both schemes.

Next: write the 39-case table into ANSWER.md with the builds_equal = no flag for the 13 e_big 14 cases.

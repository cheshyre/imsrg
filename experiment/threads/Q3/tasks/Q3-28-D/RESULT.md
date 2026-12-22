For 16O NNLOsat at e_small 6 the N7 step (6,9) -> (6,12) is -1.615 (B1), -1.688 (B4), -1.465 (B3), -1.501 (B5) MeV, so the ratio B4/B1 is 1.046 (EM1.8/2.0: about 0.95); all four (6,12) runs pass the checks.

Task Q3-28-D. Done check: pass (T/data/nnlo612_cycle28.csv written, 4 of 4 (6,12) runs rc 0, 12 N7 rows plus partners read; tables below).

Source for all numbers: T/data/nnlo612_cycle28.csv, from T/tools/cycle28_612.py (run with python3 -I). T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3. R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. Runs: R/q3-nnlo-612/n7-O16sat-<B>x10-e6-t6-E12 (6,12); R/q3-nnlo-a/n7-O16sat-<B>x10-e6-t6-E9 (6,9); R/q3-nnlo-a/n7-O16sat-<B>x10-e6-t4-E12 (4,12); R/q3-nnlo-a/i2-O16sat-<B>x10-e6 (IMSRG(2)). Equal settings: e_big 10, e_small 6, default splitting, same IMSRG(2) per basis. All values measured (E) or derived (differences). The space is written (t,E).

**Step 2: dE_N7 = E(N7) - E(IMSRG(2)), MeV (derived)**

| Basis | (4,12) | (6,9) | (6,12) | step (6,9)->(6,12) | step (4,12)->(6,12) |
|---|---|---|---|---|---|
| B1 | 1.2373 | 3.0731 | 1.4585 | -1.6146 | +0.2212 |
| B4 | 1.4107 | 3.2704 | 1.5820 | -1.6884 | +0.1714 |
| B3 | 1.8885 | 3.7882 | 2.3234 | -1.4648 | +0.4349 |
| B5 | 1.9929 | 3.8092 | 2.3080 | -1.5012 | +0.3151 |

**Step 3: ratio of the step (6,9) -> (6,12) (derived)**

| Ratio | Value |
|---|---|
| B4/B1 | 1.0457 |
| B5/B3 (not the charter pair) | 1.0248 |

EM1.8/2.0 (F-Q3-016, from the card, not re-read): steps -0.540 / -0.512, ratio about 0.95. NNLOsat steps are about 3 times larger and the ratio is above 1, not below.

**Step 4: E(N7) at e6 (measured) and basis differences (derived), MeV**

| Basis | (4,12) | (6,9) | (6,12) |
|---|---|---|---|
| B1 | -119.9218 | -118.0860 | -119.7006 |
| B4 | -121.1379 | -119.2782 | -120.9665 |
| B3 | -118.5730 | -116.6733 | -118.1381 |
| B5 | -118.6228 | -116.8065 | -118.3077 |
| B4 - B1 | -1.2161 | -1.1922 | -1.2660 |
| B5 - B3 | -0.0498 | -0.1332 | -0.1696 |

E(IMSRG(2)): B1 -121.1591, B4 -122.5486, B3 -120.4615, B5 -120.6157; B4-B1 = -1.3895, B5-B3 = -0.1542. dE_N7 B4-B1: +0.1734 (4,12), +0.1973 (6,9), +0.1235 (6,12). B5-B3: +0.1045, +0.0210, -0.0154.

**Step 5: checks (measured)**

| Check | Result |
|---|---|
| final eta < 1e-3, all 12 N7 runs | pass; (6,12): B1 9.49e-4, B4 9.86e-4, B3 8.90e-4, B5 9.00e-4 (max over all 12: 9.86e-4) |
| "BCH_Transform not converged" lines | 0 in all 12 N7 runs and 4 IMSRG(2) runs |
| "Mass != Tr(rho)" lines | 0 in all runs |
| final s (6,12) | B1 18.85, B4 17.85, B3 19.88, B5 18.41 (steps 44, 42, 46, 43) |
| wall per flow step, (6,12) | B1 2040 s, B4 2008 s, B3 2020 s, B5 1980 s (last cumulative wall column / last step number; about 33 min per step). Total wall 89758, 84350, 92939, 85144 s. For comparison (6,9): 316-351 s per step; (4,12): 153-162 s per step. |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle28_612.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/nnlo612_cycle28.csv, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-28-D/RESULT.md.

Not done or not verified: B2 not in this job (by design). The EM1.8/2.0 numbers are quoted from the card and not re-read. No run reaches eta < 1e-3 by a wide margin (all are 8.7e-4 to 9.9e-4, stopped by the threshold), but that is the stop rule, not a failure.

Notes: (6,12) is not a small correction on (4,12): dE_N7 moves by +0.17 to +0.43 MeV, and (6,9) is far from both (+1.6 to +1.7 MeV above (6,12)). The (6,9) -> (6,12) step is about 3 times the EM1.8/2.0 step.

Next: do not extrapolate the B4 - B1 gap from (6,9); use (6,12) (+0.124 MeV in dE_N7, -1.266 MeV in E(N7)) and weigh it against the (4,12) value (+0.173 / -1.216).

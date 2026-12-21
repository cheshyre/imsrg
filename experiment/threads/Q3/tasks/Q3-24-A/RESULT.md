All 20 runs of q3-ca-nnlo2 have rc 0; the 40Ca NNLOsat (4,9) table is complete (10 value cells), the 8 cells of cycle 23 are unchanged, and B3 keeps 0.72 (N7, e8) of the B5-B2 gain, against 0.50 in 16O.

Task Q3-24-A. Done check: pass (`grep -c '^value' data/total_ca_cycle24.csv` = 10; `nat.py runs` lists 20 runs, all done, rc 0).

Settings: 40Ca NNLOsat, (4,9), x10 bases, EHF = -94.5768920 in all runs. Energies in MeV. All values measured (from out.txt of each run, via the script), differences derived.

**Table 1: energies (measured; data/total_ca_cycle24.csv)**

| basis | e | E(IMSRG2) | E(N7) | dE_N7 |
|---|---|---|---|---|
| B1 | 6 | -272.443876 | -268.787437 | 3.656439 |
| B1 | 8 | -318.282371 | -314.750196 | 3.532175 |
| B4 | 6 | -280.640728 | -276.790741 | 3.849987 |
| B4 | 8 | -320.529232 | -316.837361 | 3.691871 |
| B2 | 6 | -266.896736 | -263.244050 | 3.652686 |
| B2 | 8 | -312.833415 | -309.245421 | 3.587994 |
| B5 | 6 | -274.645047 | -270.699634 | 3.945413 |
| B5 | 8 | -314.791999 | -310.952949 | 3.839050 |
| B3 | 6 | -272.699105 | -268.907358 | 3.791747 |
| B3 | 8 | -314.159976 | -310.468703 | 3.691273 |

**Table 2: step e6 -> e8 (derived), with 16O NNLOsat (4,9) beside it (from tasks/Q3-23-D/RESULT.md table 3)**

| basis | 40Ca IMSRG2 | 40Ca N7 | 40Ca dE_N7 | 16O IMSRG2 | 16O N7 | 16O dE_N7 |
|---|---|---|---|---|---|---|
| B1 | -45.838495 | -45.962759 | -0.124264 | -3.191726 | -3.161740 | 0.029986 |
| B4 | -39.888504 | -40.046620 | -0.158116 | -1.944416 | -1.985451 | -0.041035 |
| B2 | -45.936679 | -46.001371 | -0.064692 | -3.905385 | -3.760528 | 0.144857 |
| B5 | -40.146952 | -40.253315 | -0.106363 | -2.486661 | -2.467762 | 0.018899 |
| B3 | -41.460871 | -41.561345 | -0.100474 | -2.592352 | -2.580252 | 0.012100 |

**Table 3: basis differences (derived)**

| diff | e | 40Ca IMSRG2 | 40Ca N7 | 40Ca dE_N7 | 16O IMSRG2 | 16O N7 | 16O dE_N7 |
|---|---|---|---|---|---|---|---|
| B4-B1 | 6 | -8.196852 | -8.003304 | 0.193548 | -1.389477 | -1.196593 | 0.192884 |
| B4-B1 | 8 | -2.246861 | -2.087165 | 0.159696 | -0.142167 | -0.020304 | 0.121863 |
| B5-B2 | 6 | -7.748311 | -7.455584 | 0.292727 | -1.543033 | -1.137192 | 0.405841 |
| B5-B2 | 8 | -1.958584 | -1.707528 | 0.251056 | -0.124309 | 0.155574 | 0.279883 |
| B3-B2 | 6 | -5.802369 | -5.663308 | 0.139061 | -1.388804 | -1.102068 | - |
| B3-B2 | 8 | -1.326561 | -1.223282 | 0.103279 | -0.075771 | 0.078208 | - |
| B3-B5 | 6 | 1.945942 | 1.792276 | -0.153666 | 0.154229 | 0.035124 | -0.119105 |
| B3-B5 | 8 | 0.632023 | 0.484246 | -0.147777 | 0.048538 | -0.077366 | -0.125904 |

**Table 4: |dE_N7 step| differences and kept fraction (derived)**

| Quantity | 40Ca | 16O |
|---|---|---|
| \|B4\|-\|B1\| | +0.033852 | +0.011049 |
| \|B5\|-\|B2\| | +0.041671 | -0.125958 |
| \|B3\|-\|B5\| | -0.005889 | -0.006799 |
| B3 keeps of B5-B2 gain, e6 IMSRG2 / N7 | 0.749 / 0.760 | 0.900 / 0.969 |
| B3 keeps of B5-B2 gain, e8 IMSRG2 / N7 | 0.677 / 0.716 | 0.610 / 0.503 |

**Table 5: checks of the new runs (B5 e8 and B3 e8, N7 and IMSRG2; measured, script output of cycle24_ca.py)**

| Check | Result |
|---|---|
| EHF = -94.5768920 | pass in all 20 runs |
| "Mass != Tr(rho)" lines | 0 in all 20 |
| "BCH_Transform not converged" lines | 0 in all 20 |
| Final eta norm < 1e-3 | pass: B5 e8 N7 8.98e-4, I2 9.55e-4; B3 e8 N7 8.67e-4, I2 9.46e-4 (all 20: max 9.98e-4, B3 e6 I2) |
| Three energies equal to 1e-6 | pass in all 20 |
| Omega splits (N7) | B5 e6 11, B5 e8 12 (first s 0.084), B3 e6 11, B3 e8 12 (first s 0.081); B1 e6 3, B1 e8 5, B4 e6 6, B4 e8 7, B2 e6 11, B2 e8 12 |

**Table 6: cost of the 10 N7 runs (measured: wall from time.txt, steps = last flow index)**

| basis | e | wall (s) | flow steps | s/step |
|---|---|---|---|---|
| B1 | 6 | 3592 | 43 | 83.5 |
| B1 | 8 | 6082 | 50 | 121.6 |
| B4 | 6 | 3015 | 40 | 75.4 |
| B4 | 8 | 5387 | 48 | 112.2 |
| B2 | 6 | 3263 | 40 | 81.6 |
| B2 | 8 | 5409 | 45 | 120.2 |
| B5 | 6 | 3233 | 42 | 77.0 |
| B5 | 8 | 5744 | 48 | 119.7 |
| B3 | 6 | 3524 | 42 | 83.9 |
| B3 | 8 | 5684 | 47 | 120.9 |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle24_ca.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/total_ca_cycle24.csv, this file.

Not done or not verified: 16O numbers are copied from Q3-23-D table 3, not re-read from the 16O runs. The 16O B3-B2 dE_N7 cells are empty there.

Notes: Check 2 done in Python: the 8 cycle-23 value rows equal the cycle-24 rows exactly. No other unexpected observations.

Next: Use the complete 40Ca table in F-Q3-022/ANSWER (B5-B2 dE_N7 step is larger in |.| in 40Ca, opposite sign to 16O).

Partly done: 40Ca NNLOsat (4,9) is tabulated for 8 of 10 (basis, e_small) cells; B5 and B3 at e_small 8 (N7) were still running (no rc file), so the e8 values of B5 and B3 are missing. With B1, B4, B2 the dE_N7 steps e6->e8 are -0.124, -0.158, -0.065 MeV, and B4-B1 at e8 is -2.247 (IMSRG2) and -2.087 (N7) MeV.

Task Q3-23-D. Done check: partial pass (tables 2, 3, 5 and checks shown for the runs with rc = 0; rc of B5-e8 and B3-e8 N7 re-checked just before writing: no rc file, still running; the I2 runs of both are done but are left out of the CSV because the script needs both runs).

Settings equal: 40Ca A=40, NNLOsat hw16, emax 10, (t,E)=(4,9), x10 bases, method magnus, eta_criterion 1e-3, N7. Energies in MeV. E = "Core Energy" of out.txt.

**Table 1: 40Ca values (measured, from out.txt Core Energy; dE_N7 derived)** Source: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/total_ca_cycle23.csv

| basis | e | E_IMSRG2 | E_N7 | dE_N7 |
|---|---|---|---|---|
| B1 | 6 | -272.443876 | -268.787437 | 3.656439 |
| B1 | 8 | -318.282371 | -314.750196 | 3.532175 |
| B4 | 6 | -280.640728 | -276.790741 | 3.849987 |
| B4 | 8 | -320.529232 | -316.837361 | 3.691871 |
| B2 | 6 | -266.896736 | -263.244050 | 3.652686 |
| B2 | 8 | -312.833415 | -309.245421 | 3.587994 |
| B5 | 6 | -274.645047 | -270.699634 | 3.945413 |
| B5 | 8 | not done | not done | - |
| B3 | 6 | -272.699105 | -268.907358 | 3.791747 |
| B3 | 8 | not done | not done | - |

**Table 2: 40Ca steps and differences (derived from Table 1)**

| Quantity | IMSRG2 | N7 | dE_N7 |
|---|---|---|---|
| step e6->e8 B1 | -45.838495 | -45.962759 | -0.124264 |
| step e6->e8 B4 | -39.888504 | -40.046620 | -0.158116 |
| step e6->e8 B2 | -45.936679 | -46.001371 | -0.064692 |
| step e6->e8 B5, B3 | not available | not available | not available |
| B4-B1 e6 | -8.196852 | -8.003304 | 0.193548 |
| B4-B1 e8 | -2.246861 | -2.087165 | 0.159696 |
| B5-B2 e6 | -7.748311 | -7.455584 | 0.292727 |
| B3-B2 e6 | -5.802369 | -5.663308 | 0.139061 |
| B3-B5 e6 | 1.945942 | 1.792276 | -0.153666 |
| B5-B2, B3-B2, B3-B5 e8 | not available | not available | - |

- |dE step| difference: |B4|-|B1| = +0.033852 (derived). |B5|-|B2| and |B3|-|B5|: not available (need e8).
- Part of the B5-B2 gain kept by B3 (B3-B2)/(B5-B2), e6 only: IMSRG2 0.7489, N7 0.7596 (derived). e8: not available.

**Table 3: 16O NNLOsat (4,9), from data/total_nnlo_cycle22.csv (measured there; derived here)**

| Quantity | IMSRG2 | N7 | dE_N7 |
|---|---|---|---|
| step e6->e8 B1 | -3.191726 | -3.161740 | 0.029986 |
| step e6->e8 B4 | -1.944416 | -1.985451 | -0.041035 |
| step e6->e8 B2 | -3.905385 | -3.760528 | 0.144857 |
| step e6->e8 B5 | -2.486661 | -2.467762 | 0.018899 |
| step e6->e8 B3 | -2.592352 | -2.580252 | 0.012100 |
| B4-B1 e6 / e8 | -1.389477 / -0.142167 | -1.196593 / -0.020304 | 0.192884 / 0.121863 |
| B5-B2 e6 / e8 | -1.543033 / -0.124309 | -1.137192 / 0.155574 | 0.405841 / 0.279883 |
| B3-B2 e6 / e8 | -1.388804 / -0.075771 | -1.102068 / 0.078208 | - |
| B3-B5 e6 / e8 | 0.154229 / 0.048538 | 0.035124 / -0.077366 | -0.119105 / -0.125904 |

- |dE step| differences 16O: |B4|-|B1| = +0.011049; |B5|-|B2| = -0.125958; |B3|-|B5| = -0.006799 (derived).
- B3 keeps of the B5-B2 gain (16O): e6 IMSRG2 0.900, N7 0.969; e8 IMSRG2 0.610, N7 0.503 (derived).

**Table 4: checks (measured, out.txt and .flow_Rank0 of the 16 runs with rc 0; script output)**

| Check | Result |
|---|---|
| EHF = -94.5768920 | pass in all 16 runs |
| "Mass != Tr(rho)" lines | 0 in all |
| "BCH_Transform not converged" lines | 0 in all |
| Final ||eta|| (< 1e-3) | pass: N7 8.4e-4 to 9.9e-4 (max B5 e6, 9.895e-4); I2 8.2e-4 to 9.98e-4 (max B3 e6, 9.978e-4) |
| Three energies (out.txt Core Energy, last flow row in out.txt, last row of .flow_Rank0) | equal to 1e-6 in all 16 runs (I took these three as the "three Core Energies"; out.txt holds only one "Core Energy" line per run) |

Omega splits, N7 runs: s of the last step before the ||Omega_2|| drop (rows of .flow_Rank0, drop below half) (measured):
- B1 e6: 3 splits (1.91, 2.74, 4.24); B1 e8: 5 (1.22, 1.61, 2.17, 3.09, 4.59).
- B4 e6: 6 (0.81 ... 4.23); B4 e8: 7 (0.74 ... 5.15).
- B2 e6: 11 (0.09 ... 4.37); B2 e8: 12 (0.08 ... 4.64).
- B5 e6: 11 (0.09 ... 4.37); B3 e6: 11 (0.09 ... 4.23).
- Yes, the bases split differently: B1 splits first at s = 1.9 (e6) and 1.2 (e8); B2, B5, B3 start at s about 0.09; B4 at about 0.8. The number of splits is 3-12.

**Table 5: cost of N7 runs (measured: wall from time.txt, steps = last flow index)**

| basis | e | wall (s) | flow steps | s/step |
|---|---|---|---|---|
| B1 | 6 | 3592 | 43 | 83.5 |
| B1 | 8 | 6082 | 50 | 121.6 |
| B4 | 6 | 3015 | 40 | 75.4 |
| B4 | 8 | 5387 | 48 | 112.2 |
| B2 | 6 | 3263 | 40 | 81.6 |
| B2 | 8 | 5409 | 45 | 120.2 |
| B5 | 6 | 3233 | 42 | 77.0 |
| B3 | 6 | 3524 | 42 | 83.9 |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle23_ca.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/total_ca_cycle23.csv, this file.

Not done or not verified: B5 e8 and B3 e8 (N7 running); all e8 comparisons involving them. The 16O "kept" fractions and |step| differences were computed by hand from the CSV, not by the script.

Notes: The 40Ca energies at e6 (-272 to -281 IMSRG2) change by -40 to -46 MeV from e6 to e8; the e_small steps are large compared with 16O (-2 to -4). Not followed up. The script has an unused helper `row` (harmless).

Next: Run `python3 -I /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle23_ca.py` again when the B5 and B3 e8 N7 runs have rc 0, to complete the e8 rows.

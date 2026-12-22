All checks pass for all 70 runs used (30 for 40Ca, 40 for 16O); 40Ca B3 dE_N7 = 3.791747 / 3.691273 / 3.645589 at e6/e8/e10 agrees with the director's 3.792 / 3.691 / 3.646 to 0.001 MeV, and the route miss at e8 is below 0.075 MeV for 40Ca in all bases and below 0.013 MeV for 16O.

Task Q3-27-B. Done check: pass (both CSVs exist; steps 1 to 4 below; no run failed a check).

Settings: NNLOsat, x10 bases, default splitting. 40Ca (4,9), N7 = t4 E9; 16O (4,12), N7 = t4 E12. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis and e_small. All values measured (Core Energy last line of out.txt), differences derived. Energies in MeV. Runs: 40Ca e10 in R/q3-nnlo-e10, e6/e8 in R/q3-ca-nnlo2; 16O e10 in R/q3-nnlo-e10, e4/e6/e8 in R/q3-nnlo-a (R = /pscratch/sd/h/heinzm/nat-study/runs/Q3). Run names are in the CSV column run_dirs.

## Step 1: 40Ca B3 rows (ca_e10_cycle27.csv)

| Quantity | e6 | e8 | e10 |
|---|---|---|---|
| E(I2) | -272.699105 | -314.159976 | -321.452227 |
| E(N7) | -268.907358 | -310.468703 | -317.806638 |
| dE_N7 | 3.791747 | 3.691273 | 3.645589 |

dE_N7 steps for B3: 6->8 = -0.100474; 8->10 = -0.045684; 6->10 = -0.146158. T(B3,e) = E(e)-E(e10): I2: e6 48.753122, e8 7.292251; N7: e6 48.899280, e8 7.337935. Agreement with the director's 3.792/3.691/3.646: yes (largest difference 0.0005 from rounding, below 0.001).

## 40Ca all bases (derived, ca_e10_cycle27.csv)

| Basis | dE_N7 e6 | e8 | e10 | step 6->8 | 8->10 | 6->10 | T_I2 e6 | T_I2 e8 | T_N7 e6 | T_N7 e8 |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 3.656439 | 3.532175 | 3.502828 | -0.124264 | -0.029347 | -0.153611 | 53.983756 | 8.145261 | 54.137367 | 8.174608 |
| B4 | 3.849987 | 3.691871 | 3.619212 | -0.158116 | -0.072659 | -0.230775 | 45.821464 | 5.932960 | 46.052239 | 6.005619 |
| B2 | 3.652686 | 3.587994 | 3.583246 | -0.064692 | -0.004748 | -0.069440 | 54.587168 | 8.650489 | 54.656608 | 8.655237 |
| B5 | 3.945413 | 3.839050 | 3.777126 | -0.106363 | -0.061924 | -0.168287 | 46.794230 | 6.647278 | 46.962517 | 6.709202 |
| B3 | 3.791747 | 3.691273 | 3.645589 | -0.100474 | -0.045684 | -0.146158 | 48.753122 | 7.292251 | 48.899280 | 7.337935 |

|step| differences (|B4|-|B1|; |B5|-|B2|): 6->8: 0.033852; 0.041671. 8->10: 0.043312; 0.057176.
E_N7 differences (e6/e8/e10): B4-B1 -8.003304 / -2.087165 / 0.081824; B5-B2 -7.455584 / -1.707528 / 0.238507; B3-B5 1.792276 / 0.484246 / -0.144487.
dE_N7 differences (e6/e8/e10): B4-B1 0.193548 / 0.159696 / 0.116384; B5-B2 0.292727 / 0.251056 / 0.193880; B3-B5 -0.153666 / -0.147777 / -0.131537.

## Step 2: route miss, 40Ca = [E_I2(10)+dE(e)] - E_N7(10) (equals dE(e)-dE(10))

| Basis | e6 | e8 |
|---|---|---|
| B1 | 0.153611 | 0.029347 |
| B4 | 0.230775 | 0.072659 |
| B2 | 0.069440 | 0.004748 |
| B5 | 0.168287 | 0.061924 |
| B3 | 0.146158 | 0.045684 |

## Step 3: 16O (4,12) (o16_e10_cycle27.csv)

| Basis | quantity | e4 | e6 | e8 | e10 |
|---|---|---|---|---|---|
| B1 | E(I2) | -104.995470 | -121.159082 | -124.350808 | -124.599794 |
| B1 | E(N7) | -103.560485 | -119.921788 | -123.078318 | -123.320124 |
| B1 | dE_N7 | 1.434985 | 1.237294 | 1.272490 | 1.279670 |
| B4 | E(I2) | -105.984371 | -122.548559 | -124.492975 | -124.602926 |
| B4 | E(N7) | -104.360747 | -121.137898 | -123.123080 | -123.239172 |
| B4 | dE_N7 | 1.623624 | 1.410661 | 1.369895 | 1.363754 |
| B2 | E(I2) | -101.924061 | -119.072694 | -122.978079 | -123.258689 |
| B2 | E(N7) | -100.322083 | -117.482262 | -121.238737 | -121.507218 |
| B2 | dE_N7 | 1.601978 | 1.590432 | 1.739342 | 1.751471 |
| B5 | E(I2) | -103.501414 | -120.615727 | -123.102388 | -123.312875 |
| B5 | E(N7) | -101.539112 | -118.622789 | -121.092660 | -121.305350 |
| B5 | dE_N7 | 1.962302 | 1.992938 | 2.009728 | 2.007525 |
| B3 | E(I2) | -103.008031 | -120.461498 | -123.053850 | -123.234394 |
| B3 | E(N7) | -101.043028 | -118.573039 | -121.157013 | -121.341144 |
| B3 | dE_N7 | 1.965003 | 1.888459 | 1.896837 | 1.893250 |

dE_N7 steps and T (derived):

| Basis | step 4->6 | 6->8 | 8->10 | T_I2 e4 | e6 | e8 | T_N7 e4 | e6 | e8 | route miss e6 | e8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | -0.197691 | 0.035196 | 0.007180 | 19.604324 | 3.440712 | 0.248986 | 19.759639 | 3.398336 | 0.241806 | -0.042376 | -0.007180 |
| B4 | -0.212963 | -0.040766 | -0.006141 | 18.618555 | 2.054367 | 0.109951 | 18.878425 | 2.101274 | 0.116092 | 0.046907 | 0.006141 |
| B2 | -0.011546 | 0.148910 | 0.012129 | 21.334628 | 4.185995 | 0.280610 | 21.185135 | 4.024956 | 0.268481 | -0.161039 | -0.012129 |
| B5 | 0.030636 | 0.016790 | -0.002203 | 19.811461 | 2.697148 | 0.210487 | 19.766238 | 2.682561 | 0.212690 | -0.014587 | 0.002203 |
| B3 | -0.076544 | 0.008378 | -0.003587 | 20.226363 | 2.772896 | 0.180544 | 20.298116 | 2.768105 | 0.184131 | -0.004791 | 0.003587 |

|step| differences |B4|-|B1| (4->6 / 6->8 / 8->10): 0.015272 / 0.005570 / -0.001039. |B5|-|B2|: 0.019090 / -0.132120 / -0.009926.
Differences at e4/e6/e8/e10:
- E_N7 B4-B1: -0.800262 / -1.216110 / -0.044762 / 0.080952
- E_N7 B5-B2: -1.217029 / -1.140527 / 0.146077 / 0.201868
- E_N7 B3-B5: 0.496084 / 0.049750 / -0.064353 / -0.035794
- dE_N7 B4-B1: 0.188639 / 0.173367 / 0.097405 / 0.084084
- dE_N7 B5-B2: 0.360324 / 0.402506 / 0.270386 / 0.256054
- dE_N7 B3-B5: 0.002701 / -0.104479 / -0.112891 / -0.114275

## Step 4: checks of all e10 runs (and, same script, e4 to e8): pass

- Final ||eta|| < 1e-3: all 70 runs pass (largest 1.000e-03 printed, O16 B2 I2 e10; it passed the strict test, so it is just below 1e-3).
- "Mass != Tr(rho)" lines: 0 in every run.
- "BCH_Transform not converged" lines: 0 in every run.
- EHF: 40Ca -94.5768920 in all runs (equals reference). 16O -41.5170996 in all five bases at e10 and in all e4 to e8 runs (spread 0.0, within 1e-6).
- args.txt e8 vs e10: differ only in emax_imsrg, flowfile, intfile (I2) and plus scratch (N7); PASS for all 10 pairs per nucleus.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle27_e10.py, data/ca_e10_cycle27.csv, data/o16_e10_cycle27.csv, tasks/Q3-27-B/RESULT.md (all under that thread directory).

Not done or not verified: none. The script's raw print output was not saved to a file (re-run the script to see it).

Notes: O16 B2 I2 e10 final ||eta|| is 1.000e-03 to 4 digits but passed the strict < 1e-3 test; it is the closest to the limit.
Notes: 16O route miss has mixed signs (B1, B2, B5, B3 at e6 negative), 40Ca all positive.

Next: lead to use the route miss tables (40Ca e8 miss 0.005 to 0.073, 16O e8 miss at most 0.012) for the e8-versus-e10 route decision.

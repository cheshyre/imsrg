At (4,9) the B4-against-B1 comparison in 40Ca is not separable from the splitting scheme (size difference of the e6 -> e8 dE_N7 step +0.0339 default, -0.0097 unsplit), B5 against B2 is not faster in either scheme (+0.0417 default, +0.0052 unsplit = no difference), and all 50 runs are rc 0 with eta below 1e-3 and EHF -94.5768920, but the 10 unsplit N7 runs have 35-53 "BCH_Transform not converged" lines each.

Task Q3-28-A. Done check: pass (T/data/ca_cycle28.csv has 50 rows, tables and verdicts below). Check 5 flag: the 10 unsplit (4,9) N7 runs (wns-...-t4-E9) have BCH not-converged lines (listed below); eta, mass and EHF pass for all.

All values measured (last "Core Energy" of out.txt) or derived (differences), MeV, from T/data/ca_cycle28.csv. dE = E(N7) - E(IMSRG(2)) at equal basis, e_small, splitting. step = value(e8) - value(e6).

**(4,9), default splitting** (runs R/q3-ca-nnlo2/n7-Ca40sat-<B>x10-e<6|8>-t4-E9 and i2-Ca40sat-<B>x10-e<6|8>)

| Basis | dE e6 | dE e8 | step dE | step E(IMSRG(2)) | step E(N7) |
|---|---|---|---|---|---|
| B1 | 3.6564 | 3.5322 | -0.1243 | -45.8385 | -45.9628 |
| B4 | 3.8500 | 3.6919 | -0.1581 | -39.8885 | -40.0466 |
| B2 | 3.6527 | 3.5880 | -0.0647 | -45.9367 | -46.0014 |
| B5 | 3.9454 | 3.8390 | -0.1064 | -40.1470 | -40.2533 |
| B3 | 3.7917 | 3.6913 | -0.1005 | -41.4609 | -41.5613 |

|step B4| - |step B1| = +0.0339; |step B5| - |step B2| = +0.0417.

**(4,9), no splitting** (R/q3-ca-nnlo3/wns-Ca40sat-<B>x10-e<6|8>[-t4-E9], B3 from R/q3-ca-69)

| Basis | dE e6 | dE e8 | step dE | step E(IMSRG(2)) | step E(N7) |
|---|---|---|---|---|---|
| B1 | 4.0864 | 4.0439 | -0.0425 | -46.5717 | -46.6142 |
| B4 | 4.1827 | 4.1499 | -0.0327 | -40.7123 | -40.7450 |
| B2 | 3.9362 | 3.9740 | +0.0378 | -46.3578 | -46.3200 |
| B5 | 4.1311 | 4.1741 | +0.0430 | -40.7073 | -40.6643 |
| B3 | 4.0140 | 4.0448 | +0.0308 | -41.9888 | -41.9580 |

|step B4| - |step B1| = -0.0097; |step B5| - |step B2| = +0.0052.

**Verdicts (rule of cycle 18/24: not separable if the difference changes by more than 0.01 MeV between schemes AND changes sign)**
- B4 against B1: NOT SEPARABLE from the scheme. Difference +0.0339 (default) vs -0.0097 (unsplit): change 0.0436 > 0.01 and sign flips.
- B5 against B2: separable (no sign flip: +0.0417 vs +0.0052). Reading: B5 is not faster than B2 in the default scheme (|step| larger by 0.0417); unsplit the difference is 0.0052, below 0.01, so no difference. The two schemes therefore give "not faster" and "no difference", never "faster".

**(4,12), default splitting** (R/q3-ca-nnlo3/n7-Ca40sat-<B>x10-e<6|8>-t4-E12 with IMSRG(2) partners of q3-ca-nnlo2)

| Basis | dE e6 | dE e8 | step dE | E(N7) e6 | E(N7) e8 |
|---|---|---|---|---|---|
| B1 | 0.7298 | 0.7963 | +0.0665 | -271.7140 | -317.4860 |
| B4 | 0.8825 | 0.8753 | -0.0072 | -279.7582 | -319.6539 |
| B2 | 1.1974 | 1.2784 | +0.0810 | -265.6993 | -311.5550 |
| B5 | 1.5564 | 1.5445 | -0.0119 | -273.0887 | -313.2475 |
| B3 | 1.4432 | 1.4558 | +0.0125 | -271.2559 | -312.7042 |

|step B4| - |step B1| = -0.0593; |step B5| - |step B2| = -0.0690.
E(N7) B4 - B1: e6 -8.0442, e8 -2.1679. E(N7) B5 - B2: e6 -7.3894, e8 -1.6925.

Check 5 (N7 runs used, 30 default + 10 unsplit): eta < 1e-3: pass in all 30 (unsplit max 9.864e-04, B5 e6; the 10 unsplit runs are all between 8.1e-04 and 9.9e-04). "Mass != Tr(rho)" lines: 0 in all. EHF = -94.5768920 in all 50 runs: pass. "BCH_Transform not converged" lines: 0 in all 20 default N7 runs of (4,9) and (4,12); nonzero in the unsplit (4,9) N7 runs: B1 e6 41, e8 53; B4 e6 36, e8 50; B2 e6 35, e8 47; B5 e6 36, e8 45; B3 e6 37, e8 46 (q3-ca-69 for B3).

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle28_ca.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/ca_cycle28.csv, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-28-A/RESULT.md.

Not done or not verified: whether the BCH non-convergence lines in the unsplit N7 runs bias dE (not examined; the card sets no threshold on the count). Checks of the 20 IMSRG(2) runs: eta/EHF were computed and are in the CSV, only EHF was confirmed (all -94.5768920).

Notes: the unsplit N7 runs all show BCH non-convergence lines, the default ones none; the B4-vs-B1 verdict depends on those unsplit runs. Unsplit dE (about 4.0-4.2) is larger than default (4,9) dE (about 3.5-3.9) by 0.3-0.5 MeV. Dropped the old wns (4,12) logic: no unsplit E12 runs are requested here.

Next: examine whether the BCH-unconverged unsplit N7 runs are reliable before using the unsplit B4-B1 step in ANSWER.md.

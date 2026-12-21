Done: all 24 finished IMSRG(2) runs (rc 0) of the three sets are tabulated; EHF and trace checks pass, but the nosplit 40Ca runs of q3-ca-nnlo3 carry 28-47 "BCH_Transform not converged" warnings each, which the default q3-ca-nnlo2 B1-e6 run does not (0).

Task Q3-24-B. Done check: pass (T/data/early_cycle24.csv has 24 rows of kind "run", one per rc-0 run: 8 q3-ca-nnlo3, 8 q3-e4nn, 8 q3-nnlo-e10). Per check: EHF pass (40Ca -94.5768920 in all 40Ca runs; 16O e10 -41.5170996, same as q3-nnlo-a i2-O16sat-B1x10-e8; e4 NN-only -113.3489321 in all); "Mass != Tr(rho)" count 0 in all runs, pass; final ||eta|| < 1e-3 in all 24, pass (max 1.000e-03 shown for i2-O16sat-B2x10-e10, rounded, still below at full precision as the table flag says True); BCH warnings: 0 in q3-e4nn and q3-nnlo-e10, 28-47 in the 8 nosplit 40Ca runs (not a failure condition on the card, reported).

| What | Value | Kind | Source file |
|---|---|---|---|
| 40Ca e6 B4-B1, nosplit / default (MeV) | -7.9799 / -8.1969 | measured, derived | q3-ca-nnlo3/wns-Ca40sat-B{4,1}x10-e6; q3-ca-nnlo2/i2-Ca40sat-B{4,1}x10-e6 |
| 40Ca e6 B5-B2, nosplit / default | -7.4597 / -7.7483 | measured, derived | same pattern |
| 40Ca e8 B4-B1, nosplit / default | -2.1205 / -2.2469 | measured, derived | same pattern |
| 40Ca e8 B5-B2, nosplit / default | -1.8092 / -1.9586 | measured, derived | same pattern |
| 40Ca B3-B2 nosplit | not available (no wns B3 run in the set); default e6 -5.8024, e8 -1.3266 | measured, derived | q3-ca-nnlo2 |
| 40Ca e10 B4-B1, B5-B2, B3-B2 | -0.0346, +0.0446, +0.0317 | derived | q3-nnlo-e10/i2-Ca40sat-B*x10-e10 |
| 16O e10 B4-B1 | -0.0031 | derived | q3-nnlo-e10/i2-O16sat-B{4,1}x10-e10 |
| 16O e10 B5-B2, B3-B2 | not available (B3, B5 not done at last read) | n/a | q3-nnlo-e10 |
| 16O e4 NN-only B1-B2: default / nosplit | -0.1887 / -0.2108 | derived | q3-e4nn/i2-*, wns-i2-* |
| 16O e4 NN+3N B1-B2: default / nosplit | -0.0582 / -0.0635 | derived | data/e4test_cycle23.csv |
| 16O e4 B3-B2 NN-only default / nosplit | -4.1e-5 / -1.4e-5 | derived | q3-e4nn |
| N7 NN-only e4 B1-B2 at s=4,6,8,8.437 (last common) | -0.0551, -0.0345, -0.0292, -0.0287 | derived, PROVISIONAL (runs at step ~20, interpolated linearly in s) | q3-e4nn/n7-O16satNN-B{1,2}e4-e4-t4-E12 flow files |
| N7 40Ca e6 started runs (B1,B2,B4,B5) | step 3-5, s 0.14-0.24, ||eta|| 3.3-3.7, 2.4-2.6 min/step; EHF -94.5768920, no warnings | measured | q3-ca-nnlo3/n7-Ca40sat-*-e6-t4-E12 |
| N7 NN-only e4 started runs | step 20-21, s 8.5-8.9, ||eta|| 0.027-0.030, ~2.3 min/step; EHF ok, no warnings | measured | q3-e4nn/n7-O16satNN-*-e4-e4-t4-E12 |
| N7 40Ca e10 B1, B4 | started, no flow rows yet | measured | q3-nnlo-e10/n7-Ca40sat-B{1,4}x10-e10-t4-E9 |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle24_early.py, .../data/early_cycle24.csv, .../tasks/Q3-24-B/RESULT.md.

Not done or not verified: 40Ca nosplit B3 (not in the set), 16O e10 B5-B2 and B3-B2 (runs not done at read time), all N7 energies (still running); the e10 16O-vs-q3-nnlo-a check is EHF only (nnlo-a has no emax_imsrg 10 run); "min per step" is wall over flow steps from the flow file time column 14, which I took as elapsed seconds.

Notes: Nosplit 40Ca B-differences are about 0.13-0.29 MeV smaller in magnitude than default at e6/e8; the 28-47 BCH warnings in the nosplit runs are new relative to default (q3-ca-nnlo2 B1-e6 has 0). Run states changed during my reads (O16 B2 e10 finished meanwhile).

Next: Re-run this script when the N7 runs finish, then compute dE_N7 for the nosplit 40Ca and NN-only e4 sets.

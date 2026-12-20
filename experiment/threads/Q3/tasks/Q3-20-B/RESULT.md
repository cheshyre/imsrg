The cycle 20 table ran: 36 finished runs, 15 dE rows (11 new N7 runs since cycle19, none of the cycle19 rows changed), and at (4,12) the e_small 4 to 6 step of dE_N7 is -0.198 (B1), -0.012 (B2), -0.213 (B4) MeV, so |B4| - |B1| = 0.015 MeV.

Task Q3-20-B. Done check: pass (tables of steps 2 and 3 and all checks below).

Settings: default splitting, NNLOsat hw16, emax=10, A=16, eta_criterion 1e-3. dE_N7 = E(N7) - E(IMSRG(2)). All rows rc=0.

New runs vs cycle19 (derived, diff of CSVs): n7 B1 e4 E12, B1 e6 E12, B2 e4 E12, B2 e6 E12, B3 e4 E12, B3 e6 (4,9), B4 e4 E12, B4 e6 E12, B5 e4 E12 (all t=4), and B2 e8, B5 e8 at (6,9). Existing cycle19 rows: diff shows only additions.

Step 2: dE table (MeV, measured from nnlo_dE_cycle20.csv). Format (t,E).

| basis | e_small | (t,E) | E(N7) | E(IMSRG(2)) | dE_N7 |
|---|---|---|---|---|---|
| B1 | 4 | (4,12) | -103.560485 | -104.995470 | 1.434985 |
| B1 | 6 | (4,9) | -119.321734 | -121.159082 | 1.837348 |
| B1 | 6 | (4,12) | -119.921788 | -121.159082 | 1.237294 |
| B2 | 4 | (4,12) | -100.322083 | -101.924061 | 1.601978 |
| B2 | 6 | (4,9) | -116.935763 | -119.072694 | 2.136931 |
| B2 | 6 | (4,12) | -117.482262 | -119.072694 | 1.590432 |
| B2 | 8 | (6,9) | -119.399434 | -122.978079 | 3.578645 |
| B3 | 4 | (4,12) | -101.043028 | -103.008031 | 1.965003 |
| B3 | 6 | (4,9) | -118.037831 | -120.461498 | 2.423667 |
| B4 | 4 | (4,12) | -104.360747 | -105.984371 | 1.623624 |
| B4 | 6 | (4,9) | -120.518327 | -122.548559 | 2.030232 |
| B4 | 6 | (4,12) | -121.137898 | -122.548559 | 1.410661 |
| B5 | 4 | (4,12) | -101.539112 | -103.501414 | 1.962302 |
| B5 | 6 | (4,9) | -118.072955 | -120.615727 | 2.542772 |
| B5 | 8 | (6,9) | -119.297417 | -123.102388 | 3.804971 |

Steps file (nnlo_steps_cycle20.csv, measured/derived):

| basis | step | dE from | dE to | step value |
|---|---|---|---|---|
| B1 | (4,9)->(4,12) at e6 | 1.837348 | 1.237294 | -0.600054 |
| B1 | e4->e6 at (4,12) | 1.434985 | 1.237294 | -0.197691 |
| B2 | (4,9)->(4,12) at e6 | 2.136931 | 1.590432 | -0.546499 |
| B2 | e4->e6 at (4,12) | 1.601978 | 1.590432 | -0.011546 |
| B4 | (4,9)->(4,12) at e6 | 2.030232 | 1.410661 | -0.619571 |
| B4 | e4->e6 at (4,12) | 1.623624 | 1.410661 | -0.212963 |

Differences of absolute step values (derived, steps file): |B4| - |B1| = 0.019517 at (4,9)->(4,12) e6, and 0.015272 at e4->e6 (4,12). |B5| - |B2| and |B3| - |B5| do not exist: B3 and B5 have no (4,12) run at e6 (only (4,9)), and the steps file has no row for them.

Step 3: total energy steps e4 -> e6 at (4,12), MeV (derived from the energies above). 6 -> 8 does not exist at (4,12): e8 N7 runs are (6,9) only, and the e8 partners are IMSRG(2) only.

| basis | step E(N7) | step E(IMSRG(2)) |
|---|---|---|
| B1 | -16.361303 | -16.163612 |
| B2 | -17.160179 | -17.148633 |
| B4 | -16.777151 | -16.564188 |
| B3, B5 | not available (no e6 (4,12) N7 run) | partner e4 to e6: B3 -17.453, B5 -17.114 (derived) |

Checks:
- (a) last ||eta|| vs 1e-3: all 36 finished runs are below it (maximum 9.952e-04, run n7 B2 e6 (4,12); source nnlo_runs_cycle20.csv). None above.
- (b) Omega splits, counted as "Omega written to file" lines in out.txt (assumed to equal the splits): the 8 N7 runs at (4,12) with rc=0 wrote 6 (all e_small 4: B1,B2,B3,B4,B5) or 7 (e_small 6: B1,B2,B4); their IMSRG(2) partners wrote 0 in all 8 cases.
- (c) Core Energy last line in out.txt equals CSV to all six digits for N7 B1 e4, B4 e6, B2 e6 (-103.560485, -121.137898, -117.482262) and IMSRG(2) B1 e4, B4 e6, B2 e6 (-104.995470, -122.548559, -119.072694). Passed.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/nnlo_runs_cycle20.csv, nnlo_dE_cycle20.csv, nnlo_steps_cycle20.csv, and this file.

Not done or not verified: B3 and B5 e6 (4,12) runs are not finished (no rc in their run directories), so steps for B3 and B5 are missing. The dE row B3 e6 (4,9) uses the cycle20 table's E=9.

Notes: the runs CSV includes six wns-i2 runs that carry scheme "default"; I did not check them.

Next: wait for B3 and B5 e6 (4,12), then compute |B5| - |B2| and |B3| - |B5|.

The reader T/tools/nnlo_table.py runs without error on the 25 finished NNLOsat runs (19 default-scheme, 6 no-splitting), gives 4 dE_N7 rows (all at (4,9), e_small 6, default scheme), and all three checks pass; the step table is empty (no run pair at equal settings finished yet).

Task Q3-19-B. Done check: pass (`python3 T/tools/nnlo_table.py cycle19` printed "runs 25 dE rows 4 step rows 0"; tables and checks below).

E(IMSRG(2)) in MeV, 16O NNLOsat, measured (Core Energy, last line of out.txt), source T/data/nnlo_runs_cycle19.csv:

| Basis | default e4 | default e6 | default e8 | none e4 | none e6 | none e8 |
|---|---|---|---|---|---|---|
| B1 | -104.995470 | -121.159082 | -124.350808 | -105.404074 | -121.878819 | -125.253541 |
| B2 | -101.924061 | -119.072694 | -122.978079 | not finished | not finished | not finished |
| B3 | -103.008031 | -120.461498 | -123.053850 | not run | not run | not run |
| B4 | -105.984371 | -122.548559 | -124.492975 | -106.249800 | -123.191490 | -125.333538 |
| B5 | -103.501414 | -120.615727 | -123.102388 | not finished | not finished | not finished |

(No-splitting B3 is not in the q3-nnlo-ns set; B2 and B5 no-splitting runs have no rc 0 yet.)

N7 at (t,E) = (4,9), e_small 6, default scheme (source T/data/nnlo_dE_cycle19.csv; dE_N7 derived = E(N7) - E(IMSRG(2))):

| Basis | E(N7) | E(IMSRG(2)) | dE_N7 |
|---|---|---|---|
| B1 | -119.321734 | -121.159082 | 1.837348 |
| B2 | -116.935763 | -119.072694 | 2.136931 |
| B4 | -120.518327 | -122.548559 | 2.030232 |
| B5 | -118.072955 | -120.615727 | 2.542772 |
| B3 | not finished | | |

Checks:
- (a) last ||eta|| (defined as sqrt(Eta_1^2+Eta_2^2+Eta_3^2) of the last flow row; measured) against 1e-3: all 25 runs are below; the largest is 9.934e-04 (i2-O16sat-B4x10-e6). Runs above: none. Source: nnlo_runs_cycle19.csv.
- (b) density-read line in out.txt of every finished B4 and B5 run (11 runs: i2 B4/B5 e4/e6/e8, n7 B4/B5 e6 (4,9), wns-i2 B4 e4/e6/e8): all report "skipped 0" and "trace 16.0000000". Pass.
- (c) Core Energy against CSV by eye: n7 B1 e6 -119.321734, n7 B5 e6 -118.072955, i2 B1 e6 -121.159082, wns-i2 B4 e8 -125.333538 all equal the CSV values. Pass.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/nnlo_table.py; data/nnlo_runs_cycle19.csv; data/nnlo_dE_cycle19.csv; data/nnlo_steps_cycle19.csv (header only); tasks/Q3-19-B/RESULT.md (all under T).

Not done or not verified: step table (e_small and truncation steps, and the B4-B1, B5-B2, B3-B5 differences) is empty until more N7 runs finish. Only e_small 4/6/8 steps at (4,12) and (4,9) and truncation steps are coded; the script was not exercised on non-empty step data.

Notes: B5 e6 (4,9) N7 is the largest dE_N7 (2.54 MeV) of the four, single point, not followed up. The ||eta|| definition (3-component norm) is my choice; the card did not define it.

Next: rerun `python3 T/tools/nnlo_table.py cycle20` after the remaining N7 runs (q3-nnlo-a, -b, -ns) finish and read the step table.

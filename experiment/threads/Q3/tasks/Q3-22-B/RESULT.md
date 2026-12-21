Done: cycle22 tables written (7 new runs, all cycle21 rows unchanged); at (6,9) e6 dE_N7 is B1 3.073, B4 3.270, B2 3.438, B5 3.809, B3 3.788 MeV, and the emax-4 default-scheme Core Energy offsets are B0-B2 = -233.9 keV, B1-B2 = -58.2 keV, B3-B2 = -0.1 keV (EHF identical in all).

Task Q3-22-B. Done check: pass (tables of steps 2 to 4 and checks below).

T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. All energies in MeV unless "keV". Kind is "measured" for values read from CSV/out.txt, "derived" for differences I computed from them. Settings equal within each comparison: same (t,E), same e_small, default splitting unless "none".

Step 1. `python3 T/tools/nnlo_table.py cycle22` gave runs 69, dE rows 42, step rows 61. Diff of cycle21 against cycle22 files: 0 removed or changed lines in runs, dE and steps (measured, T/data/nnlo_*_cycle2{1,2}.csv). New rows in nnlo_runs: R/q3-nnlo-a/n7-O16sat-B3x10-e6-t6-E9, R/q3-nnlo-a/n7-O16sat-B5x10-e6-t6-E9, R/q3-nnlo-ns/wns-i2-O16sat-B5x10-e4, -e6, -e8, R/q3-nnlo-ns/wns-n7-O16sat-B2x10-e4-t4-E12, R/q3-nnlo-ns/wns-n7-O16sat-B2x10-e6-t4-E12. In nnlo_dE the new rows are the two (6,9) runs and the two B2 unsplit runs.

Step 2. Default splitting, (6,9). Source T/data/total_nnlo_cycle22.csv (written by T/tools/cycle22_total_nnlo.py). Total_nnlo has 77 lines; the 6 new lines versus cycle21 are the (6,9) e6 B3/B5 values and diffs and the e6->e8 steps for B3/B5 (derived).

(6,9) e6 (measured):
| basis | E(IMSRG2) | E(N7) | dE_N7 |
|---|---|---|---|
| B1 | -121.159 | -118.086 | 3.073 |
| B4 | -122.549 | -119.278 | 3.270 |
| B2 | -119.073 | -115.635 | 3.438 |
| B5 | -120.616 | -116.807 | 3.809 |
| B3 | -120.461 | -116.673 | 3.788 |
| B4-B1 (derived) | -1.389 | -1.192 | 0.197 |
| B5-B2 (derived) | -1.543 | -1.172 | 0.371 |
| B3-B5 (derived) | 0.154 | 0.133 | -0.021 |

(6,9) e8 (measured):
| basis | E(IMSRG2) | E(N7) | dE_N7 |
|---|---|---|---|
| B1 | -124.351 | -121.327 | 3.023 |
| B4 | -124.493 | -121.334 | 3.159 |
| B2 | -122.978 | -119.399 | 3.579 |
| B5 | -123.102 | -119.297 | 3.805 |
| B3 | -123.054 | -119.329 | 3.724 |
| B4-B1 (derived) | -0.142 | -0.007 | 0.135 |
| B5-B2 (derived) | -0.124 | 0.102 | 0.226 |
| B3-B5 (derived) | 0.049 | -0.032 | -0.081 |

Steps e6->e8 at (6,9) (derived, total_nnlo_cycle22.csv):
| basis | step E(N7) | step dE_N7 |
|---|---|---|
| B1 | -3.241 | -0.050 |
| B4 | -2.056 | -0.112 |
| B2 | -3.764 | +0.141 |
| B5 | -2.491 | -0.004 |
| B3 | -2.656 | -0.064 |

|B|-|B| of the dE_N7 step e6->e8 (derived; (4,9),(4,12) from T/data/nnlo_steps_cycle22.csv, (6,9) from the table above):
| space | |B4|-|B1| | |B5|-|B2| | |B3|-|B5| |
|---|---|---|---|
| (4,9) | 0.011 | -0.126 | -0.007 |
| (6,9) | 0.062 | -0.137 | 0.060 |
| (4,12) | 0.006 | -0.132 | -0.008 |

Truncation steps of dE_N7 (derived, nnlo_steps_cycle22.csv), (4,9)->(4,12) / (4,9)->(6,9):
| basis | e6 (4,9)->(4,12) | e8 (4,9)->(4,12) | e6 (4,9)->(6,9) | e8 (4,9)->(6,9) |
|---|---|---|---|---|
| B1 | -0.600 | -0.595 | 1.236 | 1.156 |
| B4 | -0.620 | -0.619 | 1.240 | 1.170 |
| B2 | -0.546 | -0.542 | 1.301 | 1.297 |
| B5 | -0.550 | -0.552 | 1.266 | 1.243 |
| B3 | -0.535 | -0.539 | 1.364 | 1.289 |

Other spaces, dE_N7 (measured): (4,9) e6 B1 1.837, B4 2.030, B2 2.137, B5 2.543, B3 2.424; e8 1.867, 1.989, 2.282, 2.562, 2.436. (4,12) e6 1.237, 1.411, 1.590, 1.993, 1.888; e8 1.272, 1.370, 1.739, 2.010, 1.897. Full in total_nnlo_cycle22.csv.

Step 3. No splitting (scheme none), (4,12), finished runs with rc 0 only (measured; R/q3-nnlo-ns/wns-n7-*, R/q3-nnlo-a/n7-*). Steps are derived.
| basis | E(N7) none e4/e6/e8 | dE none e4/e6/e8 | E(N7) default e4/e6/e8 | dE default e4/e6/e8 |
|---|---|---|---|---|
| B1 | -103.726 / -120.296 / -123.568 | 1.678 / 1.582 / 1.685 | -103.560 / -119.922 / -123.078 | 1.435 / 1.237 / 1.272 |
| B4 | -104.525 / -121.519 / not finished | 1.725 / 1.673 / not finished | -104.361 / -121.138 / -123.123 | 1.624 / 1.411 / 1.370 |
| B2 | -100.455 / -117.778 / not finished | 1.752 / 1.855 / not finished | -100.322 / -117.482 / -121.239 | 1.602 / 1.590 / 1.739 |
| B5 | not finished | not finished | -101.539 / -118.623 / -121.093 | 1.962 / 1.993 / 2.010 |

Steps e4->e6 / e6->e8, none vs default:
| basis | E(N7) none | E(N7) default | dE none | dE default |
|---|---|---|---|---|
| B1 | -16.570 / -3.272 | -16.361 / -3.157 | -0.096 / +0.103 | -0.198 / +0.035 |
| B4 | -16.994 / n.f. | -16.777 / -1.985 (derived: -123.123+121.138) | -0.052 / n.f. | -0.213 / -0.041 |
| B2 | -17.323 / n.f. | -17.160 / -3.757 (derived: -121.239+117.482) | +0.102 / n.f. | -0.012 / +0.149 |
| B5 | n.f. | -17.084 / -2.470 (derived) | n.f. | +0.031 / +0.017 |

B5 unsplit N7 runs (e4, e6, e8) have an empty rc, B2 e8 and B4 e8 unsplit N7 also: left out (not finished). The unsplit B5 IMSRG(2) runs (wns-i2-O16sat-B5x10-e4/e6/e8, rc 0) are in nnlo_runs_cycle22.csv.

"BCH_Transform not converged" lines per unsplit N7 out.txt used (measured, grep -c): B1 e4 34, B1 e6 30, B1 e8 34, B2 e4 25, B2 e6 29, B4 e4 31, B4 e6 28 (R/q3-nnlo-ns/wns-n7-O16sat-<basis>x10-e<e>-t4-E12/out.txt).

Step 4. emax-4 IMSRG(2) test, R/q3-e4test (i2-* default, wns-i2-* none), all 8 rc 0, CSV T/data/e4test_i2_cycle22.csv. EHF = -39.2276477 in all 8 runs (measured), so the offsets sit entirely in Core Energy.
| basis | Core Energy default | Core Energy none |
|---|---|---|
| B0 | -90.559613 | -90.985746 |
| B1 | -90.383900 | -91.051373 |
| B2 | -90.325665 | -90.987829 |
| B3 | -90.325794 | -90.987830 |

Offsets (derived, keV): default B0-B2 = -233.9, B1-B2 = -58.2, B3-B2 = -0.1; none B0-B2 = +2.1, B1-B2 = -63.5, B3-B2 = -0.0. N7 runs left out as asked.

Step 5. Checks.
- Last ||eta|| of the two new (6,9) runs (out.txt last flow line, norm of Eta_1, Eta_2, Eta_3 columns; matches last_eta in nnlo_runs_cycle22.csv): B3 9.287e-04, B5 8.676e-04; both below 1e-3: pass. Both reached s = 16.89 and 16.42 with 40 and 39 steps. Run dirs R/q3-nnlo-a/n7-O16sat-B3x10-e6-t6-E9 and ...B5x10-e6-t6-E9.
- Core Energy vs out.txt, 3 random rows each: nnlo_runs_cycle22.csv (n7-O16sat-B1x10-e6-t4-E9 -119.321734, i2-O16sat-B3x10-e8 -123.053850, n7-O16sat-B4x10-e6-t4-E9 -120.518327), nnlo_dE_cycle22.csv E_N7 (n7-O16sat-B2x10-e6-t6-E9 -115.634983, wns-n7-O16sat-B1x10-e6-t4-E12 -120.296408, n7-O16sat-B1x10-e8-t4-E12 -123.078318), e4test_i2_cycle22.csv (i2-O16sat-B2e4-e4 -90.325665, wns-i2-O16sat-B0e4-e4 -90.985746, i2-O16sat-B0e4-e4 -90.559613): all 9 equal out.txt: pass. The two new (6,9) runs also match (-116.673338, -116.806537).

Jobs submitted: none.
Files written: T/data/nnlo_runs_cycle22.csv, T/data/nnlo_dE_cycle22.csv, T/data/nnlo_steps_cycle22.csv, T/data/total_nnlo_cycle22.csv, T/tools/cycle22_total_nnlo.py, T/data/e4test_i2_cycle22.csv, T/tasks/Q3-22-B/RESULT.md.

Not done or not verified: unsplit N7 for B5 (all e), and B2 e8, B4 e8 (not finished); not compared the steps e6->e8 of (4,9)/(4,12) E(N7). The e4test CSV was written by an inline Python snippet (no script file, none named on the card).

Notes: In e4test, EHF is identical in all runs, so the keV offsets are Core Energy offsets; B0 offset is -234 keV in default but +2 keV in none.

Next: when unsplit B5/B2/B4 e8 N7 runs finish, rerun the cycle22 table command and fill step 3.

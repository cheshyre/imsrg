Partly done: all 4 matrix gates pass and the 4 density costs are tabulated (w1 wall 0.44-0.59 of the default); 5 of 8 readers have dE (|dE| <= 6.0 keV), 3 (nnlosat 40Ca B4/B5h/B5f) have "partner running".

Task Q5-9-B. Done check: partly (onerun.csv has 8 rows, each with an energy or the named cause "partner running"; the 3 nnlosat 40Ca partners in trunch have no rc yet).

Matrix gate (check_c.py, orientation "rho = C gamma C^T"; trace = A, sums vs R2_p1_IMSRG / R2_n1_IMSRG in out.txt):

| Density | trace p / n (measured) | r2 sum p (check_c vs out.txt) | r2 sum n (check_c vs out.txt) | Gate |
|---|---|---|---|---|
| d_em1820_ca40_B2_eb14_ed10_w1 | 20.000000000 / 20.000000000 | 209.189631970 vs 209.189631977 | 203.879752377 vs 203.879752384 | pass |
| d_em1820_ca48_B2_eb14_ed10_w1 | 20.000000000 / 28.000000000 | 208.802140140 vs 208.802140150 | 318.871769559 vs 318.871769567 | pass |
| d_nnlosat_ca40_B2_eb14_ed10_w1 | 20.000000001 / 20.000000000 | 231.360476021 vs 231.360476026 | 225.052854576 vs 225.052854585 | pass |
| d_nnlosat_o16_B2_eb14_ed10_w1 | 8.000000000 / 8.000000000 | 54.236852304 vs 54.236852315 | 53.309645103 vs 53.309645114 | pass |

(Relative differences about 1e-10; the other orientation, C^T, does not match, as expected.) Source: runs/Q5/onerun/d_*/out.txt and check_c.py output; kind measured.

Readers (dE = E(w1) - E(partner), derived from measured IMSRG(2) energies; all args.txt identical apart from the ignored words; density gate ok/ok in all 5):

| Reader | dE keV | dRch 1e-4 fm |
|---|---|---|
| em1820_ca40_B5 | -0.146 | 0.1 |
| em1820_ca48_B5 | 0.091 | 0.2 |
| nnlosat_o16_B4 | 5.971 | 0.9 |
| nnlosat_o16_B5f | -2.865 | 0.3 |
| nnlosat_o16_B5h | -2.486 | 0.6 |
| nnlosat_ca40_B4 / B5f / B5h | partner running | partner running |

Cost of the densities (wall_s measured from time.txt Elapsed; equals nat.py runs for the w1 runs; steps = flow lines with >= 15 columns):

| Density | wall_s w1 | steps w1 | wall_s default | steps default | ratio wall | ratio steps | default directory |
|---|---|---|---|---|---|---|---|
| em1820 ca40 | 15805 | 125 | 35585 | 125 | 0.444 | 1.000 | W/runs/Q1/d10/Ca40_EM1820_B2_ebig14_edens10 |
| em1820 ca48 | 17210 | 131 | 38077 | 130 | 0.452 | 1.008 | W/runs/Q1/d10/Ca48_EM1820_B2_ebig14_edens10 |
| nnlosat ca40 | 21495 | 103 | 40944 | 102 | 0.525 | 1.010 | W/runs/Q5/trunch/d_nnlosat_ca40_B2_eb14_ed10 |
| nnlosat o16 | 13532 | 107 | 22851 | 105 | 0.592 | 1.019 | W/runs/Q5/trunch/d_nnlosat_o16_B2_eb14_ed10 |

Ratios derived. Full tables with run directories: L/data/onerun.csv, L/data/onerun.md.

Jobs submitted: none.
Files written: L/tools/onerun_table.py, L/data/onerun.csv, L/data/onerun.md, L/tasks/Q5-9-B/RESULT.md (L = /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5).

Not done or not verified: dE for nnlosat 40Ca B4/B5h/B5f (partner running; rerun onerun_table.py when trunch has rc). The default em1820 density is not in runs/Q5/trunc; its directory is W/runs/Q1/d10 (found via the product path in the partner reader's args.txt); that wall excludes the separate writer run w_* that the default route needs for the matrix, so the w1 saving is larger than the ratios shown.

Notes: the default-density wall for em1820 was taken from runs/Q1/d10 time.txt, since runs/Q5/trunc has no d_ directory.

Next: rerun `python3 L/tools/onerun_table.py` when the three nnlosat 40Ca partners finish, then judge whether |dE| <= 6 keV (o16 B4 5.97 keV is the largest) is acceptable.

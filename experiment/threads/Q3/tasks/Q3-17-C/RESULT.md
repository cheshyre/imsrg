Done: the n(1-n) cut error table is written for 20 runs, and at equal stored elements the two interpolation methods disagree on whether the density bases (B4/B5) beat the MP2 bases (B1/B2) at (4,12) 13.4M and 23.2M elements and at every comparable (6,12) point, so no advantage of the density bases is shown.

Task Q3-17-C. Done check: pass (cut_error_cycle17.csv has 20 data rows; the eight (4,12) errors at eps 1e-6 and 1e-8 equal F-Q3-015 to 0.001 MeV: B1 +0.784/+0.032, B2 +0.788/+0.033, B4 +0.451/+0.020, B5 +0.461/+0.020).

Table 1, error = E_cut - E_uncut in MeV (derived from measured Core Energy; elements measured, THREEBODY_STORAGE in out.txt of the cut run).

| Space | eps | B1 err / elem | B2 err / elem | B4 err / elem | B5 err / elem |
|---|---|---|---|---|---|
| (4,12) e_big 8 | 1e-6 | +0.7835 / 1.68M | +0.7885 / 1.68M | +0.4505 / 3.25M | +0.4614 / 3.25M |
| (4,12) e_big 8 | 1e-7 | +0.3041 / 8.89M | +0.3050 / 8.89M | +0.1391 / 13.38M | +0.1414 / 13.38M |
| (4,12) e_big 8 | 1e-8 | +0.0324 / 23.23M | +0.0326 / 23.23M | +0.0198 / 25.88M | +0.0199 / 25.88M |
| (6,12) e_big 10 | 1e-7 | +0.6045 / 17.53M | +0.6021 / 17.53M | +0.4178 / 31.99M | +0.4189 / 31.99M |
| (6,12) e_big 10 | 1e-8 | +0.1930 / 100.53M | +0.1924 / 100.53M | +0.1138 / 147.21M | +0.1139 / 147.21M |

Uncut elements: not printed in any uncut out.txt, and no control run with the cut off exists for these spaces ("not found" in column elements_uncut). Column elements_uncut_from_counting_tool (cut_counts_cycle11/12.csv, derived, not from out.txt): (4,12) 36.03M, (6,12) 473.6M for the same basis names. The cut-run element counts equal those tables for (4,12).

Table 2, ratio error(density)/error(MP2 basis) at equal elements (<1 means density basis better). "ll" = linear in (log elements, log error), "lin" = linear in (elements, error). "dis" = the two methods disagree on which basis is better. "n/a" = outside the measured range. Source: data/cut_ratio_cycle17.csv.

Density point against interpolated MP2 curve:

| Space | pair | eps (density point) | elements | ll | lin | dis |
|---|---|---|---|---|---|---|
| (4,12) | B4/B1 | 1e-6 | 3.25M | 0.836 | 0.663 | no |
| (4,12) | B4/B1 | 1e-7 | 13.38M | 1.187 | 0.635 | yes |
| (4,12) | B4/B1 | 1e-8 | 25.88M | n/a | 0.769 (uses uncut end, error 0 at 36.03M) | - |
| (4,12) | B5/B2 | 1e-6 | 3.25M | 0.852 | 0.675 | no |
| (4,12) | B5/B2 | 1e-7 | 13.38M | 1.203 | 0.644 | yes |
| (4,12) | B5/B2 | 1e-8 | 25.88M | n/a | 0.770 (uses uncut end) | - |
| (6,12) | B4/B1 | 1e-7 | 31.99M | 1.024 | 0.784 | yes |
| (6,12) | B4/B1 | 1e-8 | 147.2M | n/a | n/a | - |
| (6,12) | B5/B2 | 1e-7 | 31.99M | 1.031 | 0.789 | yes |
| (6,12) | B5/B2 | 1e-8 | 147.2M | n/a | n/a | - |

MP2 point against interpolated density curve (ratio = density error interpolated / MP2 error):

| Space | pair | eps (MP2 point) | elements | ll | lin | dis |
|---|---|---|---|---|---|---|
| (4,12) | B4/B1 | 1e-6 | 1.68M | n/a | n/a | - |
| (4,12) | B4/B1 | 1e-7 | 8.89M | 0.643 | 0.912 | no |
| (4,12) | B4/B1 | 1e-8 | 23.23M | 0.839 | 1.388 | yes |
| (4,12) | B5/B2 | 1e-6 | 1.68M | n/a | n/a | - |
| (4,12) | B5/B2 | 1e-7 | 8.89M | 0.653 | 0.929 | no |
| (4,12) | B5/B2 | 1e-8 | 23.23M | 0.842 | 1.401 | yes |
| (6,12) | B4/B1 | 1e-7 | 17.53M | n/a | n/a | - |
| (6,12) | B4/B1 | 1e-8 | 100.5M | 0.816 | 1.228 | yes |
| (6,12) | B5/B2 | 1e-7 | 17.53M | n/a | n/a | - |
| (6,12) | B5/B2 | 1e-8 | 100.5M | 0.820 | 1.234 | yes |

Reading (derived): the methods agree that the density basis is better at (4,12) 3.25M and 8.9M elements (ratios 0.64 to 0.93) and disagree at (4,12) 13.4M, 23.2M and at every comparable (6,12) point (1.02 to 1.03 vs 0.78 in one direction; 0.82 vs 1.23 in the other). Ratios stay within 0.64 to 1.40, and B4/B1 and B5/B2 agree within 0.02 in each case, so no sign-stable advantage of the density basis is shown. Interpolation uses 2 to 3 points per curve; it is a coarse comparison.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle17_cut.py, .../data/cut_error_cycle17.csv, .../data/cut_ratio_cycle17.csv, .../tasks/Q3-17-C/RESULT.md.
Runs read: /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut1, q3-cut2, q3-l3p2-m, q3-l3p5-m (all rc 0).

Not done or not verified: uncut element counts from out.txt or a control run (not available; counting-tool values given as a separate column).

Notes: the "Core Energy" of (6,12) uncut partners differs from the cycle-15 last-flow values by 0.0006 to 0.0008 MeV for B1/B2 (e.g. B1 -126.968471 vs -126.967875), as expected for a converged final value.

Next: one cut run at (4,12) between eps 1e-7 and 1e-8 (about 15M to 20M elements) to replace the interpolation where the methods disagree.

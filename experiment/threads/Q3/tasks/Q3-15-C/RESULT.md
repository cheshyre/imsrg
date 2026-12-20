# Result Q3-15-C

Both controls passed (c0-B2x8 and c0-B5x8 equal their uncut partners exactly), and no eps of 1e-6 to 1e-8 reaches |error| <= 0.01 MeV in all four bases at (4,12): the smallest tested, 1e-8, gives +0.032/+0.033 MeV (B1x8/B2x8) and +0.020 MeV (B4x8/B5x8).

## Numbers
All measured (final `Core Energy` and THREEBODY_STORAGE `elements=` read from out.txt) or derived (error = E_cut - E_uncut). Table: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/cut_error_cycle15.csv (19 rows). Script: .../tools/cycle15_cut.py.

- Controls, (4,8), runs R/q3-cut1/c0-*: B2x8 -125.959297 vs R/q3-l3p-s uncut -125.959297, diff 0; B5x8 -126.013516 vs -126.013516, diff 0. PASSED, both (limit 1e-5).
- Element counts at (4,12) equal data/cut_counts_cycle11.csv in all 12 runs (R/q3-cut1/c1e-*-E12). PASSED. No run printed more than one differing THREEBODY_STORAGE count.
- Error at (4,12) (MeV, elements): eps 1e-6: B1x8 +0.784 (1.68M), B2x8 +0.788 (1.68M), B4x8 +0.451 (3.25M), B5x8 +0.461 (3.25M). eps 1e-7: +0.304, +0.305 (8.89M), +0.139, +0.141 (13.4M). eps 1e-8: +0.0324, +0.0326 (23.2M), +0.0198, +0.0199 (25.9M). Uncut partners R/q3-l3p2-m/n7-O16-<basis>-e6-t4-E12 (converged).
- (6,12) e_big 10, eps 1e-7 (R/q3-cut2): B1x10 +0.604, B2x10 +0.602 (17.5M), B4x10 +0.418, B5x10 +0.419 (32.0M). Partner R/q3-l3p5-m unconverged (last flow row s about 15.0 to 15.95), so these errors are not final. eps 1e-8 q3-cut2 runs are not finished (no row).
- (6,12) e_big 14, B2, eps 1e-8, R/q3-l4-xl6/c1e-8-n7-O16-B2-e6-t6-E12: E_cut -126.768447, uncut R/q3-n7t3-xl B2 -126.960082, error +0.192 MeV, 99,995,106 elements.
- Not in the CSV (rc 124, timed out, no Core Energy): q3-cut1 c1e-7 B2x8/B5x8 t6-E9.
- Step 4, ratio error(density)/error(MP2), interpolated at the density element counts (no extrapolation; B4x8 vs B1x8 / B5x8 vs B2x8): at 3.25M elements log-log 0.836 / 0.852, linear 0.663 / 0.675; at 13.4M log-log 1.187 / 1.203, linear 0.635 / 0.644; at 25.9M beyond the MP2 range (23.2M), not computed. The MP2 interpolation points are only 3 (1.68M, 8.89M, 23.2M).

## Answers to step 5
- Any eps with |error| <= 0.01 in all four bases at (4,12): no. The criterion in PLAN item 11c(iv) is not met at 1e-6, 1e-7, 1e-8; eps 1e-9 has no run.
- Sign of the density-vs-MP2 comparison: it depends on the interpolation and on the element count. At 3.25M density is lower in both interpolations (ratio 0.66 to 0.85); at 13.4M log-log gives density larger (1.19 to 1.20), linear gives density lower (0.64). Not robust beyond "density lower at 3.25M".

## Notes
- Uncut partners for (4,12) and (4,8) are converged; the only unconverged partners are the e_big 10 ones, marked in the CSV note.

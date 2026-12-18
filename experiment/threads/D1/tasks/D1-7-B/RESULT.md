All 33 B0 densities in products/Q1/densities have a matching MP2 C_HO2HF.mat and all 33 pairs pass the r^2 check (relative difference at most 2.4e-8, same settings, same EHF); the known case reproduces the run-printed values to 1.2e-6 fm^2 but not the card's 50.00296 (differs by 1.7e-4 fm^2).

Task D1-7-B. Done check: partly pass (CSV has one row per B0 density: 33 rows; known case matches the run-printed 50.003128 / 49.228725 to 1e-4 fm^2, but not the card's 50.00296 / 49.22856, which are 1.7e-4 / 1.6e-4 away).

| What | Value | Kind | Source file |
|---|---|---|---|
| Known case r^2 p, computed (C gamma C^T, HO r^2) | 50.003129 fm^2 | derived | runs/D1/xform/O_B1_e8_s6/ (C.mat, _OBDM.dat) |
| Known case r^2 n, computed | 49.228726 fm^2 | derived | same |
| Known case printed by run (p, n) | 50.003128, 49.228725 | measured | runs/D1/xform/O_B1_e8_s6/out.txt:323,330 |
| Card's expected values (p, n) | 50.00296, 49.22856 | assumed (from card) | TASK.md |
| Known case with opposite sign of off-diagonal r^2 | 48.296, 48.996 | derived | same |
| C^T C = 1 deviation, known case; all 33 pairs | 1.3e-15; max 2.3e-15 | derived | C.mat files |
| C outside (l,j,tz) blocks, max | 0 | derived | C.mat files |
| Pairs found / verdict ok / not ok / no matrix | 33 / 33 / 0 / 0 | derived | data/transform_pairs.csv |
| Differing settings (apart from ignored keys) | none in all 33 | derived | Q1 input.txt vs MP2 args.txt |
| EHF difference density run minus MP2 run | 0.000 in all 33 (printed to 1e-7 MeV) | derived | checks.txt vs MP2 out.txt |
| Relative r^2 difference computed vs printed, max (p, n) | 2.4e-8, 2.4e-8 | derived | data/transform_pairs.csv |
| Sign-flip test, O16_EM1820 e8 (one HF column, off-diagonal gamma 1.4e-2 to 2.9e-2) | change of r^2 0.17 to 3.2 fm^2 (e.g. col 8: +2.31 p; col 26: +3.24 p) | derived | runs/Q1/mp2e8/O16_EM1820_MP2_e8, products/Q1/densities/O16_EM1820_B0_ebig8_edens8 |

Method. Orbit order: by e=2n+l, then l descending, j descending, tz -1 then +1 (checked against density indices 10, 28, 54 and block-diagonality of C). r^2 sum = sum (2j+1) gamma_HO(i,j) r2(i,j); r2 diagonal b^2(2n+l+3/2), off-diagonal -b^2 sqrt(n(n+l+1/2)) for n,n-1, i.e. HO functions positive near the origin (sign +1 in the script); the opposite sign fails (48.30 vs 50.00). b^2 = hbarc^2/(m hw) with hbarc = 197.3269718, m = 938.918725 MeV (mean nucleon mass; src/PhysicalConstants.hh gives (938.2720813+939.5654133)/2 = 938.9187473, the difference is 2e-8 relative). Verdict "ok" requires: no differing settings, |EHF diff| < 1e-4 MeV, |rel r^2 diff| < 1e-4, C^T C dev < 1e-8.

Sign-flip sensitivity: the check can fail. The scatter between computed and printed r^2 is about 1e-6 fm^2 (2e-8 relative), a flipped column shifts the sum by at least 0.17 fm^2 for the columns tried, so a sign error of one orbital with a sizeable off-diagonal density element is detected by five orders of magnitude. Limits: a flipped orbital with a very small off-diagonal density would not be seen; the r^2 sum is one scalar per nucleon type.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/check_transform.py, /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/data/transform_pairs.csv, this file. (The flip test was run from a throwaway script /tmp/flip_test.py, not kept in the repository.)

Not done or not verified: the card's 50.00296 / 49.22856 is not reproduced (only the run-printed 50.003128 / 49.228725 is); cause not investigated. The densities with emax_imsrg < emax of the matrix (edens < ebig) were not in the B0 set, so the embedding of a smaller density into a larger matrix was only tested in the known case (emax_imsrg 6 in 8). B1/B2 densities not covered (card scope: B0). Whether the density run's own HF matrix equals the MP2 run's was shown only through r^2 and EHF agreement, not elementwise.

Notes: the flip-test script is not in the repo; the CSV pairs only B0 densities whose ebig equals the MP2 emax (ebig10 and ebig12 use the e10 and e12 matrices).

Next: use the 33 pairs for the transform step at larger e_big; if the card's 50.00296 matters, ask whoever wrote it for its source.

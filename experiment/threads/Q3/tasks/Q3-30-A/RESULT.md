At the largest common s (S = 13.45, not converged: all (6,15) runs cut at the 48 h limit) the step (6,12) -> (6,15) of E(N7) differs by -0.0015 MeV (B4x14 - B1) and -0.0014 MeV (B5x14 - B2), both below 0.01 MeV, so by the cycle-15 rule there is no difference; at S - 2 = 11.45 it is -0.0016 and -0.0015 MeV.

Task Q3-30-A. Done check: pass (T/data/xl15_cycle30.csv written, 20 rows; table below).

S choice: last rows of the (6,15) runs are s = 11.936 (B0), 13.506 (B1), 13.438 (B4x14), 13.951 (B5x14), 18.512 (B2). Grids are coarse (B1/B2 about 0.5 apart, B4x14 at 13.438). The card's S of 13.4 would pick B1 at 13.006 and B4x14 at 13.438 (0.43 apart), so I used S = 13.45 (rows with s <= 13.55: B1 13.506, B4x14 13.438, B5x14 13.451, B2 13.512, all within 0.08) and S - 2 = 11.45. B0 at S0 = 11.9 (row 11.936) and 9.9. Each (6,12)/(6,15) pair is at s within 0.004 of each other.

E in MeV, N7, 16O EM1.8/2.0, e_small 6; E from out.txt via the equal_s.py rule, measured; step and differences derived. Settings equality taken from Q3-29-B, not rechecked.

| basis | s (12 / 15) at S | E(6,12) | E(6,15) | step | s (12 / 15) at S-2 | E(6,12) | E(6,15) | step |
|---|---|---|---|---|---|---|---|---|
| B0 (S0 11.9, 9.9) | 11.939 / 11.936 | -125.217192 | -125.613542 | -0.3963 | 9.939 / 9.936 | -125.215818 | -125.612156 | -0.3963 |
| B1 | 13.507 / 13.506 | -126.971994 | -127.054839 | -0.0828 | 11.507 / 11.506 | -126.969279 | -127.051804 | -0.0825 |
| B4x14 | 13.439 / 13.438 | -126.937209 | -127.021533 | -0.0843 | 11.439 / 11.438 | -126.935587 | -127.019750 | -0.0842 |
| B5x14 | 13.452 / 13.451 | -126.968407 | -127.052379 | -0.0840 | 11.452 / 11.451 | -126.966749 | -127.050553 | -0.0838 |
| B2 | 13.513 / 13.512 | -126.958803 | -127.041391 | -0.0826 | 11.513 / 11.512 | -126.956064 | -127.038326 | -0.0823 |

| difference of steps | S = 13.45 | S - 2 = 11.45 | Rule (< 0.01 = none) |
|---|---|---|---|
| step(B4x14) - step(B1) | -0.0015 | -0.0016 | no difference |
| step(B5x14) - step(B2) | -0.0014 | -0.0015 | no difference |

Last flow row of each (6,15) run (measured, out.txt). Column 5 (estim. err) is 0.000000000 in all five; the generator norms are given instead:

| basis | last s | ||Eta_1|| | ||Eta_2|| | ||Eta_3|| |
|---|---|---|---|---|
| B0 | 11.936 | 0.000967 | 0.003206 | 0.000300 |
| B1 | 13.506 | 0.001253 | 0.004002 | 0.000412 |
| B4x14 | 13.438 | 0.001027 | 0.003133 | 0.000315 |
| B5x14 | 13.951 | 0.000909 | 0.002705 | 0.000270 |
| B2 | 18.512 | 0.000342 | 0.001162 | 0.000104 |

Counts in the five (6,15) out.txt (B0, B1, B4x14, B5x14, B2): "BCH_Transform not converged" 0 each; "nan" 0 each; "Mass != Tr" 0 each (measured, grep).

Compared with the provisional cycle-29 reading (S = 11.0, 9.0): differences -0.0017/-0.0016 and -0.0022/-0.0021, now -0.0015/-0.0014 at S and -0.0016/-0.0015 at S - 2; none near 0.01.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/xl15_cycle30.csv, this file. Run dirs under /pscratch/sd/h/heinzm/nat-study/runs/Q3: q3-l5-xl15, q3-n7t6-xl, q3-l4-xl6, q3-n7t3-xl.

Not done or not verified: runs not converged (rc 124), read at equal s only; settings equality not rechecked.

Notes: S = 13.45 instead of the card's 13.4 to avoid a 0.43 grid mismatch (B1 at 13.006 vs B4x14 at 13.438); the CSV holds S = 13.45/11.45 (B0: 11.9/9.9) only.

Next: record the (6,15) step as equal between bases within 0.002 MeV at s about 13.5 in the charter table.

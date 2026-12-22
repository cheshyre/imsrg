Provisional: at s = 11.0 the step (6,12) -> (6,15) of E(N7) differs by -0.0017 MeV (B4x14 - B1) and -0.0016 MeV (B5x14 - B2), both below 0.01 MeV, so by the cycle-15 rule there is no difference; at s = 9.0 it is -0.0022 and -0.0021 MeV.

Task Q3-29-B. Done check: pass (T/data/xl15_cycle29.csv written; table below). Reading is provisional: q3-l5-xl15 still running.

S choice: last rows of the four running (6,15) runs are s = 11.436 (B0), 13.006 (B1), 12.938 (B4x14), 12.951 (B5x14); B2 stopped at s = 18.512. The smallest is B0 (11.44), but the card's S rounded down to 11.4 would pick grid points 0.43 apart between bases (B1 at 11.006, B4x14 at 11.438). I therefore used S = 11.0 and S - 2 = 9.0, which gives grid points within 0.07 of each other (equal_s.py takes the last row with s <= S + 0.1). Each (6,12)/(6,15) pair is at s within 0.001 of each other.

E in MeV, N7, 16O EM1.8/2.0, e_small 6, all measured (T/tools/equal_s.py on out.txt); step and differences derived.

| basis | E(6,12) at S=11.0 | E(6,15) at S=11.0 | step | E(6,12) at S=9.0 | E(6,15) at S=9.0 | step |
|---|---|---|---|---|---|---|
| B0 (s 10.94/8.94) | -125.216720 | -125.613078 | -0.3964 | -125.213976 | -125.610220 | -0.3962 |
| B1 (s 11.007/9.007) | -126.967944 | -127.050327 | -0.0824 | -126.956014 | -127.037324 | -0.0813 |
| B4x14 (s 10.939/8.939) | -126.934764 | -127.018851 | -0.0841 | -126.926983 | -127.010451 | -0.0835 |
| B5x14 (s 10.952/8.952) | -126.965897 | -127.049623 | -0.0837 | -126.957780 | -127.040871 | -0.0831 |
| B2 (s 11.013/9.013) | -126.954710 | -127.036828 | -0.0821 | -126.942560 | -127.023596 | -0.0810 |

| difference of steps | S = 11.0 | S = 9.0 | Rule (< 0.01 = none) |
|---|---|---|---|
| step(B4x14) - step(B1) | -0.0017 | -0.0022 | no difference |
| step(B5x14) - step(B2) | -0.0016 | -0.0021 | no difference |

Difference moves by about 0.0005 MeV over 2 units of s (derived), growing slowly in magnitude with decreasing s.

Settings check (measured, diff of args.txt with E12/E15 normalised): each (6,15) run differs from its (6,12) partner only in e3max_imsrg (15 vs 12); e_big, NAT density file/transform, use_HF_reference_in_NAT, method, ds_0, eta_criterion unchanged. All five pairs confirmed. Partners: B0 and B2 in q3-n7t3-xl; B1, B4x14, B5x14 in q3-l4-xl6.

"BCH_Transform not converged" lines in the five (6,15) out.txt: 0 each. Lines with nan or "Mass != Tr": 0 each (grep -ci "nan|Mass != Tr").

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/xl15_cycle29.csv (run dirs under /pscratch/sd/h/heinzm/nat-study/runs/Q3: q3-l5-xl15, q3-n7t6-xl, q3-l4-xl6, q3-n7t3-xl), this file.

Not done or not verified: repeat after q3-l5-xl15 ends (about 2026-12-22T05:43Z). B0's step (-0.40) is on a different reference basis, not part of the rule.

Notes: S deviated from the card's literal rule (11.4) to 11.0 to avoid 0.43 s grid mismatch between bases; the CSV holds rows for S = 11.0 and 9.0 only.

Next: repeat at the end of the job with larger S (about 13 for B1/B4x14/B5x14, B2 at s up to 18.5).

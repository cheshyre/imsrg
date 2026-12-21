Partly done: the only comparison the rule can be applied to (|B4|-|B1| of the dE_N7 step e4->e6, e_big 10, (4,12)) is "not separable from the scheme" (none -0.025776, default +0.004042, change -0.029818, sign flips); the unsplit B5 runs and the e8 runs of B2 and B4 are not finished, and B1 (6,12) e8 is provisional.

Task Q3-22-C. Done check: pass (RESULT.md shows the tables of steps 1 to 3, the rule outcome, and the checks; gaps are listed under "Not done").

All numbers: measured from the files named, or derived (differences computed by T/tools/cycle22_em.py). Settings: EM1.8/2.0, O16, magnus, eta_criterion 1e-3, ds_0 0.01. Step 1 runs: e_big 10, (t,E)=(4,12), e_small 4/6/8; "none" = omega_norm_max unsplit (R/q3-em-ns), "default" = T/data/total_em_cycle21.csv. E in MeV.

Step 1. Values (all rc 0; none = R/q3-em-ns/wns-i2-O16-<B>x10-e<e> and wns-n7-O16-<B>x10-e<e>-t4-E12; default = rows of total_em_cycle21.csv). Full table with run directories: T/data/em_ns_cycle22.csv.

| Basis, e_small | E(IMSRG2) none | E(N7) none | dE_N7 none | dE_N7 default | scheme shift (none-default) |
|---|---|---|---|---|---|
| B1 e4 | -122.673517 | -122.551482 | 0.122035 | -0.099432 | 0.221467 |
| B1 e6 | -126.972554 | -126.810882 | 0.161672 | -0.122755 | 0.284427 |
| B1 e8 | -127.419363 | -127.245197 | 0.174166 | -0.126695 | 0.300861 |
| B4 e4 | | | 0.168709 | -0.037734 | 0.206443 |
| B4 e6 | | | 0.182570 | -0.065099 | 0.247669 |
| B2 e4 | | | 0.110886 | -0.115365 | 0.226251 |
| B2 e6 | | | 0.157088 | -0.131806 | 0.288894 |

(E(IMSRG2)/E(N7) none for B4 and B2 are in the CSV; B4 e8, B2 e8, and all B5 are not finished: running or pending in R/q3-em-ns, no rc, left out.) Default E(IMSRG2)/E(N7) are in the CSV from total_em_cycle21.csv.

Step 2. Steps of dE_N7 and E(N7) (derived):

| Basis | scheme | dE_N7 e4->e6 | dE_N7 e6->e8 | E(N7) e4->e6 | E(N7) e6->e8 |
|---|---|---|---|---|---|
| B1 | none | 0.039637 | 0.012494 | -4.259400 | -0.434315 |
| B1 | default | -0.023323 | -0.003940 | -4.194172 | -0.418331 |
| B4 | none | 0.013861 | not finished | -4.222963 | not finished |
| B4 | default | -0.027365 | -0.004685 | -4.161109 | -0.430668 |
| B2 | none | 0.046202 | not finished | -4.307074 | not finished |
| B2 | default | -0.016441 | -0.001702 | -4.242550 | -0.438892 |
| B5 | none | not finished | not finished | not finished | not finished |
| B5 | default | -0.016062 | 0.000350 | -4.208625 | -0.458491 |

Rule (cycle 18): |B4|-|B1| of the dE_N7 step e4->e6: none -0.025776, default +0.004042, change -0.029818 (> 0.01), sign changes -> NOT SEPARABLE from the scheme. Not applicable (a number is missing): B4-B1 step e6->e8 (B4 none e8 missing), B5-B2 both steps (B5 none missing). Default-scheme values alone: B4-B1 e6->e8 +0.000745; B5-B2 e4->e6 -0.000379, e6->e8 -0.001352.

E(N7) differences (derived), none | default: B4-B1 e4 -0.020575 | -0.016687; e6 +0.015862 | +0.016376; e8 missing | +0.004039. B5-B2: none missing; default e4 -0.054950, e6 -0.021025, e8 -0.040624. The E(N7) differences between bases change by 0.0039 (e4) and 0.0005 (e6) between schemes, so they are scheme-independent at the 0.01 level where both exist.

Bases against the scheme shift: the scheme shift of dE_N7 is 0.21 to 0.30 MeV, about 4 to 20 times the basis differences in dE_N7 (B4-B1: 0.047 none, 0.062 default at e4; 0.021 none, 0.058 default at e6) and 15 to 70 times the step differences (0.004 to 0.03). dE_N7(B4)-dE_N7(B1) itself changes by 0.015 (e4) and 0.037 (e6) between schemes.

Step 3. (6,12), e_big 14 (T/data/step_612_e8_cycle22.csv; N7 from "Core Energy" of out.txt, IMSRG2 partners named in the CSV):

| Basis | E(IMSRG2) e6 | E(N7) e6 | dE_N7 e6 | E(IMSRG2) e8 | E(N7) e8 | dE_N7 e8 | step dE_N7 e6->e8 | step E(N7) e6->e8 |
|---|---|---|---|---|---|---|---|---|
| B2 | -126.546535 | -126.960082 | -0.413547 | -126.999592 | -127.418260 | -0.418668 | -0.005121 | -0.458178 |
| B5x14 | -126.584410 | -126.969108 | -0.384698 | -127.063219 | -127.451481 | -0.388262 | -0.003564 | -0.482373 |
| B4x14 | -126.603009 | -126.937954 | -0.334945 | -127.046374 | -127.394208 | -0.347834 | -0.012889 | -0.456254 |
| B1 (e8 provisional, not finished) | -126.563532 | -126.973323 | -0.409791 | -126.987652 | -127.407323 | -0.419671 | -0.009880 | -0.434000 |

Run directories: B2 e6 R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12, e8 R/q3-n7t4-xl/n7-O16-B2-e8-t6-E12; B5x14, B4x14: R/q3-l4-xl6 (e6) and R/q3-l4-xl8 (e8) n7-O16-<B>-e<e>-t6-E12; B1 e6 R/q3-l4-xl6/n7-O16-B1-e6-t6-E12, e8 R/q3-l4-xl8/n7-O16-B1-e8-t6-E12 (running). IMSRG2: R/q3-tri-nat/tri-O16-B1-e6, B1-e8, B2-e6, B2-e8; R/q3-l4/i2-O16-B4x14-e6, e8, B5x14-e6, e8.

B1 e8 provisional: last row of its .flow_Rank0, s = 22.49624, E = -127.407323278, ||eta1|| = 0.000257217, ||eta2|| = 0.001061804, ||eta3|| = 0.000059705 (sqrt of sum of squares 0.001094, above 1e-3; still running). B4x14 e8 at the nearest s (22.42935): E = -127.394197, final Core Energy -127.394208 at s 22.92935, so 0.000011 MeV is left there.

Differences at (6,12), none: |B5x14|-|B2| of the dE_N7 step e6->e8 = -0.001557. |B4x14|-|B1| = +0.003009 (provisional, B1 e8). E(N7)(B5x14)-E(N7)(B2): e6 -0.009026, e8 -0.033221. E(N7)(B4x14)-E(N7)(B1): e6 +0.035369, e8 +0.013115 (provisional).

Same quantities at other spaces (from n7_correction_cycle20.csv; none of these B1 values is provisional); step e6->e8 of dE_N7 for B2 | B5x14 | B4x14 | B1; |B5x14|-|B2|; |B4x14|-|B1|; E(N7) differences B5x14-B2 (e6, e8), B4x14-B1 (e6, e8):

| Space | B2 | B5x14 | B4x14 | B1 | |B5|-|B2| | |B4|-|B1| | B5-B2 e6, e8 | B4-B1 e6, e8 |
|---|---|---|---|---|---|---|---|---|
| (4,9) | 0.001167 | 0.002930 | -0.002616 | -0.001628 | 0.001763 | 0.000988 | -0.031130, -0.055119 | 0.008262, -0.011971 |
| (4,12) | -0.000671 | 0.001666 | -0.003693 | -0.003147 | 0.000995 | 0.000546 | -0.023485, -0.046900 | 0.016730, -0.003061 |
| (6,9) | -0.001930 | -0.001401 | -0.009860 | -0.006644 | -0.000529 | 0.003216 | -0.035378, -0.060601 | 0.007275, -0.015186 |
| (6,12) | -0.005121 | -0.003564 | -0.012889 | -0.009880 (prov.) | -0.001557 | 0.003009 (prov.) | -0.009026, -0.033221 | 0.035369, 0.013115 (prov.) |

Step 4 checks.
- Last sqrt(eta1^2+eta2^2+eta3^2): B4x14 e8 9.4025e-04 (s 22.92935), B5x14 e8 9.6349e-04 (s 20.94118); both below 1e-3 (also the e6 runs: 9.958e-04, 9.625e-04). Source: .flow_Rank0 files.
- Core Energy, three rows of each CSV against out.txt (grep): em_ns_cycle22.csv B1 e4, e6, e8 N7 and IMSRG2 equal; step_612_e8_cycle22.csv B1 e6, B2 e6, B2 e8 N7 and IMSRG2 equal. These three rows of step_612 are not the two new runs; B4x14/B5x14 e8 values were read by the same function (B4x14 e8 -127.394208 also seen directly in out.txt and the flow file's last row).
- Equal settings in args.txt of the (6,12) e8 runs of B2, B4x14, B5x14, B1: eta_criterion 1e-3, ds_0 0.01, 2bme, 3bme, e3max 24, emax_3body_imsrg 6, e3max_imsrg 12 all equal; also emax 14, emax_imsrg 8, basis NAT, imsrg3_n7 true.
- exe.txt: B4x14, B5x14, B1 e8 all point to T/tools/imsrg_stack_d1c.sh. B2 e8 (R/q3-n7t4-xl) has no exe.txt, so its build is not verified.

Step 5. "BCH_Transform not converged" lines in the unsplit N7 out.txt used in step 1 (B1 e4, e6, e8; B4 e4, e6; B2 e4, e6): 0 in each (measured).

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle22_em.py, T/data/em_ns_cycle22.csv, T/data/step_612_e8_cycle22.csv, this file.

Not done or not verified: unsplit (none) B4 e8, B2 e8, B5 e4/e6/e8 (running or pending, no rc), so the rule is applied once, and B5-B2 not at all; B1 (6,12) e8 is provisional; B2 e8 build not verified (no exe.txt); the B1 e8 flow file stopped with sqrt-sum 0.001094 above the 1e-3 criterion.

Notes: nat.py runs listed wns-n7 B2 e8, B4 e8, B5 e4, B5 e6 as running and B5 e8 as pending when read.

Next: when the unsplit B4 e8, B2 e8, and B5 runs finish, rerun T/tools/cycle22_em.py to apply the rule to the remaining pairs.

Done: the emax-4 test shows an N7/IMSRG(2) ratio of the B1-B2 offset of 2.33 (default) and 2.09 (no splitting); the 16O NNLOsat rule gives "not separable from the scheme" for |B4|-|B1| at both steps (e4->e6, e6->e8), and the EM1.8/2.0 rule gives it for |B4|-|B1| e4->e6 only.

Task Q3-23-C. Done check: pass (tables of steps 1 to 3, rule outcome and checks below, each with its CSV). Numbers are measured from the files named, or derived (differences). T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. Energies in MeV.

## Step 1. emax-4 test, R/q3-e4test (16O NNLOsat, emax = emax_imsrg = 4, (t,E) = (4,12), 16 runs, all rc 0)
CSV: T/data/e4test_cycle23.csv (columns: E_IMSRG2, E_N7, dE_N7, EHF, final eta norm, both run directories). Run dirs: i2-O16sat-B<b>e4-e4 and n7-O16sat-B<b>e4-e4-t4-E12 (default); wns-i2-... and wns-n7-... (no splitting).

| scheme | basis | E(IMSRG2) | E(N7) | dE_N7 |
|---|---|---|---|---|
| default | B0 | -90.559613 | -89.057023 | 1.502590 |
| default | B1 | -90.383900 | -89.167622 | 1.216278 |
| default | B2 | -90.325665 | -89.031986 | 1.293679 |
| default | B3 | -90.325794 | -89.031998 | 1.293796 |
| none | B0 | -90.985746 | -89.180992 | 1.804754 |
| none | B1 | -91.051373 | -89.287340 | 1.764033 |
| none | B2 | -90.987829 | -89.154790 | 1.833039 |
| none | B3 | -90.987830 | -89.154801 | 1.833029 |

Offsets (derived), keV:

| scheme | method | B0-B2 | B1-B2 | B3-B2 |
|---|---|---|---|---|
| default | IMSRG(2) | -233.9 | -58.2 | -0.1 |
| default | N7 | -25.0 | -135.6 | -0.0 |
| none | IMSRG(2) | +2.1 | -63.5 | -0.0 |
| none | N7 | -26.2 | -132.5 | -0.0 |

Ratio N7/IMSRG(2) of B1-B2 (derived): default 2.329, none 2.086.

EHF: -39.2276477 in all 16 runs (measured, out.txt).
Final ||eta|| = sqrt(eta1^2+eta2^2+eta3^2), last row of each .flow_Rank0 (measured): all 16 below 1e-3. Largest 9.996e-04 (default n7 B2), 9.988e-04 (default n7 B3); smallest 8.4e-04 (default i2 B0). Full list in the CSV.
"BCH_Transform not converged" lines in out.txt: 0 in all 8 default runs; none: i2 0 in all four; n7 B0 24, B1 33, B2 31, B3 31.

## Step 2. 16O NNLOsat (T/data/nnlo_{runs,dE,steps}_cycle23.csv, from `python3 T/tools/nnlo_table.py cycle23`: 71 runs, 44 dE rows, 63 step rows)
Cycle22 rows: all 69 runs, 42 dE and 61 step rows are identical in the cycle23 files (compared row by row; measured). New runs (rc 0): R/q3-nnlo-ns wns-n7-O16sat-B4x10-e8-t4-E12 (E(N7) -123.605176) and wns-n7-O16sat-B5x10-e4-t4-E12 (E(N7) -101.681368) (the run directory is in the last column of nnlo_runs_cycle23.csv).

(4,12), e_big 10, E(N7) | dE_N7, "none" = no splitting, "default" = default scheme:

| basis | e | none E(N7) | none dE_N7 | default E(N7) | default dE_N7 |
|---|---|---|---|---|---|
| B1 | 4 | -103.726146 | 1.677928 | -103.560485 | 1.434985 |
| B1 | 6 | -120.296408 | 1.582411 | -119.921788 | 1.237294 |
| B1 | 8 | -123.568376 | 1.685165 | -123.078318 | 1.272490 |
| B4 | 4 | -104.525144 | 1.724656 | -104.360747 | 1.623624 |
| B4 | 6 | -121.518676 | 1.672814 | -121.137898 | 1.410661 |
| B4 | 8 | -123.605176 | 1.728362 | -123.123080 | 1.369895 |
| B2 | 4 | -100.454685 | 1.752398 | -100.322083 | 1.601978 |
| B2 | 6 | -117.777898 | 1.854677 | -117.482262 | 1.590432 |
| B2 | 8 | not finished | not finished | -121.238737 | 1.739342 |
| B5 | 4 | -101.681368 | 1.988277 | -101.539112 | 1.962302 |
| B5 | 6, 8 | not finished | not finished | -118.622789, -121.092660 | 1.992938, 2.009728 |

Steps of dE_N7 (derived, from nnlo_steps_cycle23.csv), none | default: B1 e4->e6 -0.095517 | -0.197691; e6->e8 +0.102754 | +0.035196. B4 e4->e6 -0.051842 | -0.212963; e6->e8 +0.055548 | -0.040766. B2 e4->e6 +0.102279 | -0.011546; e6->e8 not finished | +0.148910. B5 e4->e6, e6->e8 not finished | +0.030636, +0.016790.

|B4|-|B1| of these steps: e4->e6 none -0.043675, default +0.015272, change -0.058947, sign changes; e6->e8 none -0.047206, default +0.005570, change -0.052776, sign changes. |B5|-|B2|: none missing (B5 e6, e8 and B2 e8 not finished); default e4->e6 +0.019090, e6->e8 -0.132120.

E(N7) differences (derived), none | default: B4-B1 e4 -0.798998 | -0.800262; e6 -1.222268 | -1.216110; e8 -0.036800 | -0.044762. B5-B2: e4 -1.226683 | -1.217029; e6 none missing | -1.140527; e8 none missing | +0.146077.

## Step 3. EM1.8/2.0 (T/data/em_ns_cycle23.csv, T/data/step_612_e8_cycle23.csv, script T/tools/cycle23_em.py; changes against cycle22_em.py: output names, and the provisional flag of the (6,12) block set to False)
Unsplit, e_big 10, (4,12), none vs default (R/q3-em-ns wns-n7-O16-<B>x10-e<e>-t4-E12 and wns-i2-...; default rows from total_em_cycle21.csv). New against cycle22: B4 e8 (dE_N7 0.193716, default -0.069784, shift 0.263500), B5 e4 (0.119323 | -0.100547, shift 0.219870), B5 e6 (0.142914 | -0.116609, shift 0.259523). Still not finished (rc empty): B2 e8, B5 e8. All cycle22 rows of the table are unchanged in the script output (B1: 0.122035, 0.161672, 0.174166; B4 e4/e6 0.168709, 0.182570; B2 e4/e6 0.110886, 0.157088; same as T/tasks/Q3-22-C/RESULT.md).

Steps of dE_N7 (derived), none | default: B1 e4->e6 0.039637 | -0.023323; e6->e8 0.012494 | -0.003940. B4 0.013861 | -0.027365; 0.011146 (new) | -0.004685. B2 0.046202 | -0.016441; e6->e8 not finished | -0.001702. B5 0.023591 (new) | -0.016062; not finished | 0.000350.
Steps of E(N7), none: B1 -4.259400, -0.434315; B4 -4.222963, -0.446428 (new); B2 -4.307074, not finished; B5 -4.271243 (new), not finished.

|B4|-|B1| of dE_N7 steps: e4->e6 none -0.025776, default +0.004042, change -0.029818 -> NOT SEPARABLE (unchanged from cycle 22); e6->e8 none -0.001348, default +0.000745, change -0.002093, sign changes but change < 0.01 -> separable (rule not met). |B5|-|B2| e4->e6: none -0.022611, default -0.000379, change -0.022232, no sign change -> separable (rule not met). B5-B2 e6->e8: not applicable (B2, B5 none e8 missing).

E(N7) differences none | default: B4-B1 e4 -0.020575 | -0.016687; e6 +0.015862 | +0.016376; e8 +0.003749 | +0.004039 (new). B5-B2 e4 -0.056121 | -0.054950; e6 -0.020290 | -0.021025; e8 none missing | -0.040624. Changes between schemes 0.0003 to 0.004 (scheme-independent at 0.01).

(6,12), e_big 14 (step_612_e8_cycle23.csv): B1 e8 is now finished (R/q3-l4-xl8/n7-O16-B1-e8-t6-E12, rc 0): E(N7) -127.407352, dE_N7 -0.419700, against the provisional -127.407323 and -0.419671 (change -0.000029 each, derived). B1 step e6->e8: dE_N7 -0.009909 (was -0.009880), E(N7) -0.434029 (was -0.434000). |B4x14|-|B1| of dE_N7 step e6->e8 = +0.002980 (was +0.003009 provisional); E(N7)(B4x14)-E(N7)(B1): e6 +0.035369, e8 +0.013144 (was +0.013115). B5x14-B2 quantities unchanged (-0.001557; e6 -0.009026, e8 -0.033221). The other rows (B2, B5x14, B4x14) equal cycle22. The other spaces (4,9), (4,12), (6,9) are copied from n7_correction_cycle20.csv, unchanged. Rule (6,12): only one scheme exists, not applicable.

## Step 4. Rule of cycle 18 (change of the difference of step sizes > 0.01 MeV and sign change between schemes)
NNLOsat (4,12): |B4|-|B1| e4->e6 and e6->e8 both NOT SEPARABLE from the scheme; |B5|-|B2| not applicable (none values missing). EM1.8/2.0 (4,12): |B4|-|B1| e4->e6 NOT SEPARABLE, e6->e8 separable (rule not met), |B5|-|B2| e4->e6 separable (rule not met), e6->e8 not applicable.

## Step 5. Checks
- Core Energy against out.txt (grep, last line): em_ns_cycle23.csv B1 e4, e6, e8 N7 and IMSRG2 equal; step_612_e8_cycle23.csv B1 e6, B1 e8, B2 e6 N7 and IMSRG2 equal; nnlo_runs_cycle23.csv wns-n7 B4x10 e8 (-123.605176), wns-n7 B5x10 e4 (-101.681368), n7 B1x10 e4 (-103.560485) equal; e4test: all 16 Core Energies were read from out.txt by the script that wrote the CSV, and B1 none N7 (-89.287340) was grepped again, equal.
- eta of the (6,12) runs from the cycle22 script printout: B4x14 e8 9.4025e-04, B5x14 e8 9.6349e-04, e6 9.958e-04, 9.625e-04 (below 1e-3); B1 e8 norm not recomputed here.
- "BCH_Transform not converged" in the unsplit EM N7 out.txt used (B1, B4 e4/e6/e8, B2 e4/e6, B5 e4/e6): 0 in each.

Jobs submitted: none.
Files written: T/data/e4test_cycle23.csv, T/data/nnlo_{runs,dE,steps}_cycle23.csv, T/data/em_ns_cycle23.csv, T/data/step_612_e8_cycle23.csv, T/tools/cycle23_em.py, this file. The e4test CSV was written by an inline Python snippet (not saved as a script).

Not done or not verified: the e4test script is not saved; B2 build (R/q3-n7t4-xl, no exe.txt) not verified; unfinished unsplit runs: NNLOsat B2 e8, B5 e6, e8; EM B2 e8, B5 e8.

Notes: T/data also holds other untracked files (total_ca_cycle23.csv etc.) that are not from this task.

Next: when the unfinished unsplit runs finish, rerun T/tools/nnlo_table.py and T/tools/cycle23_em.py to apply the rule to B5-B2.

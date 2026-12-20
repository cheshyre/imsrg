# Result Q3-18-A

At e_small 6, B2, the (6,12) -> (6,15) step is -0.0824 to -0.0828 MeV at equal s (12 to 18.5, derived), the splitting test with finished unsplit (4,12) runs gives B5 - B2 step difference +0.0365 (none) vs +0.0324 (0.25), and the cut at about 8.89e6 stored elements has error ratio B4/B1 = 0.94 and B5/B2 = 0.944 (derived).

Done check: pass. Old rows of n7_correction unchanged (diff of cycle17 vs cycle18: identical, 164 data rows each, no new rows); tables below. T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. Energies MeV.

## Step 1 (collect)
- collect.py R/*/ -> T/data/runs_cycle18.csv (377 rows); n7table.py -> T/data/n7_correction_cycle18.csv: identical to cycle 17 (measured, diff). New rows: none. The rc 124 run R/q3-n7t6-xl/n7-O16-B2-e6-t6-E15 has no row (measured). No n7-O16sat-* / i2-O16sat-* row in the output (checked by id), so no NNLOsat/EM pairing.

## Step 2 (T/data/step_6_15_cycle18.csv; B2, e_small 6; runs R/q3-n7t3-xl/n7-O16-B2-e6-t6-E12 and R/q3-n7t6-xl/n7-O16-B2-e6-t6-E15; the (6,15) flow is unfinished, rc 124, last s = 18.51)
| S | s_12 | E_12 | s_15 | E_15 | step |
|---|---|---|---|---|---|
| 12 | 12.01315 | -126.957071 | 12.01234 | -127.039446 | -0.082375 |
| 15 | 15.01315 | -126.959538 | 15.01234 | -127.042227 | -0.082689 |
| 17 | 17.01315 | -126.959923 | 17.01234 | -127.042669 | -0.082746 |
| 18 | 18.01315 | -126.960009 | 18.01234 | -127.042768 | -0.082759 |
| 18.5 | 18.51315 | -126.960039 | 18.51234 | -127.042803 | -0.082764 |

s of each pair agree within 0.002 (all within 0.02). Change of E per flow step in the last three rows of the (6,15) flow (steps 39, 40, 41, s 17.51, 18.01, 18.51): -5.58e-5, -4.36e-5, -3.43e-5 (derived, out.txt of the (6,15) run). Finished (6,12) flow: E(s=18.5) - E(final) = +4.3e-5 (final: step 43, s 19.513, Core Energy -126.960082; derived). The (6,15) flow was still falling by 3.4e-5 per step; the step column changes by 5e-6 between S = 18 and 18.5.

## Step 3 (T/data/splitting_cycle18.csv; e6; rows 0.25 and 0.125 copied from cycle 12; none rows from R/q3-spl2-n7/wns-n7-O16-B{2,5}x8-e6-t4-E12, rc 0; (6,9) runs not used)
| basis | omega_norm_max | E_N7_4_12 | dE_4_12 | step (4,8)->(4,12) |
|---|---|---|---|---|
| B2x8 | 0.25 | -126.521099 | -0.138691 | -0.561802 |
| B2x8 | none | -126.649259 | 0.157139 | -0.578788 |
| B5x8 | 0.25 | -126.542875 | -0.124816 | -0.529359 |
| B5x8 | none | -126.670165 | 0.140941 | -0.542303 |

B5 - B2 of the step: 0.25: +0.032443; none: +0.036485 (derived). The E_IMSRG2 and E_N7_4_8 for none are the cycle 12 values (copied, not re-read from runs); only E_N7_4_12 is new. The old none (4,12) values (cut at 4 h, not converged) are replaced: B2 -126.647367 -> -126.649259, B5 -126.668904 -> -126.670165.

## Step 4 (T/data/cut_equal_cycle18.csv; q3-cut3-s runs with rc 0: only cm1 B4 and B5; the cm2 runs have no rc yet)
| basis | stored elements | E_cut | E_uncut | error | partner | partner error at target 8885687 | ratio |
|---|---|---|---|---|---|---|---|
| B4 | 8892542 | -126.216799 | -126.502679 | 0.28588 | B1 | 0.304142 | 0.940 |
| B5 | 8892542 | -126.254964 | -126.542875 | 0.287911 | B2 | 0.305010 | 0.944 |

E_uncut from R/q3-l3p2-m/n7-O16-B{4,5}x8-e6-t4-E12; partner errors from cut_error_cycle17.csv rows (4,12) eps 1e-7 (stored 8885687 equals the target of cut_match_cycle17.csv). Storage counts differ from the target by +0.08% (measured, THREEBODY_STORAGE in out.txt). Counts at equal storage are not exact; no interpolation.

## Step 5 (Core Energy lines read from out.txt, equal to the CSV values)
- cm1 B4 -126.216799; cm1 B5 -126.254964; wns B2 (4,12) -126.649259; wns B5 (4,12) -126.670165 (measured). Also (4,12) uncut B4 -126.502679, B5 -126.542875 and (6,12) B2 final -126.960082 read. Check passed.

## Notes
- The runs_cycle18.csv row count line in Step 1 is not verified against cycle 17 (not compared); wc gave 378 lines incl. header for cycle 18.
- Script: T/tools/cycle18_tables.py. Nothing committed.

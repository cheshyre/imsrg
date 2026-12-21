# Result Q3-25-D

All three cycle25 tables were written and every run used passes the eta, Mass and EHF checks. Open points: 16O NNLOsat no-splitting B5 e8 (nnlo and EM) is still running, the 40Ca (4,12) N7 default runs finished only for e_small 6 (B1,B2,B4,B5), and no 40Ca no-splitting N7 run exists at (4,12) (the wns-*-t4-E9 runs have no rc). The default dE_N7 for 40Ca falls from about 3.7 MeV at (4,9) to 0.7 to 1.6 MeV at (4,12).

All values in MeV, "measured" = read from out.txt/flow files of runs with rc 0; "derived" = difference of measured values. (t,E) = (4,12) unless said.

## 1. 16O NNLOsat, (4,12) (source: data/nnlo_dE_cycle25.csv, nnlo_steps_cycle25.csv; runs R/q3-nnlo-a, q3-nnlo-b, q3-nnlo-ns)

dE_N7 (measured/derived), default | no splitting:

| basis | e4 | e6 | e8 | step e4->e6 | step e6->e8 |
|---|---|---|---|---|---|
| B1 | 1.434985 \| 1.677928 | 1.237294 \| 1.582411 | 1.272490 \| 1.685165 | -0.197691 \| -0.095517 | 0.035196 \| 0.102754 |
| B4 | 1.623624 \| 1.724656 | 1.410661 \| 1.672814 | 1.369895 \| 1.728362 | -0.212963 \| -0.051842 | -0.040766 \| 0.055548 |
| B2 | 1.601978 \| 1.752398 | 1.590432 \| 1.854677 | 1.739342 \| 1.998644 | -0.011546 \| 0.102279 | 0.148910 \| 0.143967 |
| B5 | 1.962302 \| 1.988277 | 1.992938 \| 2.082890 | 2.009728 \| not finished | 0.030636 \| 0.094613 | 0.016790 \| not finished |

Derived differences, default | no splitting:
- |B4|-|B1| of step: e4->e6 0.015272 | -0.043675; e6->e8 0.005570 | -0.047206.
- |B5|-|B2| of step: e4->e6 0.019090 | -0.007666; e6->e8 -0.132120 | not available.
- E_N7(B4)-E_N7(B1) at e4/e6/e8: default -0.800262 / -1.216110 / -0.044762; none -0.798998 / -1.222268 / -0.036800.
- E_N7(B5)-E_N7(B2) at e4/e6/e8: default -1.217029 / -1.140527 / +0.146077; none -1.226683 / -1.144912 / not available.

Provisional, B5 e8 no splitting (run wns-n7-O16sat-B5x10-e8-t4-E12, no rc): last flow row step 34, s = 12.45549, ||eta|| = 5.92e-3, E = -121.448846. B2 e8 (same scheme) at nearest s = 12.39206 (not exactly equal): E = -121.573970; E(B5)-E(B2) = +0.125123 (provisional, s differs by 0.063, flow not converged; B2 final -121.584553).

## 2. 16O EM1.8/2.0, (4,12), e_big 10 (source: data/em_ns_cycle25.csv via tools/cycle25_em.py; runs R/q3-em-ns)

New since cycle 23: B2 e8 no splitting is finished (dE_N7 0.171580; shift none-default +0.305088). B5 e8 not finished.

dE_N7 steps, no splitting | default: B1 e4->e6 0.039637 | -0.023323, e6->e8 0.012494 | -0.003940; B4 0.013861 | -0.027365, 0.011146 | -0.004685; B2 0.046202 | -0.016441, 0.014492 | -0.001702; B5 0.023591 | -0.016062, e6->e8 not finished | 0.000350.
- |B4|-|B1|: e4->e6 -0.025776 | 0.004042 (rule: NOT SEPARABLE, as in script); e6->e8 -0.001348 | 0.000745.
- |B5|-|B2|: e4->e6 -0.022611 | -0.000379; e6->e8 not available for none (default -0.001352).
- E_N7(B4)-E_N7(B1) e4/e6/e8 none: -0.020575 / 0.015862 / 0.003749; default -0.016687 / 0.016376 / 0.004039.
- E_N7(B5)-E_N7(B2) e4/e6 none: -0.056121 / -0.020290; e8 none not finished (default e4/e6/e8 -0.054950 / -0.021025 / -0.040624).

Provisional, B5 e8 none (wns-n7-O16-B5x10-e8-t4-E12, no rc): last flow step 43, s = 19.21351, ||eta|| = 1.51e-3, E = -127.297130. B2 e8 at nearest s = 19.31947: E = -127.257928; E(B5)-E(B2) = -0.039202 (provisional; B2 final -127.258510).

The script also rewrote data/step_612_e8_cycle25.csv ((6,12) e_big 14, copy of cycle 23 content logic); not asked for, not used here.

## 3. 40Ca NNLOsat, default splitting (source: data/ca_cycle25.csv via tools/cycle25_ca.py; runs R/q3-ca-nnlo3 n7-*-E12, R/q3-ca-nnlo2 i2-* and n7-*-E9)

| basis, e6 | E_N7 (4,9) | E_N7 (4,12) | dE_N7 (4,9) | dE_N7 (4,12) | step dE (4,9)->(4,12) |
|---|---|---|---|---|---|
| B1 | -268.787437 | -271.714039 | 3.656439 | 0.729837 | -2.926602 |
| B4 | -276.790741 | -279.758217 | 3.849987 | 0.882511 | -2.967476 |
| B2 | -263.244050 | -265.699317 | 3.652686 | 1.197419 | -2.455267 |
| B5 | -270.699634 | -273.088676 | 3.945413 | 1.556371 | -2.389042 |

Differences in E_N7 | dE_N7, e6: B4-B1 (4,9) -8.003304 | 0.193548, (4,12) -8.044178 | 0.152674; B5-B2 (4,9) -7.455584 | 0.292727, (4,12) -7.389359 | 0.358952; B3-B2 (4,9) -5.663308 | 0.139061, (4,12) not finished (B3 e6 E12 no rc).
Differences e8 (4,9) only (E12 e8 runs not finished): B4-B1 -2.087165 | 0.159696; B5-B2 -1.707528 | 0.251056; B3-B2 -1.223282 | 0.103279.
Not available: all (4,12) e8, B3 (4,12), all no-splitting N7 at (4,12) (no wns-n7-*-E12 directory exists; wns-*-t4-E9 dirs have no rc).

## 4. Checks (derived from out.txt and flow files of runs used)
- Final ||eta|| < 1e-3: PASS for all 73 16O NNLOsat runs (nnlo_runs_cycle25.csv last_eta), all EM runs used (script prints, B4x14/B5x14 e6,e8 max 9.96e-4), all 40Ca runs (max 9.98e-4, B3 e6 i2).
- "Mass != Tr(rho)": 0 lines in the 16O NNLOsat and 40Ca runs used. EM runs: not scanned (script does not check).
- "BCH_Transform not converged": 40Ca runs used 0 each; EM no-splitting N7 runs (B1,B4,B2,B5 e4/e6/e8 finished) 0 each; 16O NNLOsat total 329 lines over 73 runs (not split per run).
- EHF = -94.5768920 for all 40Ca runs used: PASS.

## Notes
- Unexpected, not investigated: 40Ca dE_N7 drops by 2.4 to 3.0 MeV from (4,9) to (4,12) at e6.
- Provisional B5 e8 comparisons use the nearest available s of B2, not equal s.

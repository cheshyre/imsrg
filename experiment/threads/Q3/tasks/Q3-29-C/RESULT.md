Done: 30 case verdicts written (faster 1, not faster 0, no difference 2, not separable from the splitting 5, mixed (rule silent) 2, default only 20); no mismatch of a number with F-Q3-020/021/023 or ANSWER.md, three wording differences listed below.

Task Q3-29-C. Done check: pass (`python3 -I tools/charter_table.py` ran without error: 93 rows in charter_table.csv, 30 rows in charter_verdicts.csv, 0 warnings from the script's cross-checks).

D = |step(B_density)| - |step(B_MP2)| of dE_N7, MeV, derived from measured energies in the source CSVs (dE_N7 recomputed as E(N7) - E(IMSRG2); it agreed with every stated dE_N7 within 2e-6). Pairs B4-B1 and B5-B2 at equal e_big; B3 has rows in charter_table.csv only (no partner). Threshold 0.01 MeV.

| Interaction | Nucleus | e_big | Space | Step | Pair | D default | D none | Verdict | Default D alone |
|---|---|---|---|---|---|---|---|---|---|
| EM1.8/2.0 | O16 | 10 | (4,12) | e4->e6 | B4-B1 | 0.004042 | -0.025776 | not separable from the splitting | no difference |
| EM1.8/2.0 | O16 | 10 | (4,12) | e4->e6 | B5-B2 | -0.000379 | -0.022611 | mixed (rule silent) | no difference |
| EM1.8/2.0 | O16 | 10 | (4,12) | e6->e8 | B4-B1 | 0.000745 | -0.001348 | no difference | no difference |
| EM1.8/2.0 | O16 | 10 | (4,12) | e6->e8 | B5-B2 | -0.001352 | 0.000007 | no difference | no difference |
| EM1.8/2.0 | O16 | 14 | (4,12) | e6->e8 | B4-B1 | 0.000546 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (4,12) | e6->e8 | B5-B2 | 0.000995 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (4,9) | e6->e8 | B4-B1 | 0.000988 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (4,9) | e6->e8 | B5-B2 | 0.001763 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (6,12) | e6->e8 | B4-B1 | 0.002980 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (6,12) | e6->e8 | B5-B2 | -0.001557 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (6,9) | e6->e8 | B4-B1 | 0.003216 | - | default only | no difference |
| EM1.8/2.0 | O16 | 14 | (6,9) | e6->e8 | B5-B2 | -0.000529 | - | default only | no difference |
| NNLOsat | Ca40 | 10 | (4,12) | e6->e8 | B4-B1 | -0.059310 | - | default only | faster |
| NNLOsat | Ca40 | 10 | (4,12) | e6->e8 | B5-B2 | -0.069049 | - | default only | faster |
| NNLOsat | Ca40 | 10 | (4,9) | e6->e8 | B4-B1 | 0.033852 | -0.009743 | not separable from the splitting | not faster |
| NNLOsat | Ca40 | 10 | (4,9) | e6->e8 | B5-B2 | 0.041671 | 0.005177 | mixed (rule silent) | not faster |
| NNLOsat | Ca40 | 10 | (4,9) | e8->e10 | B4-B1 | 0.043312 | - | default only | not faster |
| NNLOsat | Ca40 | 10 | (4,9) | e8->e10 | B5-B2 | 0.057176 | - | default only | not faster |
| NNLOsat | Ca40 | 10 | (6,9) | e6->e8 | B4-B1 | 0.035698 | - | default only | not faster |
| NNLOsat | Ca40 | 10 | (6,9) | e6->e8 | B5-B2 | 0.036512 | - | default only | not faster |
| NNLOsat | O16 | 10 | (4,12) | e4->e6 | B4-B1 | 0.015272 | -0.043675 | not separable from the splitting | not faster |
| NNLOsat | O16 | 10 | (4,12) | e4->e6 | B5-B2 | 0.019090 | -0.007666 | not separable from the splitting | not faster |
| NNLOsat | O16 | 10 | (4,12) | e6->e8 | B4-B1 | 0.005570 | -0.047206 | not separable from the splitting | no difference |
| NNLOsat | O16 | 10 | (4,12) | e6->e8 | B5-B2 | -0.132120 | -0.040474 | faster | faster |
| NNLOsat | O16 | 10 | (4,12) | e8->e10 | B4-B1 | -0.001039 | - | default only | no difference |
| NNLOsat | O16 | 10 | (4,12) | e8->e10 | B5-B2 | -0.009926 | - | default only | no difference |
| NNLOsat | O16 | 10 | (4,9) | e6->e8 | B4-B1 | 0.011049 | - | default only | not faster |
| NNLOsat | O16 | 10 | (4,9) | e6->e8 | B5-B2 | -0.125958 | - | default only | faster |
| NNLOsat | O16 | 10 | (6,9) | e6->e8 | B4-B1 | 0.061927 | - | default only | not faster |
| NNLOsat | O16 | 10 | (6,9) | e6->e8 | B5-B2 | -0.136715 | - | default only | faster |

Counts (30 cases): faster 1; not faster 0; no difference 2; not separable from the splitting 5; mixed (rule silent) 2; default only 20.
- "mixed (rule silent)": the two schemes disagree but with no sign change, so none of the four phrases of the rule applies: EM1.8/2.0 16O e4->e6 B5-B2 (-0.0004 / -0.0226) and NNLOsat 40Ca (4,9) e6->e8 B5-B2 (+0.0417 / +0.0052).
- Default D alone, all 20 default-only cases (derived): no difference 10, not faster 6, faster 4. (EM 8 no difference + 16O (4,12) e8->e10 2 no difference; not faster: 40Ca (4,9) e8->e10 x2, 40Ca (6,9) x2, 16O (4,9) B4-B1, 16O (6,9) B4-B1; faster: 40Ca (4,12) x2, 16O (4,9) B5-B2, 16O (6,9) B5-B2.)

Mismatches with the findings (every verdict compared with F-Q3-020, F-Q3-021, F-Q3-023, ANSWER.md):
- No number differs: all D values reproduce the stated ones to the printed digits (16O NNLOsat (4,12): +0.015/-0.044, +0.019/-0.008, +0.006/-0.047, -0.132/-0.040; e8->e10 -0.001, -0.0099; (4,9) +0.011, -0.126; (6,9) +0.062, -0.137; 40Ca (4,9) +0.034/-0.010, +0.042/+0.005; (4,12) -0.059, -0.069; (6,9) +0.036, +0.037; EM e_big 10 +0.0040/-0.0258 etc.; EM e_big 14 largest 0.0032).
- Wording 1: 40Ca (4,9) e6->e8 B5-B2. Rule as written here: default not faster, none no difference, no sign change = "mixed (rule silent)". F-Q3-023 and ANSWER.md say "only formally separable". Same facts, different label.
- Wording 2: EM1.8/2.0 e4->e6 B5-B2 (-0.0004 / -0.0226). Rule as written here = "mixed (rule silent)"; F-Q3-021 says "formally not met"; data/em_ns_cycle26.csv says "separable (rule not met)". Same facts.
- Wording 3: 16O NNLOsat (4,12) e8->e10 B5-B2 = -0.009926: "no difference" here and in F-Q3-020 (below the limit by 0.07 keV); tasks/Q3-27-A had called it "not faster".
- Missing in data (not counted): EM1.8/2.0 (6,15) pairs named in ANSWER.md "still open" have no source CSV in this card; 40Ca B3 (6,9) e6 is "finished = no" in ca69_cycle28.csv (B3 has no partner anyway); 16O NNLOsat (6,12) e6 and (8,9) e8 have a single e_small, so no step.

Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/charter_table.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/charter_table.csv, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/charter_verdicts.csv, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-29-C/RESULT.md.
Jobs submitted: none.

Not done or not verified: run status was not checked in the run directories (card: energies from the tables only). "finished rc 0" holds for the (6,12) rows; the other rows in step_612_e8_cycle26.csv are labelled "from n7_correction_cycle20.csv" and were accepted. data/nnlo_steps_cycle27.csv holds space steps only (not e_small steps) and was not used; F-Q3-020's cycle-28 B5-B3 values are outside the charter pairs. Per the card, B5 is paired with B2 for NNLOsat as well.

Notes: e_big 14 EM rows are labelled B1/B2 in step_612 and B1x14/B2x14 in eb14; I treated them as the same runs (their energies agree). Scheme "none" exists only for EM (4,12) e_big 10, 16O NNLOsat (4,12) e4-e8 and 40Ca (4,9) e6-e8.

Next: decide whether "mixed (rule silent)" cases are to be labelled by a rule extension in DECISIONS.md before the charter table is written.

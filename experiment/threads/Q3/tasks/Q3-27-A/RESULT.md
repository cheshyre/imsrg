For 16O NNLOsat at (4,12), the e_small criterion is not separable from the splitting scheme in three of four comparisons (B4 vs B1 both steps, B5 vs B2 for e4->e6); B5 vs B2 for e6->e8 is separable (B5 step smaller than B2 in both schemes); all checks on the two final runs pass except that each has 30 "BCH_Transform not converged" lines.

Task Q3-27-A. Done check: pass (three CSVs exist; B5 e8 no-split run has rc 0 and appears; tables below).

All numbers measured from T/data/nnlo_dE_cycle27.csv and nnlo_steps_cycle27.csv (T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3), written by tools/nnlo_table.py cycle27 from runs in /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-a (default) and q3-nnlo-ns (none). Differences and verdicts are derived. Energies in MeV; dE_N7 = E(N7) - E(IMSRG(2)), (4,12) = (e_big 4... as in the CSV column t=4, E=12), equal basis, e_small, settings and splitting.

## Step 2: step of dE_N7 at (4,12)

| Basis | e4->e6 default | e4->e6 none | e6->e8 default | e6->e8 none |
|---|---|---|---|---|
| B1 | -0.197691 | -0.095517 | +0.035196 | +0.102754 |
| B4 | -0.212963 | -0.051842 | -0.040766 | +0.055548 |
| B2 | -0.011546 | +0.102279 | +0.148910 | +0.143967 |
| B5 | +0.030636 | +0.094613 | +0.016790 | +0.103493 |
| B3 (default only) | -0.076544 | - | +0.008378 | - |

Size differences |step(B4)|-|step(B1)| and |step(B5)|-|step(B2)|:

| Comparison | e4->e6 default | e4->e6 none | e6->e8 default | e6->e8 none |
|---|---|---|---|---|
| B4 - B1 | +0.015272 | -0.043675 | +0.005570 | -0.047206 |
| B5 - B2 | +0.019090 | -0.007666 | -0.132120 | -0.040474 |

## Step 3: rule of cycle 18 (change > 0.01 MeV between schemes AND sign change)

| Comparison | Change none - default | Sign change | Verdict |
|---|---|---|---|
| B4 vs B1, e4->e6 | -0.058947 | yes (+ to -) | not separable from the scheme |
| B4 vs B1, e6->e8 | -0.052776 | yes (+ to -) | not separable from the scheme |
| B5 vs B2, e4->e6 | -0.026756 | yes (+ to -) | not separable from the scheme |
| B5 vs B2, e6->e8 | +0.091646 | no (both -) | reading: |step(B5)| smaller than |step(B2)| by 0.132 (default) and 0.040 (none), i.e. not faster in either scheme; the size of the difference depends on the scheme |

## Step 4: total energies

E(N7) differences:

| Pair | e4 default | e4 none | e6 default | e6 none | e8 default | e8 none |
|---|---|---|---|---|---|---|
| B4 - B1 | -0.800262 | -0.798998 | -1.216110 | -1.222268 | -0.044762 | -0.036800 |
| B5 - B2 | -1.217029 | -1.226683 | -1.140527 | -1.144912 | +0.146077 | +0.126414 |

E(IMSRG(2)) step e6 -> e8:

| Basis | default | none |
|---|---|---|
| B1 | -3.191726 | -3.374722 |
| B2 | -3.905385 | -3.950622 |
| B4 | -1.944416 | -2.142048 |
| B5 | -2.486661 | -2.638822 |

## Step 5: checks (runs in /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-ns)

| Run | rc | final ||eta|| (last_eta in CSV) | "BCH_Transform not converged" lines | "Mass != Tr(rho)" lines | Result |
|---|---|---|---|---|
| wns-n7-O16sat-B5x10-e8-t4-E12 | 0 | 9.673e-04 | 30 | 0 | eta pass, Mass pass; BCH warnings present |
| wns-n7-O16sat-B2x10-e8-t4-E12 | 0 | 9.819e-04 | 30 | 0 | eta pass, Mass pass; BCH warnings present |

Jobs submitted: none.
Files written: T/data/nnlo_runs_cycle27.csv, T/data/nnlo_dE_cycle27.csv, T/data/nnlo_steps_cycle27.csv, T/tasks/Q3-27-A/RESULT.md.

Not done or not verified: the card gives no limit for the BCH warning count; I report 30 each without judging it. For comparison (not required), the B1 and B4 e8 no-split runs have 34 and 35 such lines. "Final ||eta||" is taken from the CSV column last_eta, not re-read from out.txt.

Notes: "Faster/not faster" in the B5 vs B2 e6->e8 reading is interpreted as smaller or larger |step|; both steps there are positive.

Next: lead writes the final NNLOsat e_small verdict with these three "not separable" comparisons and the one separable one.

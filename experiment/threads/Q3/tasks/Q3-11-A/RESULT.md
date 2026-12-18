Done: 16 cut-calibration runs (q3-cut1) were submitted as 4 jobs, 63411155 to 63411158.

Task Q3-11-A. Done check: pass (`nat.py runs --name q3-cut1` lists 16 runs, all pending; `nat.py jobs` shows 4 new jobs, all PENDING).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Lines / distinct ids | 16 / 16 | measured | runsets/q3-cut1.runs |
| Lines with threebody_cut=occnat | 14 | measured | runsets/q3-cut1.runs |
| All lines with eta_criterion=1e-3 ds_0=0.01 emax=8 emax_imsrg=6 | yes | measured | runsets/q3-cut1.runs |
| Lines with NAT_density_file (B4x8 / B5x8) | 8 (3 / 5) | measured | runsets/q3-cut1.runs |
| Requested node-hours | 4 x 2.75 = 11 | derived | nat.py jobs |

Jobs submitted: 63411155, 63411156, 63411157, 63411158 (nat-Q3-q3-cut1-000 to -003).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-cut1.runs, this file.

Not done or not verified: no run has started, so there are no energies.

Notes: none.

Next: collect the 16 runs when the jobs finish and compare the cut energies with the uncut ones.

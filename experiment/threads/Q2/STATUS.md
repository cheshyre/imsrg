Cycle 19, 2026-12-21T05:07Z, started. 16O NNLOsat density not finished at 05:08Z (rc missing); waiting for it inside the cycle until 05:48Z; checker reads ANSWER.md as a whole. If cut off: PLAN item 4 is still to do.
The 30% criterion in energy and radius is not met, likely: no useful gain for EM1.8/2.0, a gain in energy only for NNLOsat; waiting for Q1's NNLOsat e12 densities (d12o, d12ca), the last open item.

Cycle 18, 2026-12-21, closed. Done criteria: table for 16O and 40Ca complete (data/final_table.md), verdict likely.
- Done: cx12 and cn10 read (34 runs, all converged). F-Q2-017: 40Ca T ratios without splitting in the final flow are within 0.03 of the split ones; F-Q2-011 stands. Checked, corrected, not rechecked.
- Done: data/final_table.md (one row per case: T of B1, B4, B2, B5, B3, BF at e_small 6, 8, 10, scheme), tools/final_table.py.
- Pending: d12o 63537295, d12ca 63537296 (dependency on Q1's 63517547, 63517552; 16O NNLOsat run has no rc yet at 00:12Z).
- Next (04:30Z): if runs/Q1/hard12cpu/O16_NNLOsat_B0_ebig12_edens12/rc is 0 and d12o still pending, cancel 63537295 with nat.py and submit runs/Q2/full/d12o.sh without the dependency (PLAN item 4).
- Needs: Q1's jobs 63517547 (16O NNLOsat) and 63517552 (40Ca NNLOsat). Close by hour 132 with or without them.
- Node-hours: cpu 51 of 400 (nat.py), gpu 7 of 2500.

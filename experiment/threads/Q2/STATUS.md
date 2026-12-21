Cycle 20, 2026-12-21T07:07Z: started.

The verdict is mostly no, likely: the IMSRG(2) density lowers the energy truncation error clearly only for NNLOsat; the 30% criterion is met only formally (B5 in 16O), never in calcium. Waiting for Q1's NNLOsat e12 densities.

Cycle 19, 2026-12-21, closed. Done criteria: table for 16O and 40Ca complete (data/final_table.md), verdict likely.
- Done: ANSWER.md checked as a whole (all table rows recomputed, at most 0.05 keV off); its first paragraph was not confirmed and is rewritten: corrected, not rechecked. 11 ratios in the final table corrected by 0.01.
- Pending: d12o 63537295, d12ca 63537296 (dependency on Q1's 63517547, 63517552). The 16O NNLOsat density had no density file and no rc at 05:48Z (job running, 24.5 h).
- Next (07:00Z): if runs/Q1/hard12cpu/O16_NNLOsat_B0_ebig12_edens12/rc is 0, cancel 63537295 with nat.py and submit runs/Q2/full/d12o.sh without the dependency (PLAN item 4); then NEXT=jobs.
- Needs: Q1's jobs 63517547 (16O NNLOsat) and 63517552 (40Ca NNLOsat). Closes by hour 120 with or without them.
- Node-hours: cpu 51 of 400 (nat.py), gpu 7 of 2500.

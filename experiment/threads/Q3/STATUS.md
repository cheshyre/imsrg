Cycle 12, 2026-12-19T00:07Z: started.

Waiting for jobs: no three-body truncation is converged yet, so the comparison of IMSRG(2)-density and MP2 orbitals stays open; next milestone is the hour-192 verdict table.

Cycle 11, 2026-12-18T09:19Z. Done criteria met: 1 of 2 (products/Q3/N7_COSTS.md).
- Done: B1x10/B2x10 e4 (4,12) collected: dE_N7 -0.099/-0.115 MeV, within 0.003 MeV of e_big 8 and 14 (not checked by a second agent). No new finding.
- Submitted: q3-cut1 (63411155 to 63411158, 16 runs, 11 node-h): error of D2's n(1-n) three-body cut against known uncut energies at e_big 8, e_small 6. Predicted to keep 4 to 31% of the elements at (6,12) for eps 1e-7 to 1e-8 (data/cut_counts_cycle11.csv).
- Running: B0/B2 e8 (6,12), B1x10/B2x10 e6 (4,12). Pending: 18 jobs, the longest are (6,15) with 48 h and (6,12) x10 with 36 h.
- Next: PLAN.md items 11c (reading q3-cut1) and 12 (every B4x10/B5x10 run needs a "Core Energy" line; norm controls -126.435222/-126.418059 MeV).
- Blocked by / needs: B4/B5 at e_big 14 needs D1's transform for e_big > e_dens (xform3 queued).
- Node-hours: cpu 323.5 of 1300 (nat.py, includes queued jobs), gpu 0 of 500.

On track: yes at hour 64, because the gap queue ran, Q4 is ahead of its milestone, and Q2 has a first verdict; the weak point is Q3, which has no NNLOsat run yet.

Cycle 5, 2026-12-20T05:07Z (cycle 4 was cut off without a record).
- Result: for EM1.8/2.0 the IMSRG(2) density gives no better truncated space (truncation error 8 -> 6 within 2%); for NNLOsat in 16O it halves the error, but frozen MP2 orbitals (B3) come within 5% of the hybrid form (findings/D-001.md; numbers checked, wording corrected after the check).
- Directives: B3 is the candidate recipe; Q3 runs 16O NNLOsat first (limit 80 node-hours); Q5 tests a composite density; Q4 closes by hour 96, Q1 by hour 120; CPU jobs go to full `regular` nodes.
- Done: D1, D2. Q1's 8 densities and Q5's two jobs are queued, as Matthias asked. No budget move. CPU 1078 of 3200, GPU 18 of 15000 node-hours, queued jobs included (driver's table).
- Read first next time: Q2 eq10 and eq12 (does D-001 hold at 10 and 12?), Q3 (6,12) at e_big 14 and the NNLOsat set, checks of F-Q4-016 to 019, Q5's composite density.

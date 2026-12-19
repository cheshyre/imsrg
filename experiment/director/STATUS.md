On track: yes at hour 35, because all milestones up to hour 72 are met and the queue covers the 24-hour gap; the brakes are the job limits, and Q3's convergence is the weak point.

Cycle 3, 2026-12-19T00:07Z (in place of the pre-gap cycle of 21:07Z).
- **For Matthias:** the driver's limit of 90 pending jobs is reached and blocks four Q3 jobs and one Q2 job. Only you can raise `max_pending_jobs` (experiment/framework/config.json). Places are rationed: Q3, Q2, Q4, Q5.
- Result: in 16O (EM1.8/2.0, e_big 12) B5 has 34 to 36% less energy error than B1 at e_small 8 and 10; in calcium less than 10% change (F-Q2-002, 003). Open: better space or scheme effect.
- Q3: dE_N7 shifts by 0.3 MeV without Magnus splitting (F-Q3-012, not checked); the verdict uses truncation steps.
- Directives: Q4 withdraws 24 runs that repeat Q2's; D1 and D2 close; Q5 activated (cheaper densities, cost table, recipe). Budget unchanged: CPU 556 of 3200, GPU 44 of 15000 node-hours (driver's table).
- Gap queues, pending at 00:21Z: Q4 40, Q2 21, Q3 11 (one of 36 h), Q1 9, D2 5, D1 4.
- Read first after the gap: Q2 s8im and s12im, Q3 q3-cut1, Q4 same12 and same12h, D1 63454394 and 63426646.

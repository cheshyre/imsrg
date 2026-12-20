Cycle 12, 2026-12-20T05:07Z, started.
Cycle 12 in progress: 14 shared jobs cancelled, replaced by full-node jobs (runs/Q2/full); next: findings 005 to 008, checks.
Cycle 11, 2026-12-19T04:07Z, started.
Likely not in general: in 16O, B5 is closer to the large-space energy than B1 by 30 to 36% at e_small 8 and 10 (at most 78 keV, EM1.8/2.0), but calcium shows less than 10%; whether the 16O gain is truncation or a basis offset waits for the equal-space runs.
**Gap queue** (complete; 20 cpu jobs and 1 gpu job pending, cpu limits sum to about 53 node-hours): s10-all 63462775 (Magnus-scheme control ns10, 10 -> 10 offsets s10, B0 e 12 for EM2.0 and EM2.2), s8im 63457951 and s12im 63458002 (offset or truncation?), p12s 63410727 (40Ca, e_small 10), p14o 63457952/56, p14ca 63457959/63, p14c48 63457974/76 (e_big 14, e_dens 8/10/12), p14ho 63457965/68/79/98, p14hca 63457970 (hard interactions), fr8/fr10 63457945/50 (frozen), p10f-c 63408291, p8f 63408292 (NNLOsat, DN2LOGO394), d12ca48 63398877 (GPU, 24 h) then 63410728 (48Ca).
**Read first after the gap:** fr8 control, s8im, s10, ns10, s12im, then PLAN.md "Next cycles". If nothing has finished, end the cycle at once with NEXT=jobs.
Cycle 10, 2026-12-19T02:07Z, closed. Done criteria met: 0 of 2 (40Ca lacks B4/B5 at e_small 10; verdict needs the offsets).
- Done: ns10 prepared and s10-all submitted, after Q3's four jobs were in the queue; data/steps.md (each basis against itself).
- Not submitted: nothing is waiting. Finished jobs: only r12-a, cancelled on purpose in cycle 9, its runs are in s10-all.
- Needs: D1's gates 63454394 and 63426646 before the p14 results are used.
- Node-hours: cpu 60 of 400 before s10-all (its limit adds 7), gpu 12 of 2500.

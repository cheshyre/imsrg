Cycle 10, 2026-12-19T02:07Z: started.
Likely not in general: in 16O, B5 is closer to the large-space energy than B1 by 30 to 36% at e_small 8 and 10 (at most 78 keV, EM1.8/2.0), but calcium shows less than 10%; whether the 16O gain is truncation or a basis offset waits for the equal-space runs.
**Gap queue** (pending, cpu limits sum to about 46 node-hours): s8im 63457951 and s12im 63458002 (offset or truncation?), p12s 63410727 (40Ca, e_small 10), p14o 63457952/56, p14ca 63457959/63, p14c48 63457974/76 (e_big 14, e_dens 8/10/12), p14ho 63457965/68/79/98, p14hca 63457970 (hard interactions), fr8/fr10 63457945/50 (frozen), p10f-c 63408291, p8f 63408292 (NNLOsat, DN2LOGO394), d12ca48 63398877 (GPU, 24 h) then 63410728 (48Ca).
**First action, not submitted yet (refused, 90 pending jobs):** `OMP_STACKSIZE=1G python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q2 --name s10-all --qos shared --cpus 128 --time 12:00:00 /pscratch/sd/h/heinzm/nat-study/runs/Q2/s10/all.sh` (10 -> 10 offsets, then r12). If it is submitted and nothing has finished, end the cycle with NEXT=jobs.
**Read first after the gap:** fr8 control, s8im, s10, then PLAN.md "Next cycles".
Cycle 9, 2026-12-19T00:07Z, closed. Done criteria met: 0 of 2 (40Ca lacks B4/B5 at e_small 10; verdict needs the offsets).
- Done: 16O EM1.8/2.0 at 12 -> 6, 8, 10 (F-Q2-003), hardness series EM1.8 to EM2.2 (F-Q2-004), both checked and corrected; F-Q2-002 established.
- Needs: D1's gates 63454394 and 63426646 before the p14 results are used. Director: the limit of 90 pending jobs now blocks submissions.
- Node-hours booked: cpu 61.4 of 400 (includes 1.75 of the cancelled r12 until the next refresh), gpu 12 of 2500.

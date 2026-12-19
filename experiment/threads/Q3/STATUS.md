Cycle 13, 2026-12-19T02:07Z: started.
Gap queue (existing jobs are pending or running; four new jobs wait for queue places. REQUEST TO THE DIRECTOR: nat.py refuses them, 90 jobs pending over all threads, limit 90; needed are four places or a higher max_pending_jobs):
- Queued: q3-n7t6-xl 63398872 (running, (6,15) B2 e6); q3-l3n3-m 63408428, q3-l3p3-l 63408429, q3-l3p4-s/m/l 63408430-32, 63408434 (B4/B5 against B1/B2 at e_big 10, up to (6,9)); q3-l3p5-m 63408436 (36 h, the same at (6,12)); q3-cut1 63411155-58 (error of the n(1-n) cut).
- NOT queued yet, scripts ready in runs/Q3/<set>/chain.sh: q3-l4 (40 h, e_big 14 with B4/B5 up to (6,9)), q3-l4-xl6 (40 h, (6,12) e6), q3-cut2 (36 h, cut at (6,12)), q3-l4-xl8 (48 h, (6,12) e8). Submit with `nat.py submit --thread Q3 --name <set> --time <HH>:00:00 <chain.sh>`.
- The steering minimum is met without them: q3-n7t6-xl runs until about 2026-12-20T12:00Z and q3-l3p5-m requests 36 h. The four sets hold the e_big-14 series for the final table, so the next cycle submits them first (order as listed).
- Read first after the gap: PLAN.md item 13 (first the i2 runs of B4x14/B5x14 in q3-l4: trace, skipped 0, Core Energy; if they fail, all B4x14/B5x14 runs are void).

Cycle 12, 2026-12-19T00:49Z. Done criteria met: 1 of 2 (cost map). Waiting for jobs; next milestone is the matched pairs B4/B1 and B5/B2 at (6,12).
- Done: splitting test (values of dE_N7 uncertain by 0.3 MeV, the tested truncation step by 3%, F-Q3-012); at e_big 8 only the step (4,8) -> (4,9) differs between the bases by more than 0.01 MeV (F-Q3-013, restated after the check); dE_N7 at (6,12) e8: B0 +0.165, B2 -0.419 MeV.
- Blocked by / needs: queue places (above).
- Node-hours: cpu 269 of 1300 (driver's table), gpu 0 of 500; the four new jobs request 164.

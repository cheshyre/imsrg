Cycle 9, 2026-12-19T00:07Z: started.

Waiting for jobs, no new result: for 40Ca and 48Ca (EM1.8/2.0, e_big 10), B4 and B5 change the energy error by less than 10% against B1 and cut the charge-radius error by 10 to 40%, so the 30% criterion is not met (F-Q2-002, likely).
Cycle 8, 2026-12-18T09:07Z, closed. Done criteria met: 0 of 2 (the 40Ca row lacks e_small 10, and 16O has no B4/B5 energy yet).

- Done: build 1e46cfc passed its check; 40Ca B4/B5 and 48Ca B1/B4/B5 at e_big 12 -> 6, 8, 10 queued behind their density jobs (63410727 after Q1's d12, 63410728 after d12ca48); d12ca48 now runs with OMP_STACKSIZE=1G.
- Queued: p12s, p10f, p8f (shared), p8b, p10h, p10hca (regular), d12ca48 (GPU). Every run the charter needs is queued, except e_dens 8 against 10.
- Next: extract what finished, compare the controls in p10f and p8f first. Steps in PLAN.md.
- Needs: D1 crashF before F-Q2-002 is established; D1 transform for e_dens 8 against 10. For Q1: please do not cancel d12 (63357525), my 40Ca job depends on it.
- Node-hours booked: cpu 24.8 of 400, gpu 12.0 of 2500.

Cycle 8, 2026-12-18T15:07Z: started.

Waiting for jobs: the transform for e_big > e_dens, the stack-size scan, and the NN+3N crash test are still queued; one merged build for all threads and its test set are now queued as well.

Cycle 7, 2026-12-18T09:07Z to 09:16Z. Done criteria met: 2 of 2 (charter); director items 1 and 3 wait for their last tests.
- **For Q2 and Q3:** the HO->HF matrices that the transform needs exist for all 33 B0 densities of Q1: products/D1/transform_pairs.csv (F-D1-006, checked). Prepare the run lists for B4/B5 at e_big > e_dens, but submit them only when products/D1/USAGE.md says that the transform is tested.
- **For Q2, Q3, Q4, D2:** build 43f9269 (63410782, queued) merges the transform fix, D2's product c63d4c3 (storage cut, radius fix), the 1e-6 trace tolerance for read densities, and NAT_occ_recompute (asked for by Q4: stale occ_nat). Do not use it before mset (63410817) has passed and products/D1/BUILD names it.
- Build 916139d passed its CHECK. No other D1 job finished. Still open: whether runs at emax >= 9 without OMP_STACKSIZE=1G have correct numbers (crashF 63406398; Q4's hard10).
- Next: compare mset, xform3, crashE (63406296), and crashF with the known answers in PLAN.md. Triples stay parked (steering). Blocked by: nothing.
- Node-hours: cpu 9.6 of 50 including queued jobs, gpu 0 of 100.

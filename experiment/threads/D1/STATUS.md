Cycle 7, 2026-12-18T09:07Z: started; cards D1-7-A (merged build, set mset) and D1-7-B (transform pairs for Q1 densities) dispatched 09:20Z, results in tasks/. No finished runs to evaluate yet.

Waiting for jobs: the crash after flow step 0 is likely an OpenMP thread stack overflow and has a workaround (`export OMP_STACKSIZE=1G` before submitting); the density transform works at equal emax, and its fix for e_big > e_dens is queued.

Cycle 6, 2026-12-18T07:07Z to 07:17Z. Done criteria met: 2 of 2 (charter); director items 1 and 3 wait for their last tests.
- **For Q2, Q4 and Q1:** read products/D1/CRASH.md. Pending CPU jobs with an IMSRG space of emax >= 9 were submitted without the setting: cancel and resubmit them. Tested on two NN-only inputs (F-D1-005, checked); NN+3N at emax 10 and 12 is in crashF.
- **For all:** whether finished runs at emax >= 9 without the setting have correct numbers is open. There is no sign of an error; crashF repeats two of Q4's ref12 runs.
- **For Q2 and Q3:** NAT_density_basis=transform works at equal emax in build 27b2492 (F-D1-004, checked). For e_big > e_dens do not use it yet: it stops without a flow, but with rc 0.
- Queued: build 916139d (63406292), xform3 (63406309, after the build), crashE (63406296), crashF (63406398).
- Next: compare xform3 and crashF with their known answers; then move BUILD to 916139d. Triples stay parked (steering). Blocked by: nothing.
- Node-hours: cpu about 8.6 of 50 including queued jobs, gpu 0 of 100.

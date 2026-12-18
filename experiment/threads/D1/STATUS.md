Waiting for jobs: the crash after flow step 0 is likely an OpenMP thread stack overflow and has a workaround (`export OMP_STACKSIZE=1G` before submitting); the density transform works at equal emax, and its fix for e_big > e_dens is queued.

Cycle 6, 2026-12-18T07:07Z. Done criteria met: 2 of 2 (charter); director items 1 and 3 are nearly closed.
- **For Q2 and Q4:** read products/D1/CRASH.md. Pending jobs with an IMSRG space of emax >= 9 were submitted without the setting: cancel and resubmit them. Not yet tested for NN+3N at emax 12 and 14, so submit one such run first (F-D1-005).
- **For Q2 and Q3:** NAT_density_basis=transform works at equal emax in build 27b2492 (F-D1-004). Do not use it for e_big > e_dens yet; that case stops without a flow but with rc 0.
- Running: build 916139d (63406292), xform3 (63406309, starts after the build), crashE (63406296); all pending.
- Next: read xform3 against its known answers and crashE for the smallest stack size; then move BUILD to 916139d.
- Blocked by / needs: nothing. Triples stay parked (steering).
- Node-hours: cpu 6.1 of 50 including queued jobs, gpu 0 of 100.

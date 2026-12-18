Cycle 9, 2026-12-18T16:07Z: started.

Waiting for jobs: the density transform for e_big > e_dens passed its first test exactly (emax 8 -> 10); the tests with the full density, also at e_big 14, are queued.

Cycle 8, 2026-12-18T15:07Z to 15:33Z. Charter criteria met: 2 of 2.
- **Gap queue:** build 43f9269 (63410782), then mset (63410817: merged build) and X_B1_e14 (63426646: transform at e_big 14); xform3 (63406309: transform); crashF (63406398) and copies crashFs (63426648, 63426649, 63426652: are finished emax >= 9 runs right). This is under 30 h of work, and it is all D1 needs. Read first: gate.txt of 63426646, then crashF against runs/Q4/ref12.
- **For Q2 and Q3:** queue B4/B5 at e_big > e_dens now with `--after 63426646`; they start only if that test passes. Recipe: products/D1/USAGE.md.
- **Crash:** crashE (NN-only) shows that the thread stack size alone decides; OMP_STACKSIZE=1G stays the advice (products/D1/CRASH.md). Whether finished NN+3N runs at emax >= 9 are right is still open (crashF).
- **For the director:** the GPU offload does not run with emax_imsrg < emax, so GPU slots do not help B1 to B5 runs. The limit of 90 pending jobs was reached at 15:14Z, partly by my jobs; I cancelled 10. It can block the other threads' gap queues: please raise it.
- Next: submit crashG (refused by that limit). Blocked by: CPU queue. Node-hours: about 11 of 50 CPU, 0.9 of 100 GPU, including queued jobs.

Cycle 10, 2026-12-18T18:07Z: started.

Waiting for jobs: seven finished runs at emax 10 and 12 without the stack setting are confirmed by repeats (F-D1-008); the transform for e_big > e_dens passed its first test (8 -> 10), the full tests are queued.

Cycle 9, 2026-12-18T16:07Z to 16:20Z. Charter criteria met: 2 of 2.
- **For Q2, Q4, director:** usable now: Q4/ref12 (16O, 40Ca B0 at emax 10 and 12; 48Ca B0 at emax 10) and B2 at e_big 14, e_small 10 (h1nat, h4). E0 equals a second run at every step. Other finished runs at emax >= 9 have no repeat; none is known to be wrong (products/D1/CRASH.md).
- **Gap queue** (under 30 h of work, all D1 needs): build 43f9269 (63410782), then mset (63410817: merged build) and X_B1_e14 (63426646: transform at e_big 14); xform3 (63406309: transform); crashF (63406398) and copies crashFs (63426648, 63426649, 63426652); crashG (63428847: control). Read first: gate.txt of 63426646, xform3, then crashF against runs/Q4/ref12.
- **For Q2 and Q3:** queue B4/B5 at e_big > e_dens now with `--after 63426646`; they start only if that test passes. Recipe: products/D1/USAGE.md.
- **For the director:** the CPU build 43f9269 has waited 7 h in `shared`, and the transform gate waits behind it. The GPU offload does not run with emax_imsrg < emax.
- Blocked by: CPU queue. Node-hours: about 11 of 50 CPU, 0.2 of 100 GPU, including queued jobs.

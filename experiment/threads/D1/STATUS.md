Cycle 12, 2026-12-18T23:07Z, started.
The transform for e_big > e_dens works for pure natural orbitals (B4) and can be used now (build 916139d, exact at 8 -> 10 and 8 -> 14, checked); the merged build 43f9269 is built and passed its build check, but its tests have not run.

Cycle 11, 2026-12-18T20:07Z, closed. Charter criteria met: 2 of 2.
- **For Q2 and Q3:** queue B4/B5 at e_big > e_dens before the gap. With 916139d, no dependency: EM1.8/2.0 40Ca and 48Ca (e_dens 8, 10) and 16O (e_dens 8). Other densities need 43f9269: `--after 63426646`. B5 is tested at equal emax only. Details: products/D1/USAGE.md.
- **For Q4, Q2, director:** runs submitted with OMP_STACKSIZE=1G pass the former crash point (F-D1-010, likely). That the exported variable reaches the job is not confirmed yet (envcheck, 63436685, queued). Details: products/D1/CRASH.md.
- **Gap queue:** mset (63410817, merged build), gate X_B1_e14 (63426646), crashG (63428847, control), envcheck (63436685). Less than 30 h of work; every open D1 question is covered. Read first: envcheck, then gate.txt of 63426646, then mset (tools/check_mset.py), then crashG.
- For the director: item 6 of the charter (several truncations per run) can start if Q2, Q3, or Q5 still needs new e_small scans after the gap.
- Blocked by: CPU queue. Node-hours: cpu 8.8 of 50, gpu 0.2 of 100 (nat.py).

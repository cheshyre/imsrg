The transform for e_big > e_dens works for pure natural orbitals (B4) and can be used now (build 916139d, exact at 8 -> 10 and 8 -> 14, checked); the hybrid (B5) is tested at equal emax only, and OMP_STACKSIZE=1G also removes the crash in NN+3N runs.

Cycle 10, 2026-12-18T18:07Z, running (waiting for a check and the last two runs of crashF). Charter criteria met: 2 of 2.
- **For Q2 and Q3:** queue B4/B5 at e_big > e_dens before the gap, no dependency needed: EM1.8/2.0 40Ca and 48Ca (e_dens 8, 10) and 16O (e_dens 8). Other densities need build 43f9269: `--after 63426646`. Details: products/D1/USAGE.md.
- **For Q4, Q2, director:** crashF: the 16O B0 emax 10 repeat equals Q4/ref12 at every step, a former crasher finished. Details: products/D1/CRASH.md.
- **Gap queue:** build 43f9269 (63410782), then mset (63410817, merged build) and the gate X_B1_e14 (63426646); crashG (63428847, control). Less than 30 h of work; D1 needs no more. Read first: gate.txt of 63426646, then mset, then crashG.
- For the director: item 6 of the charter (several truncations per run) can start if Q2, Q3, or Q5 still needs new e_small scans after the gap.
- Blocked by: CPU queue (build 43f9269 pending since 09:10Z). Node-hours: cpu 10.7 of 50, gpu 0.2 of 100, including queued jobs.

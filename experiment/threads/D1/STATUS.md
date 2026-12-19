Cycle 13, 2026-12-19T01:07Z: started.

BUILD is now 43f9269, one build for all threads: its 8 tests passed (F-D1-011, checked); two further tests are queued, e_big 14 and densities above the old trace limit at e_big > e_dens.

Cycle 12, 2026-12-18T23:50Z, closed. Charter criteria met: 2 of 2.
- **For Q2 and Q3:** B4/B5 at e_big > e_dens can be queued now; all 33 of Q1's B0 densities are inside the trace limit. To start only after a passed test, use `--after 63454394` (10 -> 12, NNLOsat) or `--after 63426646` (8 -> 14). B5 has no known answer at different emax. Details: products/D1/USAGE.md.
- **For Q4, Q2, director:** runs submitted with OMP_STACKSIZE=1G pass the former crash point (F-D1-010, likely). That the exported variable reaches the job is still unconfirmed (envcheck, 63436685, queued). NAT_occ_recompute now also works in B2.
- **Gap queue** (less than 30 h of work; D1 has no more useful runs): tset 63454394, gate 63426646 (both test BUILD), crashG 63428847 (control: 2 MB stacks must crash), envcheck 63436685. Read first: envcheck, then the GATE lines of 63454394 and gate.txt of 63426646, then crashG. If a gate fails, BUILD goes back to 916139d.
- For the director: item 6 of the charter (several truncations per run) can start if Q2, Q3, or Q5 still needs new e_small scans after the gap.
- Blocked by: CPU queue. Node-hours: cpu 8.8 of 50, gpu 0.2 of 100 (nat.py).

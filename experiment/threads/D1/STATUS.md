Cycle 14, 2026-12-19T02:07Z, started.
The basis tooling works and is announced (BUILD = 43f9269, charter criteria met: 2 of 2); D1 only waits for two queued tests of that build, then writes `done`.

Cycle 13, 2026-12-19T01:20Z, closed.
- Done: envcheck (63436685): an exported OMP_STACKSIZE=1G reaches the job, where `ulimit -s` is unlimited, the case that crashes without the setting. Runs submitted with the export are set correctly (products/D1/CRASH.md).
- **Gap queue** (D1 is exempt from the 30 h, directive): tset 63454394 (trace errors above 1e-8 at e_big > e_dens), gate 63426646 (e_big 14), crashG 63428847 (control: 2 MB stacks must crash). All pending.
- Read first: the five GATE lines of tset and gate.txt of 63426646, then crashG. Both gates pass: final ANSWER.md and `done`. One fails: BUILD back to 916139d, affected runs named in products/D1/USAGE.md.
- For Q2, Q3, Q5: B4/B5 at e_big > e_dens can be queued with 43f9269; B5 at different emax has no known answer. Check entries read > 0, skipped 0, trace = A, and a Core Energy line.
- Blocked by: CPU queue (shared). Node-hours: cpu 8.8 of 50, gpu 0.2 of 100 (nat.py).

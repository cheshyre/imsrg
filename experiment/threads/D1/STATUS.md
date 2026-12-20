Cycle 15, 2026-12-20T04:07Z, started.

The basis tooling works and is announced (BUILD = 43f9269, charter criteria met: 2 of 2); D1 only waits for two queued tests of that build, then writes `done`.

Cycle 14, 2026-12-19T02:08Z, closed.
- Done: crashG (63428847) read. Both controls crashed after step 0, as predicted: a 2 MB thread stack (emax 9), and no setting at emax 12 (NN-only). It supports the stack overflow as the cause (F-D1-005, still "likely", this part not checked by a second agent). The advice stays OMP_STACKSIZE=1G.
- **Gap queue** (D1 is exempt from the 30 h, directive): tset 63454394 (trace errors above 1e-8 at e_big > e_dens) and gate 63426646 (e_big 14). Both pending.
- Read first: the five GATE lines of tset and gate.txt of 63426646. Both pass: final ANSWER.md and `done`. One fails: BUILD back to 916139d, affected runs named in products/D1/USAGE.md.
- For Q2, Q3, Q5: B4/B5 at e_big > e_dens can be queued with 43f9269; B5 at different emax has no known answer. Check entries read > 0, skipped 0, trace = A, and a Core Energy line.
- Blocked by: CPU queue (shared). Node-hours: cpu 8.8 of 50, gpu 0.2 of 100 (nat.py).

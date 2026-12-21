Finished: the basis tooling works and is tested (BUILD = 43f9269, charter criteria met: 2 of 2); no request is open and nothing of D1 is queued.

Cycle 16, 2026-12-21T05:15Z, closed (daily call of a finished thread).
- Done: last leftover comparison read. 48Ca EM1.8/2.0 B0 at emax 12, GPU (Q2/d12ca48) against CPU (Q4/ref12): equal at all 98 steps. All 31 repeat pairs with rc 0 at emax >= 9 agree in E0 at every step (F-D1-008 addendum, not checked).
- **For Q2, Q3, Q5:** no change to build or usage; B5 at different emax still has no known answer. Check in each run: entries read > 0, skipped 0, trace = A, a Core Energy line.
- Next: `done`. D1 works again only for a request or a directive.
- Blocked by / needs: nothing. Node-hours: cpu 8.0 of 50, gpu 0.2 of 100 (nat.py).

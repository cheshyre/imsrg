Cycle 16, 2026-12-21T05:07Z, started.
Finished: the basis tooling works and is tested (BUILD = 43f9269, charter criteria met: 2 of 2); the last two tests passed, and nothing of D1 is queued.

Cycle 15, 2026-12-20T04:07Z, closed.
- Done: e_big 14 gate (63426646): E0 equal to the known value at all 133 steps. tset (63454394): 16O 8 -> 10 and 40Ca 10 -> 12 equal at all steps, 16O 10 -> 12 within 3.3e-7 MeV (limit 1e-6; cause: another two-body file in the known answer). F-D1-012, checked.
- **For Q2, Q3, Q4, Q5:** both gates passed, so B4/B5 results at e_big > e_dens can be used; nothing needs a rerun. B5 at different emax has no known answer. Still check: entries read > 0, skipped 0, trace = A, a Core Energy line.
- Gap queue: none (D1 is exempt by directive).
- Next: `done`. D1 runs again only for a request or a directive.
- Blocked by / needs: nothing. Node-hours: cpu 8.0 of 50, gpu 0.2 of 100 (nat.py).

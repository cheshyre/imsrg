Cycle 18, 2026-12-19T03:07Z, started.

No new result, waiting for 5 queued jobs: check 2 agrees in every finished pair (48Ca only weakly tested so far); what remains is one reading of two small sets, then `done` (milestone hour 144).

**Gap queue** (0.47 node-hours requested, less than 30 h: D2 has no more useful runs): close = 63437597, 63437599, 63437600 (build c63d4c3: does the cut equal the projection for a stronger 48Ca list and for frozen orbitals?); final = 63437601, 63437602 (does the merged build 43f9269 give the same digits with the cut?). All 5 were pending at 2026-12-19T00:07Z; none waits for another job. Read first: close, then final (PLAN.md, Next cycles).

Cycle 17, 2026-12-19T00:07Z, closed. Done criteria: checks 1, 2, 4, 5 pass; check 3 passes against the projection reference (m-scheme only for lists without repeated orbits).
- The ca48 jobs reported as finished were already read in cycle 16 (F-D2-017).
- **For Q3 and the director:** D1's product 43f9269 contains the storage cut, but the cut has not been run on it yet. Until set final is read, use products/D2/BUILD (c63d4c3) for runs with `threebody_cut`.
- Blocked by / needs: the shared queue only. Node-hours: cpu 3.1 of 100 (nat.py), gpu 0 of 100.

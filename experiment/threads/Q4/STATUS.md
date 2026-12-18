Cycle 6, 2026-12-18T04:07Z: started (reading b3h2; 4 of 5 jobs finished).
Waiting for jobs: H4 is supported for 48Ca (F-Q4-005, checked); b3h2 (B3 + H2 norm print, 5 jobs) is queued; hard-interaction es 10 is blocked by the crash D1 owns.

Cycle 5, 2026-12-17T21:07Z (closed about 21:50Z). Done criteria met: H4 (soft), plus soft verdicts for H1, H3, H5. Hard-interaction parts, H2 and B3 are still open.

- Done this cycle: re-extracted level1.csv (crash11, h1e12, ref14ca all crashed, ref14 OK); fixed the 48Ca N/Z swap in tables.py; F-Q4-005 (H4), F-Q4-006 (basis dependence) and F-Q4-007 (NNLOsat B1 and B2 disagree) checked and revised; extract/tables now handle B3 and H2 (Q4-5-B); b3h2 submitted (Q4-5-A, 63382180-63382185, 12.5 node-hour limit).
- Running: b3h2 (pending).
- Next: read b3h2 for the B3 table, the H2 removed norms, and the _gs cross-build check.
- Blocked by / needs: D1 crash fix (rc 139/134 at emax >= 10 hard, es 12 / emax 14 EM1.8/2.0); after it, resubmit hard es 10, h1e12, ref14ca, and 16O/40Ca B1/B2 12->12. D1 density transform for B4/B5.
- Node-hours used: cpu 33.6 of 500 charged at cycle start (+12.5 limit submitted this cycle), gpu 0 of 1500

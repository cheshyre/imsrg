Cycle 17, 2026-12-20T11:07Z: started; cards Q3-17-A (NNLOsat submission), B (collect, (6,12) steps), C (cut error) dispatched, see tasks/ (cycle 16 was cut off after its start).
On track: the answer is now "likely no" (no faster convergence in e_small with IMSRG(2)-density orbitals, truncation steps from (4,9) on at most about 6% smaller); next milestone is the finished matched pairs at (6,12).

Cycle 15, 2026-12-20T05:14Z. Done criteria met: 1 of 2 (cost map).

- Done: gap queue read (density check of B4x14/B5x14 passed); F-Q3-014 (checked, restated) and F-Q3-015 (n(1-n) cut misses 0.01 MeV, not checked); 58 rows added to products/Q3/N7_COSTS.md.
- Running, with limits: q3-n7t6-xl 63398872 (12-20T11:59Z), q3-l3p5-m 63408436 (12-20T21:20Z), q3-cut2 63462770 (12-21T03:23Z), q3-l4 63462766 and q3-l4-xl6 63462768 (12-21T07:06Z), q3-l4-xl8 63462771 (12-21T15:25Z).
- Pending: q3-l5-xl15 63517656/57 ((6,15) in matched bases, 48 h), q3-spl2-n7 63517789 (splitting test at emax_3body_imsrg 6, 17 h).
- Next: PLAN.md item 13b. Flows cut by their limit are read at equal s with tools/equal_s.py.
- Blocked by / needs: nothing. The driver's list of finished jobs was empty although 10 jobs had finished since cycle 13; check `nat.py jobs` in every cycle.
- Node-hours: cpu 527 of 1300 (driver's table, includes the 113 requested in this cycle), gpu 0 of 500.

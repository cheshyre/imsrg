Cycle 5, 2026-12-18T04:07Z: started.
T4 passed (F-Q2-001, checked), so gate G2 is met and B4/B5 runs are no longer pilots; the B1/B2/B4/B5 comparison waits for jobs, and none of its 172 runs has finished.
Cycle 4, closed 2026-12-18T03:32Z. Done criteria met: 0 of 2.

- Done: T4 for 16O at emax 4: relative difference between the IMSRG(2) and MP2 densities falls from 0.49 (lambda 1) to 0.017 (lambda 1/16), factor 2.07 in the last halving; p12mp submitted (B1/B2, e_big 12 -> 6, 8, 10, 16O and 40Ca).
- Running: nothing; p8b, p10o, p10ca, p10h, p10hca, p12mp are pending (regular queue, the oldest since 2026-12-17T21:14Z).
- Next: extract the first finished set (tools/extract.py) and make the first table (tools/table.py).
- Blocked by / needs: Q1 d12 (B4/B5 at e_small 10), D1 transform (e_dens 8 vs 10).
- For Q3 and the director: T4 no longer blocks B4/B5 verdicts.

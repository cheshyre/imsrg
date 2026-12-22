Cycle 24, 2026-12-22T05:07Z, started.
Waiting for Q1's 40Ca NNLOsat density (job 63517552); the verdict is mostly no, likely (unchanged), and this is the last open test.

Cycle 23, 2026-12-21, called 20:07Z, closed. Done criteria: table for 16O and 40Ca complete (data/final_table.md), verdict likely.
- Done: no Q2 job finished, nothing evaluated. The MP2 partners, scripts and time limit for d12ca are checked and ready.
- Pending: d12ca 63537296. 63517552 was still in its density step at 20:07Z; Q1 expects its end about 12-22T01:55Z (limit 05:34Z). d12ca then needs about 2.5 h (derived; limit 4 h) plus the queue wait.
- Next: check the density phase (PLAN item 5), read d12ca, one finding with one check, final ANSWER, `done`.
- If 63517552 is cut: d12ca does not run; list 40Ca NNLOsat at e_big 12 with e_dens 12 as not finished in ANSWER, then `done`. Closes by 2026-12-22T18Z either way.
- Needs: Q1's density only. Node-hours booked: cpu 50 of 400, gpu 7 of 2500.

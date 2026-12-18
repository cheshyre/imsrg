Waiting for jobs: all of check 2 and the product regression now run as 35 small shared jobs; next milestone hour 144.

Cycle 10, 2026-12-18T03:10Z (running). Done criteria met: checks 1, 4 (empty list), 3 (projection reference), 5 (dE, n(1-n), thesis lists). Partly: check 2 (energy only, 2 nontrivial cases), check 5 for E3max.

- Done this cycle: unit-proj3 read (F-D2-011 addendum, at the checker); build c63d4c3 passed CHECK; pending bundles replaced by shared jobs 63396223 to 63396272.
- Next: tools/check2.py on fix9s, chk2b, e3proj, prodreg, lowE3f, real4, n7e4 as they finish.
- Blocked by / needs: nothing.
- FOR THE DIRECTOR: small IMSRG(3) runs (under 30 GB, 8 threads) start much faster as `--qos shared --cpus 16` than as regular bundles (D2 DECISIONS, cycle 10).
- Node-hours used: cpu 10.7 of 100 including pending requests, gpu 0 of 100.

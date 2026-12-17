Cycle 5, 2026-12-17T21:07Z, started.

Waiting for jobs: the N7 correction is not yet converged in e3max_imsrg, so tier 3 (e6/e8 at (4,12), (6,9), (6,12)) and the first B4/B5 pilot (e_big 8) are queued; perturbative triples from this build are not usable (F-Q3-003/004 established).

Cycle 4, 2026-12-17T15:55Z. Done criteria met: 1 of 2 (products/Q3/N7_COSTS.md, cycle-4 rows appended).
- Done this cycle: collected 99 runs (data/runs_cycle4.csv, n7_correction_cycle4.csv, triples_nosplit_cycle4.csv); F-Q3-004 checked and established (corrected); Q3-4-A submitted q3-n7t3-m/l/xl (63365589-603); Q3-4-B checked Q1 density (format ok, 20/20 signs) and submitted q3-l3p-s/m (63365620-28).
- Running: q3-n7p-b0 (e10 (4,8)), q3-n7p-nat (3 e10 rows), q3-tri-ns-nat (3 jobs), q3-n7t2-nat (2 jobs), plus the 14 new jobs.
- Next: collect NAT (4,10)/(4,12) and the pilot; check "ReadDensityMatrix ... skipped 0" in B4/B5 out.txt; e3max curve per basis; decide whether B4/B5 go to e_big 14.
- Blocked by / needs: nothing now; B4/B5 at e_big 14 need an HF-basis IMSRG(2) density at e_big 14 (Q1) or D1's `transform` option.
- Node-hours used: cpu 59 of 1300 at cycle start (148 incl. reservations before this cycle's ~108), gpu 0 of 500

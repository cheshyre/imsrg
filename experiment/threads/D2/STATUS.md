Cycle 4, 2026-12-17T21:07Z, started.

Waiting for jobs: part (check 5 and cut runs), build 654e758 (projection mode for check 2), unit-e3scan (check 3 blocker); check 3 is blocked by m-scheme reference failures at e3max 6 that occur without any list.

Cycle 3, 2026-12-17T15:55Z. Done criteria met: 2 of 5 (check 1; check 4 for the empty list only).

- Done this cycle: builds 1ed0a9e, 628d4c0 passed CHECK; bundle part submitted (63365462); build 3843f0d failure fixed (654e758, job 63365497); unit-chk3 read (data/unit-chk3.csv): ref mode 7/7 pass with kept list, m-scheme mode fails 5 of 7 with and without list; cause suspected in m-scheme accessor (D2-3-R, not verified).
- Running: part 63365462, build 63365497, unit-e3scan 63365606 (all PENDING).
- Next: read part (check5.py on kept files); if 654e758 CHECK ok bundle chk2 with that build (edit data/chk2-runs.txt build path); read unit-e3scan.
- Blocked by / needs: shared-queue wait. Never edit agents/proj while build 654e758 is pending.
- Node-hours used: cpu 2.0 of 100 (incl. pending), gpu 0 of 100

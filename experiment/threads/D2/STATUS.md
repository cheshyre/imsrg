Cycle 5, 2026-12-17T22:07Z, started.
Waiting for jobs: chk2 and lowE3 (check 2, and checks 2/5 at e3max < 3*emax_3body), unit-ketscan (m-scheme reference cause), unit-crash (gdb of the kept-list crash), and build dba0388 (KetMap fix).

Cycle 4, 2026-12-17T22:20Z (closed). Done criteria met: 2 of 5 established (check 1; check 4 empty list), check 5 established for dE/occnat/thesis lists, E3max not yet (F-D2-006, checked).

- Done this cycle: build 654e758 ok, chk2 submitted (63381964); part read: check5 13/13 match (data/check5-part.csv, F-D2-006); unit-e3scan read (data/unit-e3scan.csv): m-scheme fails at emax 1 e3max 3 with no truncation, kept list crashes at e3max 4 (cause: ThreeBodyChannel KetMap, D2-4-T, unverified); lowE3 submitted (63382166); products/D2/USAGE.md + BUILD.draft (DRAFT).
- Running: chk2 63381964, lowE3 63382166, unit-ketscan 63382171, unit-crash 63382190, build dba0388 (KetMap fix, job 63382230).
- Next: evaluate s-* vs j-* (chk2, lowE3) for check 2; check5 on lowE3; gdb.log + ketscan; if fix build ok, rerun unit-e3scan k50 cases on it.
- Blocked by / needs: nothing external. Never edit agents/proj while its build is pending.
- Node-hours used: cpu 2.7 of 100 (incl. pending), gpu 0 of 100
- lowE3 runs use build 654e758 without the KetMap fix; a crash there is data for D2-4-T, and the runs are repeated on dba0388 next cycle if so.

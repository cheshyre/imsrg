Cycle 8, 2026-12-18T01:07Z, started.

Waiting for jobs: unit-norep (cycle 6) was invalid (wrong unit_test binary) and is rerun as unit-norep2 on 1d0d6f6; check 2 at emax 4 with N7 (n7e4) is queued; no check changed state this cycle.

Cycle 7, 2026-12-18T00:45Z (closed). Done criteria met: check 1; check 4 (empty list, both branches); check 5 for dE/occnat/thesis; check 2 energy in 2 nontrivial cases (F-D2-008); check 3 for no-repeated-orbit lists (F-D2-007).
- Done this cycle: unit-norep read -> invalid (97a9ca8 unit_test ignores kept_file; data/unit-norep.csv); resubmitted as unit-norep2 (63388761, after build 63386993); n7e4 submitted (63388844, 8 runs, cpu-8x16); tools/parse_unit.py (mscheme mode reproduces data/unit-ketscan.csv; proj/ref untested).
- Running/pending: lowE3f 63386920, chk2b 63386922, fix9 63386924, build 1d0d6f6 63386993, unit-proj 63387211, unit-norep2 63388761, n7e4 63388844.
- Next: parse unit-proj/unit-norep2 with tools/parse_unit.py (check 3); lowE3f/chk2b/fix9 (checks 2, 5; F-D2-009 effect); n7e4 (check 2 at emax 4); findings to checker.
- FOR THE DIRECTOR: F-D2-009 effect size still pending (fix9 not started).
- Node-hours used: cpu 5.7 of 100 (incl. pending), gpu 0 of 100

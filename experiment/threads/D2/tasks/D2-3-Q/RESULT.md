Done: job 63365606 (nat-D2-unit-e3scan) submitted and listed as PENDING; no results yet.

Task D2-3-Q. Done check: pass (nat.py jobs --thread D2 lists nat-D2-unit-e3scan PENDING).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| unit_test accepts e3max= | yes (ms.SetE3max) | measured | threads/D2/agents/unittest/src/unit_test.cc |
| job id | 63365606 | measured | nat.py submit output |
| runs in script | 9 (8 mscheme, 1 ref) as on card | measured | runs/D2/unit-e3scan/run_unit.sh |

Jobs submitted: 63365606 nat-D2-unit-e3scan (shared, 8 cpus, 00:30:00).
Files written: /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-e3scan/run_unit.sh, this file.

Not done or not verified: job output not read (job pending). Script adds reference=He4 explicitly (same as template).

Notes: none.

Next: when COMPLETED, read the *.log files in runs/D2/unit-e3scan to find the e3max at which m-scheme tests first fail.

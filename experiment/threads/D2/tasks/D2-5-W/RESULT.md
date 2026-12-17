Partly done: the six lists and the ten-run run_unit.sh are written, but unit-norep was not submitted because build dba0388 is not finished (build job 63382230 is PENDING, no CHECK file, no unit_test).

Task D2-5-W. Done check: partial (lists and script exist; no nat-D2-unit-norep job; reason: build not ready).

| What | Value | Kind | Source file |
|---|---|---|---|
| norepH1_e2E4 triples | 70 | measured | runs/D2/unit-norep/norepH1_e2E4.txt |
| norepH2_e2E4 triples | 70 | measured | runs/D2/unit-norep/norepH2_e2E4.txt |
| norepE3_e2E4 triples | 74 | measured | runs/D2/unit-norep/norepE3_e2E4.txt |
| norepB1_e2E4 triples | 20 | measured | runs/D2/unit-norep/norepB1_e2E4.txt |
| norep_e2E6 triples | 220 | measured | runs/D2/unit-norep/norep_e2E6.txt |
| norepH1_e2E6 triples | 110 | measured | runs/D2/unit-norep/norepH1_e2E6.txt |
| runs in run_unit.sh | 10 | measured | runs/D2/unit-norep/run_unit.sh |
| build dba0388 | build job 63382230 PENDING since 2026-12-17T21:12Z; dir has only build.sh | measured | nat.py jobs --thread D2; builds/dba0388/ |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-norep/{make_lists.py,run_unit.sh,six list files}.

Not done or not verified: job submission (build not ready); lists use the unit-ketscan orbit order (assumed, not re-verified); norep_e2E4 itself has 140 triples by implication (70 = half) but was not written here.

Notes: none.

Next: once builds/dba0388/CHECK reports success and unit_test exists, submit with `nat.py submit --thread D2 --name unit-norep --time 01:00:00 --qos shared --cpus 8 /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-norep/run_unit.sh`.

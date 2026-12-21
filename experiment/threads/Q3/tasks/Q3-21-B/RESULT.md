Done: the emax-4 test (16 runs, B0-B3, IMSRG(2) and N7 (4,12), with and without splitting) was submitted as job 63568630 (q3-e4test, 10:00:00, 1 node).

Task Q3-21-B. Done check: pass (nat.py jobs lists q3-e4test, PENDING; chain.list has 16 lines, run file has 16 lines).

| What | Value | Kind | Source file |
|---|---|---|---|
| gen_e4test.py checks | all PASS (16 lines, ids new, keys, paths) | measured | T/tools/gen_e4test.py output |
| B0 basis keys | basis=HF only (unique over B0 lines) | measured | T/runsets/q3-n7t3-m.runs |
| wall wns-n7 e4 B1 / B4 | 4:47:15 / 4:20:10 | measured | R/q3-nnlo-ns/wns-n7-O16sat-B1x10-e4-t4-E12, ...B4x10... time.txt |
| wall wns-n7 e4 B2, B5 | no rc 0 yet (not finished) | not verified | R/q3-nnlo-ns |
| wall n7 e4 (splitting) B1/B2/B3/B4/B5 | 1:40:26 / 1:22:04 / 1:24:21 / 1:28:41 / 1:19:13 | measured | R/q3-nnlo-a/n7-O16sat-*x10-e4-t4-E12/time.txt |
| wall i2 e4 | 6-9 min | measured | R/q3-nnlo-a/i2-O16sat-*x10-e4/time.txt |
| busiest slot estimate | about 6.5 h (total about 26 slot-hours / 4 slots; the longest single chain is no more than 5.1 h wns-n7 plus 1.7 h n7) | derived | from the times above; assumes wns-n7 B0/B2/B3 take up to 4.8 h |

Estimate is below 9 h, so no N7 line with splitting was dropped. The 16 lines are in the order given: 8 i2, 4 wns- N7, 4 N7.

Jobs submitted: 63568630 nat-Q3-q3-e4test.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/gen_e4test.py, .../runsets/q3-e4test.runs, /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-e4test/, this file.

Not done or not verified: wall times of wns-n7 e4 B2 and B5 (unfinished); run results.

Notes: ids follow the card (B?e4-e4, e.g. i2-O16sat-B0e4-e4). Not committed.

Next: when 63568630 finishes, compare E(N7) and dE_N7 across B0-B3 at emax 4, with and without splitting.

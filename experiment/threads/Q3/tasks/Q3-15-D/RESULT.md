Done: 58 IMSRG(3)-N7 runs finished since cycle 12 were appended to N7_COSTS.md as table "Cycle 15 rows"; packing four runs per node at 32 threads costs 0.1415 node-h per flow step and run against 0.2866 with one run at 128 threads (derived, 2.0 times cheaper).

Task Q3-15-D. Done check: pass (grep -c "Cycle 15 rows" gives 1).

| What | Value | Kind | Source file |
|---|---|---|---|
| Rows appended (imsrg3 n7, rc 0, E_final, not finished in cycle 12) | 58 (q3-l4 15, q3-cut1 14, q3-l3p4-s 8, q3-cut2 4, q3-l3n3-m 4, q3-l3p3-l 4, q3-l3p4-l 4, q3-l3p4-m 4, q3-l4-xl6 1) | derived | data/runs_cycle15.csv, data/runs_cycle12.csv |
| Three-row check: c1e-6 B1x8 (4,12) | wall 1228.2 s, 8.25 GB, 47 steps | measured | runs/Q3/q3-cut1/c1e-6-n7-O16-B1x8-e6-t4-E12/{time,out}.txt |
| Three-row check: q3-l4 B1 e6 t4 E12 | wall 8009 s, 78.29 GB, 45 steps | measured | runs/Q3/q3-l4/n7-O16-B1-e6-t4-E12/{time,out}.txt |
| Three-row check: q3-l3p4-m B1x10 e6 t6 E9 | wall 13543 s, 27.86 GB, 46 steps | measured | runs/Q3/q3-l3p4-m/n7-O16-B1x10-e6-t6-E9/{time,out}.txt |
| (6,12) e_small 6, B2, 1 run/node, 128 threads | 1031.90 s per step (43 steps, finished) = 0.2866 node-h per step | measured / derived | runs/Q3/q3-n7t3-xl/n7-O16-B2-e6-t6-E12, data/runs_cycle15.csv |
| (6,12) e_small 6, B2x10, 4 runs/node, 32 threads | 2038.27 s per step (34 steps so far, unfinished) = 0.1415 node-h per step and run | measured / derived | runs/Q3/q3-l3p5-m/n7-O16-B2x10-e6-t6-E12/out.txt, data/runs_cycle15.csv |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/products/Q3/N7_COSTS.md (appended only), this file.

Not done or not verified: the 2.0 ratio compares B2 (emax 14) with B2x10 (emax 10) and a running mean of an unfinished run; step counts from out.txt were taken as rows minus the initial row (matched the CSV in all three rows).

Notes: the thread count for q3-l4, q3-l4-xl6, q3-cut2 (32) is taken from the card, not re-read from chain.sh. The cut eps in the basis column comes from the run id and was checked against threebody_cut_eps in args.txt for the cut2/xl6 runs.

Next: re-measure the packing ratio when q3-l3p5-m finishes.

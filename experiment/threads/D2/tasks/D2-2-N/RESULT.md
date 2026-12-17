tools/check5.py is written and all 6 finished no-cut/empty-list runs match (match=yes) between measured THREEBODY_STORAGE and the independent count3b count.

Task D2-2-N. Done check: pass (6 rows printed, 6 match=yes).

| What | Value (kets / elements / bytes) | Kind | Source file |
|---|---|---|---|
| c1-mn-e2-n7 | 2099 / 74497 / 595976, count identical | measured + derived | runs/D2/chk14/c1-mn-e2-n7/out.txt |
| c1-mn-e3-n7 | 13223 / 2261446 / 18091568, count identical | measured + derived | runs/D2/chk14/c1-mn-e3-n7/out.txt |
| c1-mn-e3-n7-e3b2-E6 | 2099 / 74497 / 595976, count identical | measured + derived | runs/D2/chk14/c1-mn-e3-n7-e3b2-E6/out.txt |
| c1-mn-e4-n7-e3b2-E6 | 2099 / 74497 / 595976, count identical | measured + derived | runs/D2/chk14/c1-mn-e4-n7-e3b2-E6/out.txt |
| c4-mn-e3-n7-e3b2-E6-empty | 0 / 0 / 0, count identical | measured + derived | runs/D2/chk14/c4-mn-e3-n7-e3b2-E6-empty/out.txt |
| c4-mn-e4-n7-e3b2-E6-empty | 0 / 0 / 0, count identical | measured + derived | runs/D2/chk14/c4-mn-e4-n7-e3b2-E6-empty/out.txt |

Jobs submitted: none.
Files written: threads/D2/tools/check5.py, threads/D2/data/check5-nocut.csv, this file (all under /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/).

Not done or not verified: the kept-file path (threebody_cut_write) is implemented but untested; no run with a kept file was read. Format taken from ThreeBodyCut.cc WriteKeptTriples (agents/kept/src), "p q r" lines.

Notes: args.txt has no emax_3body_imsrg/e3max_imsrg for c1-mn-e2-n7 and c1-mn-e3-n7; check5 uses the Parameters.hh defaults (emax, min(12,3*emax)). For threebody_cut=file runs without a write file, check5 uses threebody_cut_file as the list.

Next: run check5 on the first cut runs that write a kept file.

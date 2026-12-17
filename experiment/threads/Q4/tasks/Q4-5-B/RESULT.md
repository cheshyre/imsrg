Done: extract.py now labels NAT_frozen=true runs B3 and adds max_removed_norm/max_removed_orbit; tables.py accepts B3 and has an H2 section; B2n_e14_s8 gives max_removed_norm 2.5716e-4.

Task Q4-5-B. Done check: pass (cut -f1-22 diff of rerun vs data/level1.csv empty; H1/H3/H4/H5 diff vs data/tables.md empty; fno test as expected).

| What | Value | Kind | Source file |
|---|---|---|---|
| basis B3_e8_s6, B3_e14_s8 | B3, B3 | measured | /pscratch/sd/h/heinzm/nat-study/runs/D1/fno/*/args.txt |
| basis B2n_e8_s6, B2n_e14_s8 | B2, B2 | measured | same |
| max_removed_norm B2n_e14_s8 (orbit 1 0 1 1) | 2.5716e-4 | measured | runs/D1/fno/B2n_e14_s8/out.txt |
| max_removed_norm B2n_e8_s6 (orbit 1 0 1 1) | 2.6457e-4 | measured | runs/D1/fno/B2n_e8_s6/out.txt |
| max_removed_norm for B3 runs | empty (no such lines) | measured | runs/D1/fno/B3_*/out.txt |
| Q4 rerun rows | 112, new columns all empty | measured | /tmp/q4b_all.csv |

Jobs submitted: none.
Files written: tools/extract.py, tools/tables.py, tasks/Q4-5-B/RESULT.md (under experiment/threads/Q4/). Test outputs in /tmp/q4b_fno.csv, /tmp/q4b_all.csv, /tmp/q4b_tables.md.

Not done or not verified: B3 rows in the H1 table and populated H2 section not exercised (no B3 Q4 runs finished); the H2 table is empty on current data. Line format matched the card.

Notes: B3 columns in H1 are added only when a B3 run exists, so the H1 section stays identical to data/tables.md otherwise.

Next: rerun extract/tables once the b3h2 runs finish.

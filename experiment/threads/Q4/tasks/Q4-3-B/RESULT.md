Done: `tools/tables.py` writes the H1, H3, H4, H5 tables from level1.csv (162 table lines), and both hand checks agree to 0.1 keV.

Task Q4-3-B. Done check: pass (grep -c '^|' = 162 > 20; E(B2)-E(B1) for 16O es10 = -20.6 keV; E(B1)-E(B0 e10) = +133.1 keV).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| table lines | 162 | derived | tasks/Q4-3-B/tables.md |
| 16O hw16 E(B2)-E(B1), es10 | -20.6 keV (by hand -127.054358 - (-127.033773) = -20.585) | derived | data/level1.csv rows em1820_o16_B1/B2_eb14_es10 |
| 16O hw16 E(B1)-E(B0 e10), es10 | +133.1 keV (by hand -127.033773 - (-127.166845) = +133.072) | derived | data/level1.csv rows em1820_o16_B0_e10, B1_eb14_es10 |
| rows failed (rc 139) | 10 (all dn2lo394 and nnlosat, e10/e12/e14 B0 and es10 NAT) | measured | data/level1.csv |
| rows in progress (rc empty, skipped) | 22 | measured | data/level1.csv |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q4/lead/experiment/threads/Q4/tools/tables.py, /pscratch/sd/h/heinzm/nat-study/threads/Q4/lead/experiment/threads/Q4/tasks/Q4-3-B/tables.md, this file.

Not done or not verified: the tables are only as complete as level1.csv now is (all em1820 Ca40/Ca48 es10 NAT, eb16 and e12 rows are still in progress, so those cells show "-"). Only two numbers were hand-checked.

Notes: "E" is taken as E_IMSRG (card did not say which column); H1 "error" is E - E(largest finished B0 emax) with that emax named per row. H4 and H5 use em1820 hw16 only.

Next: rerun `tables.py` once the in-progress jobs finish; the failed rc 139 runs (dn2lo394, nnlosat, e10+) need a lead decision.

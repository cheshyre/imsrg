Done: the series script runs (96 rows), B4 rows match edens.md in all 40 rows, and for EM1.8/2.0 the missing energy at e_dens 8 is the same for B4 and B1 within about 1 to 15 keV (Ca40 es8: 1025 vs 1023 keV; O16 es8: 254 vs 240 keV), but not for NNLOsat and DN2LOGO394 Ca40.

Task Q5-4-B. Done check: pass (script ran; 40 of 40 B4 E and Rch strings equal edens.md; three energies equal grep "Core Energy": em1820_ca40_B4_eb12_es8 -342.866063, nnlosat_ca40_B4_d10_eb14_es6 -280.640746, nnlosat_o16_B1_eb14_es8 -124.975973).

| What | Value | Kind | Source file |
|---|---|---|---|
| E(8)-E(10) EM1.8/2.0 Ca40 es8, B4 / B1 | 1025.2 / 1023.3 keV | derived | data/edens_series.csv |
| E(8)-E(10) EM1.8/2.0 O16 es8, B4 / B1 | 254.2 / 239.7 keV | derived | data/edens_series.csv |
| E(8)-E(10) DN2LOGO394 Ca40 es8, B4 / B1 | 1206.0 / 899.4 keV | derived | data/edens_series.csv |
| E(8)-E(10) NNLOsat O16 es6, B4 / B1 | 2306.6 / 2101.8 keV | derived | data/edens_series.csv |
| E(10)-E(12) EM1.8/2.0 Ca40 es8, B4 / B1 | 106.4 / 102.4 keV | derived | data/edens_series.csv |
| Runs in series | 96 (B4 40, B1 56; 54 with rc 0 plus 2 without rc) | measured | data/edens_series.csv |

Jobs submitted: none.
Files written: tools/edens_series.py, tools/edens_md.py (extra helper for the md table), data/edens_series.csv, data/edens_series.md, findings/F-Q5-003.md, tasks/Q5-4-B/RESULT.md (all under experiment/threads/Q5).

Not done or not verified: the builds of one series differ (1e46cfc, e8c2cef, e0f6d48, 43f9269, nat-prep libsci-zen3); equality of their solver defaults not checked, since no solver setting is on any command line. Left out (no rc): runs/Q2/p12s/em1820_ca48_B1_eb12_es6 and _es8. Missing B1: NNLOsat Ca40 at e_big 10; no B1 at e_big 12 except EM1.8/2.0 O16, Ca40. The finding is a draft, not checked. Extra file tools/edens_md.py is outside the card's list of paths, added because the md is generated from the csv.

Notes: In the md table, "largest space" differs between B4 (10 or 12) and B1 (14), so dE columns have different zero points; the finding therefore compares E(8)-E(10) directly.

Next: have a checker verify F-Q5-003, and decide whether a build-equality check (same inputs, two builds) is needed to bound the 10 to 15 keV spread.

Done: gain_eb14.py runs, the CSV has the 18 b45 rows (322 read, 0 skipped, trace 16/40/48 for O16/Ca40/Ca48), and at e_big 14 the density gain at e_small 8 (B5h-B2) is -40, -57, -8 keV in O16, Ca40, Ca48 against -55, -1266, -2255 keV for e_small 8 -> 10.

Task Q5-3-A. Done check: pass (script ran, 18 b45 rows all rc 0 with 322/0/right trace; 3 energies match grep "Core Energy": Ca48 B5h es8 -413.525388, O16 B4 es6 -126.599026, Ca40 B2 es10 -344.096312).

| What | Value | Kind | Source file |
|---|---|---|---|
| E(B5h,8)-E(B2,8) O16/Ca40/Ca48 | -40 / -57 / -8 keV | derived | data/gain_eb14.csv |
| E(B4,8)-E(B1,8) | -37 / +36 / +226 keV | derived | data/gain_eb14.csv |
| E(B2,10)-E(B2,8) | -55 / -1266 / -2255 keV | derived | data/gain_eb14.csv |
| Rch(B2,10)-Rch(B2,8) | -0.00042 / +0.00224 / +0.00484 fm | derived | data/gain_eb14.csv |
| Rch formula | sqrt(Rp2+0.7071-0.1155 N/Z+0.033) | measured (reused) | W/threads/Q2/lead/experiment/threads/Q2/tools/extract.py |

Jobs submitted: none.
Files written: experiment/threads/Q5/tools/gain_eb14.py, data/gain_eb14.csv (53 rows incl. 3 refs), data/gain_eb14.md, findings/F-Q5-002.md (all under /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/), tasks/Q5-3-A/RESULT.md.

Not done or not verified: B3 at e_small 10 missing (rc 139, all three nuclei, runs/Q4/b3h2); O16 B2 es12 absent. F-Q5-002 not checked by a second agent. Code identity of the builds not checked.

Notes: args.txt differ only in intended items; builds differ in path (B2 and B0 builds/libsci-zen3, B5h builds/43f9269/libsci-zen3), and B0 uses a different taskset. Not followed up.

Next: have a checker confirm F-Q5-002, and decide whether the build-path difference needs a same-build rerun of one B2 run.

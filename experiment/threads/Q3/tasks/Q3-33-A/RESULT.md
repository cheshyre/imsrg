Done: at (6,9), 40Ca NNLOsat, default splitting, the route from e_small 8 misses the direct e10 N7 run by 0.004 to 0.070 MeV (below 0.1 MeV in all four bases); from e6 by 0.209 to 0.367 MeV; the charter case D(B5 vs B2) for the step e8 -> e10 is +0.066 MeV, "not faster". No EHF change, no "Mass != Tr(rho)" line, no BCH warning.

Task Q3-33-A. Done check: pass (T/data/ca69e10_cycle33.csv has 8 e10 run rows plus e6/e8 rows; 4 N7 runs rc 0; the e6/e8 (6,9) dE_N7 re-read from raw outputs differ from ca69_cycle29.csv by at most 4.4e-14 MeV, n=8).

Per basis, (6,9), e_big 10, dE_N7 in MeV (derived from last Core Energy of N7 minus partner; source: data/ca69e10_cycle33.csv, rows "value" and "summary"):

| Basis | dE_N7 e6 | e8 | e10 | step e6->e8 | step e8->e10 | M(6) | M(8) | E(N7) e10 |
|---|---|---|---|---|---|---|---|---|
| B1 | 6.109919 | 5.786616 | 5.742503 | -0.323303 | -0.044113 | 0.367416 | 0.044113 | -320.685129 |
| B2 | 6.064010 | 5.859016 | 5.855069 | -0.204994 | -0.003947 | 0.208941 | 0.003947 | -315.628835 |
| B3 | 6.262941 | 5.987574 | 5.936678 | -0.275367 | -0.050896 | 0.326263 | 0.050896 | -315.515549 |
| B5 | 6.453598 | 6.212092 | 6.141922 | -0.241506 | -0.070170 | 0.311676 | 0.070170 | -315.297355 |

M(e) = dE_N7(e) - dE_N7(10), derived. Runs: N7 at R/q3-ca69-e10/n7-Ca40sat-B?x10-e10-t6-E9 (rc 0), partners R/q3-nnlo-e10/i2-Ca40sat-B?x10-e10; e6/e8 from R/q3-ca-69 and R/q3-ca-nnlo2 (R = /pscratch/sd/h/heinzm/nat-study/runs/Q3).

Other numbers (derived, same csv):
- Gain in E(N7) at e10: B5 - B2 = +0.331480 MeV (B5 higher, i.e. less bound); B3 - B1 = +5.169580 MeV (B3 less bound).
- Step rule of cycle 18 for e8 -> e10: D = |step(B5)| - |step(B2)| = 0.070170 - 0.003947 = +0.066223 -> "not faster" (charter pair). D = |step(B3)| - |step(B1)| = +0.006783 -> "no difference" (information only, not a charter pair). One scheme only, no separability test.
- Run checks e10 (measured): all 8 rc 0; final ||eta|| 9.1e-4 to 9.9e-4 (< 1e-3); BCH warnings 0; "Mass != Tr(rho)" 0; EHF -94.5768920 in all; "pushing back another Omega" lines: 13 in every run except N7 B2 (12).
- Comparison: (4,9) misses are at most 0.231 (from e6) and 0.073 MeV (from e8) (ANSWER.md, cycle 27). At (6,9): M(6) is 0.209 to 0.367 (larger than 0.231 in B1, B3, B5), M(8) is 0.004 to 0.070 (within the 0.073 at (4,9)). D-003's Claim 5 left the (6,9) route from e8 untested and recommended e8 at (6,9); this supports it: M(8) < 0.1 MeV in every basis. Limit: default splitting only, no unsplit control at (6,9) (checker note in D-003: scheme shifts single steps by up to about 0.10 MeV at (4,9)).

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle33_ca69e10.py, T/data/ca69e10_cycle33.csv, T/tasks/Q3-33-A/RESULT.md.

Not done or not verified: B4 not in the tables (no e10 run at (6,9)); not checked by an independent checker.

Notes: step e8 -> e10 of B2 (-0.004) is much smaller than the others, so D(B5, B2) is driven by B5's -0.070 step; B3 - B1 E(N7) gap of 5.17 MeV is a different-basis offset, not a gain in the sense of B5 - B2.

Next: record the (6,9) route result (M(8) < 0.1 MeV in all four bases, M(6) up to 0.367 MeV) in ANSWER.md and F-Q3-023, and send it to a checker.

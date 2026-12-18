Cycle 6, 2026-12-18T00:07Z, started.
Waiting for jobs: at (4,12) B2's N7 correction is stable in e_small and B0's is not (F-Q3-005, established but not yet evidence for H3b), and a frozen-HF14-orbital control (q3-hf14-*) plus emax_3body 6 points (q3-n7t3-xl running, q3-n7t4-* and q3-l3p2-* queued) decide whether this holds at a converged truncation.

Cycle 5, 2026-12-17T21:30Z. Done criteria met: 1 of 2 (products/Q3/N7_COSTS.md, cycle-5 rows appended).
- Done this cycle: collected 139 runs (data/runs_cycle5.csv, n7_correction_cycle5.csv, tools/n7table.py); F-Q3-005 checked and established (narrowed: fixed three-body orbitals in B2 not excluded); B4/B5 density read checked (190 entries, skipped 0, trace 16); Q3-5-A submitted q3-n7t4-m/l/xl (63382109, 63382112-15); Q3-5-B submitted q3-l3p2-m/l (63382100, 63382105); Q3-5-C submitted control q3-hf14-n7/i2 (63382261/62).
- Running: q3-n7t3-xl (e6 (6,12), ~17 of ~45 steps); 9 jobs pending (~48 h of work queued incl. 40 h xl).
- Next: collect (6,12) e6 and tier 4; compare q3-hf14 (4,12) steps with B0/B2 (first check: did emax_imsrg truncate with basis=HF); e_small series at emax_3body 6 for B0 vs B2; pilot B4/B5 e4->e6 at (4,12).
- Blocked by / needs: B4/B5 at e_big 14 (D1 transform); triples (D1 fix); verdict on B4/B5 waits for Q2's T4 (gate G2).
- Node-hours used: cpu 97 of 1300 at cycle start; 236 incl. reservations after this cycle's 139; gpu 0 of 500

Cycle 2, 2026-12-17T23:07Z, started.

Waiting for jobs: the T4 build (b6b96cc, scale_interaction) and the first B1/B2/B4/B5 pilot sets are queued; no result yet; next milestone is T4 (gate G2) and the first B4/B5 vs B1/B2 table.

Cycle 1, 2026-12-17T21:45Z. Done criteria met: 0 of 2.

- Done this cycle: scale_interaction option committed (b6b96cc, merged on D1's e8c2cef), build job 63382202; submitted d8own (63382344), p8 (63382353, after d8own), p10o (63382354), d8ca394 (63382451), p8ca394 (63382454); Q4 references extracted (data/q4_reuse.csv).
- Running: all 6 jobs PENDING at 21:40Z; about 7.6 CPU node-hours charged.
- Next: when build 63382202 passes CHECK, submit t4 (card tasks/Q2-1-F.md, refused this cycle because the binary did not exist yet); extract p8/p10o.
- Blocked by / needs: D1 transform (e_dens 8 vs 10, e_big 14 bases), D1 crash fix (hard interactions at e_big >= 10), Q1 d10 (40Ca/48Ca e10 densities), Q1 d12 (e_small 10).
- Node-hours used: cpu 7.6 (charged/queued) of 400, gpu 0 of 2500

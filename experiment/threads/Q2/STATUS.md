Cycle 3, 2026-12-18T02:07Z: started.
Waiting for jobs: the T4 build was fixed and resubmitted (47d593f), and all pilot sets incl. new p10ca (40Ca/48Ca e_big 10) are queued; no result yet.

Cycle 2, 2026-12-17T23:50Z. Done criteria met: 0 of 2.

- Done this cycle: build b6b96cc failed at compile (arma::mat has no .norm()); fixed in 47d593f, rebuild job 63386901; tools/t4_analyze.py and tools/table.py written and format-tested; p10ca (16 runs) submitted, jobs 63387159, 63387160.
- Running: d8own, p8 (after d8own), p10o, d8ca394, p8ca394, p10ca, build 47d593f; all PENDING at 23:15Z.
- Next: when the build passes CHECK, submit t4 (refused before the binary exists); extract finished sets, phase test d8own vs Q1 GPU e8, first B1/B2/B4/B5 table.
- Blocked by / needs: D1 transform (e_dens 8 vs 10), D1 crash fix (e_small 10, hard interactions at e_big >= 10), Q1 d12.
- Node-hours used: cpu about 12.7 (charged/queued) of 400, gpu 0 of 2500

Cycle 7, 2026-12-18T08:07Z: started.
Cycle 6, 2026-12-18T05:07Z: started.
Waiting for jobs: no B1/B2/B4/B5 run has finished, so the question is open; gate G2 is met (T4 passed, F-Q2-001, checked).
Cycle 5, closed 2026-12-18T04:10Z. Done criteria met: 0 of 2.

- Done: 48Ca density at emax 12 submitted (d12ca48, GPU); the B4/B5 list for e_small 10 can now be made per nucleus.
- Running: nothing; p8b, p10o, p10ca, p10h, p10hca, p12mp and d12ca48 are pending (the oldest since 2026-12-17T21:14Z).
- Next: extract the first finished set (tools/extract.py), first table (tools/table.py); look at runs/Q1/d12/*/rc for p12im.
- Blocked by / needs: Q1 d12 (B4/B5 at e_small 10; estimated end 16O about 09Z, 40Ca about 21Z today), D1 transform (e_dens 8 vs 10).
- For Q1: hard12gpu (63393852-54) will probably run out of memory. A GPU slot has 57472 MB; emax 12 HF runs peak at 58559 MB (runs/Q4/ref12 time.txt). Two slots work around it: `nat.py submit --node gpu --qos shared --gpus 2` (example: runs/Q2/d12ca48/job.sh, not yet run).

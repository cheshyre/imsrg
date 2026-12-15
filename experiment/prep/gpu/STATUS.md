# STATUS (prep-gpu) — final, 20:10 UTC Dec 15
- Done: REPORT.md, summary.json, data/runs.csv, data/ledger.csv, profiles pushed. All jobs finished; none running or queued.
- Verdict: do not use GPU nodes; GPU node (CPU-only, 4x16) = 0.50x CPU node (8x16) per node-hour; NVBLAS slower or equal; Step B not done (BLAS 8-22%).
- Next: nothing. Budget used: see data/ledger.csv (~25 of 2000 node-hours).

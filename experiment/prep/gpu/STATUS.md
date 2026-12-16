# STATUS (prep-gpu) — follow-up analysis done, 02:55 UTC Dec 16
- Done: GPU_ANALYSIS.md (separate doc; verdict first), REPORT.md update note, summary.json followup block, data CSVs, runs.csv, ledger.
- Result: comm122+comm222 offload (IMSRG_USE_GPU, default OFF, CPU objects identical) 2.9-3.4x per run, 1.47-1.70x results/node-h
  vs CPU node at emax 8-12, identical results; ~1.1x at emax 14 (host memory); ~1.0x vs a flat-table CPU code (projection).
- Kernel: comm222 55-59x per A100 vs 16 cores (25x vs flat CPU code). Device-resident design projected 7-12x results/node-h.
- Running: nothing. Budget: 28.6 of 2000 node-hours (data/ledger.csv).

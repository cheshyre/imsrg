# Status (updated 2026-12-16 12:06 UTC) — FINAL

- Done: measurement 2026-12-15 14:00 to 2026-12-16 12:00 UTC; 8 probe rounds (252 probes, all started), 44 samples, 4 bundling rounds (384 runs OK), class-M runs incl. packed pair; REPORT.md and queue_policy.json final.
- Recipe: S = 16-run bundles on a full CPU node (regular), GPU shared array as fast lane; M = 2 runs per CPU node (one per socket), -t 1.4x runtime; L = CPU regular full node, submit early, <=24 h singleton chains if restartable.
- Running: nothing. scrontab block removed. Two prep-q-mech-survive-* jobs left pending on purpose (begin Dec 17 08:00 UTC).
- Ledger: 70.9 CPU + 59.8 GPU = 130.6 node-hours of 2,000.
- Next (after maintenance): check survival jobs, scrontab #DISABLED, holiday QOS (REPORT.md section 3).

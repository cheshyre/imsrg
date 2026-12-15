# Status (updated 2026-12-15 19:56 UTC)

- Done: build; QOS limits; mechanics (sbatch from scrontab +/- workaround, --begin in cron, afterok, --kill-on-invalid-dep, singleton, workflow/overrun/holiday access); bundling b1 (CPU + GPU, 6 variants); history reference; probe rounds 1 (14:10) and 2 (17:12, all started now); REPORT.md skeleton.
- Class M (emax 10, e3max 24, OBDM): GPU node 64 threads finished in 3:37 h (29 GB); CPU node 128 threads TIMEOUT at 4 h in OBDM. Reruns on CPU (6:30 limit, 128 and 64 threads) submitted 19:55.
- Running: scrontab sampler (OK), probe rounds every 3 h (next 20:12), NERSC snapshot hourly.
- Ledger: 21.0 CPU + 20.7 GPU node-hours.
- Next: bundling b2 ~20:45, b3 ~03:00 UTC; recipe text overnight; stop at 12:00 UTC Dec 16.

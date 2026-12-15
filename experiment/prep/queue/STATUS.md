# Status (updated 2026-12-15 21:55 UTC)

- Done: build; QOS limits; mechanics (scrontab sbatch +/- workaround, --begin in cron, afterok, --kill-on-invalid-dep, singleton, access tests); bundling b1 and b2 (6 variants each, all 192 runs OK); history reference; probe rounds 1-3; REPORT.md skeleton.
- Bundling b2: 16 CPU shared jobs 6.9 min turnaround / 0.17 nh; CPU full-node bundle 15.6 min (9.4 min wait) / 0.10 nh; GPU node bundle 42.5 min (32 min wait).
- Class M: GPU node 3:37 h; CPU 4 h TIMEOUT; CPU reruns (128/64 threads) in the OBDM step at 1:54 h.
- Running: scrontab sampler OK; probe rounds every 3 h (next 23:12); NERSC snapshot hourly.
- Ledger: 32.7 CPU + 27.5 GPU node-hours.
- Next: b3 ~03:00 UTC; recipe text overnight; stop at 12:00 UTC Dec 16.

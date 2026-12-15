# Getting jobs through the Perlmutter queue: recipe for the 10-day study (Dec 18-28, 2026)

Measured 2026-12-15 12:00 UTC to 2026-12-16 12:00 UTC (the 24 h before the Dec 16 maintenance) by preparation session 3.
Project m5410 (CPU) and m5410_g (GPU). Every job of this session is named `prep-q-*`.
All times are UTC. Waits are submit to start, in minutes.

**Bias warning.** The whole measurement ran in the last 24 h before a maintenance.
During that time the scheduler drains the machine: a job whose time limit ends after 14:00 UTC Dec 16 cannot start.
So short jobs backfill into nodes kept idle for the reservation. Their waits here are shorter than in normal operation.
Long requests cannot be tested by running at all; for them there are only estimates and history.
That is why every recipe line below also gives NERSC accounting history for normal operation (Dec 1-12, 2026), for the 2025 holidays (Dec 18-28, 2025, the closest analog to the study), and for the 48 h after the Nov 11 maintenance.
The section *Which conclusions hold in normal operation* says which numbers transfer.

## 1. Recipe

<!-- recipe-text -->
(written at the end of the measurement)
<!-- /recipe-text -->

### Waits behind the recipe

Probe columns are from this session's probes; probes that never started are counted separately, not as waits.
History columns are from `sacct -a` over all users (single-node jobs). The figure is the median over users of each user's median wait, with the p90 over users in parentheses.
Per-user weighting is used because a few users with thousands of queued jobs dominate per-job statistics.
Per-job statistics are in `data/history_waits.csv`.

<!-- auto:recipe -->
| class | submission | probes: median / p90 wait (min) | probe count | Dec 1-12 2026: median (p90) of per-user median wait, min | Dec 18-28 2025 holidays: same | 48 h after Nov 11 maintenance: same |
|---|---|---|---|---|---|---|
| S | CPU shared, 32 cores, <=1 h | 0.5 / 6.9 | 6 of 6 started | 9.9 (59) | 0.8 (20) | 8.9 (56) |
| S | CPU full node bundle (16 runs), <=1 h | 1.3 / 11 | 6 of 6 started | 47 (268) | 13 (168) | 25 (81) |
| S | GPU shared (1 GPU, 32 threads), <=1 h | 0.4 / 2.8 | 6 of 6 started | 3.0 (14) | 5.1 (37) | 4.5 (43) |
| M | CPU full node, 6-12 h | 1.2 / 30 | 6 of 6 started | 68 (270) | 16 (190) | 41 (159) |
| M | GPU full node, 6-12 h | 90 / 277 | 5 of 6 started, 1 pending | 292 (1397) | 144 (1482) | 1019 (2637) |
| M | CPU preempt node, 6-12 h | 0.8 / 11 | 6 of 6 started | 92 (993) | 10 (84) | 99 (169) |
| L | CPU full node, 24-48 h | not probed | estimate only | 65 (402) | 17 (193) | 50 (210) |
| L | GPU full node, 24-48 h | not probed | estimate only | 977 (2384) | 1055 (3124) | 1917 (17832) |
<!-- /auto:recipe -->

## 2. Limits (sacctmgr, slurm.conf, docs; Dec 15, 2026)

<!-- limits-text -->
(filled below)
<!-- /limits-text -->

## 3. Mechanics: verdicts

<!-- mechanics-text -->
(filled below)
<!-- /mechanics-text -->

## 4. Bundling of class-S runs

<!-- auto:bundling -->
| tag | mode | jobs | submit (UTC) | first start wait | last start wait | turnaround (min) | runs ok | runs failed | median run (min) | charged node-h | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| b1 | shared | 16 | 2026-12-15T15:10:40Z | 0.3 | 0.3 | 7.4 | 16 | 0 | 5.5 | 0.188 | done |
| b1 | array | 16 | 2026-12-15T15:10:41Z | 0.3 | 0.3 | 6.2 | 16 | 0 | 5.2 | 0.173 | done |
| b1 | node | 1 | 2026-12-15T15:10:41Z | 0.2 | 0.2 | 6.4 | 16 | 0 | 6.0 | 0.103 | done |
| b1 | gshared | 16 | 2026-12-15T15:37:09Z | 0.6 | 0.6 | 5.0 | 16 | 0 | 4.2 | 0.288 | done |
| b1 | garray | 16 | 2026-12-15T15:37:13Z | 0.5 | 0.5 | 4.9 | 16 | 0 | 4.2 | 0.288 | done |
| b1 | gnode | 1 | 2026-12-15T15:37:13Z | 3.2 | 3.2 | 13 | 16 | 0 | 10 | 0.171 | done |
| b2 | shared | 16 | 2026-12-15T20:54:32Z | 0.9 | 0.9 | 6.9 | 16 | 0 | 5.1 | 0.17 | done |
| b2 | array | 16 | 2026-12-15T20:54:41Z | 0.8 | 0.8 | 8.2 | 16 | 0 | 5.9 | 0.195 | done |
| b2 | node | 1 | 2026-12-15T20:54:41Z | 9.4 | 9.4 | 16 | 16 | 0 | 6.0 | 0.102 | done |
| b2 | gshared | 16 | 2026-12-15T20:54:42Z | 0.7 | 1.6 | 6.1 | 16 | 0 | 4.3 | 0.294 | done |
| b2 | garray | 16 | 2026-12-15T20:54:45Z | 1.5 | 4.6 | 8.9 | 16 | 0 | 4.2 | 0.289 | done |
| b2 | gnode | 1 | 2026-12-15T20:54:45Z | 32 | 32 | 42 | 16 | 0 | 10 | 0.173 | done |
<!-- /auto:bundling -->

## 5. Probe results

Per round (median wait over the 10 min to 12 h requests of a cell; started/submitted):

<!-- auto:rounds -->
| round | h to maintenance | cpu regular median wait (started/submitted) | cpu shared median wait (started/submitted) | cpu preempt median wait (started/submitted) | gpu regular median wait (started/submitted) | gpu shared median wait (started/submitted) | gpu preempt median wait (started/submitted) |
|---|---|---|---|---|---|---|---|
| r1215-1410 | 24 | 0.6 (6/6) | 12 (6/6) | 0.2 (4/4) | 0.6 (6/6) | 0.4 (6/6) | 0.5 (4/4) |
| r1215-1712 | 21 | 1.3 (6/6) | 0.4 (6/6) | 0.8 (4/4) | 43 (6/6) | 0.4 (6/6) | 67 (4/4) |
| r1215-2012 | 18 | 30 (6/6) | 0.9 (6/6) | 20 (4/4) | 21 (5/6) | 2.7 (6/6) | 8.7 (3/4) |
<!-- /auto:rounds -->

All cells, all rounds:

<!-- auto:probe_summary -->
| node | qos | size | request (min) | --time-min (min) | probes | started | cancelled at 6 h | pending | median wait | p90 wait | max wait | granted limits |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | debug | node | 10 | - | 3 | 3 | 0 | 0 | 0.1 | 0.1 | 0.1 | 00:10:00 |
| cpu | debug_preempt | node | 10 | - | 3 | 2 | 0 | 1 | 0.8 | 2.9 | 2.9 | 00:10:00 |
| cpu | preempt | node | 360 | - | 3 | 3 | 0 | 0 | 0.9 | 11 | 11 | 06:00:00 |
| cpu | preempt | node | 360 | 120 | 3 | 3 | 0 | 0 | 0.8 | 11 | 11 | 06:00:00 |
| cpu | preempt | node | 720 | - | 3 | 3 | 0 | 0 | 0.8 | 30 | 30 | 12:00:00 |
| cpu | preempt | node | 720 | 120 | 3 | 3 | 0 | 0 | 0.8 | 30 | 30 | 12:00:00 |
| cpu | regular | node | 10 | - | 3 | 3 | 0 | 0 | 1.4 | 12 | 12 | 00:10:00 |
| cpu | regular | node | 60 | - | 3 | 3 | 0 | 0 | 1.3 | 12 | 11 | 01:00:00 |
| cpu | regular | node | 360 | - | 3 | 3 | 0 | 0 | 1.3 | 30 | 30 | 06:00:00 |
| cpu | regular | node | 360 | 120 | 3 | 3 | 0 | 0 | 1.2 | 36 | 36 | 06:00:00 |
| cpu | regular | node | 720 | - | 3 | 3 | 0 | 0 | 1.2 | 30 | 30 | 12:00:00 |
| cpu | regular | node | 720 | 120 | 3 | 3 | 0 | 0 | 1.2 | 36 | 36 | 12:00:00 |
| cpu | shared | shared | 10 | - | 3 | 3 | 0 | 0 | 0.5 | 6.9 | 6.9 | 00:10:00 |
| cpu | shared | shared | 60 | - | 3 | 3 | 0 | 0 | 1.0 | 7.6 | 7.6 | 01:00:00 |
| cpu | shared | shared | 360 | - | 3 | 3 | 0 | 0 | 1.0 | 12 | 12 | 06:00:00 |
| cpu | shared | shared | 360 | 120 | 3 | 3 | 0 | 0 | 0.9 | 27 | 27 | 06:00:00 |
| cpu | shared | shared | 720 | - | 3 | 3 | 0 | 0 | 0.9 | 12 | 12 | 12:00:00 |
| cpu | shared | shared | 720 | 120 | 3 | 3 | 0 | 0 | 0.8 | 28 | 28 | 12:00:00 |
| gpu | debug | node | 10 | - | 3 | 3 | 0 | 0 | 0.7 | 0.7 | 0.7 | 00:10:00 |
| gpu | debug_preempt | node | 10 | - | 3 | 2 | 0 | 1 | 0.8 | 47 | 47 | 00:10:00 |
| gpu | preempt | node | 360 | - | 3 | 3 | 0 | 0 | 8.7 | 90 | 90 | 06:00:00 |
| gpu | preempt | node | 360 | 120 | 3 | 3 | 0 | 0 | 8.6 | 44 | 44 | 04:11:00;06:00:00 |
| gpu | preempt | node | 720 | - | 3 | 2 | 0 | 1 | 110 | 276 | 276 | 12:00:00 |
| gpu | preempt | node | 720 | 120 | 3 | 3 | 0 | 0 | 31 | 44 | 44 | 04:11:00;07:57:00;10:44:00 |
| gpu | regular | node | 10 | - | 3 | 3 | 0 | 0 | 7.7 | 11 | 11 | 00:10:00 |
| gpu | regular | node | 60 | - | 3 | 3 | 0 | 0 | 7.7 | 16 | 16 | 01:00:00 |
| gpu | regular | node | 360 | - | 3 | 3 | 0 | 0 | 21 | 90 | 90 | 06:00:00 |
| gpu | regular | node | 360 | 120 | 3 | 3 | 0 | 0 | 38 | 43 | 43 | 04:13:00;06:00:00 |
| gpu | regular | node | 720 | - | 3 | 2 | 0 | 1 | 110 | 277 | 277 | 12:00:00 |
| gpu | regular | node | 720 | 120 | 3 | 3 | 0 | 0 | 43 | 59 | 59 | 04:13:00;07:57:00;10:18:00 |
| gpu | shared | shared | 10 | - | 3 | 3 | 0 | 0 | 0.4 | 2.8 | 2.8 | 00:10:00 |
| gpu | shared | shared | 60 | - | 3 | 3 | 0 | 0 | 0.4 | 2.8 | 2.8 | 01:00:00 |
| gpu | shared | shared | 360 | - | 3 | 3 | 0 | 0 | 1.8 | 2.7 | 2.7 | 06:00:00 |
| gpu | shared | shared | 360 | 120 | 3 | 3 | 0 | 0 | 0.3 | 2.6 | 2.6 | 04:55:00;06:00:00 |
| gpu | shared | shared | 720 | - | 3 | 3 | 0 | 0 | 1.8 | 3.4 | 3.4 | 12:00:00 |
| gpu | shared | shared | 720 | 120 | 3 | 3 | 0 | 0 | 0.2 | 2.5 | 2.5 | 04:55:00;07:57:00;11:13:00 |
<!-- /auto:probe_summary -->

### Background sampling (squeue/sinfo every 30 min)

<!-- auto:sampling -->
15 samples, 2026-12-15T14:30:11Z to 2026-12-15T21:30:18Z.

| quantity | qos / partition | samples | min | median | max |
|---|---|---|---|---|---|
| idle nodes | cron | 15 | 0 | 0 | 2 |
| idle nodes | gpu_ss11 | 15 | 3 | 28 | 255 |
| idle nodes | regular_milan_ss11 | 15 | 3 | 29 | 134 |
| idle nodes | shared_gpu_ss11 | 15 | 3 | 28 | 255 |
| idle nodes | shared_milan_ss11 | 15 | 0 | 2 | 6 |
| idle nodes | shared_urgent_milan_ss11 | 15 | 126 | 155 | 190 |
| idle nodes | urgent_gpu_ss11 | 15 | 9 | 31 | 256 |
| idle nodes | urgent_milan_ss11 | 15 | 133 | 166 | 300 |
| pending jobs | gpu_preempt | 15 | 22 | 26 | 29 |
| pending jobs | gpu_regular | 15 | 1733 | 1808 | 2069 |
| pending jobs | gpu_shared | 15 | 696 | 772 | 1131 |
| pending jobs | preempt | 15 | 571 | 572 | 604 |
| pending jobs | regular_1 | 15 | 2654 | 2749 | 3789 |
| pending jobs | shared | 15 | 662 | 1722 | 1920 |
| pending nodes | gpu_preempt | 15 | 78 | 82 | 86 |
| pending nodes | gpu_regular | 15 | 18110 | 18780 | 20346 |
| pending nodes | gpu_shared | 15 | 696 | 772 | 1131 |
| pending nodes | preempt | 15 | 699 | 700 | 827 |
| pending nodes | regular_1 | 15 | 7965 | 8778 | 10462 |
| pending nodes | shared | 15 | 662 | 1722 | 1920 |
<!-- /auto:sampling -->

## 6. Comparison with NERSC's wait-time data

<!-- nersc-text -->
<!-- /nersc-text -->

## 7. Which conclusions hold in normal operation

<!-- bias-text -->
<!-- /bias-text -->

## 8. Not measured

<!-- missing-text -->
<!-- /missing-text -->

## 9. Budget

<!-- auto:ledger -->
CPU (m5410): 32.7 node-hours; GPU (m5410_g): 27.5 node-hours; total 60.2 of the 2,000 budget.
<!-- /auto:ledger -->

Ledger per job: `data/ledger.csv`. Charges are computed from sacct with the NERSC charging rules (shared by node fraction, preempt 2 h minimum then 0.5 CPU / 0.25 GPU, cron 0).

## Files

- `data/probes_submitted.csv`, `data/probes.csv`, `data/probe_summary.csv`, `data/estimate_only.csv`, `data/probe_cancels.csv`: probes.
- `data/sampling.csv`, `data/start_estimates.csv`: background sampling.
- `data/nersc_status.csv`: NERSC status API snapshots (hourly).
- `data/history_waits.csv`: reference waits from accounting history.
- `data/bundling.csv`: bundling test.
- `data/mechanics.log`: every mechanics command and its output.
- `data/ledger.csv`: node-hours.
- `queue_policy.json`: machine-readable recipe.
- Scripts: `tools/queue/` (`probe_round.py`, `sampler.py`, `collect.py`, `analyze.py`, `report_tables.py`, `history.py`, `bundle.sh`, `s_run.sh`, `scrontab.txt`, `scrontab_install.sh`, ...).

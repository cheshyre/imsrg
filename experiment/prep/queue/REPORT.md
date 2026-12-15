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
| S | CPU shared, 32 cores, <=1 h | 6.9 / 7.6 | 4 of 4 started | 9.9 (59) | 0.8 (20) | 8.9 (56) |
| S | CPU full node bundle (16 runs), <=1 h | 1.3 / 1.4 | 4 of 4 started | 47 (268) | 13 (168) | 25 (81) |
| S | GPU shared (1 GPU, 32 threads), <=1 h | 0.4 / 0.4 | 4 of 4 started | 3.0 (14) | 5.1 (37) | 4.5 (43) |
| M | CPU full node, 6-12 h | 1.2 / 1.3 | 4 of 4 started | 68 (270) | 16 (190) | 41 (159) |
| M | GPU full node, 6-12 h | 0.6 / 0.6 | 1 of 4 started, 3 pending | 292 (1397) | 144 (1482) | 1019 (2637) |
| M | CPU preempt node, 6-12 h | 0.8 / 0.9 | 4 of 4 started | 92 (993) | 10 (84) | 99 (169) |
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
<!-- /auto:bundling -->

## 5. Probe results

Per round (median wait over the 10 min to 12 h requests of a cell; started/submitted):

<!-- auto:rounds -->
| round | h to maintenance | cpu regular median wait (started/submitted) | cpu shared median wait (started/submitted) | cpu preempt median wait (started/submitted) | gpu regular median wait (started/submitted) | gpu shared median wait (started/submitted) | gpu preempt median wait (started/submitted) |
|---|---|---|---|---|---|---|---|
| r1215-1410 | 24 | 0.6 (6/6) | 12 (6/6) | 0.2 (4/4) | 0.6 (5/6) | 0.4 (6/6) | 0.2 (3/4) |
| r1215-1712 | 21 | 1.3 (6/6) | 0.4 (6/6) | 0.8 (4/4) | 13 (2/6) | 0.4 (6/6) | - (0/4) |
<!-- /auto:rounds -->

All cells, all rounds:

<!-- auto:probe_summary -->
| node | qos | size | request (min) | --time-min (min) | probes | started | cancelled at 6 h | pending | median wait | p90 wait | max wait | granted limits |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | debug | node | 10 | - | 2 | 2 | 0 | 0 | 0.0 | 0.1 | 0.1 | 00:10:00 |
| cpu | debug_preempt | node | 10 | - | 2 | 2 | 0 | 0 | 0.8 | 2.9 | 2.9 | 00:10:00 |
| cpu | preempt | node | 360 | - | 2 | 2 | 0 | 0 | 0.2 | 0.9 | 0.9 | 06:00:00 |
| cpu | preempt | node | 360 | 120 | 2 | 2 | 0 | 0 | 0.2 | 0.8 | 0.8 | 06:00:00 |
| cpu | preempt | node | 720 | - | 2 | 2 | 0 | 0 | 0.1 | 0.8 | 0.8 | 12:00:00 |
| cpu | preempt | node | 720 | 120 | 2 | 2 | 0 | 0 | 0.8 | 0.8 | 0.8 | 12:00:00 |
| cpu | regular | node | 10 | - | 2 | 2 | 0 | 0 | 0.7 | 1.4 | 1.4 | 00:10:00 |
| cpu | regular | node | 60 | - | 2 | 2 | 0 | 0 | 0.7 | 1.3 | 1.3 | 01:00:00 |
| cpu | regular | node | 360 | - | 2 | 2 | 0 | 0 | 0.6 | 1.3 | 1.3 | 06:00:00 |
| cpu | regular | node | 360 | 120 | 2 | 2 | 0 | 0 | 0.5 | 1.2 | 1.2 | 06:00:00 |
| cpu | regular | node | 720 | - | 2 | 2 | 0 | 0 | 0.6 | 1.2 | 1.2 | 12:00:00 |
| cpu | regular | node | 720 | 120 | 2 | 2 | 0 | 0 | 0.5 | 1.2 | 1.2 | 12:00:00 |
| cpu | shared | shared | 10 | - | 2 | 2 | 0 | 0 | 0.5 | 6.9 | 6.9 | 00:10:00 |
| cpu | shared | shared | 60 | - | 2 | 2 | 0 | 0 | 0.5 | 7.6 | 7.6 | 01:00:00 |
| cpu | shared | shared | 360 | - | 2 | 2 | 0 | 0 | 0.4 | 12 | 12 | 06:00:00 |
| cpu | shared | shared | 360 | 120 | 2 | 2 | 0 | 0 | 0.3 | 27 | 27 | 06:00:00 |
| cpu | shared | shared | 720 | - | 2 | 2 | 0 | 0 | 0.4 | 12 | 12 | 12:00:00 |
| cpu | shared | shared | 720 | 120 | 2 | 2 | 0 | 0 | 0.3 | 28 | 28 | 12:00:00 |
| gpu | debug | node | 10 | - | 2 | 2 | 0 | 0 | 0.7 | 0.7 | 0.7 | 00:10:00 |
| gpu | debug_preempt | node | 10 | - | 2 | 1 | 0 | 1 | 0.8 | 0.8 | 0.8 | 00:10:00 |
| gpu | preempt | node | 360 | - | 2 | 1 | 0 | 1 | 0.2 | 0.2 | 0.2 | 06:00:00 |
| gpu | preempt | node | 360 | 120 | 2 | 1 | 0 | 1 | 0.2 | 0.2 | 0.2 | 06:00:00 |
| gpu | preempt | node | 720 | - | 2 | 0 | 0 | 2 | - | - | - | - |
| gpu | preempt | node | 720 | 120 | 2 | 1 | 0 | 1 | 0.7 | 0.7 | 0.7 | 07:57:00 |
| gpu | regular | node | 10 | - | 2 | 2 | 0 | 0 | 0.7 | 11 | 11 | 00:10:00 |
| gpu | regular | node | 60 | - | 2 | 2 | 0 | 0 | 0.6 | 16 | 16 | 01:00:00 |
| gpu | regular | node | 360 | - | 2 | 1 | 0 | 1 | 0.6 | 0.6 | 0.6 | 06:00:00 |
| gpu | regular | node | 360 | 120 | 2 | 1 | 0 | 1 | 0.5 | 0.5 | 0.5 | 06:00:00 |
| gpu | regular | node | 720 | - | 2 | 0 | 0 | 2 | - | - | - | - |
| gpu | regular | node | 720 | 120 | 2 | 1 | 0 | 1 | 0.5 | 0.5 | 0.5 | 07:57:00 |
| gpu | shared | shared | 10 | - | 2 | 2 | 0 | 0 | 0.4 | 0.4 | 0.4 | 00:10:00 |
| gpu | shared | shared | 60 | - | 2 | 2 | 0 | 0 | 0.4 | 0.4 | 0.4 | 01:00:00 |
| gpu | shared | shared | 360 | - | 2 | 2 | 0 | 0 | 0.3 | 1.8 | 1.8 | 06:00:00 |
| gpu | shared | shared | 360 | 120 | 2 | 2 | 0 | 0 | 0.3 | 0.3 | 0.3 | 04:55:00;06:00:00 |
| gpu | shared | shared | 720 | - | 2 | 2 | 0 | 0 | 1.0 | 1.8 | 1.8 | 12:00:00 |
| gpu | shared | shared | 720 | 120 | 2 | 2 | 0 | 0 | 0.2 | 0.2 | 0.2 | 04:55:00;07:57:00 |
<!-- /auto:probe_summary -->

### Background sampling (squeue/sinfo every 30 min)

<!-- auto:sampling -->
7 samples, 2026-12-15T14:30:11Z to 2026-12-15T17:30:15Z.

| quantity | qos / partition | samples | min | median | max |
|---|---|---|---|---|---|
| idle nodes | cron | 7 | 0 | 0 | 0 |
| idle nodes | gpu_ss11 | 7 | 3 | 30 | 255 |
| idle nodes | regular_milan_ss11 | 7 | 8 | 61 | 134 |
| idle nodes | shared_gpu_ss11 | 7 | 3 | 30 | 255 |
| idle nodes | shared_milan_ss11 | 7 | 0 | 0 | 1 |
| idle nodes | shared_urgent_milan_ss11 | 7 | 155 | 166 | 190 |
| idle nodes | urgent_gpu_ss11 | 7 | 9 | 33 | 256 |
| idle nodes | urgent_milan_ss11 | 7 | 166 | 224 | 300 |
| pending jobs | gpu_preempt | 7 | 25 | 26 | 29 |
| pending jobs | gpu_regular | 7 | 1733 | 1766 | 2069 |
| pending jobs | gpu_shared | 7 | 696 | 718 | 879 |
| pending jobs | preempt | 7 | 572 | 572 | 572 |
| pending jobs | regular_1 | 7 | 2654 | 2665 | 2749 |
| pending jobs | shared | 7 | 662 | 870 | 985 |
| pending nodes | gpu_preempt | 7 | 78 | 82 | 85 |
| pending nodes | gpu_regular | 7 | 18726 | 18959 | 19710 |
| pending nodes | gpu_shared | 7 | 696 | 718 | 879 |
| pending nodes | preempt | 7 | 700 | 700 | 827 |
| pending nodes | regular_1 | 7 | 7965 | 8120 | 8235 |
| pending nodes | shared | 7 | 662 | 870 | 985 |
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
CPU (m5410): 19.3 node-hours; GPU (m5410_g): 9.3 node-hours; total 28.6 of the 2,000 budget.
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

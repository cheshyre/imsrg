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
| QOS (`-q`) | Slurm QOS | Max wall | Per-job / per-user limits | Charge factor | Usable by m5410 |
|---|---|---|---|---|---|
| regular (CPU) | regular_1 | 48 h | MaxSubmitPU 5000 | 1 | yes |
| regular (GPU) | gpu_regular | 48 h | | 1 | yes (account m5410_g) |
| shared (CPU) | shared | 48 h | 1 node, at most half a node (`-c 256` rejected, `-c 128` accepted); partition has only 70 nodes | node fraction = max(cores/128, mem/512 GB) | yes |
| shared (GPU) | gpu_shared | 48 h | at most half a node; 1 GPU gives 16 cores (32 threads) and 64 GB | GPUs/4 | yes (m5410_g) |
| preempt (CPU/GPU) | preempt / gpu_preempt | 48 h | requests under 2 h rejected; preemptible after 2 h (REQUEUE) | 2 h minimum at 1, then 0.5 CPU / 0.25 GPU | yes |
| debug | debug / gpu_debug | 30 min | 8 nodes, 2 running, 5 submitted | 1 | yes, but **production use is forbidden** |
| debug_preempt | debug_preempt | 30 min | 2 nodes, 2 running / 5 submitted | 0.5 CPU / 0.25 GPU | yes, but not for production |
| cron | cron | 24 h | 2 CPUs, 1 node, 40 jobs per user; runs on login nodes; needs `-C cron` | 0 | yes |
| workflow | workflow | 90 days | runs on workflow nodes | 0 | **no** ("Invalid qos specification"); needs the Workflow QOS request form |
| overrun / shared_overrun | | | only for projects with zero or negative balance | 0 | no (positive balance) |
| holiday_cpu / holiday_gpu | | | MaxSubmitPU = 0 on Dec 15 (disabled); priority 1440 | | not now; check after Dec 17 |
| interactive / shared_interactive | | | salloc only ("Cannot submit batch jobs to interactive_ss11") | 1 | not for batch |
| premium | | | | | **never used (rule)** |

Scheduler facts (`scontrol show config`, Slurm 25.11.8):
- Priority = QOS (weight 253440) + age (184320 over 128 days, about 60 points per hour).
  Fair share, job size and association weights are 0, so the age of a job is the only thing that moves it ahead within a QOS.
- Backfill: `bf_window=3600` min (60 h), `bf_interval=30` s, `bf_max_job_assoc=100` (at most 100 jobs per association are considered per cycle), `bf_max_job_array_resv=20`.
- `bf_min_prio_reserve=69121`. Regular jobs start at QOS priority 67679, so they get no backfill reservation until about one day of age: before that they start only by backfilling into holes.
  This is why short, accurate time requests matter in regular.
- No `kill_invalid_depend`: jobs whose dependency can never be satisfied stay pending until cancelled.
- `-q regular` is mapped by the lua submit plugin to regular_1 (CPU) or gpu_regular (`-C gpu`). GPU jobs must use account m5410_g (`-C cpu -A m5410_g` is rejected); `-C gpu -A m5410` is accepted by the test-only check.
- Node types: CPU node 128 cores (256 threads), 512 GB; GPU node 64 cores (128 threads), 256 GB, 4 A100.
- Balances on Dec 15 (from the overrun refusal message): m5410 about 3,444 CPU node-hours, m5410_g about 18,758 GPU node-hours. Both are shared with the other sessions of this user and with other project members.
- Login node: cgroup limit 30 GB and 12.5 % CPU per user.
- Reservations and outages: `maintenance_20261216` from 2026-12-16 14:00 UTC (end placeholder 2026-12-23 14:00 UTC).
  The NERSC status API gives Dec 16 06:00-22:00 PST.
  **Next planned outage: 2027-01-11 06:00 to 2027-01-15 22:00 PST** (after the study window).
- Full sacctmgr dump: `data/sacctmgr_qos_20261215.txt`.
<!-- /limits-text -->

## 3. Mechanics: verdicts

<!-- mechanics-text -->
Each test, with the exact commands and output, is in `data/mechanics.log`.

| Mechanic | Verdict | Evidence |
|---|---|---|
| sbatch from a scrontab job | **Works only with the workaround.** The sbatch itself succeeds, but the child inherits `SLURM_MEM_PER_CPU=2048` from scrontab, and its first `srun` dies with "SLURM_MEM_PER_CPU, SLURM_MEM_PER_GPU, and SLURM_MEM_PER_NODE are mutually exclusive". With `unset ${!SLURM_@}` before sbatch, the child runs normally. | Real scrontab entry (job 63248046, 15:20 UTC) and a login-submitted cron job, both with and without the workaround. All our scrontab entries use `tools/queue/cron_wrap.sh`, which unsets `SLURM_*`. |
| scrontab as a 10-day driver | **Works** (this measurement ran from scrontab: sampler every 30 min, probe rounds every 3 h, NERSC snapshot hourly; see the run count in section 5). Times are in UTC. Editing scrontab cancels and resubmits every entry with new job IDs. | `logs/cron-*.out`, `data/sampling.csv` |
| `--begin` in the cron QOS | **Works**, exact to the second (`--begin=now+10minutes` started at the begin time). Limits: `-c` at most 2, wall at most 24 h (25 h rejected), `-C cron` required, 40 cron jobs per user. `--begin=now+30days` is accepted. | mechanics.log, 14:16-14:27 |
| `afterok` | **Works on success.** When the parent fails, the child stays PENDING forever with reason DependencyNeverSatisfied (no `kill_invalid_depend` in the config) and still counts against the 100-job backfill limit. | job 63246577, cancelled by hand |
| `afterok` + `--kill-on-invalid-dep=yes` | **Works**: the child was cancelled 3 s after the parent failed. Use it on every dependent job. | jobs 63263214/63263228 |
| `afterany` | **Works** (child ran after a failed parent). | mechanics.log |
| `--dependency=singleton` | **Works**: three jobs with the same name ran strictly one after another. Good for chaining restarts of one L run. | mechanics.log |
| `--time-min` | **Works and helps near a reservation**: GPU 12 h requests with `--time-min=2:00:00` started at once with their limit cut to 7:57 (to end before the maintenance), while the same requests without it stayed pending. The job must then tolerate a shorter limit (checkpoint/restart). | probes r1215-1410 |
| `--test-only` and `squeue --start` estimates | **Not useful.** The backfill estimate ignores jobs that will finish early: a CPU shared 24 h test-only said Dec 27, and the same class of request at 10 min started in 7 min. During the drain, every estimate for 24-48 h points after the reservation end. | `data/estimate_only.csv`, `data/start_estimates.csv` |
| Maintenance (docs) | A job whose time limit crosses the reservation start does not start (reason ReqNodeNotAvail, reserved for maintenance). Pending jobs stay in the queue across the maintenance and start afterwards. scrontab entries whose job was cancelled show up as `#DISABLED` and must be re-enabled by hand. | Sampler counts `PENDING_maint_blocked` per QOS; survival test below |
| Survival across this maintenance | **Not yet answered.** Two jobs (`prep-q-mech-survive-cron` 63248084 and `prep-q-mech-survive-shared` 63248085, `--begin=2026-12-17T08:00`) were left pending on purpose. Check them after the maintenance (command below). | |
| Workflow QOS | **Not available** to m5410 (`-q workflow -C cron`: "Invalid qos specification"). To request it, use the "Workflow QOS Request Form" at help.nersc.gov. It asks for a statement of purpose, the expected memory/CPU/data/I/O, frequency and length, and external resources. It would only add a long-running workflow manager on a workflow node; the cron QOS plus scrontab already covers the study's needs. | mechanics.log, docs |
| Holiday QOS | Exists (holiday_cpu, holiday_gpu) but disabled on Dec 15 ("does not match any supported policy"). Last year its jobs waited days (history), so it is not part of the recipe. | history_waits.csv |

After the maintenance, check:

```
scrontab -l | grep -n DISABLED          # re-enable any disabled entry
sacct -X -n -S 2026-12-15 --name=prep-q-mech-survive-cron,prep-q-mech-survive-shared -o JobID,JobName%30,State,Submit,Start,End
sacctmgr -P show qos holiday_cpu,holiday_gpu format=Name,MaxSubmitPU,Priority   # did the holiday QOS open?
```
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

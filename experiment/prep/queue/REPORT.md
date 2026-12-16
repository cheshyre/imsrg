# Getting jobs through the Perlmutter queue: recipe for the 10-day study (Dec 18-28, 2026)

Measured 2026-12-15 14:00 UTC to 2026-12-16 12:00 UTC (the 24 h before the Dec 16 maintenance) by preparation session 3.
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
All classes: `#SBATCH -C cpu -A m5410` (or `-C gpu -A m5410_g`); never debug, debug_preempt or premium; job names with a study prefix.
Every waiting figure below is **median / p90 in minutes**: probes measured here during the pre-maintenance drain, then the history medians (p90) over users, first for normal operation (Dec 1-12) and then for the 2025 holidays (Dec 18-28).

### Class S: under 30 min, 16-32 cores, under 30 GB, many hundreds of jobs
- **QOS / node:** `-q regular -C cpu -N 1`, **bundles of 16 runs per full CPU node**.
  Each run is pinned to 8 cores and their hyperthreads (`taskset -c c0-c0+7,c0+128-c0+135`, `OMP_NUM_THREADS=8`) and started as a background process, followed by `wait`. Do not use an srun per run: the NERSC docs warn against many sruns in one job.
  For more runs than 16, use a task pool (`xargs -P 16`) in the same job.
- **Time request:** (number of runs / 16) × the longest run × 1.5, rounded up to 30 min (16 runs of 6 min: `-t 00:30:00`).
- **Measured:**
  - 16 runs (emax 8, e3max 16, nn3n, no OBDM) took 6.0 min each; job turnaround 6.4 / 15.6 / 20.9 / 6.6 min in rounds b1/b2/b3/b4.
  - 0.10 CPU node-hours per 16 runs, against 0.17-0.19 for 16 CPU shared jobs: **45 % cheaper**, and 1 job instead of 16 (fewer than 100 pending jobs per user keeps every job visible to backfill, `bf_max_job_assoc=100`).
  - Waits: probes in the table below (row "CPU full node bundle"); history 47 (268) normal, 13 (168) holidays.
- **Fast lane:** GPU shared array on the GPU allocation, `-q shared -C gpu -A m5410_g -n 1 -c 32 --gpus 1 --array=0-N` (16 cores, 64 GB each).
  - Runs took 4.2 min. Each run is charged 1/4 GPU node, so 16 runs cost 0.29 GPU node-hours, from a balance about 5× larger than the CPU one.
  - The array's last task started within 0.5-4.6 min in all four rounds; probes in the table below; history 3 (14) normal, 5 (37) holidays.
  - Use it for S runs that are needed quickly or when the CPU allocation runs low.
- **Avoid:**
  - CPU shared: only 70 nodes. In b3 the last of 16 jobs started after 40 min, the array's last task after 85 min; history 10 (59) normal.
  - Debug: forbidden for production.

### Class M: 1-8 h, one full node, about a hundred jobs
- **QOS / node:** `-q regular -C cpu -N 1`.
  One emax 10, e3max 24 run with OBDM took 4:09 h with 128 threads and 4:02 h with 64 threads (29 GB): a single run gains nothing from the second socket.
  **Pack two M runs per CPU node, one per socket.** Two runs pinned to one socket each (`taskset -c 0-63,128-191` and `64-127,192-255`, `OMP_NUM_THREADS=64`, background processes plus `wait`) finished in 3:29 and 3:33 h. A single unpinned run took over 4 h. So packing halves the node-hours per M run (1.8 instead of 4.1) and is even faster. This works as long as two runs fit in the 512 GB node memory (29 GB each here).
- **Time request:** 1.4 × the expected runtime (packed pair: 3.6 h measured, `-t 05:00:00`; single unpinned run: 4.1 h, `-t 06:00:00`). Without a measured runtime, use the class maximum, 8 h; never more than needed, because backfill decides when regular jobs start.
  Add `--time-min` only if the code can restart from a checkpoint.
- **Measured waits:** the four real CPU M jobs (4-6.5 h limits, `data/mruns.csv`) waited 0.5, 6.0, 6.0 and 14.2 min; probes for 6-12 h requests in the table below (drain); history 2-8 h requests 69 (270) normal, 16 (190) holidays, 41 (159) after a maintenance.
- **GPU nodes as 64-core nodes:** the same run took 3:37 h on a GPU node, charged to m5410_g. But GPU regular 2-8 h requests wait 292 (1397) min normal and 144 (1482) holidays, and even during the drain the 6-12 h GPU probes waited much longer than the CPU ones (table below). Use them only as overflow when the CPU allocation is short, and submit them early.
- **Preempt:** not for M without checkpointing. It is preemptible after 2 h, with a 2 h minimum charge.

### Class L: 24-48 h, one full node, a few tens of jobs
- **QOS / node:** `-q regular -C cpu -N 1`, `-t` = 1.3 × the estimate, at most 48:00:00.
  If the run can restart, split it into ≤24 h pieces chained with `--dependency=singleton` (same job name), which wait less (history 8-24 h: 78 (305) normal).
- **Measured waits:** not runnable during the measurement (reservation). History for 24-48 h requests: 65 (402) normal, 17 (193) holidays, 50 (210) after a maintenance.
  Submit L jobs as early as possible, even before Dec 18: pending jobs gain priority with age (about 60 points/h), and only jobs older than about 1 day get a backfill reservation.
- **Not on GPU nodes:** 977 (2384) normal, 1055 (3124) holidays.

### Rules for all classes
- Driver: scrontab (`-q cron -C cron`, ≤2 CPUs, ≤24 h), with `unset ${!SLURM_@}` before every sbatch.
- Every dependent job: `--kill-on-invalid-dep=yes`.
- Keep pending jobs per user under 100.
- No job may cross the next maintenance (Jan 11, 2027 06:00 PST). It would just wait, so plan for it.

**Budget estimate for the study (CPU, m5410):**
- S: 1,000 runs as bundles is about 6 node-hours.
- M: 100 runs, packed two per node at 3.6 h, is about 180 node-hours (410 unpacked).
- L: 30 × 36 h is about 1,080 node-hours.
- Total about 1,270 of the ~3,400 CPU node-hours left on Dec 15, which other sessions and project members also draw on.
- Overflow to the GPU allocation (18,700 node-hours) is the reserve.
<!-- /recipe-text -->

### Waits behind the recipe

Probe columns are from this session's probes; probes that never started are counted separately, not as waits.
History columns are from `sacct -a` over all users (single-node jobs). The figure is the median over users of each user's median wait, with the p90 over users in parentheses.
Per-user weighting is used because a few users with thousands of queued jobs dominate per-job statistics.
Per-job statistics are in `data/history_waits.csv`.

<!-- auto:recipe -->
| class | submission | probes: median / p90 wait (min) | probe count | Dec 1-12 2026: median (p90) of per-user median wait, min | Dec 18-28 2025 holidays: same | 48 h after Nov 11 maintenance: same |
|---|---|---|---|---|---|---|
| S | CPU shared, 32 cores, <=1 h | 1.0 / 6.9 | 16 of 16 started | 9.9 (59) | 0.8 (20) | 8.9 (56) |
| S | CPU full node bundle (16 runs), <=1 h | 2.2 / 24 | 16 of 16 started | 47 (268) | 13 (168) | 25 (81) |
| S | GPU shared (1 GPU, 32 threads), <=1 h | 0.5 / 14 | 16 of 16 started | 3.0 (14) | 5.1 (37) | 4.5 (43) |
| M | CPU full node, 6-12 h | 2.2 / 61 | 10 of 10 started | 68 (270) | 16 (190) | 41 (159) |
| M | GPU full node, 6-12 h | 41 / 218 | 10 of 10 started | 292 (1397) | 144 (1482) | 1019 (2637) |
| M | CPU preempt node, 6-12 h | 1.8 / 30 | 10 of 10 started | 92 (993) | 10 (84) | 99 (169) |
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
| scrontab as a 10-day driver | **Works** (this measurement ran from scrontab: sampler every 30 min, probe rounds every 3 h, NERSC snapshot hourly: 44 of 44 sampler runs from 14:30 to 12:00 with no gap, 7 of 7 scheduled probe rounds, 21 of 21 hourly snapshots). Times are in UTC. Editing scrontab cancels and resubmits every entry with new job IDs. | `logs/cron-*.out`, `data/sampling.csv` |
| `--begin` in the cron QOS | **Works**, exact to the second (`--begin=now+10minutes` started at the begin time). Limits: `-c` at most 2, wall at most 24 h (25 h rejected), `-C cron` required, 40 cron jobs per user. `--begin=now+30days` is accepted. | mechanics.log, 14:16-14:27 |
| `afterok` | **Works on success.** When the parent fails, the child stays PENDING forever with reason DependencyNeverSatisfied (no `kill_invalid_depend` in the config) and still counts against the 100-job backfill limit. | job 63246577, cancelled by hand |
| `afterok` + `--kill-on-invalid-dep=yes` | **Works**: the child was cancelled 3 s after the parent failed. Use it on every dependent job. | jobs 63263214/63263228 |
| `afterany` | **Works** (child ran after a failed parent). | mechanics.log |
| `--dependency=singleton` | **Works**: three jobs with the same name ran strictly one after another. Good for chaining restarts of one L run. | mechanics.log |
| `--time-min` | **Works and helps near a reservation**: GPU 12 h requests with `--time-min=2:00:00` started at once with their limit cut to 7:57 (to end before the maintenance), while the same requests without it waited 4.6 h (277 min, `data/probes.csv`, round r1215-1410). The job must then tolerate a shorter limit (checkpoint/restart). | probes r1215-1410 |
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
| b3 | shared | 16 | 2026-12-16T02:54:30Z | 5.0 | 40 | 45 | 16 | 0 | 5.3 | 0.176 | done |
| b3 | array | 16 | 2026-12-16T02:54:32Z | 46 | 85 | 91 | 16 | 0 | 5.3 | 0.182 | done |
| b3 | node | 1 | 2026-12-16T02:54:32Z | 15 | 15 | 21 | 16 | 0 | 6.0 | 0.102 | done |
| b3 | gshared | 16 | 2026-12-16T02:54:32Z | 0.5 | 0.6 | 5.0 | 16 | 0 | 4.2 | 0.287 | done |
| b3 | garray | 16 | 2026-12-16T02:54:34Z | 0.5 | 0.5 | 4.9 | 16 | 0 | 4.2 | 0.287 | done |
| b3 | gnode | 1 | 2026-12-16T02:54:34Z | 6.1 | 6.1 | 16 | 16 | 0 | 10 | 0.172 | done |
| b4 | shared | 16 | 2026-12-16T07:54:29Z | 0.6 | 0.6 | 7.6 | 16 | 0 | 5.7 | 0.191 | done |
| b4 | array | 16 | 2026-12-16T07:54:30Z | 0.6 | 0.6 | 7.0 | 16 | 0 | 5.4 | 0.176 | done |
| b4 | node | 1 | 2026-12-16T07:54:30Z | 0.5 | 0.5 | 6.6 | 16 | 0 | 6.0 | 0.102 | done |
| b4 | gshared | 16 | 2026-12-16T07:54:33Z | 0.5 | 0.5 | 4.9 | 16 | 0 | 4.2 | 0.288 | done |
| b4 | garray | 16 | 2026-12-16T07:54:34Z | 0.5 | 0.5 | 4.9 | 16 | 0 | 4.2 | 0.29 | done |
| b4 | gnode | 1 | 2026-12-16T07:54:34Z | 0.5 | 0.5 | 11 | 16 | 0 | 10 | 0.172 | done |
<!-- /auto:bundling -->

## 5. Probe results

Per round (median wait over the 10 min to 12 h requests of a cell; started/submitted):

<!-- auto:rounds -->
| round | h to maintenance | cpu regular median wait (started/submitted) | cpu shared median wait (started/submitted) | cpu preempt median wait (started/submitted) | gpu regular median wait (started/submitted) | gpu shared median wait (started/submitted) | gpu preempt median wait (started/submitted) |
|---|---|---|---|---|---|---|---|
| r1215-1410 | 24 | 0.6 (6/6) | 12 (6/6) | 0.2 (4/4) | 0.6 (6/6) | 0.4 (6/6) | 0.5 (4/4) |
| r1215-1712 | 21 | 1.3 (6/6) | 0.4 (6/6) | 0.8 (4/4) | 43 (6/6) | 0.4 (6/6) | 67 (4/4) |
| r1215-2012 | 18 | 30 (6/6) | 0.9 (6/6) | 20 (4/4) | 29 (6/6) | 2.7 (6/6) | 20 (4/4) |
| r1215-2312 | 15 | 63 (6/6) | 0.9 (6/6) | 44 (4/4) | 62 (6/6) | 22 (6/6) | 52 (4/4) |
| r1216-0212 | 12 | 26 (5/5) | 6.0 (5/5) | 8.1 (3/3) | 12 (5/5) | 0.4 (5/5) | 4.0 (3/3) |
| r1216-0512 | 8.8 | 2.2 (5/5) | 11 (5/5) | 1.7 (3/3) | 3.3 (5/5) | 0.5 (5/5) | 3.7 (3/3) |
| r1216-0812 | 5.8 | 0.3 (4/4) | 0.6 (4/4) | 1.3 (2/2) | 0.4 (4/4) | 0.4 (4/4) | 0.2 (2/2) |
| r1216-1112 | 2.8 | 0.4 (4/4) | 0.3 (4/4) | 0.5 (2/2) | 14 (4/4) | 0.3 (4/4) | 27 (2/2) |
<!-- /auto:rounds -->

All cells, all rounds:

<!-- auto:probe_summary -->
| node | qos | size | request (min) | --time-min (min) | probes | started | cancelled at 6 h | pending | median wait | p90 wait | max wait | granted limits |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | debug | node | 10 | - | 8 | 8 | 0 | 0 | 0.1 | 0.1 | 0.2 | 00:10:00 |
| cpu | debug_preempt | node | 10 | - | 8 | 8 | 0 | 0 | 32 | 219 | 273 | 00:10:00 |
| cpu | preempt | node | 360 | - | 6 | 6 | 0 | 0 | 1.8 | 11 | 24 | 06:00:00 |
| cpu | preempt | node | 360 | 120 | 8 | 8 | 0 | 0 | 1.7 | 11 | 24 | 02:46:00;05:46:00;06:00:00 |
| cpu | preempt | node | 720 | - | 4 | 4 | 0 | 0 | 30 | 65 | 65 | 12:00:00 |
| cpu | preempt | node | 720 | 120 | 8 | 8 | 0 | 0 | 1.6 | 30 | 65 | 02:46:00;05:45:00;08:45:00;11:21:00;12:00:00 |
| cpu | regular | node | 10 | - | 8 | 8 | 0 | 0 | 2.3 | 12 | 25 | 00:10:00 |
| cpu | regular | node | 60 | - | 8 | 8 | 0 | 0 | 2.2 | 12 | 24 | 01:00:00 |
| cpu | regular | node | 360 | - | 6 | 6 | 0 | 0 | 2.2 | 30 | 61 | 06:00:00 |
| cpu | regular | node | 360 | 120 | 8 | 8 | 0 | 0 | 2.1 | 36 | 89 | 02:47:00;05:47:00;06:00:00 |
| cpu | regular | node | 720 | - | 4 | 4 | 0 | 0 | 30 | 65 | 65 | 12:00:00 |
| cpu | regular | node | 720 | 120 | 8 | 8 | 0 | 0 | 2.1 | 36 | 89 | 02:47:00;05:46:00;08:45:00;11:14:00;12:00:00 |
| cpu | shared | shared | 10 | - | 8 | 8 | 0 | 0 | 0.7 | 4.8 | 6.9 | 00:10:00 |
| cpu | shared | shared | 60 | - | 8 | 8 | 0 | 0 | 1.1 | 4.8 | 7.6 | 01:00:00 |
| cpu | shared | shared | 360 | - | 6 | 6 | 0 | 0 | 1.0 | 11 | 12 | 06:00:00 |
| cpu | shared | shared | 360 | 120 | 8 | 8 | 0 | 0 | 0.9 | 11 | 27 | 02:47:00;05:46:00;06:00:00 |
| cpu | shared | shared | 720 | - | 4 | 4 | 0 | 0 | 0.9 | 12 | 12 | 12:00:00 |
| cpu | shared | shared | 720 | 120 | 8 | 8 | 0 | 0 | 0.8 | 15 | 28 | 02:46:00;05:46:00;08:32:00;11:32:00;12:00:00 |
| gpu | debug | node | 10 | - | 8 | 8 | 0 | 0 | 0.5 | 0.7 | 0.8 | 00:10:00 |
| gpu | debug_preempt | node | 10 | - | 8 | 8 | 0 | 0 | 47 | 183 | 354 | 00:10:00 |
| gpu | preempt | node | 360 | - | 6 | 6 | 0 | 0 | 4.0 | 17 | 90 | 06:00:00 |
| gpu | preempt | node | 360 | 120 | 8 | 8 | 0 | 0 | 8.6 | 30 | 44 | 02:19:00;04:11:00;04:56:00;06:00:00 |
| gpu | preempt | node | 720 | - | 4 | 4 | 0 | 0 | 218 | 276 | 276 | 12:00:00 |
| gpu | preempt | node | 720 | 120 | 8 | 8 | 0 | 0 | 28 | 44 | 73 | 02:18:00;04:11:00;04:56:00;06:52:00;07:57:00;08:42:00;10:44:00;11:33:00 |
| gpu | regular | node | 10 | - | 8 | 8 | 0 | 0 | 4.5 | 11 | 16 | 00:10:00 |
| gpu | regular | node | 60 | - | 8 | 8 | 0 | 0 | 4.5 | 16 | 27 | 01:00:00 |
| gpu | regular | node | 360 | - | 6 | 6 | 0 | 0 | 12 | 41 | 90 | 06:00:00 |
| gpu | regular | node | 360 | 120 | 8 | 8 | 0 | 0 | 27 | 43 | 83 | 02:19:00;04:13:00;04:56:00;06:00:00 |
| gpu | regular | node | 720 | - | 4 | 4 | 0 | 0 | 218 | 277 | 277 | 12:00:00 |
| gpu | regular | node | 720 | 120 | 8 | 8 | 0 | 0 | 27 | 59 | 112 | 02:19:00;04:13:00;04:56:00;06:24:00;07:13:00;07:57:00;10:18:00;11:22:00 |
| gpu | shared | shared | 10 | - | 8 | 8 | 0 | 0 | 0.5 | 2.8 | 14 | 00:10:00 |
| gpu | shared | shared | 60 | - | 8 | 8 | 0 | 0 | 0.5 | 2.8 | 14 | 01:00:00 |
| gpu | shared | shared | 360 | - | 6 | 6 | 0 | 0 | 0.5 | 2.7 | 22 | 06:00:00 |
| gpu | shared | shared | 360 | 120 | 8 | 8 | 0 | 0 | 0.4 | 2.6 | 22 | 02:46:00;04:55:00;05:46:00;06:00:00 |
| gpu | shared | shared | 720 | - | 4 | 4 | 0 | 0 | 3.4 | 24 | 24 | 12:00:00 |
| gpu | shared | shared | 720 | 120 | 8 | 8 | 0 | 0 | 0.3 | 2.5 | 24 | 02:46:00;04:55:00;04:56:00;07:16:00;07:22:00;07:57:00;11:13:00;11:46:00 |
<!-- /auto:probe_summary -->

### Background sampling (squeue/sinfo every 30 min)

<!-- auto:sampling -->
44 samples, 2026-12-15T14:30:11Z to 2026-12-16T12:00:22Z.

| quantity | qos / partition | samples | min | median | max |
|---|---|---|---|---|---|
| idle nodes | cron | 44 | 0 | 0 | 2 |
| idle nodes | gpu_ss11 | 44 | 3 | 33 | 255 |
| idle nodes | regular_milan_ss11 | 44 | 3 | 22 | 1283 |
| idle nodes | shared_gpu_ss11 | 44 | 3 | 33 | 255 |
| idle nodes | shared_milan_ss11 | 44 | 0 | 1 | 13 |
| idle nodes | shared_urgent_milan_ss11 | 44 | 111 | 152 | 235 |
| idle nodes | urgent_gpu_ss11 | 44 | 9 | 43 | 256 |
| idle nodes | urgent_milan_ss11 | 44 | 121 | 173 | 1506 |
| pending jobs | gpu_preempt | 44 | 22 | 23 | 29 |
| pending jobs | gpu_regular | 44 | 1733 | 1950 | 2108 |
| pending jobs | gpu_shared | 44 | 696 | 816 | 1547 |
| pending jobs | preempt | 44 | 571 | 582 | 646 |
| pending jobs | regular_1 | 44 | 2654 | 3214 | 3844 |
| pending jobs | shared | 44 | 662 | 1850 | 1924 |
| pending nodes | gpu_preempt | 44 | 78 | 79 | 86 |
| pending nodes | gpu_regular | 44 | 18110 | 20551 | 23104 |
| pending nodes | gpu_shared | 44 | 696 | 816 | 1547 |
| pending nodes | preempt | 44 | 699 | 738 | 1032 |
| pending nodes | regular_1 | 44 | 7965 | 9007 | 10462 |
| pending nodes | shared | 44 | 662 | 1850 | 1924 |
<!-- /auto:sampling -->

## 6. Comparison with NERSC's wait-time data

<!-- nersc-text -->
NERSC publishes queue-wait data in two places:
- the public status API (`api.nersc.gov/api/v1.2/status`, outages, notes), snapshotted hourly into `data/nersc_status.csv`;
- the Iris "Queue Wait Times" page (GraphQL `QueueWaitTimesQuery` per QOS, node count and wait bin).

**The Iris data was not fetched.** A direct authenticated query from this session was blocked by the permission system, so it was not attempted again (see DECISIONS.md).
In its place, the same quantity was computed from Slurm accounting (`sacct -a` over all users, single-node jobs, `tools/queue/history.py`). Raw per-job data is kept only in scratch and not committed, because it belongs to other users.
The aggregates in `data/history_waits.csv` give, per period × QOS × node type × size × time-limit bin:
- the job count and the number of users;
- per-job median and p90 waits;
- the fraction started within 1 h;
- the median and p90 over users of each user's median wait.

How the probes compare with the history (probe numbers: section 1 table and the per-round table in section 5):
- **CPU regular full node.** Probe waits: median 2.2 min for ≤1 h and for 6-12 h requests. The p90 was 24 and 61 min.
  Per round, the median went from under 1 min (24 h and the last 6 h before the maintenance) to 63 min (round r1215-2312, 15 h before, US afternoon).
  Normal-operation per-user median: 47-78 min (p90 235-402).
  The probes ran in the pre-maintenance drain, when the backfill fills idle nodes that the reservation keeps free. The history for the 24 h before the Nov 11 maintenance shows the same: about 1 min for CPU regular up to 8 h.
  Probe waits for this class are therefore **not** representative of the study period.
- **CPU shared.** Probe medians per round 0.3-12 min (max 28 min); normal per-user median 10-21 min.
  The shared partition has only 70 nodes, so this class does not profit from the drain. Bundling round b3 shows how quickly it fills up (last of 16 jobs started after 40 min).
- **GPU regular full node.** Probe medians per round 0.4-62 min; 6-12 h requests median 41 min, p90 218 min, and 277 min without `--time-min` in round 1.
  This matches the large GPU backlog (about 1,700-2,100 pending gpu_regular jobs, 19,000 nodes, in every sample).
  History: 17 min (≤30 min requests) to 977 min (24-48 h) per-user medians in normal operation, and worse after a maintenance.
- **GPU shared.** Probe medians per round 0.3-22 min, overall median 0.5 min (p90 14); history 3-17 min per-user median for up to 8 h. This class is consistently fast.
- **debug_preempt.** It waited up to 354 min (GPU) and 273 min (CPU), so it is useless even for tests near a maintenance.

Status snapshots: Perlmutter was "active" the whole time. The planned outages listed were the Dec 16 maintenance (06:00-22:00 PST) and **2027-01-11 06:00 to 2027-01-15 22:00 PST**.
<!-- /nersc-text -->

## 7. Which conclusions hold in normal operation

<!-- bias-text -->
Every probe ran within 24 h of a maintenance (`hours_to_maint_at_submit` in `data/probes.csv`).
The study (Dec 18-28) starts about 2 days after the maintenance and runs through the holidays.
- **Holds in normal operation:**
  - all limits and mechanics (section 2-3);
  - runtimes and node-hours of the bundling and class-M runs (they do not depend on the queue);
  - the ordering GPU shared < CPU shared < CPU regular << GPU regular for typical waits;
  - the cost of preempt (2 h minimum) and of shared (by fraction).
- **Does not hold:**
  - the ~1 min waits for CPU regular full nodes. Expect the history numbers instead: per-user median about 1 h in early December, about 15 min in the 2025 holidays, and 0.5-2.5 h in the 48 h after a maintenance.
  - The success of `--time-min` was specific to the drain: it lets the scheduler shrink the job to fit before a reservation. In normal operation it only helps backfill, and only if the job can use a shorter limit.
- **The drain is not monotonic:** CPU regular round medians were 0.6, 1.3, 30, 63, 26, 2.2, 0.3 and 0.4 min, from 24 h to 2.8 h before the maintenance. Waits peaked in the US afternoon and evening (20:00-02:00 UTC) and fell to under 1 min in the last 6 h, when only short jobs can still start. Time of day matters in normal operation too; no measurement here separates the two effects.
- **First 48 h after the maintenance (Dec 16 22:00 PST to Dec 18):** the queue refills with everything held back during the maintenance. History after Nov 11: CPU regular per-user medians 25-150 min, GPU regular hours to days.
  The study starts Dec 18, mostly after this peak. Submitting the first L jobs on Dec 17 (pending, they keep their age) gives them priority from age.
<!-- /bias-text -->

## 8. Not measured

<!-- missing-text -->
- **Iris queue-wait data** was not fetched (authenticated request blocked); accounting history replaces it.
- **24 h and 48 h requests were not run**: inside the 24 h window they could not start before the maintenance, so the reservation blocks them. Only `--test-only` / `squeue --start` estimates (unreliable, all pointing after the maintenance) and history exist.
- **Job survival across the maintenance and scrontab `#DISABLED` state**: from docs only; the two survival jobs must be checked after Dec 16 (command in section 3).
- **Holiday QOS**: disabled during the measurement; whether it opens on Dec 18 is unknown.
- **Normal-operation probe waits**: everything was measured during the pre-maintenance drain.
- **Premium**: never tried (rule).
- **Workflow QOS**: no access; the request form was not submitted (needs the PI).
- **GPU acceleration of imsrg++**: GPU nodes were used only as 64-core CPU nodes.
- **Class L runtime with real inputs**: no 24-48 h run fits before the maintenance; the time-request rule for L is extrapolated from the class-M runs.
- **NN-only runs**: the class-S calibration `e8_nn` (scratch `calib/e8_nn`, timed out in the OBDM step) used the NN-only 2-body file without the 3N file. The login-node smoke test of the build used the built-in Minnesota interaction (`2bme=Minnesota fmt2=schematic`, emax 4), not the matrix elements. Every other realistic run (calibrations `e8_e316`, `e8_e324`, bundling b1-b3, all class-M runs) used the NN 2-body file plus the 3N file (`3bme_type=no2b`, `no2b_precision=single`).
<!-- /missing-text -->

## 9. Budget

<!-- auto:ledger -->
CPU (m5410): 70.9 node-hours; GPU (m5410_g): 59.8 node-hours; total 130.6 of the 2,000 budget.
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

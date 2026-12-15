# Preparation session 3 of 3: getting jobs through the Perlmutter queue efficiently

You are working for Matthias Heinz on NERSC Perlmutter (project m5410). Nobody is watching this session. Do not ask questions: decide, and log each decision with its reason in `experiment/prep/queue/DECISIONS.md`.

## Why this matters

On December 18 a 10-day unsupervised study starts on Perlmutter. Agents will submit jobs around the clock with nobody to fix a bad submission strategy, so the strategy has to be decided now, from measurements. Your result is a submission recipe per job class plus a list of scheduler mechanics that are proven to work.

The job mix of the study:

| Class | Run time | Size | Count |
| --- | --- | --- | --- |
| S | under 30 minutes | 16 to 32 cores, under 30 GB | many hundreds |
| M | 1 to 8 hours | one full CPU node | about a hundred |
| L | 24 to 48 hours | one full CPU node | a few tens |

GPU nodes may also be used as plain 64-core, 256 GB nodes if they are easier to get, so measure both node types.

## Hard rules

1. **Deadline.** Perlmutter maintenance starts December 16, 2026 at 23:00 JST (14:00 UTC, 06:00 PST). The measurement runs for 24 hours or until 21:00 JST (12:00 UTC) on December 16, whichever comes first. Push your final report by 22:00 JST (13:00 UTC). A job whose time limit ends after the maintenance start will not start; use that fact, do not fight it.
2. **Login node.** At most 8 cores and under 16 GB there.
3. **Budget.** At most 15 CPU node-hours and 5 GPU node-hours. Probe jobs do almost no work, so this is ample. GPU jobs charge the GPU allocation; check which account name that needs (often the project name with `_g` appended). Keep a ledger in `experiment/prep/queue/data/ledger.csv`.
4. **Be a good citizen.** At most 40 of your probe jobs pending at once. Never use the premium QOS. Do not poll the scheduler more often than once a minute.
5. **Job names.** Every job name starts with `prep-q-`. Two other sessions run under the same user: never cancel, hold, or modify a job that lacks your prefix.
6. **Git.** You are in a clone of cheshyre/imsrg on branch `nat-experiment/main`. Create branch `nat-experiment/prep-queue` and push only that branch. Never push or change any other branch, and never force-push.
7. **Files.** Write only inside this clone and `$PSCRATCH/nat-prep/queue/`. Delete nothing outside them. Remove your scrontab entries when the measurement ends, and leave other scrontab entries alone.
8. **Record.** Keep `experiment/prep/queue/STATUS.md` current (done, running, next; at most 10 lines). Commit and push at least every 2 hours, so results survive if this session stops.

## Keep the measurement alive without yourself

The sampling must not depend on this session. Write a sampler script and run it from scrontab, so it continues if this session stops or hits a usage limit. Schedule yourself an hourly check-in in this session to look at the data, fix problems, and start the next probe round.

## Steps

1. **Read the rules of the machine.** From the NERSC documentation (queue policy, running jobs, scrontab, workflow QOS) and from the scheduler itself (`sacctmgr show qos`, `sinfo`, `scontrol show reservation`), write down for each QOS available to this project: node and time limits, submit and run limits per user, charge factor, and priority behavior. Include shared, regular, debug, interactive, and whichever of preempt, overrun, and flex exist.
2. **Reference data.** Use https://www.nersc.gov/users/status and the "Queue Wait Times" page linked from it as the reference for what NERSC itself reports. The status page is rendered dynamically, so if a plain fetch shows no numbers, find the data behind it (NERSC's public status API, or the message of the day on the login node). Save a snapshot every hour and compare NERSC's reported waits with your own probes in the report.
3. **Background sampling, every 30 minutes for the whole window.** Pending and running jobs and nodes per QOS and node type, idle nodes, and the scheduler's start-time estimates for your pending probes.
4. **Probe rounds, every 3 hours.** Submit jobs that do one minute of trivial work across this grid and record submit, start, and end times from `sacct`:
   - QOS: each one from step 1 that a batch job can use
   - node type: cpu, gpu
   - requested time: 10 minutes, 1 hour, 6 hours, 12 hours
   - size: a shared fraction of a node, one full node
   - with and without a minimum time (`--time-min`) for the longer requests
   For 24-hour and 48-hour requests, which cannot start before the maintenance, record only the scheduler's estimate (`--test-only`, `squeue --start`). Cancel a probe that has waited 6 hours and record it as still waiting at that point.
5. **Bundling.** Compare three ways to run 16 class-S runs: 16 jobs in the shared QOS, one job array, and one full-node job that runs them side by side. Measure total turnaround and node-hours charged. Check the NERSC workflow documentation first; it warns against some patterns of many job steps.
6. **Mechanics the 10-day run depends on.** Prove or disprove each, with the exact commands:
   - A scrontab job in the cron QOS can run a script that calls `sbatch` (known issue: scrontab sets Slurm variables that can break the submission; test the documented workaround).
   - A job with a delayed start (`--begin`) can be submitted in the cron QOS, and what its limits are.
   - Dependency chains (`afterok`, `singleton`) behave as documented.
   - What happens to pending and running jobs, and to scrontab entries, across a maintenance. Answer from the documentation now, and note what should be checked after the maintenance.
   - Whether the workflow QOS is available to this project, and how to request it if not.
7. **Bias.** The hours before a maintenance are not typical: the machine drains, and short jobs start easily. Record the time left until the maintenance with every probe, and say in the report which conclusions should hold in normal operation and which may not.

## What to deliver

In `experiment/prep/queue/`, committed and pushed:

- `REPORT.md`. Start with the recipe: for class S, M, and L, the QOS, node type, time request rule, and bundling to use, each with the measured median and 90th-percentile wait behind it. Then the limits table, the mechanics list with a verdict for each item, the comparison with NERSC's own wait data, and what was not measured.
- `data/*.csv`: the probe table (one row per probe) and the sampling table.
- `queue_policy.json`: the recipe in machine-readable form, for the agents of the 10-day run.
- The sampler and probe scripts under `tools/queue/`.

When everything is pushed and your scrontab entries are removed, print a summary of at most 10 lines: the recipe first, then what is missing.

# Runbook

## Start the run (one command, on a Perlmutter login node)

```
git clone -b nat-experiment/main git@github.com:cheshyre/imsrg.git /pscratch/sd/h/heinzm/nat-study/main
bash /pscratch/sd/h/heinzm/nat-study/main/tools/nat/launch.sh
```

It creates one checkout per thread, runs the first tick, and adds the hourly scrontab entry. Running it again changes nothing that exists.

Then, optional, the console session for Remote Control:

```
tmux new -s nat-console
cd /pscratch/sd/h/heinzm/nat-study/main && claude -n nat-console --model opus "$(cat experiment/framework/CONSOLE.md)"
```

## Before the start

1. Rehearsal (20 to 75 minutes, unattended, at most 0.2 node-hours): `bash tools/nat/rehearse.sh` from a clone of `nat-experiment/main`. It prints a table of PASS and FAIL and writes `REHEARSAL.md` into its own work directory. Do not start the run with a FAIL in `ping`, `cycle1`, `run-chk_a`, or `commit`.
2. If `nat-experiment/prep-e8` exists: merge it into `nat-experiment/main` and update `experiment/framework/layouts.json` and `INPUTS.md` from its `summary.json`.
3. `~/.claude/settings.json` has `remoteControlAtStartup: true` (interactive sessions only). No `CLAUDE_CODE_OAUTH_TOKEN` in the environment.

## Look at the run

- `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py status`
- `experiment/STATUS.md` on GitHub (pushed every hour), then each thread's `ANSWER.md`.
- Driver log: `/pscratch/sd/h/heinzm/nat-study/state/logs/pulse.log`. One agent cycle: `state/cycles/<thread>/<number>/` (prompt, result, errors).

## Steer, pause, stop

| Want | Do |
|---|---|
| Give a direction | Write it into `/pscratch/sd/h/heinzm/nat-study/STEERING.md`. Every lead reads it at its next cycle. |
| Pause the agents | `touch /pscratch/sd/h/heinzm/nat-study/state/PAUSE`. Compute jobs continue. Remove the file to resume. |
| Stop the driver | `scrontab -e`, delete the block between `BEGIN nat-study` and `END nat-study`. |
| Cancel the run's jobs | `squeue -u $USER -h -o "%i %j" \| awk '$2 ~ /^nat-/ {print $1}' \| xargs -r scancel` |

## How it works

- **Driver** (`tools/nat/nat.py pulse`, hourly from scrontab, no model calls): updates job states, records finished agent cycles, starts due cycles, copies every thread's record into `main`, writes `experiment/STATUS.md`, pushes, and re-arms a wake-up job 24 hours ahead.
- **A cycle** is one headless `claude -p` call for one thread lead (Opus), run as its own job in the cron QOS (2 cores, at most 3 hours). The lead reads its files, collects results, plans, hands task cards to Sonnet workers, has findings checked by an Opus checker, writes its files, and exits. Nothing is kept in a session.
- **When a lead is called:** when one of its jobs finished, when it asked for it (`NEXT` file), or after 8 quiet hours. At most 6 cycles per thread and day.
- **Usage limits:** a cycle that fails with a limit message pauses all launches for 60 minutes. Then one thread probes. A failed probe doubles the pause (up to 5 hours); a good probe resumes everything. Compute jobs are not affected, and leads keep 48 hours of work queued.
- **Other failures:** the thread is retried after 30 minutes, then 60, up to 4 hours. A cycle that dies leaves its files; the next cycle continues from them.
- **Threads:** Q1, Q3, Q4, D1, D2 start at hour 0. Q2 and Q5 start when the director says so, or at hour 72 and 120. The director runs every 12 hours from hour 6.
- **Code:** every thread has its own branch (`nat-experiment/<thread>`) and checkout; code-editing agents get their own (`nat-experiment/<thread>.<task>`). Builds are named by commit under `builds/`. Threads share code through `products/<thread>/BUILD`, not through merges into `main`.
- **Budgets:** per-thread node-hour caps in `experiment/framework/config.json`; the director can move them. `nat.py submit` refuses jobs beyond a cap, with a wrong time format, in a forbidden QOS, or after the freeze at hour 204.
- **End:** at hour 240 no cycle starts. The scrontab entry keeps ticking harmlessly until it is removed.

## If something is wrong

| Symptom | Cause and fix |
|---|---|
| Every cycle fails in seconds, `stderr.txt` names an argument | Claude Code rejected `--settings` or `--append-system-prompt-file`. The driver retries each cycle once without them. To drop them for good, set `claude_extra_args` to `[]` in `config.json` on `main`. |
| Cycles end with `OUT_OF_MEMORY` in `slurm.out` | The cron QOS default is 2 GB per core. Set `"cron_sbatch_extra": ["--mem=8G"]` in `config.json`. |
| `claude: command not found` in a cycle | Put `export PATH=<dir of claude>:$PATH` into `~/.nat-study-env`, or set `claude_bin` in `state/env.json`. |
| scrontab entry shows `#DISABLED` | Re-enable it with `scrontab -e`. The 24-hour wake-up job keeps the run alive in the meantime. |
| Push fails | The driver logs it and continues; the record stays in the work directory and is pushed at the next tick. |

## Tests

`python3 tools/nat/test_mock.py` runs the driver against a fake `claude` and fake Slurm tools; every check must print `ok`. It does not test Perlmutter itself; the rehearsal does.

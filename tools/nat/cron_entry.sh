#!/bin/bash
# Entry point for scrontab and for the 24-hour wake-up job. Usage: cron_entry.sh pulse
# Drops inherited SLURM_* variables first (otherwise the first srun of a child job dies).
unset ${!SLURM_@}
export TZ=UTC
[ -f "$HOME/.nat-study-env" ] && . "$HOME/.nat-study-env"   # optional: PATH for claude, modules
cd "$(dirname "$0")/../.." || exit 1
exec python3 tools/nat/nat.py "$@"

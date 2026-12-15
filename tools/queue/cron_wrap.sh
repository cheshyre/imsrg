#!/bin/bash
# Entry point for scrontab: documented NERSC workaround first (drop inherited SLURM_* vars),
# then run the given python tool from tools/queue.
unset ${!SLURM_@}
export TZ=UTC
cd /pscratch/sd/h/heinzm/nat-prep-queue/tools/queue || exit 1
exec python3 "$@"

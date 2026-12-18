#!/bin/bash
# does an OMP_STACKSIZE exported before nat.py submit arrive in the job, and which stack limit does the job get?
echo "OMP_STACKSIZE=[${OMP_STACKSIZE:-unset}] ulimit_s_soft=$(ulimit -Ss) hard=$(ulimit -Hs) host=$(hostname) job=${SLURM_JOB_ID:-none}"
bash -c 'echo "child: OMP_STACKSIZE=[${OMP_STACKSIZE:-unset}] ulimit_s=$(ulimit -s)"'

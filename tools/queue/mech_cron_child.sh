#!/bin/bash
# Runs inside a cron-QOS job. Submits one shared job that uses srun, twice:
# (raw) with the inherited environment, and (fixed) after the documented workaround unset ${!SLURM_@}.
# The child jobs report whether srun could create a step.
export TZ=UTC
LOG=/pscratch/sd/h/heinzm/nat-prep-queue/experiment/prep/queue/data/mechanics.log
L=/pscratch/sd/h/heinzm/nat-prep/queue/logs
TAG=${1:-scrontab}
{
echo "### $(date -u +%FT%TZ) [sbatch-from-cron:$TAG] host $(hostname) job $SLURM_JOB_ID qos $SLURM_JOB_QOS"
echo "inherited: $(env | grep -E '^SLURM_(MEM_PER_CPU|OPEN_MODE|CPUS_PER_TASK|NTASKS|JOB_QOS)=' | tr '\n' ' ')"
CHILD='echo "child env: $(env | grep -E "^SLURM_(MEM_PER_CPU|MEM_PER_NODE|OPEN_MODE)=" | tr "\n" " ")"; srun -n 2 -c 2 hostname && echo SRUN_OK || echo SRUN_FAILED'
echo "\$ sbatch -q shared -A m5410 -C cpu -t 00:05:00 -n 2 -c 2 --mem 4G -J prep-q-mech-fromcron-raw-$TAG --wrap '<srun -n 2 -c 2 hostname>'   (no workaround)"
sbatch -q shared -A m5410 -C cpu -t 00:05:00 -n 2 -c 2 --mem 4G -J prep-q-mech-fromcron-raw-$TAG -o $L/%x-%j.out --wrap "$CHILD" 2>&1
echo "[exit $?]"
sleep 2
( unset ${!SLURM_@}
  echo "\$ unset \${!SLURM_@}; sbatch -q shared -A m5410 -C cpu -t 00:05:00 -n 2 -c 2 --mem 4G -J prep-q-mech-fromcron-fixed-$TAG --wrap '<srun -n 2 -c 2 hostname>'"
  sbatch -q shared -A m5410 -C cpu -t 00:05:00 -n 2 -c 2 --mem 4G -J prep-q-mech-fromcron-fixed-$TAG -o $L/%x-%j.out --wrap "$CHILD" 2>&1
  echo "[exit $?]" )
} >> $LOG 2>&1

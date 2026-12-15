#!/bin/bash
# Bundling test: 16 class-S runs three ways. usage: bundle.sh shared|array|node <tag>
# Env passed through to s_run.sh: INPUT, EMAX, E3MAX.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
MODE=$1; TAG=$2
B=/pscratch/sd/h/heinzm/nat-prep/queue/bundle/$TAG/$MODE; mkdir -p $B
L=/pscratch/sd/h/heinzm/nat-prep/queue/logs
COMMON="-A m5410 -C cpu --export=ALL,INPUT=${INPUT:-nn3n},EMAX=${EMAX:-8},E3MAX=${E3MAX:-16}"
case $MODE in
shared)   # 16 independent jobs, shared QOS, 16 physical cores and 30 GB each
  for i in $(seq -w 0 15); do
    sbatch --parsable -q shared $COMMON -n 1 -c 32 --mem 30G -t ${TLIM:-00:45:00} -J prep-q-bund-$TAG-shared -o $L/%x-%j.out \
      --wrap "export OMP_NUM_THREADS=16; $HERE/s_run.sh $B/run$i"
  done ;;
array)    # one array of 16 tasks, same per-task resources
  sbatch --parsable -q shared $COMMON -n 1 -c 32 --mem 30G -t ${TLIM:-00:45:00} --array=0-15 -J prep-q-bund-$TAG-array -o $L/%x-%A_%a.out \
    --wrap "export OMP_NUM_THREADS=16; $HERE/s_run.sh $B/run\$(printf %02d \$SLURM_ARRAY_TASK_ID)" ;;
node)     # one full node, 16 runs side by side, 8 physical cores (+ their hyperthreads) each, no job steps
  sbatch --parsable -q regular $COMMON -N 1 -t ${TLIM_NODE:-01:30:00} -J prep-q-bund-$TAG-node -o $L/%x-%j.out \
    --wrap "for i in \$(seq 0 15); do c0=\$((i*8)); CPULIST=\$c0-\$((c0+7)),\$((c0+128))-\$((c0+135)) OMP_NUM_THREADS=8 $HERE/s_run.sh $B/run\$(printf %02d \$i) & done; wait" ;;
esac

#!/bin/bash
# Run one imsrg++ case and record wall time, peak RSS, peak GPU memory.
# Usage: run1.sh <tag> <binary> [imsrg++ args...]
# Env: OMP_NUM_THREADS, PRELOAD (LD_PRELOAD for the run), SRUN_OPTS, GPUMON=1 to sample nvidia-smi
set -u
TAG=$1; BIN=$2; shift 2
JOB=${SLURM_JOB_ID:-local}
D=/pscratch/sd/h/heinzm/nat-prep/gpu/runs/$JOB/$TAG
mkdir -p $D; cd $D
echo "$BIN $*" > cmdline; env | grep -E "^(OMP|NVBLAS|CUDA|IMSRG|PRELOAD|GEMM)" > env.txt
if [ "${GPUMON:-0}" = 1 ]; then
  nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits -lms 500 > gpumon.csv &
  MON=$!
fi
T0=$(date +%s.%N)
srun -n 1 ${SRUN_OPTS:--c 128 --cpu-bind=cores} --export=ALL,LD_PRELOAD=${PRELOAD:-} /usr/bin/time -v ${TIMEOUT:+timeout $TIMEOUT} ${PERF:+perf record -F 49 -g -o perf.data} $BIN "$@" 2> err.txt | gawk '{print systime(), $0; fflush()}' > out.txt
RC=${PIPESTATUS[0]}
T1=$(date +%s.%N)
[ -n "${MON:-}" ] && kill $MON
WALL=$(echo "$T1 - $T0" | bc)
RSS=$(grep "Maximum resident" err.txt | awk '{print $NF/1048576}')
GMEM=0; [ -f gpumon.csv ] && GMEM=$(awk -F, '{if($2>m)m=$2}END{print m/1024}' gpumon.csv)
echo "$TAG rc=$RC wall_s=$WALL peak_rss_gb=$RSS gpu_mem_gb=$GMEM threads=${OMP_NUM_THREADS:-} job=$JOB" | tee -a ../results.txt

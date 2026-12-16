#!/bin/bash
#SBATCH -A m5410 -C cpu -q debug -N 1 -t 00:10:00
#SBATCH -J prep-cpu-probe
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/cpu/logs/%x-%j.out
# NUMA layout of a CPU node and build check of every variant on a compute node.
lscpu
numactl -H
cat /proc/meminfo | head -3
B=/pscratch/sd/h/heinzm/nat-prep/cpu/builds
for v in libsci libsci-zen3 openblas-zen3; do
  echo "== check $v"
  OMP_NUM_THREADS=16 /pscratch/sd/h/heinzm/nat-prep-cpu/tools/check-build.sh $B/$v/imsrg++ /pscratch/sd/h/heinzm/nat-prep/cpu/check-node/$v
done

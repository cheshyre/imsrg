#!/bin/bash
#SBATCH -J prep-gpu-g222stats
#SBATCH -A m5410
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH -t 00:25:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# Basis sizes, storage and operation counts of comm222 for emax 6..14 (no operators allocated).
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
G=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/g222/g222
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=128
for e in 6 8 10 12 14; do
  SRUN_OPTS="-c 256 --cpu-bind=cores" TIMEOUT=500 $T/run1.sh g222stats_e${e} $G $e 0 0 stats
done

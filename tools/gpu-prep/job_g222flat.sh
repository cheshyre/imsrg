#!/bin/bash
#SBATCH -J prep-gpu-g222flat
#SBATCH -A m5410
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH -t 00:30:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# g222 cpuflat: library comm222 vs the GPU algorithm/layout run on 16 CPU threads (CPU node).
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
G=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/g222/g222
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=16
for e in 8 10 12 14; do
  SRUN_OPTS="-c 32 --cpu-bind=cores" TIMEOUT=900 $T/run1.sh g222flat_e${e}_t16 $G $e 2 2 cpuflat
done

#!/bin/bash
#SBATCH -J prep-gpu-g222alg
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --gpus-per-node=4
#SBATCH -t 00:15:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# Operator algebra (copy, +=, *=, Norm): library on 16 threads vs the same ops on one A100.
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
G=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/g222/g222
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=16
for e in 8 10 12 14; do
  SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=1" TIMEOUT=300 $T/run1.sh g222alg_e${e}_t16 $G $e 3 0 algebra
done

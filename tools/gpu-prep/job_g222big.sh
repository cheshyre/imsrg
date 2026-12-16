#!/bin/bash
#SBATCH -J prep-gpu-g222big
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --gpus-per-node=4
#SBATCH -t 00:30:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# g222 timings at emax 10, 12, 14: library CPU code on 16 threads vs GPU port on 1 A100.
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
G=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/g222/g222
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=16
for e in 10 12 14; do
  SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=1" GPUMON=1 TIMEOUT=900 $T/run1.sh g222_e${e}_t16 $G $e 3 2
done

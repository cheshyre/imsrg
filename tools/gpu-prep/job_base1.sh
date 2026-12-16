#!/bin/bash
#SBATCH -J prep-gpu-base1
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH -t 00:30:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
module load PrgEnv-gnu cray-libsci
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu/imsrg++
export OMP_NUM_THREADS=64 OMP_PLACES=cores OMP_PROC_BIND=spread
MIN="2bme=Minnesota fmt2=schematic hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true"
$T/run1.sh check $B $MIN emax=4 intfile=chk flowfile=chk_flow
$T/check.sh /pscratch/sd/h/heinzm/nat-prep/gpu/runs/$SLURM_JOB_ID/check/out.txt
export GEMMCOUNT_OUT=gemm.txt
PRELOAD=/pscratch/sd/h/heinzm/nat-prep/gpu/tools/libgemmcount.so $T/run1.sh min_e6_gemm $B $MIN emax=6 intfile=x flowfile=x_flow
PRELOAD=/pscratch/sd/h/heinzm/nat-prep/gpu/tools/libgemmcount.so $T/run1.sh min_e8_gemm $B $MIN emax=8 intfile=x flowfile=x_flow

#!/bin/bash
#SBATCH -J prep-gpu-e14cpu
#SBATCH -A m5410
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH -t 00:50:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# emax 14 baseline: 4 packed CPU runs (32 threads each), cut at 45 min; compared per flow step.
module load PrgEnv-gnu cray-libsci
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu/imsrg++
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=32
EM="2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
for i in 1 2 3 4; do SRUN_OPTS="-c 64 --cpu-bind=cores --exact" TIMEOUT=2700 $T/run1.sh cpu_em_e14_gs_pack4_$i $B $EM emax=14 compute_obdm=false & done; wait

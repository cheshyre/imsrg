#!/bin/bash
#SBATCH -J prep-gpu-gB2pack810
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --gpus-per-node=4
#SBATCH -t 01:00:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=16
EM="2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
P="-c 32 --cpu-bind=cores --exact --gpus=1"
# Step B: 4 packed runs per GPU node: emax 8, emax 10, emax 8 density
for i in 1 2 3 4; do SRUN_OPTS="$P" GPUMON=1 TIMEOUT=900 $T/run1.sh gB2_em_e8_gs_pack4_$i $B $EM emax=8 compute_obdm=false & done; wait
for i in 1 2 3 4; do SRUN_OPTS="$P" GPUMON=1 TIMEOUT=1500 $T/run1.sh gB2_em_e10_gs_pack4_$i $B $EM emax=10 compute_obdm=false & done; wait
for i in 1 2 3 4; do SRUN_OPTS="$P" GPUMON=1 TIMEOUT=1200 $T/run1.sh gB2_em_e8_obdm_pack4_$i $B $EM emax=8 compute_obdm=true & done; wait

#!/bin/bash
#SBATCH -J prep-gpu-cpupack
#SBATCH -A m5410
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH -t 03:00:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
module load PrgEnv-gnu cray-libsci
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu/imsrg++
G=/pscratch/sd/h/heinzm/nat-prep/gpu/tools/libgemmcount.so
NV=/opt/nvidia/hpc_sdk/Linux_x86_64/26.5/math_libs/13.2/lib64/libnvblas.so
export OMP_PLACES=cores OMP_PROC_BIND=spread GEMMCOUNT_OUT=gemm.txt OMP_STACKSIZE=256M
EM="2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
MIN="2bme=Minnesota fmt2=schematic hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
t(){ echo "OMP_NUM_THREADS=$1 SRUN_OPTS=\"-c $((2*$1)) --cpu-bind=cores\""; }

for i in $(seq 1 8); do OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --exact"  $T/run1.sh cpu_em_e8_gs_pack8_$i $B $EM emax=8 compute_obdm=false & done; wait
for i in $(seq 1 8); do OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --exact"  $T/run1.sh cpu_em_e6_obdm_pack8_$i $B $EM emax=6 compute_obdm=true & done; wait
for i in $(seq 1 8); do OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --exact" TIMEOUT=7000 $T/run1.sh cpu_em_e10_gs_pack8_$i $B $EM emax=10 compute_obdm=false & done; wait

#!/bin/bash
#SBATCH -J prep-gpu-e8prof
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH -t 02:00:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu/imsrg++
G=/pscratch/sd/h/heinzm/nat-prep/gpu/tools/libgemmcount.so
NV=/opt/nvidia/hpc_sdk/Linux_x86_64/26.5/math_libs/13.2/lib64/libnvblas.so
export OMP_PLACES=cores OMP_PROC_BIND=spread GEMMCOUNT_OUT=gemm.txt OMP_STACKSIZE=256M
EM="2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
MIN="2bme=Minnesota fmt2=schematic hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
t(){ echo "OMP_NUM_THREADS=$1 SRUN_OPTS=\"-c $((2*$1)) --cpu-bind=cores\""; }

OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores" PRELOAD=$G PERF=1 $T/run1.sh em_e8_gs_t16_prof $B $EM emax=8 compute_obdm=false
OMP_NUM_THREADS=64 SRUN_OPTS="-c 128 --cpu-bind=cores" $T/run1.sh em_e8_gs_t64 $B $EM emax=8 compute_obdm=false
OMP_NUM_THREADS=32 SRUN_OPTS="-c 64 --cpu-bind=cores" $T/run1.sh em_e8_gs_t32 $B $EM emax=8 compute_obdm=false
for i in 1 2 3 4; do OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --exact" $T/run1.sh em_e8_gs_pack4_$i $B $EM emax=8 compute_obdm=false & done; wait

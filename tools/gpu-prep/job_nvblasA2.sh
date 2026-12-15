#!/bin/bash
#SBATCH -J prep-gpu-nvblasA2
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --gpus-per-node=4
#SBATCH -t 01:30:00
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

export NVBLAS_CONFIG_FILE=$T/nvblas.conf
OMP_NUM_THREADS=64 SRUN_OPTS="-c 128 --cpu-bind=cores --gpus=4" PRELOAD=$NV GPUMON=1 TIMEOUT=900 $T/run1.sh nv_check $B 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true intfile=chk flowfile=chk_flow
$T/check.sh /pscratch/sd/h/heinzm/nat-prep/gpu/runs/$SLURM_JOB_ID/nv_check/out.txt
OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=4" PRELOAD=$NV GPUMON=1 TIMEOUT=900 $T/run1.sh nv_em_e6_gs_t16 $B $EM emax=6 compute_obdm=false
OMP_NUM_THREADS=64 SRUN_OPTS="-c 128 --cpu-bind=cores --gpus=4" PRELOAD=$NV GPUMON=1 TIMEOUT=900 $T/run1.sh nv_em_e6_gs_t64 $B $EM emax=6 compute_obdm=false
OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=4" PRELOAD=$NV GPUMON=1 TIMEOUT=2400 $T/run1.sh nv_em_e8_gs_t16 $B $EM emax=8 compute_obdm=false
OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=4" PRELOAD=$NV GPUMON=1 TIMEOUT=1200 $T/run1.sh nv_em_e6_obdm_t16 $B $EM emax=6 compute_obdm=true
NVBLAS_CONFIG_FILE=$T/nvblas1.conf OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=4" PRELOAD=$NV GPUMON=1 TIMEOUT=1200 $T/run1.sh nv1_em_e8_gs_t16 $B $EM emax=8 compute_obdm=false

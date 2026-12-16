#!/bin/bash
#SBATCH -J prep-gpu-gpuB2
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --gpus-per-node=4
#SBATCH -t 00:30:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# Step B2 (comm122 + comm222 offload, IMSRG_USE_GPU=ON): build check, emax 8 and emax 10 ground state, 16 threads + 1 GPU.
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=16
EM="2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
S="-c 32 --cpu-bind=cores --gpus=1"
SRUN_OPTS="$S" GPUMON=1 TIMEOUT=300 $T/run1.sh gB2_check $B 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true intfile=chk flowfile=chk_flow
$T/check.sh gB2_check/out.txt 2>/dev/null || $T/check.sh /pscratch/sd/h/heinzm/nat-prep/gpu/runs/$SLURM_JOB_ID/gB2_check/out.txt
SRUN_OPTS="$S" GPUMON=1 TIMEOUT=600 $T/run1.sh gB2_em_e8_gs_t16 $B $EM emax=8 compute_obdm=false
SRUN_OPTS="$S" GPUMON=1 TIMEOUT=900 $T/run1.sh gB2_em_e10_gs_t16 $B $EM emax=10 compute_obdm=false

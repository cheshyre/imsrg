#!/bin/bash
#SBATCH -J prep-gpu-gBperf
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --gpus-per-node=4
#SBATCH -t 00:20:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
# perf profile of the host-side remainder with the comm222 offload (emax 8, 16 threads + 1 A100)
module load PrgEnv-gnu cray-libsci cudatoolkit
ulimit -s unlimited
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu/imsrg++
export OMP_PLACES=cores OMP_PROC_BIND=spread OMP_STACKSIZE=256M OMP_NUM_THREADS=16
EM="2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=x flowfile=x_flow"
SRUN_OPTS="-c 32 --cpu-bind=cores --gpus=1" PERF=1 TIMEOUT=900 $T/run1.sh gB_em_e8_gs_t16_perf $B $EM emax=8 compute_obdm=false
cd /pscratch/sd/h/heinzm/nat-prep/gpu/runs/$SLURM_JOB_ID/gB_em_e8_gs_t16_perf
perf report -i perf.data --no-children --sort dso --stdio 2>/dev/null | head -40 > perf_dso.txt
perf report -i perf.data --no-children --sort sym --stdio 2>/dev/null | grep -v "^$" | head -80 > perf_sym.txt

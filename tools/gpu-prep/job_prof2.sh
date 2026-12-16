#!/bin/bash
#SBATCH -J prep-gpu-prof2
#SBATCH -A m5410_g
#SBATCH -C gpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH -t 01:15:00
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/gpu/runs/slurm-%j.out
module load PrgEnv-gnu cray-libsci
T=/pscratch/sd/h/heinzm/nat-prep-gpu/tools/gpu-prep
B=/pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu/imsrg++
G=/pscratch/sd/h/heinzm/nat-prep/gpu/tools/libgemmcount.so
export OMP_PLACES=cores OMP_PROC_BIND=spread GEMMCOUNT_OUT=gemm.txt
MIN="2bme=Minnesota fmt2=schematic hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1"
# 1) emax 6 with obdm: dgemm counter + perf, 64 threads
OMP_NUM_THREADS=64 PRELOAD=$G PERF=1 $T/run1.sh min_e6_prof $B $MIN compute_obdm=true emax=6 intfile=x flowfile=x_flow
# 2) small IMSRG(3): dgemm counter + perf
OMP_NUM_THREADS=64 PRELOAD=$G PERF=1 TIMEOUT=900 $T/run1.sh min_e4_imsrg3_prof $B $MIN emax=4 IMSRG3=true e3max_imsrg=8 intfile=x flowfile=x_flow
# 3) thread scaling, emax 6, ground state only (no obdm)
for t in 16 32 64; do OMP_NUM_THREADS=$t SRUN_OPTS="-c $((2*t)) --cpu-bind=cores" $T/run1.sh min_e6_gs_t$t $B $MIN compute_obdm=false emax=6 intfile=x flowfile=x_flow; done
# 4) packing: 4 concurrent ground-state runs, 16 threads each
for i in 1 2 3 4; do OMP_NUM_THREADS=16 SRUN_OPTS="-c 32 --cpu-bind=cores --exact" $T/run1.sh min_e6_gs_pack4_$i $B $MIN compute_obdm=false emax=6 intfile=x flowfile=x_flow & done; wait

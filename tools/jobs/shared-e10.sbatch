#!/bin/bash
#SBATCH -A m5410 -C cpu -q shared -N 1 -n 1 -c 16 --mem=40G -t 01:30:00
#SBATCH -J prep-cpu-shared-e10
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/cpu/logs/%x-%j.out
#SBATCH --deadline=2026-12-16T05:30:00
module unload cudatoolkit craype-accel-nvidia80 gpu 2>/dev/null; module load cpu 2>/dev/null
RUNS=/pscratch/sd/h/heinzm/nat-prep/cpu/runs
rm -rf $RUNS/sharedqos/O16_e10_shared_T8; mkdir -p $RUNS/sharedqos/O16_e10_shared_T8; echo concurrent=shared-qos > $RUNS/sharedqos/O16_e10_shared_T8/meta.pre
echo "cpus allowed: $(taskset -cp $$)"
# shared node: bind 8 threads to the physical cores that Slurm gave us (OMP_PLACES=cores within the cpuset)
/pscratch/sd/h/heinzm/nat-prep-cpu/tools/run1.sh $RUNS/sharedqos/O16_e10_shared_T8 O16_e10_shared_T8 libsci-zen3 8 spread 0 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=10 A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=$RUNS/sharedqos/O16_e10_shared_T8/out flowfile=$RUNS/sharedqos/O16_e10_shared_T8/flow

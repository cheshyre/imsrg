#!/bin/bash
#SBATCH -A m5410 -C cpu -q regular -N 1 -t 03:00:00
#SBATCH -J prep-cpu-thr-T128-spread-none
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/cpu/logs/%x-%j.out
#SBATCH --exclusive
#SBATCH --deadline=2026-12-16T05:30:00
module unload cudatoolkit craype-accel-nvidia80 gpu 2>/dev/null; module load cpu 2>/dev/null
RUN=/pscratch/sd/h/heinzm/nat-prep-cpu/tools/run1.sh
RUNS=/pscratch/sd/h/heinzm/nat-prep/cpu/runs
echo "job start $(date -u +%FT%TZ) on $(hostname)"
rm -rf $RUNS/threads/O16_e10_T128_spread; mkdir -p $RUNS/threads/O16_e10_T128_spread; echo concurrent=1 > $RUNS/threads/O16_e10_T128_spread/meta.pre
$RUN $RUNS/threads/O16_e10_T128_spread O16_e10_T128_spread libsci-zen3 128 spread 0 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=10 A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=$RUNS/threads/O16_e10_T128_spread/out flowfile=$RUNS/threads/O16_e10_T128_spread/flow 
echo "group done $(date -u +%FT%TZ)"
rm -rf $RUNS/threads/O16_e10_T128_none; mkdir -p $RUNS/threads/O16_e10_T128_none; echo concurrent=1 > $RUNS/threads/O16_e10_T128_none/meta.pre
$RUN $RUNS/threads/O16_e10_T128_none O16_e10_T128_none libsci-zen3 128 none 0 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=10 A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 intfile=$RUNS/threads/O16_e10_T128_none/out flowfile=$RUNS/threads/O16_e10_T128_none/flow 
echo "group done $(date -u +%FT%TZ)"
echo "job end $(date -u +%FT%TZ)"

#!/bin/bash
#SBATCH -A m5410 -C cpu -q regular -N 1 -t 05:00:00
#SBATCH -J prep-cpu-nat-pack-e16-4x32
#SBATCH -o /pscratch/sd/h/heinzm/nat-prep/cpu/logs/%x-%j.out
#SBATCH --exclusive
#SBATCH --deadline=2026-12-16T05:30:00
module unload cudatoolkit craype-accel-nvidia80 gpu 2>/dev/null; module load cpu 2>/dev/null
RUN=/pscratch/sd/h/heinzm/nat-prep-cpu/tools/run1.sh
RUNS=/pscratch/sd/h/heinzm/nat-prep/cpu/runs
echo "job start $(date -u +%FT%TZ) on $(hostname)"
rm -rf $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r0; mkdir -p $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r0; echo concurrent=4 > $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r0/meta.pre
$RUN $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r0 O16_NAT_e16_imsrg10_4x32_r0 libsci-zen3 32 close 0 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=16 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT emax_imsrg=10 Operators=R2_p1,R2_n1 intfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r0/out flowfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r0/flow &
rm -rf $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r1; mkdir -p $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r1; echo concurrent=4 > $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r1/meta.pre
$RUN $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r1 O16_NAT_e16_imsrg10_4x32_r1 libsci-zen3 32 close 32 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=16 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT emax_imsrg=10 Operators=R2_p1,R2_n1 intfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r1/out flowfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r1/flow &
rm -rf $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r2; mkdir -p $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r2; echo concurrent=4 > $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r2/meta.pre
$RUN $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r2 O16_NAT_e16_imsrg10_4x32_r2 libsci-zen3 32 close 64 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=16 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT emax_imsrg=10 Operators=R2_p1,R2_n1 intfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r2/out flowfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r2/flow &
rm -rf $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r3; mkdir -p $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r3; echo concurrent=4 > $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r3/meta.pre
$RUN $RUNS/nat/O16_NAT_e16_imsrg10_4x32_r3 O16_NAT_e16_imsrg10_4x32_r3 libsci-zen3 32 close 96 -- 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 emax=16 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT emax_imsrg=10 Operators=R2_p1,R2_n1 intfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r3/out flowfile=$RUNS/nat/O16_NAT_e16_imsrg10_4x32_r3/flow &
wait
echo "group done $(date -u +%FT%TZ)"
echo "job end $(date -u +%FT%TZ)"

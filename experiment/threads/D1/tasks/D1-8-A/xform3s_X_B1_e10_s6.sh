#!/bin/bash
export OMP_STACKSIZE=1G
mkdir -p /pscratch/sd/h/heinzm/nat-study/runs/D1/xform3s/X_B1_e10_s6
cd /pscratch/sd/h/heinzm/nat-study/runs/D1/xform3s/X_B1_e10_s6
echo '2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT Operators=Rp2,Rn2,R2_p1,R2_n1 emax=10 emax_imsrg=6 NAT_density_file=/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_MP2_OBDM.dat NAT_density_basis=transform NAT_density_transform=/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_C_HO2HF.mat NAT_density_emax=8 intfile=X_B1_e10_s6 flowfile=X_B1_e10_s6.flow' > args.txt
echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info
echo "ulimit-s $(ulimit -s)" >> run.info
echo "OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" >> run.info
OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 1680 /usr/bin/time -v -o time.txt /pscratch/sd/h/heinzm/nat-study/builds/916139d/libsci-zen3/imsrg++ 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT Operators=Rp2,Rn2,R2_p1,R2_n1 emax=10 emax_imsrg=6 NAT_density_file=/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_MP2_OBDM.dat NAT_density_basis=transform NAT_density_transform=/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_C_HO2HF.mat NAT_density_emax=8 intfile=X_B1_e10_s6 flowfile=X_B1_e10_s6.flow > out.txt 2>&1
echo $? > rc
echo "end $(date -u +%FT%TZ)" >> run.info
python3 /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/gate.py /pscratch/sd/h/heinzm/nat-study/runs/D1/xform3s/X_B1_e10_s6 -126.392345185 | tee gate.txt; exit ${PIPESTATUS[0]}

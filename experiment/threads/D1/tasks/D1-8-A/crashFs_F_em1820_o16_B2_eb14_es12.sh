#!/bin/bash
# OMP_STACKSIZE is not set here: it comes from the submitting shell (route under test)
mkdir -p /pscratch/sd/h/heinzm/nat-study/runs/D1/crashFs/F_em1820_o16_B2_eb14_es12
cd /pscratch/sd/h/heinzm/nat-study/runs/D1/crashFs/F_em1820_o16_B2_eb14_es12
echo 'A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=NAT emax=14 emax_imsrg=12 use_HF_reference_in_NAT=true' > args.txt
echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info
echo "ulimit-s $(ulimit -s)" >> run.info
echo "OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" >> run.info
OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 8880 /usr/bin/time -v -o time.txt /pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++ A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=NAT emax=14 emax_imsrg=12 use_HF_reference_in_NAT=true > out.txt 2>&1
echo $? > rc
echo "end $(date -u +%FT%TZ)" >> run.info
python3 /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/gate.py /pscratch/sd/h/heinzm/nat-study/runs/D1/crashFs/F_em1820_o16_B2_eb14_es12 | tee gate.txt; exit ${PIPESTATUS[0]}

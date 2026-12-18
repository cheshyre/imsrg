#!/bin/bash
export OMP_STACKSIZE=1G
mkdir -p /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/D1r_e8_s4 /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/D1r_e8_s4/scr
cd /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/D1r_e8_s4
echo '2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT emax=8 emax_imsrg=4 emax_3body_imsrg=2 e3max_imsrg=6 IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=/pscratch/sd/h/heinzm/nat-study/runs/D1/msets/D1r_e8_s4/scr eta_criterion=1e-3 ds_0=0.01 OccNat3Cut=1e-5 NAT_occ_imsrg=true intfile=D1r_e8_s4 flowfile=D1r_e8_s4.flow NAT_occ_recompute=true' > args.txt
echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info
echo "ulimit-s $(ulimit -s)" >> run.info
echo "OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" >> run.info
OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 1680 /usr/bin/time -v -o time.txt /pscratch/sd/h/heinzm/nat-study/builds/43f9269/libsci-zen3/imsrg++ 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT emax=8 emax_imsrg=4 emax_3body_imsrg=2 e3max_imsrg=6 IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=/pscratch/sd/h/heinzm/nat-study/runs/D1/msets/D1r_e8_s4/scr eta_criterion=1e-3 ds_0=0.01 OccNat3Cut=1e-5 NAT_occ_imsrg=true intfile=D1r_e8_s4 flowfile=D1r_e8_s4.flow NAT_occ_recompute=true > out.txt 2>&1
echo $? > rc
echo "end $(date -u +%FT%TZ)" >> run.info
python3 /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/gate.py /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/D1r_e8_s4 | tee gate.txt; exit ${PIPESTATUS[0]}

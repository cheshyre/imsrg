#!/bin/bash
export OMP_STACKSIZE=1G
mkdir -p /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/S_nnlosat_B1_e8_s4
cd /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/S_nnlosat_B1_e8_s4
echo 'A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/NNLOsat/TwBME-HO_NN-only_N2LO_sat_bare_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/NNLOsat/NO2B_ThBME_N2LOsat_3NFJmax15_IS_hw16_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=NAT emax=8 emax_imsrg=4 intfile=S_nnlosat_B1_e8_s4 flowfile=S_nnlosat_B1_e8_s4.flow NAT_occ_imsrg=true NAT_occ_recompute=true' > args.txt
echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info
echo "ulimit-s $(ulimit -s)" >> run.info
echo "OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" >> run.info
OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 1680 /usr/bin/time -v -o time.txt /pscratch/sd/h/heinzm/nat-study/builds/43f9269/libsci-zen3/imsrg++ A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/NNLOsat/TwBME-HO_NN-only_N2LO_sat_bare_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/NNLOsat/NO2B_ThBME_N2LOsat_3NFJmax15_IS_hw16_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=NAT emax=8 emax_imsrg=4 intfile=S_nnlosat_B1_e8_s4 flowfile=S_nnlosat_B1_e8_s4.flow NAT_occ_imsrg=true NAT_occ_recompute=true > out.txt 2>&1
echo $? > rc
echo "end $(date -u +%FT%TZ)" >> run.info
python3 /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/gate.py /pscratch/sd/h/heinzm/nat-study/runs/D1/msets/S_nnlosat_B1_e8_s4 | tee gate.txt; exit ${PIPESTATUS[0]}

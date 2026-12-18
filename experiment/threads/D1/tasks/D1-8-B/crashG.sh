#!/bin/bash
# D1-8-B crashG: control runs for the crash after flow step 0
R=/pscratch/sd/h/heinzm/nat-study/runs/D1/crashG
BIN=/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++
EM10="A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=none method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=HF emax=10"
EM12="${EM10% emax=10} emax=12"
DN9="A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/Delta_N2LOGO_394/TwBME-HO_NN-only_DN2LOGO394_bare_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=none method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=HF emax=9"
mkdir -p $R/E8_dn9_8192_2M $R/E9_em12_unlim_unset

( cd $R/E8_dn9_8192_2M && ulimit -s 8192; export OMP_STACKSIZE=2M; echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none} ulimit-s $(ulimit -s) OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" > run.info && OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 420 /usr/bin/time -v -o time.txt $BIN $DN9 intfile=E8_dn9_8192_2M flowfile=E8_dn9_8192_2M > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%FT%TZ)" >> run.info ) &
( cd $R/E9_em12_unlim_unset && ulimit -s unlimited; unset OMP_STACKSIZE; echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none} ulimit-s $(ulimit -s) OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" > run.info && OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 420 /usr/bin/time -v -o time.txt $BIN $EM12 intfile=E9_em12_unlim_unset flowfile=E9_em12_unlim_unset > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%FT%TZ)" >> run.info ) &
wait

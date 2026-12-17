#!/bin/bash
# D1-4-B crashD: gdb backtrace and stack-size test of the crash after flow step 0
R=/pscratch/sd/h/heinzm/nat-study/runs/D1/crashD
BIN=/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++
EM="A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=none method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=HF emax=10"
DN="A=16 reference=O16 valence_space=O16 2bme=/pscratch/sd/h/heinzm/MEs/Delta_N2LOGO_394/TwBME-HO_NN-only_DN2LOGO394_bare_hw16.0_emax18_e2max36.me2j.gz fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16 3bme=none method=magnus Operators=Rp2,Rn2,R2_p1,R2_n1 basis=HF emax=9"
mkdir -p $R/G_em1820_e10_nnonly $R/S_em1820_e10_nnonly $R/G_dn2lo394_e9_nn $R/S_dn2lo394_e9_nn

( cd $R/G_em1820_e10_nnonly && echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info && OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 timeout 1000 taskset -c 0-15,128-143 gdb -batch -ex run -ex bt -ex "info threads" -ex "thread apply all bt 15" --args $BIN $EM intfile=G_em1820_e10_nnonly flowfile=G_em1820_e10_nnonly > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%FT%TZ)" >> run.info ) &
( cd $R/S_em1820_e10_nnonly && echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info && ulimit -s unlimited; export OMP_STACKSIZE=1G; OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 timeout 1000 /usr/bin/time -v -o time.txt taskset -c 16-31,144-159 $BIN $EM intfile=S_em1820_e10_nnonly flowfile=S_em1820_e10_nnonly > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%FT%TZ)" >> run.info ) &
( cd $R/G_dn2lo394_e9_nn && echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info && OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 timeout 1000 taskset -c 32-47,160-175 gdb -batch -ex run -ex bt -ex "info threads" -ex "thread apply all bt 15" --args $BIN $DN intfile=G_dn2lo394_e9_nn flowfile=G_dn2lo394_e9_nn > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%FT%TZ)" >> run.info ) &
( cd $R/S_dn2lo394_e9_nn && echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info && ulimit -s unlimited; export OMP_STACKSIZE=1G; OMP_NUM_THREADS=16 OPENBLAS_NUM_THREADS=1 timeout 1000 /usr/bin/time -v -o time.txt taskset -c 48-63,176-191 $BIN $DN intfile=S_dn2lo394_e9_nn flowfile=S_dn2lo394_e9_nn > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%FT%TZ)" >> run.info ) &
wait

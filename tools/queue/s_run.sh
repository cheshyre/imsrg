#!/bin/bash
# One class-S imsrg++ run (O16, magnus, R2 operators, OBDM) in directory $1.
# env: INPUT = nn3n (default) | nn | minnesota ; EMAX (8) ; E3MAX (16) ; OBDM (false) ; OMP_NUM_THREADS ; CPULIST (optional taskset list)
set -u
RUN=$1; mkdir -p "$RUN"; cd "$RUN" || exit 1
ME=/pscratch/sd/h/heinzm/MEs/1820_EM_magic
BIN=/pscratch/sd/h/heinzm/nat-prep/queue/build/imsrg++
EMAX=${EMAX:-8}; E3MAX=${E3MAX:-16}; INPUT=${INPUT:-nn3n}
case $INPUT in
  minnesota) INT="2bme=Minnesota fmt2=schematic hw=16 3bme=none" ;;
  nn)   INT="2bme=$ME/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none" ;;
  nn3n) INT="2bme=$ME/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=$ME/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=$E3MAX no2b_precision=single" ;;
esac
PIN=""; [ -n "${CPULIST:-}" ] && PIN="taskset -c $CPULIST"
echo "start $(date -u +%FT%TZ) host $(hostname) input $INPUT emax $EMAX e3max $E3MAX threads ${OMP_NUM_THREADS:-?} cpus ${CPULIST:-all}" > run.info
/usr/bin/time -v -o time.txt $PIN $BIN $INT emax=$EMAX A=16 reference=O16 valence_space=O16 basis=HF method=magnus \
   Operators=R2_p1,R2_n1 compute_obdm=${OBDM:-false} intfile=O16_e$EMAX flowfile=O16_e$EMAX.flow > out.txt 2>&1
rc=$?
echo "end $(date -u +%FT%TZ) rc $rc" >> run.info
exit $rc

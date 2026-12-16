#!/bin/bash
# Build check (Minnesota, emax=4, 16O) against reference values. Usage: check-build.sh <imsrg++> <rundir>
set -u
exe=$1; d=$2; mkdir -p "$d"; cd "$d"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
"$exe" 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 \
  method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true intfile=chk flowfile=chk_flow > check.log 2>&1
echo "exit $?"
grep -E 'EHF|Core Energy|OBDM_trace|R2_p1' check.log

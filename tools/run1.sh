#!/bin/bash
# Run one imsrg++ calculation with timing and memory measurement.
# Usage: run1.sh <rundir> <tag> <build> <threads> <bind> <first_core> -- <imsrg++ args...>
#   bind: close  -> OMP_PROC_BIND=close, OMP_PLACES={first_core}:threads (one place per physical core, consecutive)
#         spread -> OMP_PROC_BIND=spread, OMP_PLACES=cores (all 128 cores of the node; threads spread over them)
#         none   -> OMP_PROC_BIND=false, no places (OS scheduling)
# Writes <rundir>/meta.txt, out.log (stdout+stderr of imsrg++), time.log (/usr/bin/time -v).
rundir=$1; tag=$2; build=$3; T=$4; bind=$5; c0=$6; shift 6; [ "$1" == "--" ] && shift
exe=/pscratch/sd/h/heinzm/nat-prep/cpu/builds/$build/imsrg++
mkdir -p "$rundir"; cd "$rundir" || exit 1
export OMP_NUM_THREADS=$T
case $bind in
  close)  export OMP_PROC_BIND=close OMP_PLACES="{$c0}:$T" ;;
  spread) export OMP_PROC_BIND=spread OMP_PLACES=cores ;;
  none)   export OMP_PROC_BIND=false; unset OMP_PLACES ;;
esac
# OpenBLAS (pthreads build) must not start its own thread pool inside OpenMP regions.
export OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-1}
{
  echo "tag=$tag"; echo "build=$build"; echo "threads=$T"; echo "bind=$bind"; echo "first_core=$c0"
  echo "jobid=${SLURM_JOB_ID:-none}"; echo "node=$(hostname)"; echo "start=$(date -u +%FT%TZ)"
  echo "OMP_PLACES=${OMP_PLACES:-}"; echo "OPENBLAS_NUM_THREADS=$OPENBLAS_NUM_THREADS"
  echo "args=$*"
  cat meta.pre 2>/dev/null
} > meta.txt
# Every output line is prefixed with a Unix timestamp (s) so phases (HF, flow, density, operators) can be timed.
/usr/bin/time -v -o time.log "$exe" "$@" 2>&1 | python3 -u -c 'import sys,time
for l in sys.stdin: sys.stdout.write("%.2f %s" % (time.time(), l))' > out.log
rc=${PIPESTATUS[0]}
echo "exit=$rc" >> meta.txt; echo "end=$(date -u +%FT%TZ)" >> meta.txt
exit $rc

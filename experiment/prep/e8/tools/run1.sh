#!/bin/bash
# Run one imsrg++ calculation with timing, peak memory (/usr/bin/time -v), RSS and GPU-memory sampling.
# Usage: run1.sh <rundir> <tag> <exe> <threads> <first_core|none> -- <imsrg++ args...>
# first_core=N: OMP_PLACES={N}:T OMP_PROC_BIND=close (one place per physical core); none: no binding (inside a shared/srun cpuset).
rundir=$1; tag=$2; exe=$3; T=$4; c0=$5; shift 5; [ "$1" == "--" ] && shift
mkdir -p "$rundir"; cd "$rundir" || exit 1
export OMP_NUM_THREADS=$T OMP_STACKSIZE=${OMP_STACKSIZE:-256M}
if [ "$c0" != none ]; then export OMP_PROC_BIND=close OMP_PLACES="{$c0}:$T"; else export OMP_PROC_BIND=false; unset OMP_PLACES; fi
{ echo "tag=$tag"; echo "exe=$exe"; echo "threads=$T"; echo "first_core=$c0"; echo "jobid=${SLURM_JOB_ID:-none}"
  echo "node=$(hostname)"; echo "start=$(date -u +%FT%TZ)"; echo "concurrent=${CONCURRENT:-1}"; echo "layout=${LAYOUT:-}"
  echo "cuda_visible=${CUDA_VISIBLE_DEVICES:-}"; echo "args=$*"; } > meta.txt
/usr/bin/time -v -o time.log "$exe" "$@" > >(python3 -u -c 'import sys,time
for l in sys.stdin: sys.stdout.write("%.2f %s" % (time.time(), l))' > out.log) 2>&1 &
tp=$!; sleep 3; tt=$(pgrep -P $tp -x time | head -1); [ -z "$tt" ] && tt=$tp; ip=; ex=$(readlink -f "$exe"); for c in $(pgrep -P $tt); do [ "$(readlink /proc/$c/exe)" = "$ex" ] && ip=$c; done; [ -z "$ip" ] && ip=$tt; echo "pid=$ip" >> meta.txt
( while kill -0 $tp 2>/dev/null; do
    r=$(awk '/VmRSS/{print $2}' /proc/$ip/status 2>/dev/null); echo "$(date +%s) $r" >> rss.log
    if command -v nvidia-smi >/dev/null && [ -n "${GPUMON:-}" ]; then
      nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits 2>/dev/null | awk -v p=$ip -v t=$(date +%s) -F', ' '$1==p{print t, $2}' >> gpumem.log
      echo "$(date +%s) $(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1) $(nvidia-smi --query-compute-apps=pid --format=csv,noheader | wc -l)" >> gputotal.log; fi
    sleep 10; done ) &
wait $tp; rc=$?
echo "exit=$rc" >> meta.txt; echo "end=$(date -u +%FT%TZ)" >> meta.txt
exit $rc

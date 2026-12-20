#!/usr/bin/env python3
"""Full-node job script (regular queue) for existing run directories, from several sets in one job.
Usage: gen_full.py JOB PARALLEL THREADS LISTFILE ; LISTFILE has one <set>/<run> per line, in the order of execution. Writes runs/Q2/full/JOB.sh.
Same files per run as nat.py bundle. Runs are pinned per slot. A run with rc 0, or whose density run has no rc 0, is not started."""
import os, sys
W = '/pscratch/sd/h/heinzm/nat-study'; B = f'{W}/builds/43f9269/libsci-zen3/imsrg++'
job, par, thr, lst = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
assert par * thr <= 128
ids = [l.strip() for l in open(lst) if l.strip()]
assert ids and len(set(ids)) == len(ids)
for i in ids:
    d = f'{W}/runs/Q2/{i}'
    assert os.path.isfile(d + '/args.txt') and not os.path.exists(d + '/rc') and not os.path.exists(d + '/run.info'), d
os.makedirs(f'{W}/runs/Q2/full', exist_ok=True)
s = f'{W}/runs/Q2/full/{job}.sh'; assert not os.path.exists(s), s
open(s, 'w').write(f'''#!/bin/bash
# {len(ids)} runs, {par} at a time with {thr} threads, build 43f9269 (tools/gen_full.py)
export OMP_NUM_THREADS={thr} OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G B={B}
grep -q "EHF = -104.7160805" {W}/builds/43f9269/CHECK && grep -q "Core Energy = -142.649636" {W}/builds/43f9269/CHECK || {{ echo "build check failed"; exit 1; }}
one() {{
  cd {W}/runs/Q2/$1 || return
  [ "$(cat rc 2>/dev/null)" = 0 ] && return
  f=$(tr ' ' '\\n' < args.txt | sed -n 's/^NAT_density_file=//p')
  if [ -n "$f" ] && {{ [ "$(cat $(dirname $f)/rc 2>/dev/null)" != 0 ] || [ ! -s "$f" ]; }}; then echo "$1: density not finished: $f"; return 1; fi
  c=$((SLOT * {thr})); cores=$c-$((c + {thr} - 1)),$((c + 128))-$((c + 128 + {thr} - 1))
  echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID cores $cores" > run.info
  /usr/bin/time -v -o time.txt taskset -c $cores $B $(cat args.txt) > out.txt 2>&1; echo $? > rc
  echo "end $(date -u +%FT%TZ)" >> run.info
}}
export -f one
xargs -P {par} --process-slot-var=SLOT -I{{}} bash -c 'one {{}}' <<'L'
''' + '\n'.join(ids) + '\nL\n')
print(s, len(ids))

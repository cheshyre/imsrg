#!/usr/bin/env python3
"""Run directories and a half-node shared-queue job script (same files per run as nat.py bundle).
Usage: gen_shared.py SET JOB BUILD PARALLEL THREADS RUNSFILE [REGEX] ; writes runs/Q2/SET/<run>/args.txt and runs/Q2/SET/JOB.sh.
REGEX filters run names (fullmatch). Runs with rc 0 are skipped at run time; a run whose density file is missing or whose density run has no rc 0 is not started. OMP_STACKSIZE=1G: products/D1/CRASH.md."""
import os, re, sys
W = '/pscratch/sd/h/heinzm/nat-study'
name, job, build, par, thr, runs = sys.argv[1:7]
rx = sys.argv[7] if len(sys.argv) > 7 else '.*'
par, thr = int(par), int(thr)
assert par * thr <= 64
B = f'{W}/builds/{build}/libsci-zen3/imsrg++'
base = f'{W}/runs/Q2/{name}'
os.makedirs(base, exist_ok=True)
script = f'{base}/{job}.sh'
assert not os.path.exists(script), script
ids = []
for line in open(runs):
    rid, _, args = line.strip().partition(' ')
    if not rid or rid.startswith('#') or not re.fullmatch(rx, rid): continue
    d = f'{base}/{rid}'
    os.makedirs(d)  # fails if the run exists already
    open(d + '/args.txt', 'w').write(args + f' intfile={rid} flowfile={rid}.flow\n')
    ids.append(rid)
assert ids
open(script, 'w').write(f'''#!/bin/bash
# set {name}, {len(ids)} runs, {par} at a time with {thr} threads, build {build} (tools/gen_shared.py)
export OMP_NUM_THREADS={thr} OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G
B={B}
grep -q "EHF = -104.7160805" {W}/builds/{build}/CHECK && grep -q "Core Energy = -142.649636" {W}/builds/{build}/CHECK || {{ echo "build check failed"; exit 1; }}
one() {{
  cd {base}/$1 || return
  [ "$(cat rc 2>/dev/null)" = 0 ] && return
  f=$(tr ' ' '\\n' < args.txt | sed -n 's/^NAT_density_file=//p')
  if [ -n "$f" ] && {{ [ "$(cat $(dirname $f)/rc 2>/dev/null)" != 0 ] || [ ! -s "$f" ]; }}; then echo "$1: density not finished: $f"; return 1; fi
  echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID" > run.info
  /usr/bin/time -v -o time.txt $B $(cat args.txt) > out.txt 2>&1; echo $? > rc
  echo "end $(date -u +%FT%TZ)" >> run.info
}}
export -f one; export B
printf '%s\\n' {' '.join(ids)} | xargs -P {par} -I{{}} bash -c 'one {{}}'
''')
print(script, len(ids), ids)

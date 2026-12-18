#!/usr/bin/env python3
"""Write run directories and a shared-queue job script for set t4 (same files per run as nat.py bundle)."""
import os
W = '/pscratch/sd/h/heinzm/nat-study'
B = W + '/builds/a2e0edd/libsci-zen3/imsrg++'
base = W + '/runs/Q2/t4'
assert os.path.isfile(B) and not os.path.exists(base + '/job_shared.sh')
here = os.path.dirname(os.path.abspath(__file__))
out = ['#!/bin/bash', '# set t4, shared queue, 10 runs, 4 at a time with 4 threads each (tools/gen_t4_shared.py)',
       'export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false']
k = 0
for line in open(here + '/../runsets/t4.runs'):
    rid, _, args = line.strip().partition(' ')
    if not rid or rid.startswith('#'): continue
    d = f'{base}/{rid}'; os.makedirs(d, exist_ok=True)
    args += f' intfile={rid} flowfile={rid}.flow'
    open(d + '/args.txt', 'w').write(args + '\n')
    out.append(f'( cd {d} && echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID" > run.info && '
               f'timeout 420 /usr/bin/time -v -o time.txt {B} {args} > out.txt 2>&1; echo $? > rc; '
               'echo "end $(date -u +%FT%TZ)" >> run.info ) &')
    k += 1
    if k % 4 == 0: out.append('wait')
out.append('wait')
open(base + '/job_shared.sh', 'w').write('\n'.join(out) + '\n')
print(k, 'runs')

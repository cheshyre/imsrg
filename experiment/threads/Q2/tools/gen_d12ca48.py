#!/usr/bin/env python3
"""Run directory and job script for the 48Ca EM1.8/2.0 B0 density at emax 12 (GPU build, 2 GPU slots for the memory:
one slot has 57472 MB, the run needs about 58560 MB)."""
import os
W = '/pscratch/sd/h/heinzm/nat-study'
SRC = W + '/runs/Q1/d10/Ca48_EM1820_B0_ebig10_edens10/args.txt'
B = '/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++'
rid = 'Ca48_EM1820_B0_ebig12_edens12'
base = W + '/runs/Q2/d12ca48'; d = f'{base}/{rid}'
assert os.path.isfile(B) and not os.path.exists(d)
k = [t for t in open(SRC).read().split() if not t.startswith(('emax=', 'intfile=', 'flowfile='))]
assert 'reference=Ca48' in k and 'basis=HF' in k and 'compute_obdm=true' in k
args = ' '.join(k + ['emax=12', f'intfile={rid}', f'flowfile={rid}.flow'])
os.makedirs(d); open(d + '/args.txt', 'w').write(args + '\n')
open(base + '/job.inner.sh', 'w').write(f'''#!/bin/bash
cd {d} || exit 1
echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID" > run.info
OMP_STACKSIZE=1G OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 86280 /usr/bin/time -v -o time.txt {B} {args} > out.txt 2>&1
echo $? > rc
echo "end $(date -u +%FT%TZ)" >> run.info
''')
open(base + '/job.sh', 'w').write(f'#!/bin/bash\nsrun -n1 -c64 --gpus=2 bash {base}/job.inner.sh\n')
print(args)

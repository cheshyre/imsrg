#!/usr/bin/env python3
"""Cycle 13: check 2 in 48Ca (N != Z): real4 settings, e3max_imsrg 9, build c63d4c3; n(1-n) 1e-5 storage / projection and no cut."""
import os
R='/pscratch/sd/h/heinzm/nat-study/runs/D2/ca48/'; B='/pscratch/sd/h/heinzm/nat-study/builds/c63d4c3/libsci-zen3/imsrg++'
L=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/real4-runs.txt')
base={l.split(None,1)[0]:l.split(None,1)[1].split() for l in open(L) if l.strip() and l[0]!='#'}
def sub(a,**k): return [t for t in a if t.split('=')[0] not in k]+['%s=%s'%x for x in k.items()]
nuc=dict(A=48,reference='Ca48',valence_space='Ca48',e3max_imsrg=9)
runs={'s-c-occ':sub(base['s-r-occA'],**nuc),'j-c-occ':sub(base['s-r-occA'],threebody_projection='true',**nuc),'c-none':sub(base['r-none'],**nuc)}
for n,a in runs.items():
    p=R+n; os.makedirs(p+'/scr',exist_ok=True)
    a=['scratch='+p+'/scr' if t=='scratch=AUTO' else t for t in a]+['intfile='+n,'flowfile='+n+'.flow']
    assert 'scratch='+p+'/scr' in a
    open(p+'/args.txt','w').write(' '.join(a)+'\n')
    open(R+n+'.sh','w').write('''#!/bin/bash
export OMP_PLACES=cores OMP_PROC_BIND=close
cd %s && echo "start $(date -u +%%FT%%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info
OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 timeout 5100 /usr/bin/time -v -o time.txt %s %s > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%%FT%%TZ)" >> run.info
'''%(p,B,' '.join(a)))

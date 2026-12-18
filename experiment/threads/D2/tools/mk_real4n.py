#!/usr/bin/env python3
"""Cycle 12: write run dirs and shared scripts for real4/j-r-dE4, real4n (native vs list, EM1.8/2.0) and memomega (Omega kept in memory)."""
import os
R='/pscratch/sd/h/heinzm/nat-study/runs/D2/'; B='/pscratch/sd/h/heinzm/nat-study/builds/97a9ca8/libsci-zen3/imsrg++'
L='/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/data/'
base={}
for l in open(L+'real4-runs.txt'):
    if l.startswith('#'): continue
    n,a=l.split(None,1); base[n]=a.split()
def sub(a,**k):
    o=[t for t in a if t.split('=')[0] not in k]
    return o+['%s=%s'%(x,y) for x,y in k.items() if y is not None]
none=base['r-none']; w=dict(threebody_cut_write='kept.txt')
proj=lambda f: sub(none,threebody_cut='file',threebody_cut_file=L+'lists/'+f,threebody_projection='true',**w)
mem=sub(open(R+'fix9s/f-e3-none/args.txt').read().split(),scratch=None,intfile=None,flowfile=None)
jobs={'real4/dE4j.sh':[('real4/j-r-dE4',sub(base['s-r-dE4'],threebody_projection='true'))],
 'real4n/b2.sh':[('real4n/n-r-b2',sub(none,emax_3body_imsrg=2,e3max_imsrg=6)),('real4n/j-r-b2',proj('e4_b2.txt'))],
 'real4n/E6.sh':[('real4n/n-r-E6',sub(none,e3max_imsrg=6)),('real4n/j-r-E6',proj('e3_E6.txt'))],
 'memomega/mem.sh':[('memomega/m-e3-none',mem)]}
for s,rs in jobs.items():
    os.makedirs(os.path.dirname(R+s),exist_ok=True)
    with open(R+s,'w') as f:
        f.write('#!/bin/bash\nexport OMP_PLACES=cores OMP_PROC_BIND=close\n')
        for d,a in rs:
            n=os.path.basename(d); p=R+d; os.makedirs(p+'/scr',exist_ok=True)
            a=['scratch='+p+'/scr' if t=='scratch=AUTO' else t for t in a]+['intfile='+n,'flowfile='+n+'.flow']
            open(p+'/args.txt','w').write(' '.join(a)+'\n')
            f.write('[ "$(cat %s/rc 2>/dev/null)" = 0 ] || ( cd %s && echo "start $(date -u +%%FT%%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info && OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 timeout 2640 /usr/bin/time -v -o time.txt %s %s > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%%FT%%TZ)" >> run.info )\n'%(p,p,B,' '.join(a)))

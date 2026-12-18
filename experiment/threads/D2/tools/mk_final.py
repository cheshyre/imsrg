#!/usr/bin/env python3
"""Cycle 16 run sets.
close (c63d4c3): s/j pairs for a stronger 48Ca list (n(1-n) 5e-5, 34% of the elements) and for frozen orbitals (n(1-n) 1e-5, 16O).
final (43f9269, merged build): repeats of finished or queued c63d4c3 runs; every flow digit must be equal (tools/flowdiff.py)."""
import os
W='/pscratch/sd/h/heinzm/nat-study/'; R=W+'runs/D2/'
def rd(p):
    return [t for t in open(R+p+'/args.txt').read().split() if t.split('=')[0] not in ('scratch','intfile','flowfile')]
def sub(a,**k): return [t for t in a if t.split('=')[0] not in k]+['%s=%s'%x for x in k.items()]
ca=sub(rd('ca48/s-c-occ'),threebody_cut_eps='5e-5'); fn=sub(rd('prodreg/g-s-occ'),NAT_frozen='true')
P=dict(threebody_projection='true')
sets={('close','c63d4c3'):{'s-c-occ5':ca,'j-c-occ5':sub(ca,**P),'s-o-fno':fn,'j-o-fno':sub(fn,**P)},
      ('final','43f9269'):{'f-none':rd('prodreg/g-none'),'f-s-occ':rd('prodreg/g-s-occ'),'f-s-occ-B2':rd('prodreg/g-s-occ-B2'),
                           'f-s-occ-read':rd('prodreg/g-s-occ-read'),'f-s-fno':fn,'f-s-ca48':ca}}
jobs={'close':[['s-c-occ5'],['j-c-occ5'],['s-o-fno','j-o-fno']],
      'final':[['f-none','f-s-occ','f-s-occ-B2'],['f-s-occ-read','f-s-fno','f-s-ca48']]}
for (s,b),runs in sets.items():
    B=W+'builds/%s/libsci-zen3/imsrg++'%b
    for n,a in runs.items():
        p=R+s+'/'+n; assert not os.path.exists(p+'/out.txt'); os.makedirs(p+'/scr',exist_ok=True)
        open(p+'/args.txt','w').write(' '.join(a+['scratch='+p+'/scr','intfile='+n,'flowfile='+n+'.flow'])+'\n')
    for k,j in enumerate(jobs[s]):
        with open(R+s+'/job_%02d.sh'%k,'w') as f:
            f.write('#!/bin/bash\nexport OMP_PLACES=cores OMP_PROC_BIND=close OMP_STACKSIZE=1G\n')
            for n in j:
                p=R+s+'/'+n
                f.write('[ "$(cat %s/rc 2>/dev/null)" = 0 ] || ( cd %s && echo "start $(date -u +%%FT%%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info && OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 timeout %d /usr/bin/time -v -o time.txt %s $(cat args.txt) > out.txt 2>&1; echo $? > rc; echo "end $(date -u +%%FT%%TZ)" >> run.info )\n'%(p,p,5100 if 'occ5' in n or 'ca48' in n else 1500,B))
        print(R+s+'/job_%02d.sh'%k,j)

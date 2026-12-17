#!/usr/bin/env python3
"""Compare two *_OBDM.dat files. usage: cmp_obdm.py A B. key=(i,j), value=gamma (last column)."""
import sys
def rd(f):
    d={}
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        t=l.split(); d[(int(t[0]),int(t[1]))]=float(t[-1])
    return d
a,b=rd(sys.argv[1]),rd(sys.argv[2])
keys=sorted(set(a)&set(b))
mx=max(abs(a[k]-b[k]) for k in keys)
dg=[abs(a[k]-b[k]) for k in keys if k[0]==k[1]]
flips=sum(1 for k in keys if k[0]!=k[1] and abs(a[k])>1e-6 and abs(b[k])>1e-6 and a[k]*b[k]<0)
print(f"common={len(keys)} onlyA={len(set(a)-set(b))} onlyB={len(set(b)-set(a))} maxdiff={mx:.3e} maxdiag={max(dg) if dg else float('nan'):.3e} signflips={flips}")

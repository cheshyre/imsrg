#!/usr/bin/env python3
"""normalise_obdm.py infile outfile A : scale gamma (column 8) by A/trace."""
import sys
src, dst, A = sys.argv[1], sys.argv[2], float(sys.argv[3])
lines = open(src).read().splitlines()
def data(l): return l.strip() and not l.startswith('#')
tr = sum(float(l.split()[7])*(int(l.split()[3])+1) for l in lines if data(l) and l.split()[0]==l.split()[1])
f = A/tr
out = [f"# Normalised from {src} by factor A/trace = {f!r} (trace {tr!r}, A {A:g})"]
for l in lines:
    if data(l):
        p = l.split(); p[7] = f"{float(p[7])*f:.15e}"; out.append(" ".join(p))
    else: out.append(l)
open(dst,'w').write("\n".join(out)+"\n")
print(src, "trace", tr, "factor", f)

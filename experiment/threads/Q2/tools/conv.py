#!/usr/bin/env python3
"""Last flow line of every run with rc 0 in the given sets. Usage: conv.py <set> ...  (sets below runs/, e.g. Q2/ns10)
Columns: run, last s, E, |eta1|, |eta2|, max |Omega2| over the flow, number of flow steps, build, flag if |eta| > 1e-5."""
import glob, os, re, sys
R = "/pscratch/sd/h/heinzm/nat-study/runs/"; bad = n = 0
for s in sys.argv[1:]:
    for d in sorted(glob.glob(R + s + "/*/")):
        if not os.path.isfile(d + "rc") or open(d + "rc").read().strip() != "0": continue
        L = [l.split() for l in open(d + "out.txt", errors="replace") if re.match(r"^ +\d+ +\d+\.\d{5} +-?\d+\.\d{9} ", l)]
        n += 1
        if not L: print("NOFLOW", d); bad += 1; continue
        l = L[-1]; e = (float(l[8]), float(l[9])); f = "" if max(e) < 1e-5 else "NOTCONV"; bad += bool(f)
        info = open(d + "run.info").read() if os.path.isfile(d + "run.info") else ""
        b = re.search(r"(?:build|binary|exe)\S*[=: ]+(\S+)", info)
        print(f"{s}/{os.path.basename(d[:-1]):42s} s={l[1]} E={l[2]} eta1={e[0]:.1e} eta2={e[1]:.1e} Om2max={max(float(x[6]) for x in L):.3f} n={len(L)} {b.group(1)[-40:] if b else ''} {f}")
print(n, "runs,", bad, "flagged")

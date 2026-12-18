#!/usr/bin/env python3
"""Split B1/B2/B3 differences at e_big 14 into the part present at e_big = e_small (same space) and the rest.
Usage: trunc_split.py > data/trunc_split.md . E = "Core Energy" from out.txt of rc 0 runs; hw 16."""
import os, re
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q4/"
def E(sets, name):
    for s in sets:
        d = f"{R}{s}/{name}"
        if os.path.isfile(d + "/rc") and open(d + "/rc").read().strip() == "0":
            m = re.findall(r"Core Energy\s*=\s*(-?\d+\.\d+)", open(d + "/out.txt", errors="replace").read())
            if m: return float(m[-1])
S14 = ("h1nat", "h4", "intnat", "b3h2", "ca40h")
def k(x): return "-" if x is None else f"{1e3*x:+.1f}"
def sub(a, b): return None if a is None or b is None else a - b
print("| case | es | B2-B1 same space [keV] | B2-B1 eb14 | rest | B3-B2 same space | B3-B2 eb14 | rest | E(eb14) - E(same space) B1 / B2 / B3 |")
print("|" + "---|" * 9)
for i, n, e in [("em1820","o16",6),("em1820","o16",8),("em1820","ca40",8),("em1820","ca48",8),("dn2lo394","o16",8),
                ("dn2lo394","ca40",8),("nnlosat","o16",6),("nnlosat","o16",8),("nnlosat","ca40",8)]:
    a = [E(("same8",), f"{i}_{n}_B{b}_eb{e}_es{e}") for b in (1,2,3)]
    c = [E(S14, f"{i}_{n}_B{b}_eb14_es{e}") for b in (1,2,3)]
    d1, D1, d3, D3 = sub(a[1],a[0]), sub(c[1],c[0]), sub(a[2],a[1]), sub(c[2],c[1])
    print(f"| {i} {n} | {e} | {k(d1)} | {k(D1)} | {k(sub(D1,d1))} | {k(d3)} | {k(D3)} | {k(sub(D3,d3))} | " + " / ".join(k(sub(y,x)) for x,y in zip(a,c)) + " |")

#!/usr/bin/env python3
"""Phase check of an IMSRG(2) density against the MP2 density written with the HO->HF transform. usage: phase.py IMSRG.dat MP2.dat
Per block: best orbital sign pattern (relative to the first orbital) that aligns the IMSRG with the MP2 matrix; prints blocks in which it is not all +."""
import sys, itertools
def rd(f): return {(int(t[0]), int(t[1])): float(t[-1]) for t in (l.split() for l in open(f)) if t and t[0][0] != "#"}
a, b = rd(sys.argv[1]), rd(sys.argv[2])
bl = {}
for l in open(sys.argv[1]):
    if l[0] != '#' and l.strip():
        t = l.split(); bl.setdefault(tuple(t[2:5]), set()).update((int(t[0]), int(t[1])))
bad = tot = fl = 0; mind = 9
for q, s in sorted(bl.items()):
    s = sorted(s); ks = [(i, j) for i in s for j in s if i < j and (i, j) in a and (i, j) in b]
    if not ks: continue
    tot += 1; res = []
    for p in itertools.product((1, -1), repeat=len(s) - 1):
        d = dict(zip(s, (1,) + p)); res.append((sum(d[i] * d[j] * a[i, j] * b[i, j] for i, j in ks), p))
    res.sort(reverse=True); n = sum(a[k] * a[k] for k in ks) ** .5 * sum(b[k] * b[k] for k in ks) ** .5
    ident = sum(a[k] * b[k] for k in ks) / n if n else 0; mind = min(mind, ident)
    fl += sum(a[k] * b[k] < 0 and min(abs(a[k]), abs(b[k])) > 1e-4 for k in ks)
    if -1 in res[0][1]: bad += 1; print("block", q, "best pattern", res[0][1], "overlap best %.4f identity %.4f" % (res[0][0] / n, ident))
print(f"blocks={tot} not_identity={bad} lowest identity overlap={mind:.4f} sign differences above 1e-4: {fl}")

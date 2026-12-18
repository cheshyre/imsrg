#!/usr/bin/env python3
"""Compare the first 12 columns of all flow rows of out.txt. Usage: flowdiff.py <runA> <runB> [<runA> <runB> ...]"""
import sys
def rows(p):
    o = []
    for l in open(p + '/out.txt', errors='replace'):
        t = l.split()
        if len(t) >= 12 and t[0].isdigit():
            try: [float(x) for x in t[1:11]]
            except ValueError: continue
            o.append(t[:12])
    return o
v = sys.argv[1:]
for a, b in zip(v[::2], v[1::2]):
    x, y = rows(a), rows(b)
    d = [(i, p, q) for i, (p, q) in enumerate(zip(x, y)) if p != q]
    print(a, b, 'rows', len(x), len(y), 'differing', len(d), 'first', d[:1], 'last', x[-1:] )

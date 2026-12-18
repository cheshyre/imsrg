#!/usr/bin/env python3
"""Storage against eps, from the 'NAT Single particle energies' table of out.txt and count3b.
Usage: pick_eps_out.py <out.txt> <emax_imsrg> <emax_3body_imsrg> <e3max_imsrg>"""
import itertools, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count3b
f, em, e3b, e3m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
o = []
for l in open(f):
    t = l.split()
    if len(t) > 8 and t[0][-1] == ':' and t[0][:-1].isdigit() and t[8] == '|':
        e = 2*int(t[1]) + int(t[2])
        if e <= e3b: o.append((int(t[0][:-1]), e, abs(float(t[7])), float(t[6]) > 0.5))
T = [c for c in itertools.combinations_with_replacement(o, 3) if sum(x[1] for x in c) <= e3m]
def prod(c, g):
    v = 1.0
    for x in c: v *= g(x)
    return v
M = {'occnat': lambda x: x[2]*(1-x[2]), 'thesis': lambda x: 1-x[2] if x[3] else x[2]}
print('orbits', len(o), 'triples', len(T))
for nm, g in M.items():
    for eps in (1e-5, 2e-5, 3e-5, 4e-5, 5e-5, 7e-5, 1e-4):
        k = [c for c in T if prod(c, g) >= eps]
        with tempfile.NamedTemporaryFile('w', suffix='.txt') as p:
            p.write(''.join('%d %d %d\n' % tuple(x[0] for x in c) for c in k)); p.flush()
            print(nm, eps, len(k), count3b.count(em, e3b, e3m, triples_in=p.name)[0])

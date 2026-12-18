#!/usr/bin/env python3
"""Predicted three-body elements kept by the n(1-n) ("occnat") cut, from the occNAT table printed in out.txt of a finished run.
Uses count() of D2's count3b.py (read-only import). usage: cutcount.py E3B E3MAX EPS[,EPS..] OUT.txt [OUT.txt ..]   (CSV to stdout)"""
import sys, re, tempfile, os
sys.dont_write_bytecode = True
sys.path.insert(0, '/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tools')
import count3b as c
e3b, e3m = int(sys.argv[1]), int(sys.argv[2])
orbs = c.orbits(e3b)
R = re.compile(r'^\s*(\d+):\s+(\d+)\s+(\d+)\s+(\d+)\s+(-?\d)\s+\S+\s+\S+\s+(\S+)\s+\|')
print('run,emax3b,e3max,eps,triples,elements,elements_nocut,fraction,n_negative_occ')
for f in sys.argv[4:]:
    occ = {}
    for l in open(f):
        m = R.match(l)
        if m:
            occ[tuple(int(x) for x in m.groups()[1:5])] = float(m.group(6))
    with tempfile.NamedTemporaryFile('w', delete=False) as t:
        for o in orbs:
            t.write('%d %.9f\n' % (o['idx'], occ[(o['n'], o['l'], o['j2'], o['tz2'])]))   # KeyError = table incomplete
    for eps in sys.argv[3].split(','):
        cut, full, nt = c.count(e3b, e3b, e3m, 'occnat', float(eps), t.name)
        print('%s,%d,%d,%s,%d,%d,%d,%.4f,%d' % (os.path.basename(os.path.dirname(f)), e3b, e3m, eps, nt, cut[2], full[2], cut[2] / full[2], sum(v < 0 for v in occ.values())))
        sys.stdout.flush()
    os.unlink(t.name)

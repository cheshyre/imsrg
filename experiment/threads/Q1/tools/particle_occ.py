#!/usr/bin/env python3
"""16O particle occupation and hole depletion per isospin from an occ_table.py CSV.
usage: particle_occ.py occ.csv   (holes: largest eigenvalue of s1/2, p3/2, p1/2)"""
import csv, sys, collections
H = {(0, 1): 's1/2', (1, 3): 'p3/2', (1, 1): 'p1/2'}
d = collections.defaultdict(lambda: collections.defaultdict(list))
for r in csv.DictReader(open(sys.argv[1])):
    d[r['run'], int(r['tz2'])][int(r['l']), int(r['j2'])].append(float(r['occ']))
print('run,tz2,particle_occ,particle_occ_without_spj_blocks,total,dep_s1/2,dep_p3/2,dep_p1/2')
for (run, tz), b in sorted(d.items()):
    tot = sum((j + 1) * sum(o) for (l, j), o in b.items())
    hole = sum((j + 1) * max(b[l, j]) for l, j in H)
    rest = sum((j + 1) * sum(o) for (l, j), o in b.items() if (l, j) not in H)
    print(run, tz, '%.4f' % (tot - hole), '%.4f' % rest, '%.6f' % tot,
          *['%.4f' % (1 - max(b[k])) for k in H], sep=',')

#!/usr/bin/env python3
"""Bases side by side, from data/collected.csv (run trunc.py first). Writes data/ratios.md. Density-only pairs: B4/B1 (pure), B5/B2 (hybrid), BF/B3 (frozen).
T(e): truncation error within the basis, X(e_small) - X(e_small = e_big). S(a->b): step X(a) - X(b). err(e): X - X(B0, e_big). O: X(e_small = e_big) - X(B0, e_big).
Energies in keV, charge radii in 1e-4 fm. B1, B2, B3 use the MP2 density of the e_big space; B4, B5, BF a density at e_dens."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)) + '/../data/'
BS = ('B1', 'B4', 'B2', 'B5', 'B3', 'BF'); IM = ('B4', 'B5', 'BF')
E = {}
for r in csv.DictReader(open(H + 'collected.csv')):
    if r['rc'] != '0' or not r['E_imsrg2'] or r['dens_ok'] == '0': continue
    E.setdefault((r['interaction'], r['nucleus'], '%g' % float(r['hw']), r['ns'], int(r['e_big']), int(r['e_dens'] or 0), r['basis'], int(r['e_small'])), (float(r['E_imsrg2']), float(r['Rch'])))
out = ['# Bases side by side', '', __doc__.strip(), '', '| int | nuc | hw | ns | e_big | e_dens | X | quantity | B1 | B4 | B2 | B5 | B3 | BF | B4/B1 | B5/B2 | BF/B3 | B5/B1 |', '|' + '---|' * 18]
for c in sorted({k[:6] for k in E if k[5] and k[6] in IM}):
    i, n, hw, ns, eb, ed = c
    g = lambda b, es: E.get((i, n, hw, ns, eb, ed if b in IM else 0, b, es))
    b0 = E.get((i, n, hw, ns, eb, 0, 'B0', eb))
    Q = []
    for es in (4, 6, 8, 10, 12):
        if es < eb: Q.append((f'T({es})', lambda b, es=es: (g(b, es), g(b, eb))))
        if es == eb: Q.append(('O', lambda b, es=es: (g(b, es), b0)))
        if es < eb: Q.append((f'err({es})', lambda b, es=es: (g(b, es), b0)))
        if es + 2 <= eb: Q.append((f'S({es}->{es+2})', lambda b, es=es: (g(b, es), g(b, es + 2))))
    for x, u in ((0, 1e3), (1, 1e4)):
        for q, f in Q:
            v = {b: (None if None in f(b) else u * (f(b)[0][x] - f(b)[1][x])) for b in BS}
            if all(v[b] is None for b in IM): continue
            ra = lambda a, b: '' if v[a] is None or v[b] is None or abs(v[b]) < 1e-9 else '%.3f' % (v[a] / v[b])
            out.append('| ' + ' | '.join(map(str, [i, n, hw, ns, eb, ed, 'ER'[x], q] + ['' if v[b] is None else '%.1f' % v[b] for b in BS] + [ra('B4', 'B1'), ra('B5', 'B2'), ra('BF', 'B3'), ra('B5', 'B1')])) + ' |')
open(H + 'ratios.md', 'w').write('\n'.join(out) + '\n')

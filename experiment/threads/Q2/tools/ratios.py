#!/usr/bin/env python3
"""Ratios B4/B1 and B5/B2 (density only), B5/B1, from data/collected.csv. Writes data/ratios.md. Needs trunc.py first.
T: truncation error within the basis, E(e_small) - E(e_small = e_big). S: step E(e_small) - E(next e_small). err: E - E(B0, e_big). In keV; ratio of radii not given, differences in fm are in trunc.md."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)) + '/../data/'
E = {}
for r in csv.DictReader(open(H + 'collected.csv')):
    if r['rc'] != '0' or not r['E_imsrg2'] or r['dens_ok'] == '0': continue
    E.setdefault((r['interaction'], r['nucleus'], '%g' % float(r['hw']), r['ns'], int(r['e_big']), int(r['e_dens'] or 0), r['basis'], int(r['e_small'])), (float(r['E_imsrg2']), float(r['Rch'])))
out = ['# Ratios between bases', '', __doc__.strip(), '', '| int | nuc | hw | ns | e_big | e_dens | quantity | B1 | B2 | B4 | B5 | B4/B1 | B5/B2 | B5/B1 |', '|' + '---|' * 14]
for c in sorted({k[:6] for k in E if k[5] and k[6] in ('B4', 'B5')}):
    i, n, hw, ns, eb, ed = c
    g = lambda b, es: E.get((i, n, hw, ns, eb, ed if b in ('B4', 'B5') else 0, b, es))
    b0 = E.get((i, n, hw, ns, eb, 0, 'B0', eb))
    Q = []
    for es in (4, 6, 8, 10, 12):
        if es < eb: Q.append((f'T({es})', lambda b, es=es: (g(b, es), g(b, eb))))
        if es == eb: Q.append(('O', lambda b, es=es: (g(b, es), b0)))
        if es < eb: Q.append((f'err({es})', lambda b, es=es: (g(b, es), b0)))
        if es + 2 < eb: Q.append((f'S({es}->{es+2})', lambda b, es=es: (g(b, es), g(b, es + 2))))
    for q, f in Q:
        v = {b: (None if None in f(b) else 1e3 * (f(b)[0][0] - f(b)[1][0])) for b in ('B1', 'B2', 'B4', 'B5')}
        if v['B4'] is None and v['B5'] is None: continue
        ra = lambda a, b: '' if v[a] is None or v[b] is None else '%.3f' % (v[a] / v[b])
        out.append('| ' + ' | '.join(map(str, [i, n, hw, ns, eb, ed, q] + ['' if v[b] is None else '%.1f' % v[b] for b in v] + [ra('B4', 'B1'), ra('B5', 'B2'), ra('B5', 'B1')])) + ' |')
open(H + 'ratios.md', 'w').write('\n'.join(out) + '\n')

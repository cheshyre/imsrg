#!/usr/bin/env python3
"""Cycle 12 tables: es 6/8/10 convergence (B1/B2/B3, e_big 14, hw 16), stack repeats, signed ordering.
Usage: python3 tools/hard10.py > data/hard10.md   (reads data/level1.csv)"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
R = [r for r in csv.DictReader(open(H + '/../data/level1.csv')) if r['rc'] == '0' and r['converged'] == '1' and r['E_IMSRG']]
D = {}
for r in R: D.setdefault(r['run_id'], r)
NZ = {'o16': 1.0, 'ca40': 1.0, 'ca48': 28 / 20}
E = lambda r: float(r['E_IMSRG'])
rp = lambda r: math.sqrt(float(r['Rp2']))
def rch(r, n): return math.sqrt(float(r['Rp2']) + 0.7071 - 0.1155 * NZ[n] + 0.033)
k = lambda x: '%+.1f' % (1000 * x)
CASES = [('em1820', 'o16'), ('em1820', 'ca40'), ('em1820', 'ca48'), ('dn2lo394', 'o16'), ('nnlosat', 'o16')]
print('# es 6/8/10 at e_big 14, hw 16 (keV unless given)\n')
print('| Case | es | E(B1) [MeV] | E(B2) | E(B3) | B2-B1 | B3-B1 | B3-B2 | R_ch B1/B2/B3 [fm] |\n|---|---|---|---|---|---|---|---|---|')
for i, n in CASES:
    for es in (6, 8, 10):
        b = [D.get(f'{i}_{n}_B{x}_eb14_es{es}') for x in (1, 2, 3)]
        if None in b: print('| missing', i, n, es, '|'); continue
        e = [E(x) for x in b]
        print(f"| {n} {i} | {es} | " + ' | '.join('%.6f' % x for x in e) + f" | {k(e[1]-e[0])} | {k(e[2]-e[0])} | {k(e[2]-e[1])} | " + ' / '.join('%.4f' % rch(x, n) for x in b) + ' |')
print('\n## Change with e_small, each basis against itself\n\n| Case | basis | es 6->8 | es 8->10 | dR_ch 6->8 [fm] | dR_ch 8->10 [fm] |\n|---|---|---|---|---|---|')
for i, n in CASES:
    for x in (1, 2, 3):
        b = [D.get(f'{i}_{n}_B{x}_eb14_es{es}') for es in (6, 8, 10)]
        if None in b: continue
        print(f"| {n} {i} | B{x} | {k(E(b[1])-E(b[0]))} | {k(E(b[2])-E(b[1]))} | {rch(b[1],n)-rch(b[0],n):+.4f} | {rch(b[2],n)-rch(b[1],n):+.4f} |")
print('\n## Repeats with OMP_STACKSIZE=1G (set hard10, build e0f6d48) minus old run\n\n| Run | dE [eV] | dRp2 | dRn2 | d steps |\n|---|---|---|---|---|')
for n in ('o16', 'ca40', 'ca48'):
    a, b = D[f'em1820_{n}_B2_eb14_es10_stk'], D[f'em1820_{n}_B2_eb14_es10']
    print(f"| {n} | {1e6*(E(a)-E(b)):+.1f} | {float(a['Rp2'])-float(b['Rp2']):+.6f} | {float(a['Rn2'])-float(b['Rn2']):+.6f} | {int(a['n_steps'])-int(b['n_steps'])} |")
print('\n## Signed minus absolute occupation ordering (h5sgn, build 68e15ec)\n\n| Run | E abs [MeV] | E signed [MeV] | dE [keV] | dE_MP2 [keV] | dR_ch [fm] |\n|---|---|---|---|---|---|')
for s in sorted(D):
    if s.endswith('_ordoccsgn'):
        a, b = D[s], D.get(s[:-10])
        if b: print(f"| {s[:-10]} | {E(b):.6f} | {E(a):.6f} | {k(E(a)-E(b))} | {k(float(a['E_MP2'])-float(b['E_MP2']))} | {rch(a,'o16')-rch(b,'o16'):+.4f} |")

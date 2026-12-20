#!/usr/bin/env python3
"""Cycle 14 tables: large-space references, es convergence incl. es 12, e_big 16, hw spread at es 10, B4/B5.
Usage: python3 tools/cycle14.py > data/cycle14.md   (reads data/level1.csv)"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
ALL = list(csv.DictReader(open(H + '/../data/level1.csv')))
D = {}
for r in ALL:
    if r['rc'] == '0' and r['converged'] == '1' and r['E_IMSRG']: D.setdefault(r['run_id'], r)
NZ = {'o16': 1.0, 'ca40': 1.0, 'ca48': 1.4}
E = lambda r: float(r['E_IMSRG'])
def rch(r, n): return math.sqrt(float(r['Rp2']) + 0.7071 - 0.1155 * NZ[n] + 0.033)
def k(a, b): return '-' if a is None or b is None else '%+.1f' % (1000 * (E(a) - E(b)))
def dr(a, b, n): return '-' if a is None or b is None else '%+.4f' % (rch(a, n) - rch(b, n))
CASES = [('em1820', 'o16'), ('em1820', 'ca40'), ('em1820', 'ca48'), ('dn2lo394', 'o16'), ('dn2lo394', 'ca40'), ('nnlosat', 'o16'), ('nnlosat', 'ca40')]
print('# Cycle 14 tables (hw 16, energies E_IMSRG(2) differences in keV)\n\n## HF references\n\n| case | e10 [MeV] | e12 | e14 | e12-e10 | e14-e12 | R_ch e12 / e14 | dR 12->14 |\n|' + '---|' * 8)
for i, n in CASES:
    z = {e: D.get(f'{i}_{n}_B0_e{e}') for e in (10, 12, 14)}
    f = lambda r: '-' if r is None else '%.6f' % E(r)
    g = lambda r: '-' if r is None else '%.4f' % rch(r, n)
    print(f"| {i} {n} | {f(z[10])} | {f(z[12])} | {f(z[14])} | {k(z[12],z[10])} | {k(z[14],z[12])} | {g(z[12])} / {g(z[14])} | {dr(z[14],z[12],n)} |")
print('\n## e_big 14: each basis against HF e14 and against itself\n\n| case | es | E-E(HF e14) B0 / B1 / B2 / B3 | step from es-2: B1 / B2 / B3 | B2-B1 | B3-B2 | dR_ch to HF e14 B1 / B2 / B3 [fm] |\n|' + '---|' * 7)
for i, n in CASES:
    z = D.get(f'{i}_{n}_B0_e14')
    p = [None] * 3
    for es in (6, 8, 10, 12):
        b = [D.get(f'{i}_{n}_B{x}_eb14_es{es}') for x in (1, 2, 3)]
        h = D.get(f'{i}_{n}_B0_e{es}')
        print(f"| {i} {n} | {es} | " + ' / '.join(k(x, z) for x in [h] + b) + ' | ' + ' / '.join(k(x, y) for x, y in zip(b, p)) + f" | {k(b[1],b[0])} | {k(b[2],b[1])} | " + ' / '.join(dr(x, z, n) for x in b) + ' |')
        p = b
print('\n## Same e_small = e_big = 12: B2-B1, B3-B2 and the part that truncation adds (eb14 es12 minus 12 -> 12)\n\n| case | B2-B1 12->12 | B2-B1 14->12 | B2-B1 14->10 | B3-B2 12->12 | 14->12 |\n|' + '---|' * 6)
for i, n in CASES:
    g = lambda x, eb, es: D.get(f'{i}_{n}_{x}_eb{eb}_es{es}')
    print(f"| {i} {n} | {k(g('B2',12,12),g('B1',12,12))} | {k(g('B2',14,12),g('B1',14,12))} | {k(g('B2',14,10),g('B1',14,10))} | {k(g('B3',12,12),g('B2',12,12))} | {k(g('B3',14,12),g('B2',14,12))} |")
print('\n## e_big 14 -> 16\n\n| case | es | basis | dE | dR_ch [fm] |\n|' + '---|' * 5)
for i, n in CASES:
    for es in (8, 10, 12):
        for x in ('B1', 'B2', 'B3'):
            a, b = D.get(f'{i}_{n}_{x}_eb16_es{es}'), D.get(f'{i}_{n}_{x}_eb14_es{es}')
            if a and b: print(f"| {i} {n} | {es} | {x} | {k(a,b)} | {dr(a,b,n)} |")
print('\n## B4/B5 at e_big 14, density space e10 (set b45)\n\n| case | es | B4-B1 | B5h-B2 | B5f-B3 | B1d-B1 | B2d-B2 | B3d-B3 | B4-B1d | B5h-B2d | B5f-B3d | B5h-B4 | B5f-B5h | error to HF e14 B4 / B5h / B5f |\n|' + '---|' * 14)
for i, n in CASES:
    z = D.get(f'{i}_{n}_B0_e14')
    for es in (6, 8):
        d = {x: D.get(f'{i}_{n}_{x}_d10_eb14_es{es}') for x in ('B4', 'B5h', 'B5f', 'B1d', 'B2d', 'B3d')}
        b = {x: D.get(f'{i}_{n}_{x}_eb14_es{es}') for x in ('B1', 'B2', 'B3')}
        if not d['B4']: print(f'| {i} {n} | {es} | none |'); continue
        print(f"| {i} {n} | {es} | " + ' | '.join([k(d['B4'],b['B1']), k(d['B5h'],b['B2']), k(d['B5f'],b['B3']), k(d['B1d'],b['B1']), k(d['B2d'],b['B2']), k(d['B3d'],b['B3']), k(d['B4'],d['B1d']), k(d['B5h'],d['B2d']), k(d['B5f'],d['B3d']), k(d['B5h'],d['B4']), k(d['B5f'],d['B5h'])]) + ' | ' + ' / '.join(k(d[x], z) for x in ('B4', 'B5h', 'B5f')) + ' |')
print('\n## Runs in the sets read in this cycle without rc 0 or convergence\n')
for r in ALL:
    if r['set'] in ('same12','same12h','nat12','ref14h','ref14c','hwhardr','hwhard10','ca40hr','hard12','ca40h','eb16h','ca48b3','ca40hr14','b45','b45c') and not (r['rc'] == '0' and r['converged'] == '1'):
        print('-', r['set'], r['run_id'], 'rc', r['rc'], 'converged', r['converged'])
print('\n## Truncation error of each basis against its own es 12 value (e_big 14)\n\n| case | es | B1 / B2 / B3 [keV] | dR_ch B1 / B2 / B3 [fm] |\n|' + '---|' * 4)
for i, n in CASES:
    for es in (6, 8, 10):
        b = [(D.get(f'{i}_{n}_B{x}_eb14_es{es}'), D.get(f'{i}_{n}_B{x}_eb14_es12')) for x in (1, 2, 3)]
        print(f"| {i} {n} | {es} | " + ' / '.join(k(*x) for x in b) + ' | ' + ' / '.join(dr(*x, n) for x in b) + ' |')
print('\n## Frequency at es 10 and in the HF basis, 16O (E in MeV; spread = max - min, keV)\n\n| interaction | basis | es | E at each hw | spread | R_ch spread [fm] |\n|' + '---|' * 6)
for i, hws in [('nnlosat', ('hw12', 'hw14', '')), ('dn2lo394', ('hw12', '', 'hw20'))]:
    for x in ('B0', 'B1', 'B2', 'B3'):
        for es in (6, 8, 10, 12):
            rr = [D.get(f'{i}{h}_o16_B0_e{es}' if x == 'B0' else f'{i}{h}_o16_{x}_eb14_es{es}') for h in hws]
            if sum(r is not None for r in rr) < 2: continue
            e = [E(r) for r in rr if r]; R = [rch(r, 'o16') for r in rr if r]
            print(f"| {i} | {x} | {es} | " + ' / '.join('-' if r is None else '%.4f' % E(r) for r in rr) + f" | {1e3*(max(e)-min(e)):.1f} | {max(R)-min(R):.4f} |")
print('\n## 48Ca EM1.8/2.0, H4 grid for B3 and B2\n\n| basis | eb | es | E [MeV] | R_ch [fm] | skin R_n-R_p [fm] |\n|' + '---|' * 6)
for x in ('B0', 'B1', 'B2', 'B3'):
    for eb in (14, 16) if x != 'B0' else (14,):
        for es in (8, 10, 12) if x != 'B0' else (12, 14):
            r = D.get(f'em1820_ca48_{x}_eb{eb}_es{es}' if x != 'B0' else f'em1820_ca48_B0_e{es}')
            if r: print(f"| {x} | {eb if x != 'B0' else '-'} | {es} | {E(r):.6f} | {rch(r,'ca48'):.4f} | {math.sqrt(float(r['Rn2']))-math.sqrt(float(r['Rp2'])):.4f} |")
print('\n## mp2 ordering minus occupation ordering (B2)\n\n| run | dE [keV] | dR_ch [fm] |\n|' + '---|' * 3)
for s in sorted(D):
    if 'mp2' in s and '_eb14_' in s:
        b = D.get(s.split('_ord')[0]); n = s.split('_')[1]
        print(f"| {s} | {k(D[s], b)} | {dr(D[s], b, n)} |")
print('\n## Same-space offsets B4/B5/BF (Q2 s8im, 8 -> 8, e_dens 8) against HF e8, and eb14 es8 (d10) minus 8 -> 8\n\n| case | B1 / B2 / B3 offset | B4 / B5h / B5f offset | eb14 es8 - same space: B1 / B2 / B3 | B4 / B5h / B5f |\n|' + '---|' * 5)
import re
def q2(i, n, x):
    d = f"/pscratch/sd/h/heinzm/nat-study/runs/Q2/s8im/{i.replace('dn2lo394','dn2logo394')}_{n}_{x}_eb8_ed8_es8"
    if not os.path.isfile(d + '/rc') or open(d + '/rc').read().strip() != '0': return None
    return {'E_IMSRG': re.findall(r'Core Energy = (-?\d+\.\d+)', open(d + '/out.txt', errors='replace').read())[-1]}
for i, n in CASES:
    z = D.get(f'{i}_{n}_B0_e8'); s = [D.get(f'{i}_{n}_{x}_eb8_es8') for x in ('B1','B2','B3')]
    t = [q2(i, n, x) for x in ('B4', 'B5', 'BF')]
    a = [D.get(f'{i}_{n}_{x}_eb14_es8') for x in ('B1','B2','B3')]
    b = [D.get(f'{i}_{n}_{x}_d10_eb14_es8') for x in ('B4','B5h','B5f')]
    J = lambda u, v: ' / '.join(k(x, y) for x, y in zip(u, v))
    print(f"| {i} {n} | {J(s,[z]*3)} | {J(t,[z]*3)} | {J(a,s)} | {J(b,t)} |")

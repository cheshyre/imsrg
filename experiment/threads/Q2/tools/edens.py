#!/usr/bin/env python3
"""E and Rch of B4 and B5 against e_dens at hw 16, from data/collected.csv (run trunc.py first). Writes products/Q2/edens.md.
B4 with e_small <= e_dens does not depend on e_big (F-Q2-008), so its rows join all e_big. B5 rows are given per e_big. Column dE: E(e_dens) - E(largest e_dens of the series)."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)) + '/../data/'; P = '/pscratch/sd/h/heinzm/nat-study/products/Q2/'
S = {}
for r in csv.DictReader(open(H + 'collected.csv')):
    if r['rc'] != '0' or not r['E_imsrg2'] or r['dens_ok'] != '1' or r['basis'] not in ('B4', 'B5') or float(r['hw']) != 16 or r['ns'] != '0': continue
    ed, es, eb = int(r['e_dens']), int(r['e_small']), int(r['e_big'])
    if r['basis'] == 'B4' and es > ed: continue
    k = (r['interaction'], r['nucleus'], r['basis'], 'any' if r['basis'] == 'B4' else eb, es)
    S.setdefault(k, {}).setdefault(ed, (float(r['E_imsrg2']), float(r['Rch']), r['run_dir'].split('runs/')[1]))
o = ['# Energy and charge radius against the density space e_dens', '', __doc__.strip().split('\n', 1)[1], 'Unchecked table, measured values; dE and dR derived.', '', '| int | nuc | basis | e_big | e_small | e_dens | E MeV | Rch fm | dE keV | dR 1e-4 fm | run |', '|' + '---|' * 11]
for k in sorted(S, key=str):
    if len(S[k]) < 2: continue
    m = S[k][max(S[k])]
    for ed in sorted(S[k]):
        v = S[k][ed]; o.append('| ' + ' | '.join(map(str, k)) + f' | {ed} | {v[0]:.6f} | {v[1]:.5f} | {1e3*(v[0]-m[0]):.1f} | {1e4*(v[1]-m[1]):.1f} | {v[2]} |')
os.makedirs(P, exist_ok=True); open(P + 'edens.md', 'w').write('\n'.join(o) + '\n')

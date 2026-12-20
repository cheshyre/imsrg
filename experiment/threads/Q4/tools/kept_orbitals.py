#!/usr/bin/env python3
"""Kept orbitals (e_small 8) of B2/B3 (e_dens 14) against B2d/B3d, B5h/B5f (e_dens 10), EM1.8/2.0, 16O, 40Ca, 48Ca, e_big 14 (no 16O MP2 control at e_dens 10).
Reads the orbital table in out.txt (HO overlaps, 6 digits). Prints per channel with a hole:
 tail  = sum over kept particle orbitals of the weight at HO shells e > 10 (no density there at e_dens 10)
 lost  = sum over the kept particle orbitals a of B3 (e_dens 14) of (2j+1) occNAT_a (1 - |P a|^2), P = projector on the kept space of the other run
 and occNAT of the kept particle orbitals."""
import csv, os, re, collections
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
D = {(r['nucleus'], r['basis']): r['run_dir'] for r in csv.DictReader(open(H + '/../data/level1.csv'))
     if 'em1820' in r['run_id'] and r['emax'] == '14' and r['emax_imsrg'] == '8' and r['rc'] == '0' and r['set'] in ('h1nat','h4','b3h2','b45','b45c')
     and not re.search('ord|hw', r['run_id'])}
def load(d):
    o = collections.defaultdict(dict); on = 0
    for l in open(d + '/out.txt'):
        if l.startswith('NAT Single particle energies'): on = 1; continue
        m = re.match(r'\s*\d+:\s+(\d+)\s+(\d+)\s+(\d+)\s+(-?1)\s+(\S+)\s+(\S+)\s+(\S+)\s+\|\s+(.*)', l) if on else None
        if m:
            n, L, j, t = map(int, m.groups()[:4])
            o[L, j, t][n] = (float(m[6]), float(m[7]), np.array([float(x) for x in m[8].split()]))
        elif on and len(o) > 5 and not l.strip(): break
    return o
for nuc in ('O16', 'Ca40', 'Ca48'):
    runs = {b: load(D[nuc, b]) for b in ('B2', 'B3', 'B2d', 'B3d', 'B5h', 'B5f') if (nuc, b) in D}
    ref = runs['B3']
    print(f'\n## {nuc}\n\n| channel l 2j tz | basis | tail e>10 | lost | occNAT of kept particle orbitals |\n|---|---|---|---|---|')
    tot = collections.Counter(); tothole = collections.Counter(); ttail = collections.Counter()
    for c in sorted(ref):
        L, j, t = c
        kept = lambda o: [n for n in o[c] if 2*n + L <= 8]
        hole = any(ref[c][n][0] > .5 for n in ref[c])
        for b, o in runs.items():
            k = kept(o)
            if not k: continue
            S = np.array([o[c][n][2] for n in k])
            Q = np.linalg.svd(S, full_matrices=False)[2]
            lost = sum((j+1)*ref[c][n][1]*(1 - np.sum((Q @ ref[c][n][2])**2)) for n in kept(ref) if ref[c][n][0] < .5)
            p = [n for n in k if o[c][n][0] < .5]
            tail = sum(np.sum(o[c][n][2][[i for i in range(len(o[c][n][2])) if 2*i + L > 10]]**2) for n in p)
            tot[b] += lost; tothole[b] += lost*hole; ttail[b] += tail*hole
            if hole: print(f'| {L} {j} {t} | {b} | {tail:.4f} | {lost:.5f} | ' + ' '.join(f'{o[c][n][1]:.5f}' for n in p) + ' |')
    print('\n| basis | lost, all channels | lost, hole channels | tail, hole channels |\n|---|---|---|---|')
    for b in runs: print(f'| {b} | {tot[b]:.5f} | {tothole[b]:.5f} | {ttail[b]:.4f} |')

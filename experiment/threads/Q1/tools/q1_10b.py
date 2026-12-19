#!/usr/bin/env python3
"""Q1-10-B: MP2 vs IMSRG(2), 16O emax 8, hw scan. Run from experiment/threads/Q1.
Loss formula copied from tools/loss_by_order.py (does not write its csv)."""
import csv, re, subprocess, sys, json, collections
import numpy as np
sys.path.insert(0, 'tools')
from compare_obdm import read_obdm
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q1/'
ints = {'EM1820': [12, 20], 'EM2020': [12, 20], 'EM2220': [12, 20], 'DN2LOGO394': [12, 20], 'NNLOsat': [12, 14]}
def ehf(d):
    for l in open(d + '/out.txt'):
        m = re.match(r'EHF\s*=\s*(\S+)', l)
        if m: v = float(m.group(1))
    return v
def occ(files, tag):
    out = f'/tmp/q110b_{tag}.csv'
    subprocess.run(['python3', 'tools/occ_table.py', out] + files, check=True)
    r = subprocess.run(['python3', 'tools/particle_occ.py', out], check=True, stdout=subprocess.PIPE, universal_newlines=True).stdout
    return {l.split(',')[0] + ',' + l.split(',')[1]: l.split(',') for l in r.strip().split('\n')[1:]}, out
def loss(m, g, E):
    A, B = read_obdm(m), read_obdm(g); t = {'abs': 0., 'signed': 0., 'HF': 0., 'disc': 0.}
    for k in A:
        K = (E - k[0]) // 2 + 1; M, G = A[k][1], B[k][1]
        if not 0 < K < len(M): continue
        w, v = np.linalg.eigh(M); ev = np.sort(np.linalg.eigvalsh(G))[::-1]
        best = ev[:K].sum(); U = v[:, np.argsort(-abs(w))[:K]]
        t['abs'] += (k[1] + 1) * (best - np.trace(U.T @ G @ U))
        Us = v[:, np.argsort(-w)[:K]]; t['signed'] += (k[1] + 1) * (best - np.trace(Us.T @ G @ Us))
        t['HF'] += (k[1] + 1) * (best - np.trace(G[:K, :K]))
        t['disc'] += (k[1] + 1) * ev[K:].sum()
    return t
def negs(f):
    tr = collections.defaultdict(float); neg = []
    on = False
    for line in open(f):
        if line.startswith('# Occupation numbers'): on = True; continue
        if not on or not line.startswith('#'): continue
        t = line[1:].split()
        try: l, j2, tz = int(t[0]), int(t[1]), int(t[2]); o = [float(x) for x in t[3:]]
        except ValueError: continue
        tr[tz] += (j2 + 1) * sum(o)
        neg += [(x, (l, j2, tz)) for x in o if x < 0]
    return dict(tr), neg
rows = []; checks = []; mp = []; gi = []
cases = []
for it, hws in ints.items():
    for hw in hws:
        cases.append((it, hw, R + f'mp2hw8/O16_{it}_hw{hw}_MP2_e8', R + f'hw8gpu/O16_{it}_hw{hw}_B0_ebig8_edens8', f'O16_{it}_hw{hw}_MP2_e8'))
import glob
for c in cases:
    d1, d2 = c[2], c[3]
    f1 = glob.glob(d1 + '/*_MP2_OBDM.dat')[0]; f2 = glob.glob(d2 + '/*_OBDM.dat')[0]
    e1, e2 = ehf(d1), ehf(d2)
    tr, neg = negs(f1)
    chk = dict(case=f'{c[0]}_hw{c[1]}', EHF_mp2=e1, EHF_imsrg=e2, ok=abs(e1 - e2) < 1e-6, tr=tr, trok=all(abs(x - 8) < 1e-6 for x in tr.values()),
               nneg=len(neg), minneg=min(neg)[0] if neg else None, negblocks=sorted(set(b for _, b in neg)))
    checks.append(chk); print(chk)
    chk['f1'], chk['f2'] = f1, f2
good = [c for c in checks if c['ok']]
po_m, om = occ([c['f1'] for c in good], 'mp'); po_g, og = occ([c['f2'] for c in good], 'gi')
out = []
def addrow(case, hw, dm, dg, pm, pg, lowest, losses):
    rat = {tz: float(pm[tz][2]) / float(pg[tz][2]) for tz in (-1, 1)}
    for E, t in losses.items():
        out.append([case, hw, E, dm, dg, rat[-1], rat[1], lowest, t['signed'], t['abs'], t['HF'], t['disc']])
# lowest eigenvalue
def lowest(f):
    return min(o for tz in (0,) for o in [x[0] for x in negs(f)[1]] or [None]) if negs(f)[1] else None
for c in good:
    key = c['case']; dm = c['f1'].rsplit('/', 1)[0]; dg = c['f2'].rsplit('/', 1)[0]
    pm = {tz: po_m[f'{dm.split("/")[-1]},{tz}'] for tz in (-1, 1)}
    pg = {tz: po_g[f'{dg.split("/")[-1]},{tz}'] for tz in (-1, 1)}
    rat = {tz: float(pm[tz][2]) / float(pg[tz][2]) for tz in (-1, 1)}
    c['rat'] = rat
    for E in (4, 6):
        t = loss(c['f1'], c['f2'], E)
        out.append([c['case'].split('_')[0], int(c['case'].split('hw')[1]), E, dm, dg, rat[-1], rat[1], c['minneg'], t['signed'], t['abs'], t['HF'], t['disc']])
# hw16 reference rows
L = {(r['pair'], int(r['E'])): r for r in csv.DictReader(open('data/mp2_vs_imsrg_loss_order.csv'))}
O = {r['pair']: r for r in csv.DictReader(open('data/mp2_vs_imsrg_occ_e8.csv'))}
for it in ints:
    p = f'O16_{it}_MP2_e8'
    for E in (4, 6):
        r = L[(p, E)]; o = O[f'O16_{it}']
        out.append([it, 16, E, r['mp2_file'].rsplit('/', 1)[0], r['imsrg_file'].rsplit('/', 1)[0], float(o['Npart_tz-1_ratio']), float(o['Npart_tz+1_ratio']), 'see occ csv', float(r['loss_signed']), float(r['loss_abs']), float(r['loss_HF']), float(r['discarded'])])
out.sort(key=lambda r: (r[0], r[1], r[2]))
hdr = 'interaction hw E_small dir_mp2 dir_imsrg ratio_n ratio_p lowest_mp2_eig loss_signed loss_abs loss_HF discarded'.split()
with open('data/mp2_vs_imsrg_hw_O16.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(hdr); w.writerows(out)
json.dump(checks, open('data/loss_e8hw/checks.json', 'w'), indent=1, default=str)
for c in checks: print(c['case'], c['EHF_mp2'], c['EHF_imsrg'], c['ok'], c['trok'], c['nneg'], c['minneg'], c['negblocks'], c.get('rat'))

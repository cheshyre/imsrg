#!/usr/bin/env python3
"""loss(MP2) with the kept MP2 orbits ordered by signed occupation and by
absolute occupation, for every pair in data/mp2_vs_imsrg_loss.csv. Run from experiment/threads/Q1.
Writes data/mp2_vs_imsrg_loss_order.csv. The code uses the ABSOLUTE order (src/HFMBPT.cc, GetNaturalOrbitals);
loss_signed is hypothetical."""
import csv, glob, sys
import numpy as np
sys.path.insert(0, 'tools')
from compare_obdm import read_obdm
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q1/'


def one(pat):
    g = [f for p in pat for f in glob.glob(R + p)]
    assert len(g) == 1, (pat, g)
    return g[0]


out = []
for r in csv.DictReader(open('data/mp2_vs_imsrg_loss.csv')):
    run, e, E = r['pair'], int(r['emax']), int(r['E'])
    n, i = run.split('_')[:2]
    m = one([f'mp2e{e}*/{run}/*MP2_OBDM.dat'] + ([f'mp2e10/{run}/*MP2_OBDM.dat'] if e == 12 else []))
    dirs = ['d8gpu', 'hard8gpu_O16', 'hard8gpu_Ca40'] if e == 8 else ['d12', 'hard12cpu', 'hard12cpuO', 'hard12cpuCa'] if e == 12 else ['d10'] if i == 'EM1820' else ['hard10gpu', 'hard10gpuCa']
    g = one([f'{d}/{n}_{i}_B0_ebig{e}_edens{e}/*OBDM.dat' for d in dirs])
    A, B = read_obdm(m), read_obdm(g)
    tot = {'signed': 0., 'abs': 0.}
    for k in A:
        K = (E - k[0]) // 2 + 1
        M, G = A[k][1], B[k][1]
        if not 0 < K < len(M):
            continue
        w, v = np.linalg.eigh(M)
        best = np.sort(np.linalg.eigvalsh(G))[::-1][:K].sum()
        for name, key in (('signed', -w), ('abs', -abs(w))):
            U = v[:, np.argsort(key)[:K]]
            tot[name] += (k[1] + 1) * (best - np.trace(U.T @ G @ U))
    assert abs(tot['signed'] - float(r['loss_MP2'])) < 1e-10
    out.append([run, e, E, tot['signed'], tot['abs'], r['loss_HF'], r['discarded'], m, g])
with open('data/mp2_vs_imsrg_loss_order.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow('pair emax E loss_signed loss_abs loss_HF discarded mp2_file imsrg_file'.split())
    w.writerows(out)
for o in out:
    print('%-24s %2d %d signed %.3e abs %.3e HF %.3e disc %.3e' % (*o[:5], float(o[5]), float(o[6])))

#!/usr/bin/env python3
"""Principal angles between kept MP2 subspace (ABSOLUTE-occupation order, as in the code) and kept IMSRG(2)
subspace, per block. Run from experiment/threads/Q1. Writes data/angles_abs_blocks.csv, data/angles_abs.csv."""
import csv, sys
import numpy as np
sys.path.insert(0, 'tools')
from compare_obdm import read_obdm, principal_angles
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q1/'
pairs = {}
for r in csv.DictReader(open('data/mp2_vs_imsrg_loss_order.csv')):
    pairs.setdefault((r['pair'], int(r['emax']), r['mp2_file'], r['imsrg_file']), {})[int(r['E'])] = float(r['loss_abs'])
k = ('Ca40_EM1820_MP2_e12', 12)
if not any(p[0] == k[0] and p[1] == 12 for p in pairs):
    import glob
    m = glob.glob(R + 'mp2e12/Ca40_EM1820_MP2_e12/*_MP2_OBDM.dat'); g = glob.glob(R + 'd12/Ca40_EM1820_B0_ebig12_edens12/*_OBDM.dat')
    assert len(m) == 1 and len(g) == 1
    pairs[(k[0], 12, m[0], g[0])] = {}
print(len(pairs), 'pairs')
lname = 'spdfghiklmnoqrt'
rows, agg, test = [], [], []
for (pair, emax, mf, gf), ref in sorted(pairs.items()):
    A, B = read_obdm(mf), read_obdm(gf)
    for E in (4, 6, 8, 10):
        if E >= emax:
            continue
        tot = 0.; blk = []
        for key in sorted(A):
            l, j2, tz = key
            K = (E - l) // 2 + 1
            M, G = A[key][1], B[key][1]
            if not 0 < K < len(M):
                continue
            w, v = np.linalg.eigh(M)
            U = v[:, np.argsort(-abs(w))[:K]]
            gw, gv = np.linalg.eigh(G)
            o = np.argsort(-gw); gw = gw[o]; V = gv[:, o[:K]]
            loss = (j2 + 1) * (gw[:K].sum() - np.trace(U.T @ G @ U))
            ang = principal_angles(U, V).max()
            gap = gw[K - 1] - gw[K]
            name = '%s%d/2 %s' % (lname[l], j2, 'n' if tz == 1 else 'p' if tz == -1 else str(tz))
            blk.append((name, K, ang, loss, gap)); tot += loss
            rows.append([pair, emax, E, name, l, j2, tz, K, ang, loss, gap])
        a = max(blk, key=lambda b: b[2]); L = max(blk, key=lambda b: b[3])
        big = [b for b in blk if b[2] > 10]
        sh = sum(b[3] for b in big) / tot if tot > 0 else float('nan')
        agg.append([pair, emax, E, a[0], a[2], a[3], a[4], L[0], L[2], L[3], tot, len(big), sh])
        if E in ref:
            test.append((pair, emax, E, tot, ref[E]))
with open('data/angles_abs_blocks.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('pair emax e_small block l j2 tz2 K angle_deg loss gap'.split()); w.writerows(rows)
with open('data/angles_abs.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow('pair emax e_small maxangle_block maxangle_deg maxangle_block_loss maxangle_block_gap maxloss_block maxloss_block_angle maxloss_block_loss total_loss n_blocks_gt10deg share_loss_gt10deg'.split())
    w.writerows(agg)
print(len(agg), 'agg rows;', len(test), 'tests, max |sum-loss_abs| =', max(abs(t[3] - t[4]) for t in test))
for a in agg:
    if a[0].startswith('O16_EM1820') and (a[1], a[2]) in ((12, 8), (12, 10)):
        print(a)

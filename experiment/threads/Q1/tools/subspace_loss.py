#!/usr/bin/env python3
"""Per-block subspace comparison of an MP2 density (M) and an IMSRG(2) density (G).

Usage: subspace_loss.py FILE_MP2 FILE_IMSRG --esmall E [E ...] --json OUT
Blocks (l,j2,tz2) with K=(E-l)//2+1, 0<K<dim. Per block: sign test over all
2^(dim-1) sign vectors (first orbit fixed), largest principal angle between top-K
eigenvectors of M and G, loss_MP2, loss_HF, discarded, gaps. Angles/losses use the
unflipped G (identity); a non-identity best sign choice is only reported.
"""
import sys, json, argparse, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from compare_obdm import read_obdm, top_vecs, principal_angles


def sign_test(M, G):
    n = len(M)
    best = None
    d_id = float(np.linalg.norm(M - G))
    for bits in itertools.product([1, -1], repeat=n - 1):
        s = np.array((1,) + bits, float)
        d = float(np.linalg.norm(M - np.outer(s, s) * G))
        if best is None or d < best[0] - 1e-15:
            best = (d, s)
    dmin, s = best
    flip = np.outer(s, s) < 0
    iu = np.triu_indices(n, 1)
    fm = [(i, j) for i, j in zip(*iu) if flip[i, j]]
    return d_id, dmin, s.astype(int).tolist(), \
        (max(abs(M[i, j]) for i, j in fm) if fm else 0.0), \
        (max(abs(G[i, j]) for i, j in fm) if fm else 0.0)


def analyse(A, B, E):
    rows = []
    for key in sorted(set(A) & set(B)):
        l, j2, tz2 = key
        if A[key][0] != B[key][0]:
            rows.append({'l': l, 'j2': j2, 'tz2': tz2, 'comparable': False}); continue
        M, G = A[key][1], B[key][1]
        dim = len(M)
        K = (E - l) // 2 + 1
        if not (0 < K < dim):
            continue
        d_id, dmin, s, fM, fG = sign_test(M, G)
        wM, UM = top_vecs(M, K)
        wG, UG = top_vecs(G, K)
        ang = float(principal_angles(UM, UG).max())
        top = float(wG[:K].sum())
        lossM = (j2 + 1) * (top - float(np.trace(UM.T @ G @ UM)))
        UH = np.eye(dim)[:, :K]
        lossH = (j2 + 1) * (top - float(np.trace(UH.T @ G @ UH)))
        rows.append({'l': l, 'j2': j2, 'tz2': tz2, 'comparable': True, 'dim': dim, 'K': K,
                     'd_identity': d_id, 'd_min': dmin, 'best_s': s,
                     'max_abs_M_flipped': fM, 'max_abs_G_flipped': fG,
                     'identity_best': bool(d_id <= dmin + 1e-12),
                     'angle_deg': ang, 'loss_MP2': lossM, 'loss_HF': lossH,
                     'discarded': (j2 + 1) * float(wG[K:].sum()),
                     'gap_G': float(wG[K - 1] - wG[K]), 'gap_M': float(wM[K - 1] - wM[K])})
    return rows


def totals(rows):
    c = [r for r in rows if r['comparable']]
    worst = max(c, key=lambda r: r['angle_deg']) if c else None
    return {'loss_MP2': sum(r['loss_MP2'] for r in c), 'loss_HF': sum(r['loss_HF'] for r in c),
            'discarded': sum(r['discarded'] for r in c), 'n_blocks': len(c),
            'n_not_comparable': len(rows) - len(c),
            'max_angle_deg': worst['angle_deg'] if worst else 0.0,
            'max_angle_block': [worst['l'], worst['j2'], worst['tz2']] if worst else None,
            'max_angle_block_loss_MP2': worst['loss_MP2'] if worst else None,
            'n_identity_not_best': sum(not r['identity_best'] for r in c)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('mp2'); p.add_argument('imsrg')
    p.add_argument('--esmall', type=int, nargs='+', required=True)
    p.add_argument('--json', required=True)
    a = p.parse_args()
    A, B = read_obdm(a.mp2), read_obdm(a.imsrg)
    out = {}
    for E in a.esmall:
        rows = analyse(A, B, E)
        t = totals(rows)
        out[str(E)] = {'totals': t, 'blocks': rows}
        print(f"E={E}: " + ' '.join(f"{k}={v}" for k, v in t.items()))
    json.dump({'mp2': a.mp2, 'imsrg': a.imsrg, 'results': out}, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()

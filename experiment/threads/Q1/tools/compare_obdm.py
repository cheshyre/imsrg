#!/usr/bin/env python3
"""Compare two one-body density matrix files (<intfile>_Rank0_OBDM.dat).

Usage:
  compare_obdm.py FILE_A FILE_B [--json OUT] [--keep K]

File format (src/imsrg_util.cc:872-902, WriteOneBodyDensityMatrix): comment lines
start with '#'; data lines `i j l j2 tz2 n_i n_j gamma_ij` give the upper triangle
(i<=j) of each (l,j2,tz2) block, gamma per m-substate. Each block is rebuilt as a
symmetric matrix. Blocks need identical orbit-index lists in A and B, otherwise
the block is reported as not comparable.
Per block: Frobenius norm of A-B, max |eigenvalue difference| (both sorted
descending), number of negative eigenvalues in A and B, and with --keep K the
principal angles (degrees) between the spans of the K largest-occupation
eigenvectors of A and of B (K capped at block dimension).
Totals: sum over blocks of (2j+1)*||diff||_F^2 (derived: j2+1 = 2j+1), and the
largest principal angle.

Basis the matrix is written in (src/imsrg++.cc:1410-1423): gamma is computed by
imsrg_util::OneBodyDensityMatrix(modelspace_imsrg, ...) (imsrg_util.cc:826) and
indexed by the orbits of modelspace_imsrg, i.e. the single-particle basis of the
IMSRG calculation: HF basis for basis=HF, NAT basis for basis=NAT, HO for
basis=oscillator. The file contains no basis coefficients. The coefficient matrix
is written separately as <intfile>C.mat (hf.C for HF, hf.C_HO2NAT for NAT;
src/imsrg++.cc:1820-1826), which appears to sit inside the `if (write_omega)`
block (src/imsrg++.cc:1772); without write_omega=true it is not written.
Files from different bases are therefore not comparable orbit by orbit
(angles between them are meaningless unless both are in the same basis).
"""
import sys, json, argparse
import numpy as np


def read_obdm(path):
    blocks = {}  # (l,j2,tz2) -> {'orbs': set, 'el': {(i,j): v}}
    with open(path) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            t = line.split()
            i, j, l, j2, tz2 = (int(x) for x in t[:5])
            b = blocks.setdefault((l, j2, tz2), {'orbs': set(), 'el': {}})
            b['orbs'].update((i, j))
            b['el'][(i, j)] = float(t[7])
    out = {}
    for k, b in blocks.items():
        orbs = sorted(b['orbs'])
        idx = {o: n for n, o in enumerate(orbs)}
        m = np.zeros((len(orbs), len(orbs)))
        for (i, j), v in b['el'].items():
            m[idx[i], idx[j]] = v
            m[idx[j], idx[i]] = v
        out[k] = (orbs, m)
    return out


def top_vecs(m, k):
    w, v = np.linalg.eigh(m)
    o = np.argsort(-w)
    return w[o], v[:, o[:k]]


def principal_angles(u, v):
    """Principal angles (deg); arcsin form for small angles (accurate near 0)."""
    c = np.linalg.svd(u.T @ v, compute_uv=False)
    sn = np.linalg.svd(v - u @ (u.T @ v), compute_uv=False)  # sines (u, v orthonormal)
    c = np.sort(c)[::-1]; sn = np.sort(sn)
    ang = np.where(c > 0.7071067811865476, np.arcsin(np.clip(sn, 0, 1)), np.arccos(np.clip(c, -1, 1)))
    return np.degrees(ang)


def compare(A, B, keep=None, esmall=None, align=False):
    res = []
    tot = 0.0
    maxang = 0.0
    for key in sorted(set(A) | set(B)):
        r = {'l': key[0], 'j2': key[1], 'tz2': key[2]}
        if key not in A or key not in B or A[key][0] != B[key][0]:
            r['comparable'] = False
            res.append(r)
            continue
        ma, mb = A[key][1], B[key][1]
        nflip = 0
        if align:
            mb = mb.copy()
            for j in range(1, len(ma)):
                if ma[0, j] * mb[0, j] < 0 and abs(ma[0, j]) > 1e-6:
                    mb[j, :] *= -1; mb[:, j] *= -1; nflip += 1
            r['n_flips'] = nflip
        kk = keep
        if esmall is not None:
            K = (esmall - key[0]) // 2 + 1 if key[0] <= esmall else 0
            kk = K if 0 < K < len(ma) else None
            r['K'] = K
        wa, ua = top_vecs(ma, kk or 1)
        wb, ub = top_vecs(mb, kk or 1)
        fro = float(np.linalg.norm(ma - mb))
        r.update(comparable=True, dim=len(ma), frob=fro,
                 max_eig_diff=float(np.max(np.abs(wa - wb))),
                 neg_A=int(np.sum(wa < 0)), neg_B=int(np.sum(wb < 0)))
        tot += (key[1] + 1) * fro ** 2
        if kk:
            k = min(kk, len(ma))
            ang = principal_angles(ua[:, :k], ub[:, :k])
            r['angles_deg'] = [float(a) for a in ang]
            maxang = max(maxang, float(ang.max()))
        res.append(r)
    return res, tot, maxang


def main():
    p = argparse.ArgumentParser()
    p.add_argument('a'); p.add_argument('b')
    p.add_argument('--json'); p.add_argument('--keep', type=int)
    p.add_argument('--esmall', type=int); p.add_argument('--align-signs', action='store_true')
    a = p.parse_args()
    res, tot, maxang = compare(read_obdm(a.a), read_obdm(a.b), a.keep, a.esmall, a.align_signs)
    for r in res:
        if not r['comparable']:
            print(f"l={r['l']} j2={r['j2']} tz2={r['tz2']}: NOT COMPARABLE")
            continue
        s = (f"l={r['l']} j2={r['j2']} tz2={r['tz2']} dim={r['dim']} frob={r['frob']:.3e} "
             f"max_eig_diff={r['max_eig_diff']:.3e} neg(A,B)=({r['neg_A']},{r['neg_B']})")
        if 'angles_deg' in r:
            s += ' angles=' + ','.join(f'{x:.6g}' for x in r['angles_deg'])
        print(s)
    nc = sum(not r['comparable'] for r in res)
    print(f"TOTAL sum (2j+1)*frob^2 = {tot:.6e}; largest angle = {maxang:.6g} deg; "
          f"blocks = {len(res)}, not comparable = {nc}")
    if a.json:
        with open(a.json, 'w') as f:
            json.dump({'blocks': res, 'total_weighted_frob2': tot,
                       'largest_angle_deg': maxang, 'not_comparable': nc,
                       'n_flips': sum(r.get('n_flips', 0) for r in res)}, f, indent=1)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Pair each Q1 B0 HF-basis density with an MP2 run's C_HO2HF.mat and test the pair via r^2 sums.
Usage: check_transform.py            (writes data/transform_pairs.csv, prints calibration)
Conventions: orbit index order = by e=2n+l, then l descending, j descending, tz=-1 then +1 (verified
against the density files: index 10 = 1s1/2, 28 = 2s1/2, 54 = 3s1/2). Density = per m-substate gamma,
<r^2>_tz = sum_ij (2j+1) gamma_HO(i,j) r2(i,j).  gamma_HO = C gamma_HF C^T (C rows HO, cols HF).
"""
import os, re, glob, sys, csv
import numpy as np
Q = '/pscratch/sd/h/heinzm/nat-study'
L = Q + '/threads/D1/lead'
HBARC = 197.3269718
MNUC = 938.91874735   # (m_p+m_n)/2 MeV, assumed to be the imsrg++ value; sensitivity is reported
IGNORE = {'basis', 'Operators', 'emax_imsrg', 'intfile', 'flowfile', 'compute_obdm', 'NAT_write_density',
          'write_omega', 'build', 'emax'}

def orbits(emax):
    o = []
    for e in range(emax + 1):
        for l in range(e, -1, -2):
            n = (e - l) // 2
            for j2 in (2 * l + 1, 2 * l - 1):
                if j2 < 1: continue
                for tz in (-1, 1):
                    o.append((n, l, j2, tz))
    return o

def read_mat(fn):
    with open(fn, 'rb') as f:
        assert f.readline().startswith(b'ARMA_MAT_BIN')
        r, c = map(int, f.readline().split())
        a = np.frombuffer(f.read(), dtype='<f8')
    assert a.size == r * c
    return a.reshape((c, r)).T  # column-major

def read_dens(fn, N):
    g = np.zeros((N, N)); 
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        t = line.split(); i, j = int(t[0]), int(t[1]); v = float(t[7])
        g[i, j] = g[j, i] = v
    return g

def r2_mat(orbs, hw, sgn):
    b2 = HBARC**2 / (MNUC * hw)
    N = len(orbs); R = np.zeros((N, N))
    for a, (n, l, j2, tz) in enumerate(orbs):
        for c, (m, l2, k2, tz2) in enumerate(orbs):
            if (l, j2, tz) != (l2, k2, tz2): continue
            if n == m: R[a, c] = b2 * (2 * n + l + 1.5)
            elif n == m + 1: R[a, c] = sgn * b2 * -np.sqrt(n * (n + l + 0.5))
            elif m == n + 1: R[a, c] = sgn * b2 * -np.sqrt(m * (m + l + 0.5))
    return R

def r2_sums(gHO, orbs, hw, sgn):
    R = r2_mat(orbs, hw, sgn)
    w = np.array([o[2] + 1 for o in orbs], float)
    out = {}
    for tz, name in ((-1, 'p'), (1, 'n')):
        idx = [i for i, o in enumerate(orbs) if o[3] == tz]
        out[name] = float(sum(w[i] * gHO[i, j] * R[i, j] for i in idx for j in idx))
    return out

def block_offdiag(C, orbs):
    """largest |C| element outside (l,j,tz) blocks"""
    key = np.array([(o[1], o[2], o[3]) for o in orbs])
    same = (key[:, None, :] == key[None, :, :]).all(axis=2)
    return float(np.abs(C[~same]).max())

def parse_args(fn):
    d = {}
    for t in open(fn).read().split():
        if '=' in t:
            k, v = t.split('=', 1); d[k] = v
    return d

def parse_input(fn):
    for line in open(fn):
        if '2bme=' in line: return parse_args(fn)
    return parse_args(fn)

def run_dir_of(name):
    for sub in ('mp2e8', 'mp2e10', 'mp2e10h', 'mp2e12', 'mp2hw8'):
        p = f'{Q}/runs/Q1/{sub}/{name}'
        if os.path.isdir(p): return p
    return None

def ehf(fn):
    for line in open(fn):
        m = re.search(r'EHF\s*=\s*(-?[\d.]+)', line)
        if m: return float(m.group(1))

def checks_vals(fn):
    d = {}
    for line in open(fn):
        m = re.match(r'T3 (R2_[pn])1: IMSRG=([\d.]+)', line)
        if m: d[m.group(1)] = float(m.group(2))
        m = re.search(r'EHF=(-?[\d.]+)', line)
        if m: d['EHF'] = float(m.group(1))
    return d

def calibrate():
    d = Q + '/runs/D1/xform/O_B1_e8_s6/'
    orbs = orbits(8); C = read_mat(d + 'O_B1_e8_s6_Rank0C.mat'); g = read_dens(d + 'O_B1_e8_s6_Rank0_OBDM.dat', 90)
    print('calib C^T C max dev', np.abs(C.T @ C - np.eye(90)).max(), 'block-offdiag max', block_offdiag(C, orbs))
    res = {}
    for sgn in (1, -1):
        r = r2_sums(C @ g @ C.T, orbs, 16.0, sgn); res[sgn] = r
        print('calib sign', sgn, r)
    return res

def main():
    cal = calibrate()
    if len(sys.argv) > 1 and sys.argv[1] == 'cal': return
    rows = []
    for dd in sorted(glob.glob(Q + '/products/Q1/densities/*_B0_*')):
        base = os.path.basename(dd)
        m = re.match(r'(.+)_B0_ebig(\d+)_edens(\d+)$', base)
        stem, eb, ed = m.group(1), int(m.group(2)), int(m.group(3))
        dens = glob.glob(dd + '/*_OBDM.dat')[0]
        inp = parse_input(dd + '/input.txt'); hw = float(inp['hw'])
        row = dict(density=dens, matrix='', differing_settings='', dEHF='', r2p_calc='', r2n_calc='',
                   r2p_printed='', r2n_printed='', rel_p='', rel_n='', CtC_dev='', blockoff='', verdict='no matrix')
        rd = run_dir_of(stem + f'_MP2_e{eb}')
        if rd is None:
            rows.append(row); continue
        mats = glob.glob(rd + '/*_C_HO2HF.mat')
        if not mats:
            rows.append(row); continue
        row['matrix'] = mats[0]
        ma = parse_args(rd + '/args.txt')
        diffs = []
        for k in sorted(set(inp) | set(ma)):
            if k in IGNORE: continue
            if inp.get(k) != ma.get(k): diffs.append(f'{k}: {inp.get(k)} vs {ma.get(k)}')
        row['differing_settings'] = '; '.join(diffs) or 'none'
        ck = checks_vals(dd + '/checks.txt'); e2 = ehf(rd + '/out.txt')
        row['dEHF'] = f"{ck['EHF'] - e2:.3e}" if e2 is not None and 'EHF' in ck else ''
        C = read_mat(mats[0]); N = C.shape[0]; orbs = orbits(eb)
        assert N == len(orbs), (N, len(orbs))
        g = read_dens(dens, N)
        row['CtC_dev'] = f'{np.abs(C.T @ C - np.eye(N)).max():.2e}'
        row['blockoff'] = f'{block_offdiag(C, orbs):.2e}'
        r = r2_sums(C @ g @ C.T, orbs, hw, 1)
        row['r2p_calc'] = f"{r['p']:.6f}"; row['r2n_calc'] = f"{r['n']:.6f}"
        row['r2p_printed'] = ck['R2_p']; row['r2n_printed'] = ck['R2_n']
        rp = (r['p'] - ck['R2_p']) / ck['R2_p']; rn = (r['n'] - ck['R2_n']) / ck['R2_n']
        row['rel_p'] = f'{rp:.2e}'; row['rel_n'] = f'{rn:.2e}'
        ok = abs(rp) < 1e-4 and abs(rn) < 1e-4 and row['differing_settings'] == 'none' \
             and abs(ck['EHF'] - e2) < 1e-4 and float(row['CtC_dev']) < 1e-8
        row['verdict'] = 'ok' if ok else 'not ok'
        rows.append(row)
    out = L + '/experiment/threads/D1/data/transform_pairs.csv'
    with open(out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print('wrote', out, len(rows))
    for r in rows: print(os.path.basename(os.path.dirname(r['density'])), r['verdict'], r['dEHF'], r['rel_p'], r['rel_n'], r['differing_settings'][:80])

if __name__ == '__main__':
    main()

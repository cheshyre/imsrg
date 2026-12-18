#!/usr/bin/env python3
"""T4 analysis: compare IMSRG(2) OBDM with MP2 density (both in HF basis) per lambda.
usage: t4_analyze.py RUNDIR            (pairs t4_mp2_l<lam>, t4_im_l<lam>, rc 0)
       t4_analyze.py --pair MP2FILE IMFILE [--ref O16]
File format: '# ...' headers, then 'i j l j2 tz2 n_i n_j gamma_ij' per orbit (i = orbit index,
n = radial quantum number), upper triangle i<=j, gamma per m-substate (trace = sum gamma_ii (j2+1)).
HF occupation n_i^HF = 1 for orbits of the closed-shell reference (HO shells 2n+l < Nshell), else 0.
Norms: full symmetric matrix (off-diagonal counted twice), no (j2+1) weight.
"""
import sys, os, math
SHELLS = {'O16': 2, 'Ca40': 3}   # number of filled HO shells (N=Z closed shell)

def rd(f):
    d = {}; meta = {}
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        t = l.split()
        i, j, ll, j2, tz, ni, nj = map(int, t[:7]); g = float(t[7])
        d[(i, j)] = g
        if i == j: meta[i] = (ll, j2, tz, ni)
        else:
            meta.setdefault(i, None); meta.setdefault(j, None)
    return d, meta

def occ(m, nshell):
    ll, j2, tz, n = m
    return 1.0 if 2 * n + ll < nshell else 0.0

def analyze(mp2f, imf, ref):
    nshell = SHELLS[ref]
    a, ma = rd(mp2f); b, mb = rd(imf)
    if set(a) != set(b): raise SystemExit(f"index sets differ: {len(set(a)^set(b))} keys")
    meta = {i: m for i, m in ma.items() if m}
    diag = set(meta)
    for (i, j) in a:
        if i not in diag or j not in diag: raise SystemExit(f"orbit {i} or {j} without diagonal entry")
    tr_a = sum(a[(i, i)] * (meta[i][1] + 1) for i in diag)
    tr_b = sum(b[(i, i)] * (meta[i][1] + 1) for i in diag)
    d2 = {'hh': 0, 'pp': 0, 'ph': 0}; n2 = {'hh': 0, 'pp': 0, 'ph': 0}
    for (i, j), g in a.items():
        hi, hj = occ(meta[i], nshell), occ(meta[j], nshell)
        blk = 'hh' if hi and hj else ('pp' if not hi and not hj else 'ph')
        w = 1 if i == j else 2
        rhf = (1.0 if i == j else 0.0) * hi
        d2[blk] += w * (b[(i, j)] - g) ** 2
        n2[blk] += w * (g - rhf) ** 2
    d = {k: math.sqrt(v) for k, v in d2.items()}; n = {k: math.sqrt(v) for k, v in n2.items()}
    r = math.sqrt(d2['hh'] + d2['pp']) / math.sqrt(n2['hh'] + n2['pp'])
    return tr_a, tr_b, d, n, r

HDR = "lam,run_mp2,run_im,trace_mp2,trace_im,d_hh,d_pp,d_ph,n_hh,n_pp,r_hhpp"
def row(lam, rm, ri, res):
    tm, ti, d, n, r = res
    return f"{lam},{rm},{ri},{tm:.6f},{ti:.6f},{d['hh']:.6e},{d['pp']:.6e},{d['ph']:.6e},{n['hh']:.6e},{n['pp']:.6e},{r:.6f}"

def find(rd_, suffix):
    for f in os.listdir(rd_):
        if f.endswith(suffix): return os.path.join(rd_, f)

def runref(rd_):
    for t in open(os.path.join(rd_, 'args.txt')).read().split():
        if t.startswith('reference='): return t.split('=')[1]

def rc0(rd_):
    try: return open(os.path.join(rd_, 'rc')).read().strip() == '0'
    except OSError: return False

def main():
    a = sys.argv[1:]
    ref = 'O16'
    if '--ref' in a:
        k = a.index('--ref'); ref = a[k + 1]; del a[k:k + 2]
    print(HDR)
    if a and a[0] == '--pair':
        print(row('NA', os.path.basename(a[1]), os.path.basename(a[2]), analyze(a[1], a[2], ref))); return
    root = a[0]
    for lam in ['1', '0.5', '0.25', '0.125', '0.0625']:
        rm, ri = os.path.join(root, f't4_mp2_l{lam}'), os.path.join(root, f't4_im_l{lam}')
        if not (os.path.isdir(rm) and os.path.isdir(ri) and rc0(rm) and rc0(ri)):
            print(f"# lam={lam}: run missing or rc!=0, skipped"); continue
        fm, fi = find(rm, '_MP2_OBDM.dat'), find(ri, '_OBDM.dat')
        if not (fm and fi): print(f"# lam={lam}: density file missing, skipped"); continue
        print(row(lam, os.path.basename(rm), os.path.basename(ri), analyze(fm, fi, runref(rm) or ref)))
main()

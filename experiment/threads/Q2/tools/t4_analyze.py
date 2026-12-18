#!/usr/bin/env python3
"""T4 analysis: compare IMSRG(2) OBDM with MP2 density (both in HF basis) per lambda.
usage: t4_analyze.py RUNDIR            (pairs t4_mp2_l<lam>, t4_im_l<lam>, rc 0)
       t4_analyze.py --pair MP2FILE IMFILE [--ref O16]
Run-directory mode also reads out.txt of t4_im_l<lam> (EHF, first EMP2), prints the sanity checks
(EHF spread, EMP2/lam^2 spread, traces = 16), the order ratios r(lam)/r(lam/2), d_xx ratios, and a
last line T4 PASS / T4 FAIL / T4 INCOMPLETE. The IMSRG density file is *_OBDM.dat but NOT *_MP2_OBDM.dat.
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

LAMS = ['1', '0.5', '0.25', '0.125', '0.0625']

def find(rd_, suffix, exclude=None):
    for f in sorted(os.listdir(rd_)):
        if f.endswith(suffix) and not (exclude and f.endswith(exclude)):
            return os.path.join(rd_, f)

def runref(rd_):
    try:
        for t in open(os.path.join(rd_, 'args.txt')).read().split():
            if t.startswith('reference='): return t.split('=')[1]
    except OSError: pass

def rc0(rd_):
    try: return open(os.path.join(rd_, 'rc')).read().strip() == '0'
    except OSError: return False

def readout(rd_):
    """returns (EHF, EMP2 first occurrence, scale_residual or None) from out.txt"""
    p = os.path.join(rd_, 'out.txt')
    if not os.path.exists(p): return None, None, None
    ehf = emp2 = sc = None
    for l in open(p, errors='replace'):
        t = l.split()
        if len(t) >= 3 and t[1] == '=':
            try: v = float(t[2])
            except ValueError: continue
            if t[0] == 'EHF' and ehf is None: ehf = v
            elif t[0] == 'EMP2' and emp2 is None: emp2 = v
            elif t[0] == 'scale_residual' and sc is None: sc = v
    return ehf, emp2, sc

def need_scale(rd_, lam):
    ehf, emp2, sc = readout(rd_)
    if float(lam) != 1.0 and (sc is None or abs(sc - float(lam)) > 1e-12 * max(1.0, abs(float(lam)))):
        raise SystemExit(f"STOP: {rd_}: lambda={lam} but out.txt has no 'scale_residual = {lam}' (found {sc})")
    return ehf, emp2

def ratio(x, y):
    return x / y if y else float('nan')

def main():
    a = sys.argv[1:]
    ref = 'O16'
    if '--ref' in a:
        k = a.index('--ref'); ref = a[k + 1]; del a[k:k + 2]
    if a and a[0] == '--pair':
        print(HDR)
        print(row('NA', os.path.basename(a[1]), os.path.basename(a[2]), analyze(a[1], a[2], ref))); return
    root = a[0]
    print(HDR)
    got = {}
    for lam in LAMS:
        rm, ri = os.path.join(root, f't4_mp2_l{lam}'), os.path.join(root, f't4_im_l{lam}')
        if not (os.path.isdir(rm) and os.path.isdir(ri) and rc0(rm) and rc0(ri)):
            print(f"# lam={lam}: run missing or rc!=0, skipped"); continue
        fm = find(rm, '_MP2_OBDM.dat'); fi = find(ri, '_OBDM.dat', exclude='_MP2_OBDM.dat')
        if not (fm and fi): print(f"# lam={lam}: density file missing, skipped"); continue
        need_scale(rm, lam)
        ehf, emp2 = need_scale(ri, lam)
        res = analyze(fm, fi, runref(rm) or ref)
        print(row(lam, os.path.basename(rm), os.path.basename(ri), res))
        got[lam] = (res, ehf, emp2)
    if not got:
        print("T4 INCOMPLETE: no complete lambda pair found"); return
    ls = [l for l in LAMS if l in got]
    print("CHECK per lambda: lam EHF EMP2 EMP2/lam^2")
    ehfs = []; sc = []
    for l in ls:
        _, ehf, emp2 = got[l]
        s = emp2 / float(l) ** 2 if emp2 is not None else None
        print(f"CHECK lam={l} EHF={ehf} EMP2={emp2} EMP2/lam^2={s}")
        if ehf is not None: ehfs.append(ehf)
        if s is not None: sc.append(s)
    if ehfs: print(f"CHECK EHF spread (max-min) = {max(ehfs) - min(ehfs):.3e} MeV over {len(ehfs)} lambda")
    else: print("CHECK EHF: not found in out.txt")
    if sc: print(f"CHECK EMP2/lam^2 relative spread = {(max(sc) - min(sc)) / abs(sum(sc) / len(sc)):.3e} over {len(sc)} lambda")
    else: print("CHECK EMP2/lam^2: not found in out.txt")
    dev = max(max(abs(got[l][0][0] - 16.0), abs(got[l][0][1] - 16.0)) for l in ls)
    print(f"CHECK traces: largest |trace-16| (MP2 and IMSRG) = {dev:.3e}")
    print("ORDER lam_pair r_ratio d_hh_ratio d_pp_ratio d_ph_ratio(not a criterion)")
    steps = []
    for k in range(len(LAMS) - 1):
        l1, l2 = LAMS[k], LAMS[k + 1]
        if l1 in got and l2 in got:
            g1, g2 = got[l1][0], got[l2][0]
            rr = ratio(g1[4], g2[4])
            steps.append((l1, l2, rr, g1[4], g2[4]))
            print(f"ORDER {l1}/{l2} {rr:.4f} {ratio(g1[2]['hh'], g2[2]['hh']):.4f} "
                  f"{ratio(g1[2]['pp'], g2[2]['pp']):.4f} {ratio(g1[2]['ph'], g2[2]['ph']):.4f}")
    missing = [l for l in LAMS if l not in got]
    if missing:
        print(f"T4 INCOMPLETE: lambda missing: {','.join(missing)}"); return
    falls = all(s[3] > s[4] for s in steps)
    last = steps[-1][2]
    if not falls:
        bad = [f"{s[0]}->{s[1]}" for s in steps if not s[3] > s[4]]
        print(f"T4 FAIL: r_hhpp does not fall at step(s) {', '.join(bad)}")
    elif not last >= 1.7:
        print(f"T4 FAIL: last ratio r(0.125)/r(0.0625) = {last:.3f} < 1.7")
    else:
        print(f"T4 PASS: r_hhpp falls at every step, last ratio r(0.125)/r(0.0625) = {last:.3f} >= 1.7")

main()

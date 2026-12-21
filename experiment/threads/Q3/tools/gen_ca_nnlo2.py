#!/usr/bin/env python3
"""Q3 cycle 22 task A: as gen_ca_nnlo.py but A=40; run lines for q3-ca-nnlo2."""
import os, re, sys, glob
sys.path.insert(0, '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools')
import gen_nnlo as g
T = g.T
C = g.COMMON
ok = True
def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
if C.count('reference=O16') != 1 or C.count('valence_space=O16') != 1:
    print('FAIL reference/valence O16 not exactly once'); sys.exit(1)
if C.split().count('A=16') != 1:
    print('FAIL A=16 not exactly once in COMMON'); sys.exit(1)
C = C.replace(' A=16 ', ' A=40 ')
C = C.replace('reference=O16', 'reference=Ca40').replace('valence_space=O16', 'valence_space=Ca40')
DD = '/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/Ca40_NNLOsat_B0_ebig10_edens10'
fs = glob.glob(DD + '/*_OBDM.dat')
if len(fs) != 1:
    print('FAIL density files', fs); sys.exit(1)
DF = fs[0]
D = ' NAT_density_file=%s NAT_density_basis=HF' % DF
def basis(b, e):
    s = 'basis=NAT emax=10 emax_imsrg=%d' % e
    if b in ('B2x10', 'B5x10'): s += ' use_HF_reference_in_NAT=true'
    if b == 'B3x10': s += ' NAT_frozen=true'
    if b in ('B4x10', 'B5x10'): s += D
    return s
def n7(b, e):
    return 'n7-Ca40sat-%s-e%d-t4-E9 %s %s %s emax_3body_imsrg=4 e3max_imsrg=9 IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO' % (b, e, g.W, C, basis(b, e))
def i2(b, e):
    return 'i2-Ca40sat-%s-e%d %s %s %s' % (b, e, g.W, C, basis(b, e))
BS = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']
L = [i2(b, 6) for b in BS] + [i2(b, 8) for b in BS] + [n7(b, 6) for b in BS] + [n7(b, 8) for b in BS]
out = T + '/runsets/q3-ca-nnlo2.runs'
PREV = T + '/runsets/q3-ca-nnlo.runs'
old = set()
for f in glob.glob(T + '/runsets/*.runs'):
    if f not in (out, PREV): old |= {l.split()[0] for l in open(f) if l.strip()}
chk(len(L) == 20, '20 lines')
ids = [l.split()[0] for l in L]
chk(len(set(ids)) == 20 and not (set(ids) & old), 'ids distinct and new in runsets')
def has(l, k): return any(x.startswith(k) for x in l.split())
chk(all(has(l, 'reference=Ca40') and has(l, 'valence_space=Ca40') and 'emax=10' in l.split() and 'O16' not in l.replace('O16sat', '') for l in L), 'Ca40 reference/valence, emax=10, no O16')
chk(all('eta_criterion=1e-3' in l.split() and 'ds_0=0.01' in l.split() for l in L), 'eta_criterion, ds_0')
chk(all(('2bme=' + g.N2) in l and ('3bme=' + g.N3) in l for l in L), 'NNLOsat 2bme and 3bme in every line')
gg = True
for l in L:
    b = re.search(r'-(B\dx10)-', l.split()[0]).group(1)
    if has(l, 'NAT_density_file=') != (b in ('B4x10', 'B5x10')) or has(l, 'NAT_density_basis=HF') != (b in ('B4x10', 'B5x10')): gg = False
    if has(l, 'NAT_frozen=true') != (b == 'B3x10'): gg = False
    if has(l, 'use_HF_reference_in_NAT=true') != (b in ('B2x10', 'B5x10')): gg = False
chk(gg, 'density keys only B4/B5; NAT_frozen only B3; use_HF_reference only B2/B5')
chk(all(('emax_3body_imsrg=4' in l.split() and 'e3max_imsrg=9' in l.split() and 'imsrg3_n7=true' in l.split() and 'scratch=AUTO' in l.split()) == l.startswith('n7-') for l in L), 'N7 keys only in N7 lines')
chk(not any('omega_norm_max' in l for l in L), 'no omega_norm_max')
inp = open(DD + '/input.txt').read()
chk(('2bme=' + g.N2) in inp and ('3bme=' + g.N3) in inp, 'density input.txt has same 2bme and 3bme')
paths = set(re.findall(r'=(/\S+)', ' '.join(L))) | {g.W}
chk(all(os.path.exists(p) for p in paths), 'all paths exist (%d)' % len(paths))
ARGS = '/pscratch/sd/h/heinzm/nat-study/runs/Q1/hard10gpuCa/Ca40_NNLOsat_B0_ebig10_edens10/args.txt'
ref = open(ARGS).read().split()
chk(all(l.split().count('A=40') == 1 and 'A=16' not in l.split() for l in L), 'every line has A=40 exactly once, no A=16')
keys = ['A', 'reference', 'valence_space', 'hw', 'e3max', 'file3e1max', 'file3e2max', 'file3e3max', 'no2b_precision', 'emax']
miss = []
for k in keys:
    rv = [w for w in ref if w.startswith(k + '=')]
    if len(rv) != 1: miss.append(k + ':ref has %d' % len(rv)); continue
    for l in L:
        if rv[0] not in l.split(): miss.append(k + ' ' + l.split()[0] + ' ' + rv[0])
chk(not miss, 'words in common with Q1 Ca40 args.txt: ' + ' '.join(keys) + ' ' + str(miss[:3]))
prev = [l.rstrip('\n') for l in open(PREV) if l.strip()]
chk(len(prev) == 20 and all(a.replace(' A=16 ', ' A=40 ') == b for a, b in zip(prev, L)), 'differs from q3-ca-nnlo.runs only by A=16 -> A=40')
if ok: open(out, 'w').write('\n'.join(L) + '\n')
print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)

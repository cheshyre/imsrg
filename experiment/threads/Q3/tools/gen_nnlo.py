#!/usr/bin/env python3
"""Q3 cycle 17 task A: run lines for q3-nnlo-a and q3-nnlo-b (16O NNLOsat IMSRG(3)-N7, five bases) and checks."""
import os, re, sys, filecmp
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
src = [l for l in open(T + '/runsets/q3-n7t3-m.runs') if l.startswith('n7-O16-B2-e6-t4-E12 ')][0].strip()
a = src.split(' ', 1)[1]
COMMON = a[a.index('2bme='):a.index('valence_space=O16') + len('valence_space=O16')]
M2 = '/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz'
M3 = '/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin'
N2 = '/pscratch/sd/h/heinzm/MEs/NNLOsat/TwBME-HO_NN-only_N2LO_sat_bare_hw16.0_emax18_e2max36.me2j.gz'
N3 = '/pscratch/sd/h/heinzm/MEs/NNLOsat/NO2B_ThBME_N2LOsat_3NFJmax15_IS_hw16_ms18_36_24.stream.bin'
assert M2 in COMMON and M3 in COMMON
COMMON = COMMON.replace(M2, N2).replace(M3, N3)
DD = '/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_NNLOsat_B0_ebig10_edens10'
DF = DD + '/O16_NNLOsat_B0_ebig10_edens10_Rank0_OBDM.dat'
D = ' NAT_density_file=%s NAT_density_basis=HF' % DF
W = T + '/tools/imsrg_stack_d1c.sh'
def basis(b, e):
    s = 'basis=NAT emax=10 emax_imsrg=%d' % e
    if b in ('B2x10', 'B5x10'): s += ' use_HF_reference_in_NAT=true'
    if b == 'B3x10': s += ' NAT_frozen=true'
    if b in ('B4x10', 'B5x10'): s += D
    return s
def n7(b, e, t, E):
    return 'n7-O16sat-%s-e%d-t%d-E%d %s %s %s emax_3body_imsrg=%d e3max_imsrg=%d IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO' % (b, e, t, E, W, COMMON, basis(b, e), t, E)
def i2(b, e):
    return 'i2-O16sat-%s-e%d %s %s %s' % (b, e, W, COMMON, basis(b, e))
BS = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']
A = []
for kind, e, t, E in [('i2', 6, 0, 0), ('n', 6, 4, 9), ('i2', 4, 0, 0), ('i2', 8, 0, 0), ('n', 4, 4, 12), ('n', 6, 4, 12), ('n', 8, 4, 12), ('n', 6, 6, 9)]:
    A += [i2(b, e) if kind == 'i2' else n7(b, e, t, E) for b in BS]
B = [n7(b, 8, 6, 9) for b in BS] + [n7(b, 8, 4, 9) for b in BS]
sets = {'q3-nnlo-a': A, 'q3-nnlo-b': B}
if __name__ == '__main__':
    ok = True
    def chk(c, m):
        global ok
        print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
    for n, ls in sets.items():
        open('%s/runsets/%s.runs' % (T, n), 'w').write('\n'.join(ls) + '\n')
    chk([len(v) for v in sets.values()] == [40, 10], 'line counts %s' % [len(v) for v in sets.values()])
    allL = [l for v in sets.values() for l in v]
    ids = [l.split()[0] for l in allL]
    chk(len(set(ids)) == len(ids), 'ids distinct')
    def has(l, k): return any(x.startswith(k) for x in l.split())
    g = True
    for l in allL:
        b = re.search(r'-(B\dx10)-', l.split()[0]).group(1)
        if has(l, 'NAT_density_file=') != (b in ('B4x10', 'B5x10')) or has(l, 'NAT_density_basis=HF') != (b in ('B4x10', 'B5x10')): g = False; print('density', l.split()[0])
        if has(l, 'NAT_frozen=true') != (b == 'B3x10'): g = False; print('frozen', l.split()[0])
        if has(l, 'use_HF_reference_in_NAT=true') != (b in ('B2x10', 'B5x10')): g = False; print('hfref', l.split()[0])
    chk(g, 'density keys only in B4/B5; NAT_frozen only B3; use_HF_reference only B2/B5')
    chk(all('eta_criterion=1e-3' in l.split() and 'ds_0=0.01' in l.split() for l in allL), 'eta_criterion and ds_0 in every line')
    chk(not any('1820_EM_magic' in l for l in allL), 'no 1820_EM_magic path')
    paths = set(re.findall(r'=(/\S+)', ' '.join(allL))) | {W}
    chk(all(os.path.exists(p) for p in paths), 'all input files exist (%d paths)' % len(paths))
    inp = open(DD + '/input.txt').read()
    chk(('2bme=' + N2) in inp and ('3bme=' + N3) in inp, 'density input.txt has same 2bme and 3bme')
    Q = '/pscratch/sd/h/heinzm/nat-study/runs/Q2/ns10s/'
    def words(f):
        return [w for w in open(Q + f + '/args.txt').read().split() if w.startswith(('basis=', 'emax=', 'emax_imsrg=', 'NAT_', 'use_HF'))]
    def mine(rid):
        l = [x for x in allL if x.startswith(rid + ' ')][0]
        return [w for w in l.split()[2:] if w.startswith(('basis=', 'emax=', 'emax_imsrg=', 'NAT_', 'use_HF'))]
    for f, rid in [('nnlosat_o16_B3_eb10_es6_ns', 'i2-O16sat-B3x10-e6'), ('nnlosat_o16_B5_eb10_es6_ns', 'i2-O16sat-B5x10-e6')]:
        w = words(f); w2 = [x for x in w if not x.startswith('NAT_density_file=')]; m2 = [x for x in mine(rid) if not x.startswith('NAT_density_file=')]
        chk(sorted(w2) == sorted(m2), 'basis words of %s agree with Q2 %s' % (rid, f))
    q5 = [x for x in words('nnlosat_o16_B5_eb10_es6_ns') if x.startswith('NAT_density_file=')][0].split('=')[1]
    chk(filecmp.cmp(q5, DF, shallow=False), 'density files identical (cmp)')
    print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)

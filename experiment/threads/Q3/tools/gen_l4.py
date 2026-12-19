#!/usr/bin/env python3
"""Q3 cycle 12 task A: build run lines for q3-l4, q3-l4-xl6, q3-l4-xl8 and check them."""
import os, re, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
src = [l for l in open(T + '/runsets/q3-n7t3-m.runs') if l.startswith('n7-O16-B2-e6-t4-E12 ')][0].strip()
a = src.split(' ', 1)[1]
COMMON = a[a.index('2bme='):a.index('valence_space=O16') + len('valence_space=O16')]
DF = '/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig12_edens12/O16_EM1820_B0_ebig12_edens12_Rank0_OBDM.dat'
DT = '/pscratch/sd/h/heinzm/nat-study/runs/Q1/mp2e10/O16_EM1820_MP2_e12/O16_EM1820_MP2_e12_Rank0_C_HO2HF.mat'
D = ' NAT_density_file=%s NAT_density_basis=transform NAT_density_transform=%s NAT_density_emax=12' % (DF, DT)
W1C, W1, W2 = T + '/tools/imsrg_stack_d1c.sh', T + '/tools/imsrg_stack_d1.sh', T + '/tools/imsrg_stack_d2.sh'
def basis(b, e):
    if b == 'B1': return 'basis=NAT emax=14 emax_imsrg=%d' % e
    if b == 'B2': return 'basis=NAT use_HF_reference_in_NAT=true emax=14 emax_imsrg=%d' % e
    if b == 'B4x14': return basis('B1', e) + D
    if b == 'B5x14': return basis('B2', e) + D
    if b == 'B0': return 'basis=HF emax=%d' % e
def n7(b, e, t, E, w=W1C, extra=''):
    rid = 'n7-O16-%s-e%d-t%d-E%d' % (b, e, t, E)
    return '%s %s %s %s emax_3body_imsrg=%d e3max_imsrg=%d IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO%s' % (rid, w, COMMON, basis(b, e), t, E, extra)
def i2(b, e):
    return 'i2-O16-%s-e%d %s %s %s' % (b, e, W1C, COMMON, basis(b, e))
def spl(b):
    for l in open(T + '/runsets/q3-spl-n7.runs'):
        if l.startswith('wns-n7-O16-%sx8-e6-t4-E8 ' % b):
            rid, args = l.strip().split(' ', 1)
            return '%s %s %s' % (rid.replace('-e6-', '-e4-'), W1, args.replace('emax_imsrg=6', 'emax_imsrg=4'))
X = ['B4x14', 'B5x14']; XB = ['B1'] + X
L4 = [i2(b, e) for b in X for e in (4, 6, 8)] if False else []
L4 += [i2(b, e) for b in X for e in (4, 6, 8)]
L4 += [n7(b, 4, 4, 12) for b in X]
for (t, E, e) in [(4, 12, 6), (4, 12, 8), (6, 9, 6), (6, 9, 8), (4, 9, 6), (4, 9, 8)]:
    L4 += [n7(b, e, t, E) for b in XB]
L4 += [n7(b, 8, 4, 10) for b in X]
L4 += [spl('B2'), spl('B5')]
L4 += [i2(b, 10) for b in X]
L4 += [n7(b, 10, 4, 12) for b in XB]
L4 += [n7(b, 10, 6, 9) for b in X]
XL6 = [n7(b, 6, 6, 12) for b in XB]
XL6.append(n7('B2', 6, 6, 12, W2, ' threebody_cut=occnat threebody_cut_eps=1e-8 threebody_cut_write=kept.txt').replace('n7-O16-B2-e6-t6-E12', 'c1e-8-n7-O16-B2-e6-t6-E12', 1))
XL8 = [n7(b, 8, 6, 12) for b in XB] + [n7('B0', 10, 6, 12)]
sets = {'q3-l4': L4, 'q3-l4-xl6': XL6, 'q3-l4-xl8': XL8}
if __name__ == '__main__':
    ok = True
    def chk(c, m):
        global ok
        print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
    for n, ls in sets.items():
        open('%s/runsets/%s.runs' % (T, n), 'w').write('\n'.join(ls) + '\n')
    chk([len(v) for v in sets.values()] == [37, 4, 4], 'line counts %s' % [len(v) for v in sets.values()])
    allL = [l for v in sets.values() for l in v]
    ids = [l.split()[0] for l in allL]
    chk(len(set(ids)) == len(ids), 'ids distinct')
    good = True
    for l in allL:
        w = l.split(); rid = w[0]
        isx = bool(re.search(r'-B[45]x14-', rid))
        has = ('NAT_density_file=' + DF in w) and ('NAT_density_transform=' + DT in w) and 'NAT_density_emax=12' in w
        if isx != has: good = False; print('density mismatch', rid)
        if (not isx) and any(x.startswith('NAT_density_transform=') for x in w): good = False; print('stray transform', rid)
        if 'eta_criterion=1e-3' not in w or 'ds_0=0.01' not in w: good = False; print('missing eta/ds', rid)
    chk(good, 'density/eta/ds checks')
    chk(os.path.exists(DF) and os.path.exists(DT), 'both D files exist')
    def refline(f, rid):
        for l in open(T + '/runsets/' + f):
            if l.startswith(rid + ' '): return l.strip().split(' ', 1)[1].split()
    for rid, f, b, e, t, E in [('n7-O16-B2-e6-t4-E12', 'q3-n7t3-m.runs', 'B2', 6, 4, 12), ('n7-O16-B2-e10-t6-E9', 'q3-n7t4-l.runs', 'B2', 10, 6, 9), ('n7-O16-B0-e10-t6-E9', 'q3-n7t4-l.runs', 'B0', 10, 6, 9)]:
        mine = n7(b, e, t, E).split(' ', 2)[2].split()
        chk(set(mine) == set(refline(f, rid)), 'word set equal to ' + rid)
    print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)

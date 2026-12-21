#!/usr/bin/env python3
"""Q3-21-B: emax=4 emax_imsrg=4 test of 16O NNLOsat, bases B0..B3, IMSRG(2) and N7 (4,12), with and without Omega splitting."""
import os, re, sys
sys.path.insert(0, '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools')
from gen_nnlo import COMMON, W, N2, N3, T
# B0 basis keys from the B0 lines of q3-n7t3-m.runs
b0 = set()
for l in open(T + '/runsets/q3-n7t3-m.runs'):
    if re.match(r'^\S*-B0-', l):
        b0.add(tuple(w for w in l.split()[2:] if w.startswith(('basis=', 'NAT_', 'use_HF'))))
assert len(b0) == 1, b0
B0 = ' '.join(b0.pop())
KEYS = {'B0': B0, 'B1': 'basis=NAT', 'B2': 'basis=NAT use_HF_reference_in_NAT=true', 'B3': 'basis=NAT NAT_frozen=true'}
def i2(b): return 'i2-O16sat-%se4-e4 %s %s %s emax=4 emax_imsrg=4' % (b, W, COMMON, KEYS[b])
def n7(b): return 'n7-O16sat-%se4-e4-t4-E12 %s %s %s emax=4 emax_imsrg=4 emax_3body_imsrg=4 e3max_imsrg=12 IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO' % (b, W, COMMON, KEYS[b])
def wns(l): return 'wns-' + l + ' omega_norm_max=50000'
Bs = ['B0', 'B1', 'B2', 'B3']
I = [i2(b) for b in Bs]; N = [n7(b) for b in Bs]
L = I + [wns(x) for x in I] + [wns(x) for x in N] + N
out = T + '/runsets/q3-e4test.runs'
if __name__ == '__main__':
    ok = True
    def chk(c, m):
        global ok
        print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
    chk(not os.path.exists(out), 'run file does not exist yet')
    existing = set()
    for f in os.listdir(T + '/runsets'):
        for l in open(T + '/runsets/' + f):
            if l.strip(): existing.add(l.split()[0])
    ids = [l.split()[0] for l in L]
    chk(len(L) == 16, '16 lines')
    chk(len(set(ids)) == 16 and not (set(ids) & existing), 'ids distinct and new')
    g = True
    for l in L:
        w = l.split(); p = w[0]
        c = (w.count('emax=4') == 1 and w.count('emax_imsrg=4') == 1 and 'eta_criterion=1e-3' in w and 'ds_0=0.01' in w
             and ('2bme=' + N2) in w and ('3bme=' + N3) in w and not any(x.startswith('NAT_density_file') for x in w)
             and (any(x.startswith('omega_norm_max=') for x in w) == p.startswith('wns-')))
        if '-n7-' in p or p.startswith('n7-'):
            c = c and 'imsrg3_n7=true' in w and 'scratch=AUTO' in w and 'emax_3body_imsrg=4' in w and 'e3max_imsrg=12' in w
        if not c: g = False; print('bad line', p)
    chk(g, 'per-line checks')
    chk(sum(1 for i in ids if i.startswith('wns-n7')) == 4 and sum(1 for i in ids if i.startswith('n7')) == 4 and sum(1 for i in ids if 'i2-' in i) == 8, 'composition 8 i2, 4 wns n7, 4 n7')
    chk(all(os.path.exists(p) for p in set(re.findall(r'=(/\S+)', ' '.join(L))) | {W}), 'all paths exist')
    print('B0 keys:', B0)
    if ok: open(out, 'w').write('\n'.join(L) + '\n')
    print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)

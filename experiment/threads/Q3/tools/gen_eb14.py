#!/usr/bin/env python3
"""Q3 cycle 25 task B: q3-eb14.runs (18 lines), built only by editing lines of q3-ca-nnlo2.runs and q3-l4.runs."""
import os, re, glob, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
Q5 = '/pscratch/sd/h/heinzm/nat-study/runs/Q5/onerun/nnlosat_ca40_B5f_eb14_tb10_es8_w1/args.txt'
def rd(f): return {l.split()[0]: l.rstrip('\n') for l in open(T + '/runsets/' + f) if l.strip()}
ca, l4 = rd('q3-ca-nnlo2.runs'), rd('q3-l4.runs')
q5w = open(Q5).read().split()
DW = [w for w in q5w if w.startswith('NAT_density_')]
ok = True
def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
def ca_line(sid, b, e):
    src = ca[sid]; w = src.split()
    nid = sid.replace('B3x10', b + 'x14').replace('-e8', '-e%d' % e)
    assert w.count('emax=10') == 1 and w.count('emax_imsrg=8') == 1 and w.count('NAT_frozen=true') == 1
    w = [x.replace('emax=10', 'emax=14').replace('emax_imsrg=8', 'emax_imsrg=%d' % e) for x in w]
    w[0] = nid
    if b == 'BF':
        i = w.index('NAT_frozen=true'); w[i+1:i+1] = DW
    return ' '.join(w)
def o_line(sid, e):
    w = l4[sid].split()
    nid = sid.replace('B5x14', 'B3x14').replace('-e%d' % (6 if e == 6 else 8), '-e%d' % e)
    w = [x for x in w if x != 'use_HF_reference_in_NAT=true' and not x.startswith('NAT_density_')]
    i = w.index('basis=NAT'); w.insert(i+1, 'NAT_frozen=true')
    w[0] = nid
    return ' '.join(w)
def cai(b, e): return ca_line('i2-Ca40sat-B3x10-e8', b, e)
def can(b, e): return ca_line('n7-Ca40sat-B3x10-e8-t4-E9', b, e)
def oi(e): return o_line('i2-O16-B5x14-e%d' % e, e)
def on(t, E, e): return o_line('n7-O16-B5x14-e%d-t%d-E%d' % (e, t, E), e)
L = [cai(b, e) for e in (6, 8, 10) for b in ('B3', 'BF')]
L += [oi(6), oi(8)]
L += [can(b, 10) for b in ('B3', 'BF')] + [can(b, 8) for b in ('B3', 'BF')]
L += [on(6, 9, 8), on(6, 9, 6)] + [can(b, 6) for b in ('B3', 'BF')] + [on(4, 12, 8), on(4, 12, 6)]
out = T + '/runsets/q3-eb14.runs'
old = set()
for f in glob.glob(T + '/runsets/*.runs'):
    if f != out: old |= {l.split()[0] for l in open(f) if l.strip()}
ids = [l.split()[0] for l in L]
chk(len(L) == 18, '18 lines (%d)' % len(L))
chk(len(set(ids)) == 18 and not (set(ids) & old), 'ids distinct and not in any other runset')
chk(all(l.split().count('emax=14') == 1 for l in L), 'emax=14 once per line')
chk(all(l.split().count('emax_imsrg=%s' % re.search(r'-e(\d+)', l.split()[0]).group(1)) == 1 and sum(x.startswith('emax_imsrg=') for x in l.split()) == 1 for l in L), 'emax_imsrg equals e in id')
chk(all(('A=40' in l.split() and 'reference=Ca40' in l.split()) if 'Ca40sat' in l.split()[0] else ('A=16' in l.split() and 'reference=O16' in l.split()) for l in L), 'A/reference consistent with nucleus')
chk(all(l.split().count('NAT_frozen=true') == 1 for l in L), 'NAT_frozen=true in every line')
chk(all('use_HF_reference_in_NAT=true' not in l.split() for l in L), 'no use_HF_reference_in_NAT')
chk(len(DW) == 4, 'Q5 has 4 NAT_density_ words')
chk(all((l.split()[0].count('-BFx14-') == 1) == all(w in l.split() for w in DW) for l in L) and all(sum(x.startswith('NAT_density_') for x in l.split()) == (4 if '-BFx14-' in l.split()[0] else 0) for l in L), 'density words in BF lines only, equal to Q5')
chk(all('eta_criterion=1e-3' in l.split() and 'ds_0=0.01' in l.split() for l in L), 'eta_criterion and ds_0')
chk(all(not any(x.startswith('omega_norm_max') for x in l.split()) for l in L), 'no omega_norm_max')
chk(all(('scratch=AUTO' in l.split()) == l.split()[0].startswith('n7-') for l in L), 'scratch=AUTO in all N7 lines only')
chk(all(l.split()[1] == T + '/tools/imsrg_stack_d1c.sh' for l in L), 'wrapper in every line')
paths = set(re.findall(r'=(/\S+)', ' '.join(L))) | {l.split()[1] for l in L}
chk(all(os.path.exists(p) for p in paths), 'all paths exist (%d)' % len(paths))
if ok: open(out, 'w').write('\n'.join(L) + '\n')
print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)

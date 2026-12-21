#!/usr/bin/env python3
"""Q3 cycle 23 task E: q3-nnlo-e10.runs, built only by editing lines of existing runsets (emax_imsrg 8 -> 10)."""
import os, re, glob, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
def rd(f): return {l.split()[0]: l.rstrip('\n') for l in open(T + '/runsets/' + f) if l.strip()}
ca, ox = rd('q3-ca-nnlo2.runs'), rd('q3-nnlo-a.runs')
BS = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']
ok = True
def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
def ed(src, sid):
    nid = sid.replace('-e8', '-e10', 1)
    l = nid + src[sid][len(sid):]
    assert l.count('emax_imsrg=8') == 1
    return l.replace('emax_imsrg=8', 'emax_imsrg=10'), sid, src
items = [ed(ca, 'i2-Ca40sat-%s-e8' % b) for b in BS] + [ed(ox, 'i2-O16sat-%s-e8' % b) for b in BS]
items += [ed(ca, 'n7-Ca40sat-%s-e8-t4-E9' % b) for b in BS] + [ed(ox, 'n7-O16sat-%s-e8-t4-E12' % b) for b in BS]
L = [i[0] for i in items]
out = T + '/runsets/q3-nnlo-e10.runs'
old = set()
for f in glob.glob(T + '/runsets/*.runs'):
    if f != out: old |= {l.split()[0] for l in open(f) if l.strip()}
ids = [l.split()[0] for l in L]
chk(len(L) == 20, '20 lines (%d)' % len(L))
chk(len(set(ids)) == 20 and not (set(ids) & old), 'ids distinct and not in any other runset')
chk(all(l.split().count('emax=10') == 1 and l.split().count('emax_imsrg=10') == 1 for l in L), 'emax=10 and emax_imsrg=10 once per line')
chk(all(('A=40' in l.split() and 'reference=Ca40' in l.split()) if 'Ca40sat' in l.split()[0] else ('A=16' in l.split() and 'reference=O16' in l.split()) for l in L), 'A/reference consistent with nucleus')
chk(all(not any(x.startswith('omega_norm_max') for x in l.split()) for l in L), 'no omega_norm_max')
d = True
for l, s, src in items:
    a = [x for x in src[s].split()[1:] if not x.startswith('emax_imsrg=')]
    b = [x for x in l.split()[1:] if not x.startswith('emax_imsrg=')]
    if a != b or l.split()[0] != s.replace('-e8', '-e10', 1): d = False
chk(d, 'each line differs from source only in id and emax_imsrg')
paths = set(re.findall(r'=(/\S+)', ' '.join(L))) | {l.split()[1] for l in L}
chk(all(os.path.exists(p) for p in paths), 'all paths exist (%d)' % len(paths))
if ok:
    open(out, 'w').write('\n'.join(L) + '\n')
print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)

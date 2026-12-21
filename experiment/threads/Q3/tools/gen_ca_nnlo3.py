#!/usr/bin/env python3
"""Q3 cycle 23 task A: q3-ca-nnlo3.runs, built only by editing lines of q3-ca-nnlo2.runs."""
import os, re, glob, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
src = {l.split()[0]: l.rstrip('\n') for l in open(T + '/runsets/q3-ca-nnlo2.runs') if l.strip()}
BS = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']
B4 = BS[:4]
ok = True
def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
def wns(sid, extra=''):
    l = src[sid]; nid = 'wns-' + sid.split('-', 1)[1]
    return nid + l[len(sid):] + ' omega_norm_max=50000', sid
def e12(sid):
    l = src[sid]; nid = sid.replace('-t4-E9', '-t4-E12')
    l = nid + l[len(sid):]
    assert l.count('e3max_imsrg=9') == 1
    return l.replace('e3max_imsrg=9', 'e3max_imsrg=12'), sid
E = [(6,), (8,)]
items = []
for e in (6, 8):
    pass
items += [wns('i2-Ca40sat-%s-e%d' % (b, e)) for e in (6, 8) for b in B4]          # (a)
items += [e12('n7-Ca40sat-%s-e6-t4-E9' % b) for b in BS]                            # (b)
items += [wns('n7-Ca40sat-%s-e6-t4-E9' % b) for b in B4]                            # (c)
items += [e12('n7-Ca40sat-%s-e8-t4-E9' % b) for b in BS]                            # (d)
items += [wns('n7-Ca40sat-%s-e8-t4-E9' % b) for b in B4]                            # (e)
L = [i[0] for i in items]
out = T + '/runsets/q3-ca-nnlo3.runs'
old = set()
for f in glob.glob(T + '/runsets/*.runs'):
    if f != out: old |= {l.split()[0] for l in open(f) if l.strip()}
ids = [l.split()[0] for l in L]
chk(len(L) == 26, '26 lines (%d)' % len(L))
chk(len(set(ids)) == 26 and not (set(ids) & old), 'ids distinct and not in any other runset')
chk(all(l.split().count('A=40') == 1 and 'A=16' not in l.split() for l in L), 'A=40 once, no A=16')
chk(all(('omega_norm_max=50000' in l.split()) == l.startswith('wns-') and l.split().count('omega_norm_max=50000') <= 1 for l in L), 'omega_norm_max exactly in wns- lines')
chk(all(('e3max_imsrg=12' in l.split()) == ('-t4-E12' in l.split()[0]) for l in L) and sum('e3max_imsrg=12' in l.split() for l in L) == 10, 'e3max_imsrg=12 exactly in E12 lines (10)')
d = True
for l, s in items:
    a = src[s].split(); b = l.split()
    a = [x for x in a[1:] if not x.startswith('e3max_imsrg=')]
    b = [x for x in b[1:] if not x.startswith('e3max_imsrg=') and not x.startswith('omega_norm_max=')]
    if a != b: d = False
    if not l.startswith('wns-') and 'e3max_imsrg=9' in l.split(): d = False
chk(d, 'each line differs from source only in id, omega_norm_max, e3max_imsrg')
paths = set(re.findall(r'=(/\S+)', ' '.join(L))) | {l.split()[1] for l in L}
chk(all(os.path.exists(p) for p in paths), 'all paths exist (%d)' % len(paths))
if ok:
    open(out, 'w').write('\n'.join(L) + '\n')
print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)

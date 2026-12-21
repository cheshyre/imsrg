#!/usr/bin/env python3
"""Q3 cycle 25 task C: q3-nnlo-89.runs and q3-ca-69.runs, built only by editing lines of existing runsets."""
import os, re, glob, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
def rd(f): return {l.split()[0]: l.rstrip('\n') for l in open(T + '/runsets/' + f) if l.strip()}
ca, ox = rd('q3-ca-nnlo2.runs'), rd('q3-nnlo-b.runs')
BS = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']
ok = True
def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
def ed(src, sid, nid, old, new):
    l = nid + src[sid][len(sid):]
    if old:
        assert l.count(old) == 1
        l = l.replace(old, new)
    return (l, sid, src, old, new)
O = [ed(ox, 'n7-O16sat-%s-e8-t6-E9' % b, 'n7-O16sat-%s-e8-t8-E9' % b, 'emax_3body_imsrg=6', 'emax_3body_imsrg=8') for b in ['B1x10', 'B4x10', 'B3x10', 'B5x10']]
W = ' omega_norm_max=50000'
def addw(src, sid, nid):
    l = nid + src[sid][len(sid):] + W
    return (l, sid, src, None, None)
C = [addw(ca, 'i2-Ca40sat-B3x10-e%d' % e, 'wns-Ca40sat-B3x10-e%d' % e) for e in (6, 8)]
C += [ed(ca, 'n7-Ca40sat-%s-e8-t4-E9' % b, 'n7-Ca40sat-%s-e8-t6-E9' % b, 'emax_3body_imsrg=4', 'emax_3body_imsrg=6') for b in BS]
C += [addw(ca, 'n7-Ca40sat-B3x10-e%d-t4-E9' % e, 'wns-Ca40sat-B3x10-e%d-t4-E9' % e) for e in (8, 6)]
C += [ed(ca, 'n7-Ca40sat-%s-e6-t4-E9' % b, 'n7-Ca40sat-%s-e6-t6-E9' % b, 'emax_3body_imsrg=4', 'emax_3body_imsrg=6') for b in BS]
outs = {'q3-nnlo-89.runs': (O, 4, 16, 'O16'), 'q3-ca-69.runs': (C, 14, 40, 'Ca40')}
old = set()
for f in glob.glob(T + '/runsets/*.runs'):
    if os.path.basename(f) not in outs: old |= {l.split()[0] for l in open(f) if l.strip()}
for name, (items, n, A, ref) in outs.items():
    print('==', name)
    L = [i[0] for i in items]; ids = [l.split()[0] for l in L]
    chk(len(L) == n, '%d lines (%d)' % (n, len(L)))
    chk(len(set(ids)) == n and not (set(ids) & old), 'ids distinct and not in any other runset')
    chk(all(('A=%d' % A) in l.split() and ('reference=' + ref) in l.split() for l in L), 'A=%d, reference=%s' % (A, ref))
    chk(all(l.split().count('emax=10') == 1 for l in L), 'emax=10 once per line')
    def kv(l, k): return [x.split('=')[1] for x in l.split() if x.startswith(k + '=')]
    chk(all(kv(l, 'emax_imsrg') == [re.search(r'-e(\d+)', l.split()[0]).group(1)] for l in L), 'emax_imsrg equals e in id')
    def tE(l):
        m = re.search(r'-t(\d+)-E(\d+)', l.split()[0]); return m.groups() if m else None
    chk(all((tE(l) is None) or (kv(l, 'emax_3body_imsrg') == [tE(l)[0]] and kv(l, 'e3max_imsrg') == [tE(l)[1]]) for l in L), 'emax_3body_imsrg, e3max_imsrg equal t, E in id (where id has them)')
    chk(all((kv(l, 'omega_norm_max') == ['50000']) == l.split()[0].startswith('wns-') and len(kv(l, 'omega_norm_max')) <= 1 for l in L), 'omega_norm_max=50000 in wns lines and no other')
    d = True
    for l, s, src, o, nw in items:
        a = src[s].split()[1:]
        b = l.split()[1:]
        if o:
            a = [nw if x == o else x for x in a]
        else:
            a = a + ['omega_norm_max=50000']
        if a != b: d = False
    chk(d, 'each line differs from its source only in id and the named words')
    paths = set(re.findall(r'=(/\S+)', ' '.join(L))) | {l.split()[1] for l in L}
    chk(all(os.path.exists(p) for p in paths), 'all paths exist (%d)' % len(paths))
    outs[name] = L
if ok:
    for name, L in outs.items():
        open(T + '/runsets/' + name, 'w').write('\n'.join(L) + '\n')
print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)

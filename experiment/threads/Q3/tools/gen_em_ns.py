#!/usr/bin/env python3
"""Q3-19-C: 24 EM1.8/2.0 O16 no-split lines (prefix wns-, omega_norm_max=50000) built from finished runs."""
import os, re, shlex
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q3'
DENS = 'O16_EM1820_B0_ebig10_edens10_norm_Rank0_OBDM.dat'
def srcdir(kind, B, e):
    pos = B in ('B1x10', 'B2x10')
    if kind == 'i2':
        return '%s/%s/i2-O16-%s-e%d' % (R, 'q3-l3p3-s' if pos else 'q3-l3n3-s', B, e)
    s = 'q3-l3p3-l' if e == 8 else ('q3-l3p3-m' if pos else 'q3-l3n3-m')
    return '%s/%s/n7-O16-%s-e%d-t4-E12' % (R, s, B, e)
def get(d):
    """wrapper and argument string of a source run (args.txt, exe.txt or time.txt)"""
    a = open(d + '/args.txt').read().strip()
    if os.path.exists(d + '/exe.txt'):
        w = open(d + '/exe.txt').read().strip()
    else:
        m = re.search(r'Command being timed: "(.*)"', open(d + '/time.txt').read())
        toks = shlex.split(m.group(1))
        if toks[0] == 'taskset':
            toks = toks[3:]
        w = toks[0]
    return w, a
def kv(s):
    return set(s.split())
order = []
for B in ['B1x10', 'B4x10', 'B2x10', 'B5x10']:
    for kind, e in [('i2', 6), ('i2', 4), ('i2', 8), ('n7', 6), ('n7', 4), ('n7', 8)]:
        order.append((kind, B, e))
out, info, ok_rc, no_om = [], [], True, True
wr = set()
for kind, B, e in order:
    d = srcdir(kind, B, e)
    rcf = d + '/rc'
    ok_rc &= os.path.exists(rcf) and open(rcf).read().strip() == '0'
    w, a = get(d)
    no_om &= 'omega_norm_max' not in a
    toks = [t for t in a.split() if not t.startswith('intfile=') and not t.startswith('flowfile=')]
    toks = ['scratch=AUTO' if t.startswith('scratch=') else t for t in toks]
    rid = 'wns-%s-O16-%s-e%d' % (kind, B, e) + ('-t4-E12' if kind == 'n7' else '')
    out.append('%s %s %s omega_norm_max=50000' % (rid, w, ' '.join(toks)))
    info.append((rid, kind, B, a)); wr.add(w)
os.makedirs(T + '/runsets', exist_ok=True)
open(T + '/runsets/q3-em-ns.runs', 'w').write('\n'.join(out) + '\n')
c = [('24 lines', len(out) == 24),
     ('ids distinct', len(set(o.split(' ', 1)[0] for o in out)) == 24),
     ('every source rc 0', ok_rc),
     ('no source has omega_norm_max', no_om)]
diff_ok = True
for o, (rid, kind, B, a) in zip(out, info):
    new = set(o.split(' ', 2)[2].split())
    old = kv(a)
    gone = old - new; added = new - old
    g_ok = all(t.split('=')[0] in ('intfile', 'flowfile', 'scratch') for t in gone)
    a_ok = all(t.split('=')[0] in ('omega_norm_max', 'scratch') for t in added)
    diff_ok &= g_ok and a_ok and 'omega_norm_max=50000' in new
c.append(('differs only in omega_norm_max/intfile/flowfile/scratch', diff_ok))
n7 = [o for o in out if o.split(' ', 1)[0].startswith('wns-n7-')]
c.append(('12 N7 lines: imsrg3_n7=true, scratch=AUTO', len(n7) == 12 and all('imsrg3_n7=true' in o and 'scratch=AUTO' in o for o in n7)))
dens = True
for o in out:
    neg = ('B4x10' in o.split(' ', 1)[0] or 'B5x10' in o.split(' ', 1)[0])
    dens &= (DENS in o) == neg
c.append(('density file only in B4x10/B5x10 lines', dens))
for n, r in c:
    print(n, 'PASS' if r else 'FAIL')
print('wrappers:', sorted(wr))
print('ALL', 'PASS' if all(r for _, r in c) else 'FAIL')

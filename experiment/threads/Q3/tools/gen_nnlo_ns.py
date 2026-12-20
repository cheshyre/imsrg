#!/usr/bin/env python3
"""Q3-18-B: 24 lines of q3-nnlo-a.runs with prefix wns- and omega_norm_max=50000 appended."""
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
src = {}
for l in open(T + '/runsets/q3-nnlo-a.runs'):
    l = l.rstrip('\n')
    if l.strip() and not l.startswith('#'):
        src[l.split(' ', 1)[0]] = l
order = []
for B in ['B1x10', 'B4x10', 'B2x10', 'B5x10']:
    for e in ['e6', 'e4', 'e8']:
        order.append('i2-O16sat-%s-%s' % (B, e))
    for e in ['e6', 'e4', 'e8']:
        order.append('n7-O16sat-%s-%s-t4-E12' % (B, e))
ok = True
out = []
srclines = []
for rid in order:
    if rid not in src:
        print('missing', rid); ok = False; continue
    l = src[rid]; srclines.append(l)
    out.append('wns-' + l + ' omega_norm_max=50000')
open(T + '/runsets/q3-nnlo-ns.runs', 'w').write('\n'.join(out) + '\n')
c = []
c.append(('24 lines', len(out) == 24))
c.append(('ids distinct', len(set(o.split(' ', 1)[0] for o in out)) == 24))
c.append(('only prefix and key differ', all(o == 'wns-' + s + ' omega_norm_max=50000' for o, s in zip(out, srclines))))
c.append(('no source has omega_norm_max', not any('omega_norm_max' in s for s in srclines)))
n7 = [o for o in out if o.startswith('wns-n7-')]
c.append(('12 N7 lines with imsrg3_n7=true, scratch=AUTO', len(n7) == 12 and all('imsrg3_n7=true' in o and 'scratch=AUTO' in o for o in n7)))
for n, r in c:
    print(n, 'PASS' if r else 'FAIL')
print('ALL', 'PASS' if ok and all(r for _, r in c) else 'FAIL')

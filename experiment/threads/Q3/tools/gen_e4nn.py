#!/usr/bin/env python3
"""Q3-23-B: NN-only version of q3-e4test: 8 i2 lines and 4 default-splitting n7 lines, O16sat -> O16satNN, 3N input replaced by 3bme=none."""
import os, re, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
src = T + '/runsets/q3-e4test.runs'; out = T + '/runsets/q3-e4nn.runs'
RM = ('3bme=', '3bme_type=', 'file3e1max=', 'file3e2max=', 'file3e3max=', 'e3max=', 'no2b_precision=')
S = [l.rstrip('\n') for l in open(src) if l.strip()]
sel = [l for l in S if re.match(r'^(wns-)?i2-', l) or re.match(r'^n7-O16sat-B[0-3]e4-e4-t4-E12 ', l)]
def conv(l):
    w = l.split(); w[0] = w[0].replace('O16sat', 'O16satNN')
    o = []; done = False
    for x in w[1:]:
        if x.startswith(RM):
            if not done: o.append('3bme=none'); done = True
        else: o.append(x)
    return ' '.join([w[0]] + o)
L = [conv(l) for l in sel]
ok = True
def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m); ok = ok and c
chk(len(L) == 12, '12 lines')
existing = set()
for f in os.listdir(T + '/runsets'):
    if f == 'q3-e4nn.runs': continue
    for l in open(T + '/runsets/' + f):
        if l.strip(): existing.add(l.split()[0])
ids = [l.split()[0] for l in L]
chk(len(set(ids)) == 12 and not (set(ids) & existing), 'ids distinct, not in other runsets')
chk(all(l.split().count('3bme=none') == 1 and not any(x.startswith(RM) and x != '3bme=none' for x in l.split()) for l in L), '3bme=none once, no removed words')
chk(all(any(x.startswith('2bme=') for x in a.split()) and [x for x in a.split() if x.startswith('2bme=')] == [x for x in b.split() if x.startswith('2bme=')] for a, b in zip(L, sel)), '2bme unchanged')
def rest(l): return [x for x in l.split()[1:] if not x.startswith(RM)]
chk(all(rest(a) == [x for x in rest(b) if x != '3bme=none'] or rest(a) == rest(b) for a, b in zip(L, sel)), 'otherwise equal to source')
chk(all(os.path.exists(p) for p in set(re.findall(r'=(/\S+)', ' '.join(L))) | {L[0].split()[1]}), 'all paths exist')
if ok: open(out, 'w').write('\n'.join(L) + '\n')
print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)

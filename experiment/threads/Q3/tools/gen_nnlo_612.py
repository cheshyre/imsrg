#!/usr/bin/env python3
import glob, os, re
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
src = T + '/runsets/q3-nnlo-a.runs'
out = T + '/runsets/q3-nnlo-612.runs'
order = ['B1', 'B4', 'B3', 'B5']
lines = [l.rstrip('\n') for l in open(src) if l.strip() and not l.startswith('#')]
new, old = [], []
for b in order:
    sid = 'n7-O16sat-%sx10-e6-t6-E9 ' % b
    m = [l for l in lines if l.startswith(sid)]
    assert len(m) == 1, sid
    old.append(m[0])
    l = m[0].replace('emax_3body_imsrg=6 e3max_imsrg=9', 'emax_3body_imsrg=6 e3max_imsrg=12')
    new.append(l.replace(sid, 'n7-O16sat-%sx10-e6-t6-E12 ' % b, 1))
open(out, 'w').write('\n'.join(new) + '\n')
ok = True
def chk(name, c):
    global ok
    print(('PASS ' if c else 'FAIL ') + name); ok = ok and c
chk('4 lines', len(new) == 4)
ids = [l.split(' ')[0] for l in new]
others = ''.join(open(f).read() for f in glob.glob(T + '/runsets/*.runs') if os.path.abspath(f) != out)
chk('ids distinct and new', len(set(ids)) == 4 and not any(re.search(r'(^|\s)' + re.escape(i) + r'(\s|$)', others) for i in ids))
chk('differ only in id and e3max', all(n.split(' ', 1)[1].replace('e3max_imsrg=12', 'e3max_imsrg=9') == o.split(' ', 1)[1] and n.split(' ')[0] != o.split(' ')[0] for n, o in zip(new, old)))
chk('required flags', all(all(k in l.split() for k in ['imsrg3_n7=true', 'scratch=AUTO', 'eta_criterion=1e-3', 'ds_0=0.01']) for l in new))
chk('no omega_norm_max', not any('omega_norm_max' in l for l in new))
dens = True
for l in (new[1], new[3]):
    m = re.search(r'NAT_density_file=(\S+)', l)
    dens = dens and bool(m) and os.path.exists(m.group(1))
chk('B4/B5 density file', dens)
chk('B3 frozen', 'NAT_frozen=true' in new[2].split())
print('ALL PASS' if ok else 'SOME FAIL')

#!/usr/bin/env python3
"""Cycle 12: (1) set p12n: NNLOsat, 16O and 40Ca, e_big 12 -> 6, 8, 10, B1/B2 (arguments of Q4 same12h/same12) and B4/B5 (arguments of s12im), only emax_imsrg changed.
(2) run lists for the full-node jobs that replace the pending shared jobs; the 24 p14 runs that Q4's b45 has done are left out (compared by arguments and file content)."""
import glob, os, re, filecmp
R = '/pscratch/sd/h/heinzm/nat-study/runs/'; H = os.path.dirname(os.path.abspath(__file__)) + '/../runsets/'
new = []
for n in ('o16', 'ca40'):
    for b in ('B1', 'B2', 'B4', 'B5'):
        src = [p for p in glob.glob(R + f'Q4/same12*/nnlosat_{n}_{b}_eb12_es12') + glob.glob(R + f'Q2/s12im/nnlosat_{n}_{b}_eb12_ed10_es12')]
        assert len(src) == 1, (n, b, src)
        a = open(src[0] + '/args.txt').read().split()
        a = [x for x in a if not x.startswith(('intfile=', 'flowfile='))]
        assert a.count('emax_imsrg=12') == 1 and a.count('emax=12') == 1, a
        for es in (6, 8, 10):
            rid = f'nnlosat_{n}_{b}_eb12_' + ('ed10_' if b in ('B4', 'B5') else '') + f'es{es}'
            args = ' '.join(a).replace('emax_imsrg=12', f'emax_imsrg={es}')
            d = R + 'Q2/p12n/' + rid; os.makedirs(d, exist_ok=True)
            assert not os.path.exists(d + '/rc')
            open(d + '/args.txt', 'w').write(args + f' intfile={rid} flowfile={rid}.flow\n'); new.append('p12n/' + rid)
            open(H + 'p12n.runs', 'a').write(rid + ' ' + args + '\n')
def key(d):
    k, p = [], []
    for x in open(d + '/args.txt').read().split():
        if x.startswith(('intfile=', 'flowfile=')): continue
        if x.startswith(('NAT_density_file=', 'NAT_density_transform=')): p.append(x.split('=')[1]); x = x.split('=')[0]
        k.append(x)
    return tuple(sorted(k)), p
b45 = [key(d) for d in glob.glob(R + 'Q4/b45/*/') if open(d + 'rc').read().strip() == '0']
def todo(s, rx='.*'):
    o = []
    for d in sorted(glob.glob(R + f'Q2/{s}/*/')):
        if os.path.exists(d + 'rc') or not os.path.exists(d + 'args.txt'): continue
        k, p = key(d)
        if s.startswith('p14') and any(k == q and len(p) == len(r) and all(filecmp.cmp(x, y, False) for x, y in zip(p, r)) for q, r in b45): continue
        if re.search(rx, d.rstrip('/').split('/')[-1]): o.append(s + '/' + d.rstrip('/').split('/')[-1])
    return o
es = lambda l: sorted(l, key=lambda r: int(re.search(r'_es(\d+)', r).group(1)) if '_es' in r else 99)
ho = es(todo('p14ho'))
J = {'eq12': todo('s12im'), 'eq10': todo('ns10') + todo('s10', 'em1820|nnlosat') + todo('s10', 'em2|dn2'),
     'eb12': es(todo('p12s')) + es(new) + todo('r12'),
     'p14-o16': es(todo('p14o')), 'p14-ca40': es(todo('p14ca')),
     'p14-ho1': [r for r in ho if 'em2' in r][:8] + [r for r in ho if 'nnlosat' in r or 'dn2' in r], 'p14-ho2': [r for r in ho if 'em2' in r][8:],
     'p14-ca': es(todo('p14c48')) + es(todo('p14hca'))}
for j, l in J.items():
    open(H + f'full_{j}.txt', 'w').write('\n'.join(l) + '\n'); print(j, len(l))

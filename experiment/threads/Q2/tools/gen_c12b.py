#!/usr/bin/env python3
"""Cycle 12, second version of the run lists (replaces the lists of gen_c12.py except eq12). Changes:
(1) B4 with e_small <= e_dens does not depend on e_big (10 pairs e_big 10 and 14 equal to all digits): B4 copies of done or queued runs left out.
(2) EM2.0/2.0 and EM2.2/2.0 at e_big 14 dropped (director, cycle 5). (3) Frozen bases B3 and BF added for NNLOsat at e_big 12 and at 10 -> 10."""
import os, re
R = '/pscratch/sd/h/heinzm/nat-study/runs/'; H = os.path.dirname(os.path.abspath(__file__)) + '/../runsets/'
new = {}
def make(dst, src, es):
    a = [x for x in open(R + src + '/args.txt').read().split() if not x.startswith(('intfile=', 'flowfile=', 'use_HF_reference_in_NAT='))]
    old = [x for x in a if x.startswith('emax_imsrg=')]; assert len(old) == 1
    a[a.index(old[0])] = f'emax_imsrg={es}'
    if 'NAT_frozen=true' not in a: a.append('NAT_frozen=true')
    s, rid = dst.split('/'); d = R + 'Q2/' + dst; assert not os.path.exists(d + '/rc'); os.makedirs(d, exist_ok=True)
    open(d + '/args.txt', 'w').write(' '.join(a) + f' intfile={rid} flowfile={rid}.flow\n')
    new.setdefault(s, []).append(rid + ' ' + ' '.join(a)); return dst
eq10x = [make('s10/nnlosat_o16_B3_eb10_es10', 'Q2/fr10/nnlosat_o16_B3_eb10_es8', 10), make('s10/nnlosat_o16_BF_eb10_ed10_es10', 'Q2/fr10/nnlosat_o16_BF_eb10_ed10_es8', 10)]
fro, eq = [], []
for n in ('o16', 'ca40'):
    for es in (6, 8, 10):
        fro.append(make(f'p12n/nnlosat_{n}_B3_eb12_es{es}', f'Q4/same12h/nnlosat_{n}_B3_eb12_es12', es))
        fro.append(make(f'p12n/nnlosat_{n}_BF_eb12_ed10_es{es}', f'Q2/s12im/nnlosat_{n}_B4_eb12_ed10_es12', es))
    eq.append(make(f'p12n/nnlosat_{n}_BF_eb12_ed10_es12', f'Q2/s12im/nnlosat_{n}_B4_eb12_ed10_es12', 12))
for s, l in new.items(): open(H + f'{s}_frozen.runs', 'w').write('\n'.join(l) + '\n')
L = {k: open(H + f'full_{k}.txt').read().split() for k in ('eq10', 'eb12', 'p14-o16', 'p14-ca40', 'p14-ho1', 'p14-ho2', 'p14-ca')}
E = lambda r: int(re.search(r'_es(\d+)', r).group(1)); D = lambda r: int(re.search(r'_ed(\d+)', r).group(1))
dup = lambda r: '_B4_' in r and E(r) <= D(r)
eb = [r for r in L['eb12'] if not (r.startswith('p12n') and '_B4_' in r and r != 'p12n/nnlosat_ca40_B4_eb12_ed10_es10')]
r12 = [r for r in eb if r.startswith('r12')]
rest = sorted([r for r in eb if r not in r12] + fro, key=lambda r: (0 if 'nnlosat_o16' in r else 1, E(r)))
p = [r for k in ('p14-o16', 'p14-ca40', 'p14-ho1', 'p14-ho2', 'p14-ca') for r in L[k] if 'em20' not in r and 'em22' not in r and not dup(r)]
main = lambda r: r.startswith(('p14o/', 'p14ca/'))
o = {'eq10b': [r for r in L['eq10'] if 'nnlosat' in r] + eq10x + [r for r in L['eq10'] if 'nnlosat' not in r], 'eb12b': eq + r12 + rest,
     'p14a': sorted([r for r in p if main(r)], key=E), 'p14b': sorted([r for r in p if not main(r)], key=E)}
for k, l in o.items():
    open(H + f'full_{k}.txt', 'w').write('\n'.join(l) + '\n'); print(k, len(l), l if k.startswith('p14') else '')

#!/usr/bin/env python3
"""16O NNLOsat N7 reader. usage: nnlo_table.py TAG
Reads R/q3-nnlo-a, q3-nnlo-b (default splitting) and q3-nnlo-ns (no splitting, prefix wns-); only runs with rc == 0.
Writes T/data/nnlo_runs_TAG.csv, nnlo_dE_TAG.csv, nnlo_steps_TAG.csv. ||eta|| = sqrt(Eta_1^2+Eta_2^2+Eta_3^2) of the last flow row.
Python 3.6, standard library only."""
import csv, math, os, re, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q3'
SETS = ['q3-nnlo-a', 'q3-nnlo-b', 'q3-nnlo-ns']
ID = re.compile(r'^(wns-)?(i2|n7)-O16sat-(B\d)x10-e(\d+)(?:-t(\d+)-E(\d+))?$')
tag = sys.argv[1]

def wall(d):
    try:
        for l in open(os.path.join(d, 'time.txt'), errors='replace'):
            m = re.search(r'Elapsed \(wall clock\) time.*?: ([\d:.]+)', l)
            if m:
                t = 0.0
                for x in m.group(1).split(':'):
                    t = t * 60 + float(x)
                return t
    except IOError:
        pass
    return ''

def read(d):
    out = open(os.path.join(d, 'out.txt'), errors='replace').read().split('\n')
    core = ''; n = 0; s = ''; eta = ''; dens = ''
    for l in out:
        if l.startswith('Core Energy ='):
            core = l.split('=')[1].strip()
        f = l.split()
        if len(f) >= 15 and re.match(r'^\d+$', f[0]) and re.match(r'^-?\d+\.\d+$', f[1]) and '/' in l:
            n = int(f[0]); s = f[1]
            try:
                eta = '%.3e' % math.sqrt(sum(float(f[k]) ** 2 for k in (8, 9, 10)))
            except ValueError:
                pass
        if l.startswith('ReadDensityMatrix: read') or l.startswith('ReadDensityMatrix: trace'):
            dens += l.strip()[:200] + ' | '
    return core, n, s, eta, dens

rows = []
for sname in SETS:
    sd = os.path.join(R, sname)
    if not os.path.isdir(sd):
        continue
    for rid in sorted(os.listdir(sd)):
        d = os.path.join(sd, rid)
        m = ID.match(rid)
        if not m or not os.path.exists(os.path.join(d, 'rc')) or open(os.path.join(d, 'rc')).read().strip() != '0':
            continue
        core, n, s, eta, dens = read(d)
        rows.append(dict(id=rid, scheme='none' if m.group(1) else 'default', kind=m.group(2), basis=m.group(3),
                         e_small=int(m.group(4)), t=m.group(5) or '', E=m.group(6) or '', core_energy=core,
                         n_flow_steps=n, last_s=s, last_eta=eta, wall_s=wall(d), run_dir=d, density_read=dens))
F = ['id', 'scheme', 'basis', 'e_small', 't', 'E', 'core_energy', 'n_flow_steps', 'last_s', 'last_eta', 'wall_s', 'run_dir']
def wr(name, hdr, data):
    with open(os.path.join(T, 'data', name), 'w') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(hdr)
        for r in data:
            w.writerow(r)
wr('nnlo_runs_%s.csv' % tag, F, [[r[k] for k in F] for r in rows])

i2 = {(r['scheme'], r['basis'], r['e_small']): r for r in rows if r['kind'] == 'i2' and r['core_energy']}
dE = {}; dr = []
for r in rows:
    if r['kind'] != 'n7' or not r['core_energy']:
        continue
    p = i2.get((r['scheme'], r['basis'], r['e_small']))
    if p is None:
        print('no finished partner:', r['id'])
        continue
    v = float(r['core_energy']) - float(p['core_energy'])
    dE[(r['scheme'], r['basis'], r['e_small'], int(r['t']), int(r['E']))] = v
    dr.append([r['id'], r['scheme'], r['basis'], r['e_small'], r['t'], r['E'], r['core_energy'], p['core_energy'],
               '%.6f' % v, r['run_dir'], p['run_dir']])
wr('nnlo_dE_%s.csv' % tag, ['id', 'scheme', 'basis', 'e_small', 't', 'E', 'E_N7', 'E_IMSRG2', 'dE_N7', 'run_dir_N7', 'run_dir_IMSRG2'], dr)

st = {}
for sc in ('default', 'none'):
    for b in ('B1', 'B2', 'B3', 'B4', 'B5'):
        for name, a, c in [('e4->e6 (4,12)', (4, 4, 12), (6, 4, 12)), ('e6->e8 (4,12)', (6, 4, 12), (8, 4, 12)),
                           ('e6->e8 (4,9)', (6, 4, 9), (8, 4, 9)),
                           ('(4,9)->(4,12) at e6', (6, 4, 9), (6, 4, 12)), ('(4,9)->(6,9) at e6', (6, 4, 9), (6, 6, 9)),
                           ('(4,9)->(4,12) at e8', (8, 4, 9), (8, 4, 12)), ('(4,9)->(6,9) at e8', (8, 4, 9), (8, 6, 9))]:
            x = dE.get((sc, b, a[0], a[1], a[2])); y = dE.get((sc, b, c[0], c[1], c[2]))
            if x is not None and y is not None:
                st[(sc, b, name)] = (y - x, x, y)
sr = [[sc, b, name, '%.6f' % v[1], '%.6f' % v[2], '%.6f' % v[0], ''] for (sc, b, name), v in sorted(st.items())]
for sc in ('default', 'none'):
    for name in sorted(set(k[2] for k in st)):
        for lab, p, q in [('|B4|-|B1|', 'B4', 'B1'), ('|B5|-|B2|', 'B5', 'B2'), ('|B3|-|B5|', 'B3', 'B5')]:
            a = st.get((sc, p, name)); c = st.get((sc, q, name))
            if a and c:
                sr.append([sc, lab, name, '', '', '', '%.6f' % (abs(a[0]) - abs(c[0]))])
wr('nnlo_steps_%s.csv' % tag, ['scheme', 'basis_or_diff', 'step', 'dE_from', 'dE_to', 'step_value', 'abs_diff'], sr)
print('runs', len(rows), 'dE rows', len(dr), 'step rows', len(sr))

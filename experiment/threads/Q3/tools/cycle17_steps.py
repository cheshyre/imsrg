#!/usr/bin/env python3
"""Steps of dE_N7 for matched basis pairs (cycle 17, task B). Standard library only."""
import csv
D = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/'
FAM = {8: ['B1x8', 'B4x8', 'B2x8', 'B5x8'],
       10: ['B1x10', 'B4x10', 'B2x10', 'B5x10'],
       14: ['B1', 'B4x14', 'B2', 'B5x14']}
dE = {}
for r in csv.DictReader(open(D + 'n7_correction_cycle17.csv')):
    if not r['run_id'].startswith('n7-'):
        continue
    dE[(r['basis'], int(r['e_small']), int(r['emax_3body_imsrg']), int(r['e3max_imsrg']))] = float(r['dE_N7'])

def g(b, e, t, E):
    return dE.get((b, e, t, E))

rows = []
for eb, bases in sorted(FAM.items()):
    for b in bases:
        for (t, E) in [(4, 9), (4, 12), (6, 9)]:
            for e0, e1 in [(4, 6), (6, 8), (8, 10)]:
                a, c = g(b, e0, t, E), g(b, e1, t, E)
                if a is not None and c is not None:
                    rows.append((b, eb, 'e_small', 'e%d(%d,%d)' % (e0, t, E), 'e%d(%d,%d)' % (e1, t, E), e0 if False else '%d-%d' % (e0, e1), a, c))
        for es in (6, 8):
            for (t0, E0), (t1, E1) in [((4, 9), (4, 12)), ((4, 9), (6, 9)), ((6, 9), (6, 12)), ((4, 12), (6, 12))]:
                a, c = g(b, es, t0, E0), g(b, es, t1, E1)
                if a is not None and c is not None:
                    rows.append((b, eb, 'truncation', '(%d,%d)' % (t0, E0), '(%d,%d)' % (t1, E1), es, a, c))
step = {}
with open(D + 'steps_cycle17.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['basis', 'e_big', 'kind', 'from', 'to', 'e_small', 'dE_from', 'dE_to', 'step'])
    for b, eb, k, fr, to, es, a, c in rows:
        s = c - a
        step[(b, eb, k, fr, to, es)] = s
        w.writerow([b, eb, k, fr, to, es, '%.6f' % a, '%.6f' % c, '%.4f' % s])
with open(D + 'steps_pairs_cycle17.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['e_big', 'kind', 'from', 'to', 'e_small', 'pair', 'step_dens', 'step_ref', 'absdens_minus_absref'])
    for (b, eb, k, fr, to, es), s in sorted(step.items(), key=lambda x: (x[0][1], x[0][2], x[0][5], x[0][3], x[0][4], x[0][0])):
        bs = FAM[eb]
        for dens, ref, name in [(bs[1], bs[0], 'B4-B1'), (bs[3], bs[2], 'B5-B2')]:
            if b == dens:
                sr = step.get((ref, eb, k, fr, to, es))
                if sr is not None:
                    w.writerow([eb, k, fr, to, es, name, '%.4f' % s, '%.4f' % sr, '%.4f' % (abs(s) - abs(sr))])

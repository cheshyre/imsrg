import csv, os, sys
T = '/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3'
D = T + '/data/'
THR = 0.01
I2 = {}   # (int,nuc,ebig,scheme,basis,e) -> (E, dir)
N7 = {}   # (int,nuc,ebig,space,scheme,basis,e) -> (E, dir, stated_dE)
warn = []

def put(dct, key, val, src):
    if key in dct and abs(dct[key][0] - val[0]) > 2e-6:
        warn.append('conflict %s %s old %.6f new %.6f (%s)' % (src, key, dct[key][0], val[0], dct[key][1]))
    dct.setdefault(key, val)

def rows(f):
    return list(csv.DictReader(open(D + f)))

def bn(b):
    return b.split('x')[0].split('-')[0]

# EM e_big 10, both schemes, space (4,12)
for r in rows('em_ns_cycle26.csv'):
    if r['kind'] != 'value': continue
    k = ('EM1.8/2.0', 'O16', 10, r['scheme'], r['basis'], int(r['e_small']))
    put(I2, k, (float(r['E_IMSRG2']), r['run_dir_IMSRG2']), 'em_ns')
    put(N7, k[:3] + ('(4,12)',) + k[3:], (float(r['E_N7']), r['run_dir_N7'], float(r['dE_N7'])), 'em_ns')
# EM e_big 14, default only, four spaces (step_612: B1,B2,B4x14,B5x14; labels follow eb14 = x14)
for r in rows('step_612_e8_cycle26.csv'):
    if r['kind'] != 'value' or r['basis'] not in ('B1', 'B2', 'B4x14', 'B5x14'): continue
    if not (r['status'].startswith('finished rc 0') or r['status'].startswith('from n7_correction')): continue
    b = bn(r['basis']); e = int(r['e_small'])
    put(I2, ('EM1.8/2.0', 'O16', 14, 'default', b, e), (float(r['E_IMSRG2']), r['run_dir_IMSRG2']), 'step612')
    put(N7, ('EM1.8/2.0', 'O16', 14, r['space'], 'default', b, e), (float(r['E_N7']), r['run_dir_N7'], float(r['dE_N7'])), 'step612')
# eb14: B3x14 (O16, Ca), plus cross-check of the others
for r in rows('eb14_cycle27.csv'):
    if r['kind'] != 'value' or r['quantity'] not in ('E_IMSRG2', 'E_N7', 'dE_N7'): continue
    if r['basis'] not in ('B1x14', 'B2x14', 'B3x14', 'B4x14', 'B5x14'): continue
    b = bn(r['basis']); e = int(r['e_small']); sp = r['space']
    nuc = 'Ca40' if '-Ca40' in r['run_dirs'] else 'O16'
    inter = 'NNLOsat' if nuc == 'Ca40' else 'EM1.8/2.0'
    if r['quantity'] == 'E_IMSRG2':
        put(I2, (inter, nuc, 14, 'default', b, e), (float(r['value']), r['run_dirs']), 'eb14')
    elif r['quantity'] == 'E_N7':
        key = (inter, nuc, 14, sp, 'default', b, e)
        st = N7.get(key)
        dE = None
        put(N7, key, (float(r['value']), r['run_dirs'], None), 'eb14')
# NNLOsat O16 e_big 10
for r in rows('nnlo_runs_cycle27.csv'):
    b = r['basis']; e = int(r['e_small']); sc = r['scheme']
    if r['id'].startswith('i2-') or r['id'].startswith('wns-i2'):
        put(I2, ('NNLOsat', 'O16', 10, sc, b, e), (float(r['core_energy']), r['run_dir']), 'nnlo_runs')
    else:
        sp = '(%s,%s)' % (r['t'], r['E'])
        put(N7, ('NNLOsat', 'O16', 10, sp, sc, b, e), (float(r['core_energy']), r['run_dir'], None), 'nnlo_runs')
for r in rows('o16_e10_cycle27.csv'):
    if r['kind'] != 'value' or r['quantity'] not in ('E_IMSRG2', 'E_N7') or r['e_small'] != '10': continue
    b = r['basis']
    if r['quantity'] == 'E_IMSRG2':
        put(I2, ('NNLOsat', 'O16', 10, 'default', b, 10), (float(r['value']), r['run_dirs']), 'o16_e10')
    else:
        put(N7, ('NNLOsat', 'O16', 10, '(4,12)', 'default', b, 10), (float(r['value']), r['run_dirs'], None), 'o16_e10')
for r in rows('nnlo89_cycle28.csv'):
    b = r['basis']; e = int(r['e_small'])
    if r['kind'] == 'N7':
        put(N7, ('NNLOsat', 'O16', 10, r['space'], 'default', b, e), (float(r['E']), r['run_dir'], float(r['dE_N7'])), 'nnlo89')
    else:
        put(I2, ('NNLOsat', 'O16', 10, 'default', b, e), (float(r['E']), r['run_dir']), 'nnlo89')
for r in rows('nnlo612_cycle28.csv'):
    if r['kind'] != 'value': continue
    put(N7, ('NNLOsat', 'O16', 10, r['space'], 'default', r['basis'], 6), (float(r['E_N7']), r['run_dir_N7'], float(r['dE_N7'])), 'nnlo612')
    put(I2, ('NNLOsat', 'O16', 10, 'default', r['basis'], 6), (float(r['E_IMSRG2']), r['run_dir_IMSRG2']), 'nnlo612')
# NNLOsat 40Ca e_big 10
for r in rows('ca_cycle28.csv'):
    sc, kd = r['scheme'].split(' ')
    b = r['basis']; e = int(r['e_small'])
    if kd == 'IMSRG2':
        put(I2, ('NNLOsat', 'Ca40', 10, sc, b, e), (float(r['E']), r['run_dir']), 'ca28')
    else:
        put(N7, ('NNLOsat', 'Ca40', 10, r['space'], sc, b, e), (float(r['E']), r['run_dir'], float(r['dE_N7'])), 'ca28')
for r in rows('ca69_cycle28.csv'):
    if not r['kind'].startswith('run') or r['finished'] != 'yes': continue
    b = r['basis']; e = int(r['e_small'])
    if r['kind'] == 'run I2':
        put(I2, ('NNLOsat', 'Ca40', 10, 'default', b, e), (float(r['E']), r['run_dir']), 'ca69')
    else:
        put(N7, ('NNLOsat', 'Ca40', 10, r['space'], 'default', b, e), (float(r['E']), r['run_dir'], None), 'ca69')
for r in rows('ca_e10_cycle27.csv'):
    if r['kind'] != 'value' or r['quantity'] not in ('E_IMSRG2', 'E_N7') or r['e_small'] != '10': continue
    if r['quantity'] == 'E_IMSRG2':
        put(I2, ('NNLOsat', 'Ca40', 10, 'default', r['basis'], 10), (float(r['value']), r['run_dirs']), 'ca_e10')
    else:
        put(N7, ('NNLOsat', 'Ca40', 10, '(4,9)', 'default', r['basis'], 10), (float(r['value']), r['run_dirs'], None), 'ca_e10')

# combine to dE
dE = {}  # (int,nuc,ebig,space,scheme,basis,e) -> (dE,E2,E7,dirN7,dirI2)
for k, (e7, d7, st) in N7.items():
    ik = (k[0], k[1], k[2], k[4], k[5], k[6])
    if ik not in I2: continue
    e2, d2 = I2[ik]
    de = e7 - e2
    if st is not None and abs(de - st) > 2e-6:
        warn.append('stated dE differs %s: derived %.6f stated %.6f' % (k, de, st))
    dE[k] = (de, e2, e7, d7, d2)

# table
tab = []
groups = {}
for k in dE:
    groups.setdefault(k[:6], []).append(k[6])
steps = {}  # (int,nuc,ebig,space,scheme,basis,e)->step dE
for g, es in sorted(groups.items()):
    es = sorted(es)
    for e in es:
        if e + 2 in es:
            a = dE[g + (e,)]; b = dE[g + (e + 2,)]
            st = b[0] - a[0]
            steps[g + (e,)] = st
            tab.append(list(g) + ['e%d->e%d' % (e, e + 2), '%.6f' % a[0], '%.6f' % b[0], '%.6f' % st,
                                  '%.6f' % (b[1] - a[1]), '%.6f' % (b[2] - a[2]),
                                  a[3] + ' ; ' + b[3] + ' ; ' + a[4] + ' ; ' + b[4]])
with open(D + 'charter_table.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['interaction', 'nucleus', 'e_big', 'space', 'scheme', 'basis', 'step', 'dE_N7(e)', 'dE_N7(e+2)',
                'step_dE_N7', 'step_E_IMSRG2', 'step_E_N7', 'run_dirs(N7e;N7e+2;I2e;I2e+2)'])
    w.writerows(tab)

# verdicts
def cls(d):
    return 'faster' if d < -THR else ('not faster' if d > THR else 'no difference')
def verdict(Ds):
    vals = list(Ds.values())
    if all(abs(x) < THR for x in vals): return 'no difference'
    if all(x < -THR for x in vals): return 'faster'
    if all(x > THR for x in vals): return 'not faster'
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if vals[i] * vals[j] < 0 and abs(vals[i] - vals[j]) > THR: return 'not separable from the splitting'
    return 'mixed (rule silent)'
out = []
for pair, (bd, bm) in (('B4-B1', ('B4', 'B1')), ('B5-B2', ('B5', 'B2'))):
    seen = set()
    for k in steps:
        if k[5] != bd: continue
        inter, nuc, eb, sp, sc, b, e = k
        kk = (inter, nuc, eb, sp, e)
        if kk in seen: continue
        seen.add(kk)
        Ds = {}; dirs = []
        for s in ('default', 'none'):
            kd = (inter, nuc, eb, sp, s, bd, e); km = (inter, nuc, eb, sp, s, bm, e)
            if kd in steps and km in steps:
                Ds[s] = abs(steps[kd]) - abs(steps[km])
        if not Ds: continue
        if 'none' in Ds:
            v = verdict(Ds); dflt = cls(Ds['default']) if 'default' in Ds else ''
        else:
            v = 'default only'; dflt = cls(Ds['default'])
        out.append([inter, nuc, eb, sp, 'e%d->e%d' % (e, e + 2), pair,
                    '%.6f' % Ds['default'] if 'default' in Ds else '', '%.6f' % Ds['none'] if 'none' in Ds else '', v, dflt])
out.sort()
with open(D + 'charter_verdicts.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['interaction', 'nucleus', 'e_big', 'space', 'step', 'pair', 'D_default', 'D_none', 'verdict', 'class_of_default_D'])
    w.writerows(out)
print('table rows', len(tab), 'verdict rows', len(out))
for x in warn: print('WARN', x)

import csv, os, sys, re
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

# ---- cycle 30 additions: 9 EM1.8/2.0 cases, read from out.txt (Core Energy, last line) of the run dirs below ----
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q3/'
def core(d):
    ce = None
    for l in open(d + '/out.txt', errors='ignore'):
        if 'Core Energy' in l:
            ce = float(l.split('=')[-1])
    return ce
def rc0(d):
    return os.path.exists(d + '/rc') and open(d + '/rc').read().strip() == '0'
skipped = []
def add_n7(eb, sp, b, e, dr):
    d = R + dr
    if not rc0(d) or core(d) is None:
        skipped.append(d); return
    E = core(d)
    k = ('EM1.8/2.0', 'O16', eb, sp, 'default', b, e)
    put(N7, k, (E, d, None), 'cycle30')
# (4,9) and (6,9) at e_big 10: N7 from q3-l3p4-s/-m/-l (I2 already in the table from q3-l3p3-s, q3-l3n3-s)
for b in ('B1', 'B2', 'B4', 'B5'):
    for e in (6, 8):
        add_n7(10, '(4,9)', b, e, 'q3-l3p4-s/n7-O16-B%sx10-e%d-t4-E9' % (b[1], e))
for b in ('B1', 'B2', 'B4', 'B5'):
    add_n7(10, '(6,9)', b, 6, 'q3-l3p4-m/n7-O16-B%sx10-e6-t6-E9' % b[1])
    add_n7(10, '(6,9)', b, 8, 'q3-l3p4-l/n7-O16-B%sx10-e8-t6-E9' % b[1])
# e_big 14 (4,12)
def nm(b, e, t, E):
    return 'n7-O16-%s-e%d-t%d-E%d' % ('B%sx14' % b[1] if b in ('B4', 'B5') else b, e, t, E)
n7src = {  # (basis, e) -> run dir of the (4,12) N7 run
 ('B1', 4): 'q3-n7t2-nat', ('B2', 4): 'q3-n7t2-nat', ('B4', 4): 'q3-l4', ('B5', 4): 'q3-l4',
 ('B1', 6): 'q3-l4', ('B2', 6): 'q3-n7t3-m', ('B4', 6): 'q3-l4', ('B5', 6): 'q3-l4',
 ('B1', 8): 'q3-l4', ('B2', 8): 'q3-n7t3-m', ('B4', 8): 'q3-l4', ('B5', 8): 'q3-l4',
 ('B1', 10): 'q3-l4', ('B2', 10): 'q3-n7t4-m', ('B4', 10): 'q3-l4', ('B5', 10): 'q3-l4'}
for (b, e), s in n7src.items():
    add_n7(14, '(4,12)', b, e, '%s/%s' % (s, nm(b, e, 4, 12)))
# e_big 14 (6,9) e8 -> e10, B2 and B5 only
add_n7(14, '(6,9)', 'B2', 8, 'q3-n7t3-l/n7-O16-B2-e8-t6-E9')
add_n7(14, '(6,9)', 'B2', 10, 'q3-n7t4-l/n7-O16-B2-e10-t6-E9')
add_n7(14, '(6,9)', 'B5', 8, 'q3-l4/n7-O16-B5x14-e8-t6-E9')
add_n7(14, '(6,9)', 'B5', 10, 'q3-l4/n7-O16-B5x14-e10-t6-E9')
# IMSRG(2) partners of e_big 14, default: q3-tri-nat (B1, B2), q3-l4 (B4x14, B5x14)
for b in ('B1', 'B2', 'B4', 'B5'):
    for e in (4, 6, 8, 10):
        dr = ('q3-tri-nat/tri-O16-%s-e%d' % (b, e)) if b in ('B1', 'B2') else ('q3-l4/i2-O16-%sx14-e%d' % (b, e))
        d = R + dr
        if rc0(d) and core(d) is not None:
            put(I2, ('EM1.8/2.0', 'O16', 14, 'default', b, e), (core(d), d), 'cycle30')
        else:
            skipped.append(d)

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

# ---- steps ----
groups = {}
for k in dE:
    groups.setdefault(k[:6], []).append(k[6])
steps = {}
for g, es in sorted(groups.items()):
    es = sorted(es)
    for e in es:
        if e + 2 in es:
            steps[g + (e,)] = dE[g + (e + 2,)][0] - dE[g + (e,)][0]

# ---- per-run info: build, rc, Omega splits ----
def dirs_of(s):
    return re.findall(r'/pscratch/[^ ;,]+', s)
_job = {}
def wrapper_of(d):
    p = os.path.join(d, 'exe.txt')
    if os.path.exists(p):
        w = open(p).read().strip()
    else:
        par = os.path.dirname(d); w = None
        if par not in _job:
            _job[par] = [open(os.path.join(par, f), errors='ignore').read() for f in sorted(os.listdir(par)) if f.startswith('job_') and f.endswith('.sh')]
        for txt in _job[par]:
            for line in txt.splitlines():
                if 'cd ' + d + ' &&' in line:
                    m = re.search(r'(/\S*tools/imsrg_stack\w*\.sh|/\S*/imsrg\+\+)', line)
                    if m: w = m.group(1)
                    break
            if w: break
    if not w: return 'unknown'
    if w.endswith('.sh') and os.path.exists(w):
        m = re.search(r'exec (\S+)', open(w).read())
        return (m.group(1) if m else w)
    return w
def splits(d):
    return sum(1 for l in open(d + '/out.txt', errors='ignore') if 'pushing back another Omega' in l)
info = {}
def run_info(d):
    if d not in info:
        info[d] = (open(d + '/rc').read().strip() if os.path.exists(d + '/rc') else 'none', core(d), wrapper_of(d), splits(d))
    return info[d]

# ---- verdicts ----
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
    # cycle-29 rule: both schemes, no sign change, one below 0.01, D differs by more than 0.01
    if len(Ds) == 2 and min(abs(x) for x in vals) < THR and abs(vals[0] - vals[1]) > THR and vals[0] * vals[1] >= 0:
        big = max(Ds, key=lambda s: abs(Ds[s]))
        return cls(Ds[big]) + (' without splitting only' if big == 'none' else ' by default only')
    return 'mixed (rule silent)'
out = []; runrows = {}
for pair, (bd, bm) in (('B4-B1', ('B4', 'B1')), ('B5-B2', ('B5', 'B2'))):
    seen = set()
    for k in sorted(steps):
        if k[5] != bd: continue
        inter, nuc, eb, sp, sc, b, e = k
        kk = (inter, nuc, eb, sp, e)
        if kk in seen: continue
        seen.add(kk)
        Ds = {}; dd = []; blds = set(); spl = []; case_runs = []
        for s in ('default', 'none'):
            kd = (inter, nuc, eb, sp, s, bd, e); km = (inter, nuc, eb, sp, s, bm, e)
            if kd in steps and km in steps:
                Ds[s] = abs(steps[kd]) - abs(steps[km])
                parts = []
                for bb, kx in ((bm, km), (bd, kd)):
                    a = dE[kx]; c = dE[kx[:6] + (e + 2,)]
                    rs = [('N7', e, a[3]), ('N7', e + 2, c[3]), ('I2', e, a[4]), ('I2', e + 2, c[4])]
                    sp_s = []
                    for kind, ee, dr in rs:
                        for d in dirs_of(dr):
                            rc, ce, w, n = run_info(d)
                            blds.add(w); sp_s.append('%s e%d %d' % (kind, ee, n))
                            runrows[d] = [inter, nuc, eb, sp if kind == 'N7' else '', s, bb, ee, kind, ce, rc, w, n]
                    parts.append('%s %s' % (bb, '/'.join(sp_s)))
                    dd.append('%s %s: %s' % (s, bb, ' ; '.join(';'.join(dirs_of(x[3 if kind_i < 2 else 4])) for kind_i, x in enumerate([a, c, a, c]))))
                spl.append('%s[%s]' % (s, ' | '.join(parts)))
        if 'none' in Ds:
            v = verdict(Ds); label = v
        else:
            v = 'default only'; label = cls(Ds['default']) + ' (default only)'
        dflt = cls(Ds['default']) if 'default' in Ds else ''
        border = 'yes' if any(0.009 <= abs(x) <= 0.011 for x in Ds.values()) else 'no'
        out.append([inter, nuc, eb, sp, 'e%d->e%d' % (e, e + 2), pair,
                    '%.6f' % Ds['default'] if 'default' in Ds else '', '%.6f' % Ds['none'] if 'none' in Ds else '', v, dflt,
                    'yes' if len(blds) == 1 else 'no', ' + '.join(spl), border, ' || '.join(dd), ' ; '.join(sorted(blds)), label])
out.sort()
with open(D + 'charter_verdicts_cycle30.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['interaction', 'nucleus', 'e_big', 'space', 'step', 'pair', 'D_default', 'D_none', 'verdict', 'class_of_default_D',
                'builds_equal', 'omega_splits', 'borderline', 'run_dirs(N7e;N7e+2;I2e;I2e+2 per scheme and basis)', 'builds', 'label'])
    w.writerows(out)
with open(D + 'charter_table_cycle30.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['interaction', 'nucleus', 'e_big', 'space', 'scheme', 'basis', 'e_small', 'kind', 'core_energy', 'rc', 'build', 'omega_splits', 'run_dir'])
    for d, r in sorted(runrows.items(), key=lambda x: (x[1][:7], x[1][7], x[0])):
        w.writerow(r[:8] + ['%.6f' % r[8], r[9], r[10], r[11], d])
print('runs', len(runrows), 'verdict rows', len(out))
from collections import Counter
print('all', dict(Counter(x[15] for x in out)))
print('builds_equal=yes', dict(Counter(x[15] for x in out if x[10] == 'yes')), 'n', sum(1 for x in out if x[10] == 'yes'))
print('skipped', skipped)
for x in warn: print('WARN', x)

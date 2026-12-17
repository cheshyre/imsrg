import os, re, csv, glob
R = '/pscratch/sd/h/heinzm/nat-study/runs/D1'
L = '/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1'
FIELDS = ['set','run','dir','rc','wall_s','emax','emax_imsrg','use_HF_reference_in_NAT','NAT_write_density','NAT_density_file','NAT_frozen','EHF','e3Nat','EMP2_1','EMP2_2','E0_final','Core_Energy','Rp2_IMSRG','Rn2_IMSRG','R2_p1_IMSRG','read_entries','read_skipped','read_trace','FrozenNAT_max','HybridRemovedNorm_max']
num = r'(-?\d+\.\d+(?:[eE][-+]?\d+)?)'
def first(rx, lines, last=False):
    m = None
    for l in lines:
        mm = re.search(rx, l)
        if mm:
            m = mm
            if not last: break
    return m
def wall(s):
    m = re.search(r'Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)', s)
    if not m: return ''
    p = [float(x) for x in m.group(1).split(':')]
    t = 0
    for x in p: t = t*60 + x
    return '%.2f' % t
rows = []; fails = []
for a in sorted(glob.glob(R + '/*/*/args.txt')):
    d = os.path.dirname(a); st = os.path.basename(os.path.dirname(d)); run = os.path.basename(d)
    args = dict(t.split('=',1) for t in open(a).read().split() if '=' in t)
    row = dict.fromkeys(FIELDS, '')
    row.update(set=st, run=run, dir=d, emax=args.get('emax',''), emax_imsrg=args.get('emax_imsrg',''),
        use_HF_reference_in_NAT=args.get('use_HF_reference_in_NAT',''), NAT_write_density=args.get('NAT_write_density',''),
        NAT_density_file=os.path.basename(args.get('NAT_density_file','')), NAT_frozen=args.get('NAT_frozen',''))
    def rd(f):
        p = os.path.join(d, f)
        return open(p, errors='replace').read() if os.path.exists(p) else None
    rc = rd('rc'); row['rc'] = rc.strip() if rc else ''
    t = rd('time.txt'); row['wall_s'] = wall(t) if t else ''
    out = rd('out.txt')
    lines = out.splitlines() if out else []
    if rc is not None and rc.strip() != '0' or rc is None:
        if rc is not None or True:
            fails.append('== %s/%s rc=%s\n%s\n' % (st, run, row['rc'], '\n'.join(lines[-5:])))
    m = first(r'^EHF = ' + num, lines);  row['EHF'] = m.group(1) if m else ''
    m = first(r'e3Nat = ' + num, lines); row['e3Nat'] = m.group(1) if m else ''
    em = [re.search(r'EMP2 = ' + num, l).group(1) for l in lines if re.search(r'EMP2 = ' + num, l)]
    row['EMP2_1'] = em[0] if len(em) > 0 else ''; row['EMP2_2'] = em[1] if len(em) > 1 else ''
    ci = [i for i, l in enumerate(lines) if l.startswith('Core Energy')]
    if ci:
        row['Core_Energy'] = re.search(num, lines[ci[-1]]).group(1)
        for l in reversed(lines[:ci[-1]]):
            f = l.split()
            if len(f) > 3 and re.fullmatch(r'\d+', f[0]) and re.fullmatch(num, f[2]):
                row['E0_final'] = f[2]; break
    for k in ('Rp2_IMSRG','Rn2_IMSRG','R2_p1_IMSRG'):
        m = first(r'^' + k + r': ' + num, lines); row[k] = m.group(1) if m else ''
    m = first(r'ReadDensityMatrix: read (\d+) entries .*skipped (\d+)', lines)
    if m: row['read_entries'], row['read_skipped'] = m.group(1), m.group(2)
    m = first(r'ReadDensityMatrix: trace .* = ' + num, lines); row['read_trace'] = m.group(1) if m else ''
    m = first(r'FrozenNAT: max .* = ' + num, lines); row['FrozenNAT_max'] = m.group(1) if m else ''
    m = first(r'HybridRemovedNorm: max=' + num, lines); row['HybridRemovedNorm_max'] = m.group(1) if m else ''
    rows.append(row)
os.makedirs(L + '/data', exist_ok=True)
with open(L + '/data/runs.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(rows)
open(L + '/data/failures.txt', 'w').write('\n'.join(fails))
print(len(rows), 'rows;', len(fails), 'without rc=0')

# derived tables
by = {(r['set'], r['run']): r for r in rows}
def g(r, k):
    try: return float(r[k])
    except Exception: return None
def df(a, b):
    return '' if a is None or b is None else '%.9f' % (a - b)
def fmt(x): return '' if x is None else '%.9f' % x
t5 = []
for r in rows:
    if r['set'] != 't5-read' or r['rc'] != '0': continue
    case = r['run'][2:]
    w = by.get(('t5-write', 'W_' + case)); b = by.get(('ref-b12', case))
    if not w or not b: continue
    o = {'case': case}
    for k, tag in (('E0_final', 'E0'), ('Rp2_IMSRG', 'Rp2')):
        a, c, d = g(r, k), g(w, k), g(b, k)
        o.update({tag + '_read': fmt(a), tag + '_write': fmt(c), tag + '_baseline': fmt(d),
                  'd' + tag + '_read_write': df(a, c), 'd' + tag + '_read_baseline': df(a, d), 'd' + tag + '_write_baseline': df(c, d)})
    t5.append(o)
if t5:
    with open(L + '/data/t5.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, list(t5[0])); w.writeheader(); w.writerows(t5)
fno = []
for sz in ('e8_s6', 'e14_s8'):
    for lab, key in (('B3', ('fno', 'B3_' + sz)), ('B2n', ('fno', 'B2n_' + sz)), ('B2', ('ref-b12', 'B2_' + sz)), ('B1', ('ref-b12', 'B1_' + sz))):
        r = by.get(key)
        if r: fno.append({'size': sz, 'basis': lab, 'EHF': r['EHF'], 'e3Nat': r['e3Nat'], 'E0_final': r['E0_final'], 'FrozenNAT_max': r['FrozenNAT_max'], 'HybridRemovedNorm_max': r['HybridRemovedNorm_max']})
with open(L + '/data/fno.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(fno[0])); w.writeheader(); w.writerows(fno)

#!/usr/bin/env python3
"""Make markdown tables and power-law fits from experiment/prep/cpu/data/*.csv -> experiment/prep/cpu/tables.md"""
import csv, math, os, collections
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'experiment', 'prep', 'cpu', 'data')
OUT = os.path.join(DATA, '..', 'tables.md')

def rd(c):
    p = os.path.join(DATA, c + '.csv')
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []

def f(x, nd=0):
    try: return ('%.' + str(nd) + 'f') % float(x)
    except: return '-'

def fit(xs, ys):
    """least squares of log y = a + p log x -> p"""
    lx = [math.log(x) for x in xs]; ly = [math.log(y) for y in ys]
    n = len(lx); mx = sum(lx) / n; my = sum(ly) / n
    sxx = sum((a - mx) ** 2 for a in lx); sxy = sum((a - mx) * (b - my) for a, b in zip(lx, ly))
    return sxy / sxx

def ok(r): return r.get('exit') == '0'
L = []
def table(head, rows):
    L.append('| ' + ' | '.join(head) + ' |'); L.append('|' + '---|' * len(head))
    for r in rows: L.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    L.append('')

# emax scaling
L.append('## IMSRG(2) against emax (NN+3N, 128 threads, close binding, libsci-zen3)\n')
em = rd('emax')
rows = []
for r in sorted(em, key=lambda r: (r['nucleus'], int(r['emax']))):
    st = 'ok' if ok(r) else ('running' if r['exit'] == 'running' else 'exit ' + r['exit'])
    ptr = float(r['t_after_s']) / 2 if r['t_after_s'] not in ('', None) and ok(r) else None
    rows.append([r['nucleus'], r['emax'], f(r['wall_s']), f(float(r['wall_s']) / 60, 1) if r['wall_s'] else '-', f(r['peak_rss_gb'], 1),
                 f(r['t_read_s']), f(r['t_hf_mbpt_s']), f(r['t_flow_s']), r['n_flow_steps'] or '-', r['n_omega'] or '-', f(ptr, 1) if ptr else '-', r['jobid'], st])
table(['nucleus', 'emax', 'wall s', 'wall min', 'peak RSS GB', 'read s', 'HF+MBPT s', 'flow s', 'flow steps (so far)', 'N_Omega', 's per op transform', 'job', 'status'], rows)
L.append('Fitted power laws t = c * emax^p (log-log least squares; only completed runs):\n')
fr = []
for nuc in sorted(set(r['nucleus'] for r in em)):
    pts = [(int(r['emax']), float(r['wall_s']), float(r['peak_rss_gb']), float(r['t_flow_s'] or 'nan')) for r in em if r['nucleus'] == nuc and ok(r)]
    pts.sort()
    for lo in (6, 8):
        q = [p for p in pts if p[0] >= lo]
        if len(q) >= 3:
            fr.append([nuc, '%d-%d' % (q[0][0], q[-1][0]), len(q), f(fit([p[0] for p in q], [p[1] for p in q]), 2),
                       f(fit([p[0] for p in q], [p[3] for p in q]), 2), f(fit([p[0] for p in q], [p[2] for p in q]), 2)])
table(['nucleus', 'emax range', 'points', 'p (wall)', 'p (flow)', 'p (peak RSS)'], fr)

# density
L.append('## One-body density matrix (compute_obdm=true)\n')
ob = rd('obdm')
rows = []
for r in sorted(ob, key=lambda r: (r['nucleus'], int(r['emax']), int(r['threads']), r['tag'])):
    st = 'ok' if ok(r) else ('running' if r['exit'] == 'running' else 'exit ' + r['exit'])
    rows.append([r['tag'], r['emax'], r['threads'], r['concurrent'], f(r['wall_s']), f(r['peak_rss_gb'], 1), f(r['t_flow_s']), r['n_obdm'] or '-', f(r['t_obdm_s']), f(r['t_per_transform_s'], 2), r['jobid'], st])
table(['run', 'emax', 'threads', 'runs/node', 'wall s', 'peak RSS GB', 'flow s', 'n transforms', 'density s', 's per transform', 'job', 'status'], rows)

# threads
L.append('## Thread scaling, 16O emax=10\n')
th = rd('threads') + [r for r in rd('packing') if r['tag'] == 'O16_e10_1x128_r0'] + [r for r in rd('build') if r['build'] == 'libsci-zen3']
rows = []
for r in sorted(th, key=lambda r: (int(r['threads']), r['bind'])):
    st = 'ok' if ok(r) else ('running' if r['exit'] == 'running' else 'exit ' + r['exit'])
    rows.append([r['threads'], r['bind'], f(r['wall_s']), f(r['t_read_s']), f(r['t_hf_mbpt_s']), f(r['t_flow_s']), f(float(r['t_after_s']) / 2, 1) if r['t_after_s'] and ok(r) else '-', f(r['peak_rss_gb'], 1), r['jobid'], st])
table(['threads', 'binding', 'wall s', 'read s', 'HF+MBPT s', 'flow s', 's per op transform', 'peak RSS GB', 'job', 'status'], rows)

# packing
L.append('## Packing (16O, close binding to consecutive core blocks)\n')
pk = rd('packing')
g = collections.defaultdict(list)
for r in pk:
    k = r['tag'].split('_')[2]; g[(int(r['emax']), k)].append(r)
rows = []
for (e, k), rs in sorted(g.items(), key=lambda x: (x[0][0], -int(x[0][1].split('x')[1]))):
    done = [r for r in rs if ok(r)]
    n = int(k.split('x')[0])
    if len(done) == n:
        mx = max(float(r['wall_s']) for r in done); mean = sum(float(r['wall_s']) for r in done) / n
        rows.append([e, k, n, f(mean), f(mx), f(n * 3600 / mx, 1), f(sum(float(r['peak_rss_gb']) for r in done), 1), done[0]['jobid'], 'ok'])
    else:
        st = ','.join(sorted(set(r['exit'] for r in rs if not ok(r))))
        rows.append([e, k, n, '-', '-', '-', '-', rs[0]['jobid'], st])
table(['emax', 'layout', 'runs', 'mean wall s', 'max wall s', 'runs per node-hour', 'sum peak RSS GB', 'job', 'status'], rows)

# NAT
L.append('## Basis construction (HF + MP2 natural orbitals, then IMSRG(2) in the truncated space)\n')
rows = []
for r in sorted(rd('nat'), key=lambda r: (r['nucleus'], r['basis'], int(r['emax']), int(r['emax_imsrg']))):
    st = 'ok' if ok(r) else ('running' if r['exit'] == 'running' else 'exit ' + r['exit'])
    rows.append([r['nucleus'], r['basis'], r['emax'], r['emax_imsrg'], f(r['wall_s']), f(r['peak_rss_gb'], 1), f(r['t_read_s']), f(r['t_hf_mbpt_s']), f(r['t_flow_s']), f(r['E_core'] if r['E_core'] else None, 3), r['jobid'], st])
table(['nucleus', 'basis', 'emax (basis)', 'emax_imsrg', 'wall s', 'peak RSS GB', 'read s', 'HF+MBPT+NAT+trunc s', 'flow s', 'E (MeV)', 'job', 'status'], rows)

# IMSRG3
L.append('## IMSRG(3) and perturbative triples (16O)\n')
rows = []
for r in sorted(rd('imsrg3') + rd('imsrg3diag'), key=lambda r: r['tag']):
    st = 'ok' if ok(r) else ('running/cancelled' if r['exit'] == 'running' else {'137': 'killed (OOM)', '139': 'segfault'}.get(r['exit'], 'exit ' + r['exit']))
    rows.append([r['tag'], r['emax'], r['threads'], r['imsrg3'] or '-', f(r['wall_s']), f(r['peak_rss_gb'], 1), f(r['t_flow_s']), r['E_pt3'] or '-', f(r.get('prof_GetPerturbativeTriples'), 1), r['jobid'], st])
table(['run', 'emax', 'threads', 'mode', 'wall s', 'peak RSS GB', 'flow s', 'dE triples MeV', 'triples s (profiler)', 'job', 'status'], rows)
open(OUT, 'w').write('\n'.join(L) + '\n')
print('wrote', OUT)

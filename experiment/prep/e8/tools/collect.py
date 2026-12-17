#!/usr/bin/env python3
"""Collect prep-e8 runs: /pscratch/sd/h/heinzm/nat-prep/e8/runs/<campaign>/<tag>/{meta.txt,out.log,time.log,rss.log,gpumem.log}
-> experiment/prep/e8/data/runs.csv. Phase split from the per-line timestamps of run1.sh."""
import csv, glob, os, re
RUNS = '/pscratch/sd/h/heinzm/nat-prep/e8/runs'
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
F = ['campaign','tag','workload','exe','nucleus','layout','concurrent','threads','jobid','node','exit','wall_s','peak_rss_gb',
     'peak_gpu_mem_gb','gpu_total_peak_gb','gpu_nprocs_at_peak','t_setup_s','t_flow_s','t_obdm_s','t_rest_s','setup_share','n_flow_steps','s_per_flow_step','n_obdm',
     'EHF','E_core','R2_p1_IMSRG','R2_p1_OBDM_trace','OBDM_trace_Z','OBDM_trace_N','last_line','start','end','args']
def wall(s):
    t = 0.0
    for x in s.split(':'): t = t*60 + float(x)
    return t
def wl(a):
    b = a.get('basis','HF'); e = a.get('emax',''); d = 'd' if a.get('compute_obdm') == 'true' else ''
    w = ('HF%s' % e) if b == 'HF' else ('NAT%s-%s' % (e, a.get('emax_imsrg', e)))
    if a.get('IMSRG3') == 'true': w = 'I3-' + w + '-e3b%s-E3%s' % (a.get('emax_3body_imsrg'), a.get('e3max_imsrg'))
    return w + d + ('' if a.get('reference','O16') == 'O16' else '-' + a.get('reference'))
def one(c, d):
    m = {}
    for l in open(os.path.join(d, 'meta.txt')):
        if '=' in l: k, v = l.rstrip('\n').split('=', 1); m.setdefault(k, v)
    a = dict(t.split('=',1) for t in m.get('args','').split() if '=' in t)
    r = {k: '' for k in F}
    r.update(campaign=c, tag=m.get('tag'), workload=wl(a), exe=os.path.basename(os.path.dirname(m.get('exe',''))), nucleus=a.get('reference'),
             layout=m.get('layout'), concurrent=m.get('concurrent'), threads=m.get('threads'), jobid=m.get('jobid'), node=m.get('node'),
             exit=m.get('exit','running'), start=m.get('start'), end=m.get('end',''), args=m.get('args'))
    p = os.path.join(d, 'time.log')
    if os.path.exists(p):
        for l in open(p):
            if 'Elapsed (wall clock)' in l: r['wall_s'] = '%.1f' % wall(l.split('):',1)[1].strip())
            if 'Maximum resident set size' in l: r['peak_rss_gb'] = '%.2f' % (int(l.split(':')[1]) / 1048576.0)
    if not r['peak_rss_gb'] and os.path.exists(os.path.join(d,'rss.log')):
        v = [int(x.split()[1]) for x in open(os.path.join(d,'rss.log')) if len(x.split()) == 2]
        if v: r['peak_rss_gb'] = '%.2f (sampled)' % (max(v)/1048576.0)
    g = os.path.join(d, 'gpumem.log')
    if os.path.exists(g):
        v = [float(x.split()[1]) for x in open(g) if len(x.split()) == 2]
        if v: r['peak_gpu_mem_gb'] = '%.2f' % (max(v)/1024.0)
    g = os.path.join(d, 'gputotal.log')
    if os.path.exists(g):
        v = [x.split() for x in open(g) if len(x.split()) == 3]
        if v: b = max(v, key=lambda x: float(x[1])); r['gpu_total_peak_gb'] = '%.2f' % (float(b[1])/1024.0); r['gpu_nprocs_at_peak'] = b[2]
    ts = {}; lines = []; steps = 0
    p = os.path.join(d, 'out.log')
    if os.path.exists(p):
        for l in open(p, errors='replace'):
            mm = re.match(r'^(\d+\.\d+) (.*)$', l.rstrip('\n'))
            if not mm: continue
            t, s = float(mm.group(1)), mm.group(2); lines.append((t, s))
            if s.startswith('EHF ='): r['EHF'] = s.split('=')[1].strip()
            if 'Walltime (s)' in s or re.match(r'^\s*i\s+s\s+E0', s): ts.setdefault('flow0', t)
            if re.match(r'^\s*\d+\s+[0-9.]+\s+-?[0-9.]+\s', s):
                ts.setdefault('flow0', t); steps = int(s.split()[0]); ts['laststep'] = t
            if s.startswith('Core Energy ='): ts.setdefault('core', t); r['E_core'] = s.split('=')[1].strip()
            if re.match(r'Computing one-body density matrix', s): ts.setdefault('obdm0', t)
            if s.startswith('OBDM_trace_Z'):
                ts.setdefault('obdm1', t); x = s.split(); r['OBDM_trace_Z'] = x[1]; r['OBDM_trace_N'] = x[3] if len(x) > 3 else ''
            m3 = re.match(r'R2_p1_IMSRG: ([-0-9.eE+]+)$', s.strip())
            if m3: r['R2_p1_IMSRG'] = m3.group(1)
            m4 = re.match(r'R2_p1_OBDM_trace: ([-0-9.eE+]+)', s.strip())
            if m4: r['R2_p1_OBDM_trace'] = m4.group(1)
        if lines:
            t0 = lines[0][0] - 2; t1 = lines[-1][0]; r['last_line'] = lines[-1][1][:80].replace(',', ';')
            if 'flow0' in ts: r['t_setup_s'] = '%.1f' % (ts['flow0'] - t0)
            if 'flow0' in ts:
                tf = ts.get('core', ts.get('laststep', t1)); r['t_flow_s'] = '%.1f' % (tf - ts['flow0'])
                r['n_flow_steps'] = steps
                if steps: r['s_per_flow_step'] = '%.2f' % ((ts.get('laststep', tf) - ts['flow0']) / max(1, steps))
            if 'obdm0' in ts and 'obdm1' in ts: r['t_obdm_s'] = '%.1f' % (ts['obdm1'] - ts['obdm0'])
            if 'core' in ts: r['t_rest_s'] = '%.1f' % (t1 - ts['core'] - (float(r['t_obdm_s']) if r['t_obdm_s'] else 0))
            if r['wall_s'] and r['t_setup_s']: r['setup_share'] = '%.2f' % (float(r['t_setup_s']) / float(r['wall_s']))
        prof = []; on = False
        for t, s in lines:
            if 'COUNTERS' in s: on = True
            if on: prof.append(s)
        if prof:
            pd = os.path.join(DATA, 'profiles', c); os.makedirs(pd, exist_ok=True)
            open(os.path.join(pd, r['tag'] + '.txt'), 'w').write('\n'.join(prof) + '\n')
    return r
rows = []
for d in sorted(glob.glob(os.path.join(RUNS, '*', '*'))):
    if os.path.exists(os.path.join(d, 'meta.txt')): rows.append(one(os.path.basename(os.path.dirname(d)), d))
with open(os.path.join(DATA, 'runs.csv'), 'w') as fh:
    w = csv.DictWriter(fh, fieldnames=F); w.writeheader(); w.writerows(rows)
print(len(rows), 'runs')

#!/usr/bin/env python3
"""Collect run results. Usage: collect.py <campaign> [<campaign> ...]
Reads /pscratch/sd/h/heinzm/nat-prep/cpu/runs/<campaign>/<tag>/{meta.txt,out.log,time.log}
and writes experiment/prep/cpu/data/<campaign>.csv (one row per run) plus the
profiler table of each run to experiment/prep/cpu/data/profiles/<campaign>/<tag>.txt.
Phase times come from the per-line timestamps that tools/run1.sh adds to out.log."""
import csv, glob, os, re, subprocess, sys
RUNS = '/pscratch/sd/h/heinzm/nat-prep/cpu/runs'
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'experiment', 'prep', 'cpu', 'data')

def parse_args(s):
    d = {}
    for tok in s.split():
        if '=' in tok:
            k, v = tok.split('=', 1); d[k] = v
    return d

def wall(s):  # h:mm:ss or m:ss.ss
    p = [float(x) for x in s.split(':')]
    t = 0.0
    for x in p: t = t * 60 + x
    return t

FIELDS = ['campaign', 'tag', 'build', 'nucleus', 'interaction', 'emax', 'e3max', 'emax_imsrg', 'basis', 'method', 'imsrg3',
          'threads', 'bind', 'first_core', 'concurrent', 'wall_s', 'peak_rss_gb', 'jobid', 'node', 'exit',
          't_read_s', 't_hf_mbpt_s', 't_flow_s', 't_obdm_s', 'n_obdm', 't_per_transform_s', 't_after_s',
          'n_omega', 'n_flow_steps', 'prof_GetPerturbativeTriples', 'prof_HF_Solve', 'prof_GetNaturalOrbitals', 'prof_HF_GetNaturalOrbitals', 'prof_GetNormalOrderedHNAT', 'prof_GetDensityMatrix', 'prof_ThreeBodyStorage_no2b_ReadFile', 'EHF', 'E_core', 'E_pt3', 'R2_p1', 'start', 'end', 'args']

def one(campaign, d):
    meta = {}
    for l in open(os.path.join(d, 'meta.txt')):
        if '=' in l:
            k, v = l.rstrip('\n').split('=', 1); meta[k] = v
    a = parse_args(meta.get('args', ''))
    r = {k: '' for k in FIELDS}
    r.update(campaign=campaign, tag=meta.get('tag'), build=meta.get('build'), threads=meta.get('threads'),
             bind=meta.get('bind'), first_core=meta.get('first_core'), jobid=meta.get('jobid'), node=meta.get('node'),
             exit=meta.get('exit', 'running'), start=meta.get('start'), end=meta.get('end', ''), args=meta.get('args'),
             concurrent=meta.get('concurrent', '1'))
    r['nucleus'] = a.get('reference', '')
    tb = a.get('3bme', 'none')
    if 'Minnesota' in a.get('2bme', ''):
        r['interaction'] = 'Minnesota'
    elif tb in ('none', ''):
        r['interaction'] = 'EM1.8/2.0 NN-only'
    else:
        r['interaction'] = 'EM1.8/2.0 NN+3N(NO2B)'
        r['e3max'] = a.get('e3max', '12')
    r['emax'] = a.get('emax', ''); r['emax_imsrg'] = a.get('emax_imsrg', a.get('emax', ''))
    r['basis'] = a.get('basis', 'HF'); r['method'] = a.get('method', 'magnus')
    if a.get('IMSRG3') == 'true':
        r['imsrg3'] = 'IMSRG3 e3max_imsrg=%s emax_3body_imsrg=%s' % (a.get('e3max_imsrg', '-1'), a.get('emax_3body_imsrg', '-1'))
    if a.get('perturbative_triples') == 'true':
        r['imsrg3'] = (r['imsrg3'] + ' ' if r['imsrg3'] else '') + 'pert_triples'
    tl = os.path.join(d, 'time.log')
    if os.path.exists(tl):
        for l in open(tl):
            if 'Elapsed (wall clock)' in l: r['wall_s'] = '%.1f' % wall(l.split('):', 1)[1].strip())
            if 'Maximum resident set size' in l: r['peak_rss_gb'] = '%.3f' % (int(l.split(':')[1]) / 1048576.0)
    ts = {}
    lines = []
    ol = os.path.join(d, 'out.log')
    if os.path.exists(ol):
        for l in open(ol, errors='replace'):
            m = re.match(r'^(\d+\.\d+) (.*)$', l.rstrip('\n'))
            if not m: continue
            t, s = float(m.group(1)), m.group(2)
            lines.append((t, s))
            def mark(k):
                if k not in ts: ts[k] = t
            if s.startswith('done reading'): ts['read'] = t
            if s.startswith('EHF ='): mark('ehf'); r['EHF'] = s.split('=')[1].strip()
            if 'Walltime (s)' in s: mark('flow0')
            if s.startswith('Core Energy ='): mark('core'); r['E_core'] = s.split('=')[1].strip()
            m2 = re.match(r'Computing one-body density matrix: (\d+)', s)
            if m2: mark('obdm0'); r['n_obdm'] = m2.group(1)
            if s.startswith('OBDM_trace_Z'): mark('obdm1')
            if s.startswith('Perturbative triples:'): r['E_pt3'] = s.split(':')[1].split('->')[0].strip()
            m4 = re.match(r'^(GetPerturbativeTriples|HF_GetNaturalOrbitals|GetNaturalOrbitals|GetNormalOrderedHNAT|HF_Solve|ThreeBodyStorage_no2b::ReadFile|GetDensityMatrix):\s+([0-9.]+)', s)
            if m4: r['prof_' + m4.group(1).replace('::', '_')] = m4.group(2)
            m3 = re.match(r'R2_p1_IMSRG: ([-0-9.eE+]+)$', s.strip())
            if m3: r['R2_p1'] = m3.group(1)
            if s.startswith('N_Omega') or s.startswith('N_Operators'): r['n_omega'] = s.split(':')[1].strip()
            if re.match(r'^\s*\d+\s+[0-9.]+\s+-?[0-9.]+\s', s): r['n_flow_steps'] = s.split()[0]
        if lines:
            t0, t1 = lines[0][0], lines[-1][0]
            if 'read' in ts: r['t_read_s'] = '%.1f' % (ts['read'] - t0)
            if 'flow0' in ts: r['t_hf_mbpt_s'] = '%.1f' % (ts['flow0'] - ts.get('read', t0))
            if 'core' in ts and 'flow0' in ts: r['t_flow_s'] = '%.1f' % (ts['core'] - ts['flow0'])
            if 'obdm0' in ts and 'obdm1' in ts:
                r['t_obdm_s'] = '%.1f' % (ts['obdm1'] - ts['obdm0'])
                r['t_per_transform_s'] = '%.3f' % ((ts['obdm1'] - ts['obdm0']) / max(1, int(r['n_obdm'])))
            if 'core' in ts: r['t_after_s'] = '%.1f' % (t1 - ts.get('obdm1', ts['core']))
        # profiler table
        prof = []
        on = False
        for t, s in lines:
            if 'COUNTERS' in s: on = True
            if on: prof.append(s)
        if prof:
            pd = os.path.join(DATA, 'profiles', campaign); os.makedirs(pd, exist_ok=True)
            with open(os.path.join(pd, r['tag'] + '.txt'), 'w') as fh: fh.write('\n'.join(prof) + '\n')
    # sacct MaxRSS is not per run when runs share a job; /usr/bin/time -v is used instead.
    return r

for campaign in sys.argv[1:]:
    rows = []
    for d in sorted(glob.glob(os.path.join(RUNS, campaign, '*'))):
        if os.path.exists(os.path.join(d, 'meta.txt')):
            rows.append(one(campaign, d))
    with open(os.path.join(DATA, campaign + '.csv'), 'w') as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    print(campaign, len(rows), 'runs')

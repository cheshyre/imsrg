#!/usr/bin/env python3
"""Q3 collector: set directories -> one CSV row per run (stdout).
usage: collect.py SETDIR [SETDIR ...]
A run directory contains args.txt (nat.py bundle layout: out.txt, time.txt, rc, run.info)
or meta.txt (prep layout: out.log with a leading timestamp per line, time.log, exit=).
Python 3.6, standard library only."""
import csv, glob, os, re, sys

F = ['set', 'run_id', 'rc', 'nucleus', 'basis', 'use_HF_reference_in_NAT', 'emax', 'emax_imsrg',
     'emax_3body_imsrg', 'e3max_imsrg', 'imsrg3', 'threads', 'EHF', 'E_final', 'E_triples',
     'n_flow_steps', 's_final', 'seconds_per_flow_step', 't_setup_s', 'wall_s', 'peak_rss_gb',
     'last_line', 'run_dir']
ROW = re.compile(r'^\s*(\d+)\s+(-?[0-9.]+)\s+(-?[0-9.]+)\s+[0-9.]+\s+')


def first(*names, d):
    for n in names:
        p = os.path.join(d, n)
        if os.path.exists(p):
            return p
    return None


def read_args(d):
    p = os.path.join(d, 'args.txt')
    if os.path.exists(p):
        return open(p).read().strip(), None
    m = {}
    for l in open(os.path.join(d, 'meta.txt')):
        if '=' in l:
            k, v = l.rstrip('\n').split('=', 1)
            m.setdefault(k, v)
    return m.get('args', ''), m


def parse_wall(s):
    t = 0.0
    for x in s.split(':'):
        t = t * 60 + float(x)
    return t


def one(setname, d):
    args, meta = read_args(d)
    a = dict(t.split('=', 1) for t in args.split() if '=' in t)
    r = {k: '' for k in F}
    r.update(set=setname, run_id=os.path.basename(d), run_dir=d, nucleus=a.get('A', ''),
             basis=a.get('basis', 'HF'), use_HF_reference_in_NAT=a.get('use_HF_reference_in_NAT', ''),
             emax=a.get('emax', ''), emax_imsrg=a.get('emax_imsrg', ''),
             emax_3body_imsrg=a.get('emax_3body_imsrg', ''), e3max_imsrg=a.get('e3max_imsrg', ''))
    if a.get('IMSRG3') == 'true':
        r['imsrg3'] = 'n7' if a.get('imsrg3_n7') == 'true' else 'yes'
    else:
        r['imsrg3'] = 'no'
    # rc
    p = os.path.join(d, 'rc')
    if os.path.exists(p):
        r['rc'] = open(p).read().strip()
    elif meta is not None:
        r['rc'] = meta.get('exit', '')
    # threads: job script of the bundle names OMP_NUM_THREADS per run line; else meta
    r['threads'] = (meta or {}).get('threads', '')
    for js in glob.glob(os.path.join(os.path.dirname(d), 'job_*.sh')):
        for l in open(js):
            if d in l and 'OMP_NUM_THREADS=' in l:
                r['threads'] = re.search(r'OMP_NUM_THREADS=(\d+)', l).group(1)
    # time file
    p = first('time.txt', 'time.log', d=d)
    if p:
        txt = open(p, errors='replace').read()
        m = re.search(r'Elapsed \(wall clock\) time.*?: ([\d:.]+)', txt)
        if m:
            r['wall_s'] = '%.1f' % parse_wall(m.group(1))
        m = re.search(r'Maximum resident set size \(kbytes\): (\d+)', txt)
        if m:
            r['peak_rss_gb'] = '%.2f' % (int(m.group(1)) / 1048576.0)
    # output
    p = first('out.txt', 'out.log', d=d)
    if p:
        steps = 0; wt = []; tfirst = None; tflow = None; last = ''
        for l in open(p, errors='replace'):
            l = l.rstrip('\n')
            ts = None
            mm = re.match(r'^(\d{9,}\.\d+) (.*)$', l)   # prep layout: unix timestamp prefix
            if mm:
                ts, l = float(mm.group(1)), mm.group(2)
                if tfirst is None:
                    tfirst = ts
            if l.strip():
                last = l.strip()
            if l.startswith('EHF ='):
                r['EHF'] = l.split('=')[1].strip()
            elif l.startswith('Core Energy ='):
                r['E_final'] = l.split('=')[1].strip()
            elif l.startswith('Perturbative triples:'):
                r['E_triples'] = l.split()[2]       # dE_triples; the number after '->' is E0 + dE
            else:
                m = ROW.match(l)
                if m and '/' in l:
                    t = l.split()
                    steps = int(t[0]); r['s_final'] = t[1]
                    try:
                        wt.append(float(t[-4]))      # Walltime (s) column precedes 'mem / max'
                    except ValueError:
                        pass
                    if tflow is None and ts is not None:
                        tflow = ts
        r['n_flow_steps'] = str(steps) if steps or wt else ''
        if len(wt) > 1:
            r['seconds_per_flow_step'] = '%.2f' % ((wt[-1] - wt[0]) / (len(wt) - 1))
        if tflow is not None and tfirst is not None:
            r['t_setup_s'] = '%.1f' % (tflow - tfirst)   # timestamped (prep) output only
        r['last_line'] = last[:100].replace(',', ';')
    return r


def main():
    w = csv.DictWriter(sys.stdout, fieldnames=F, lineterminator='\n')
    w.writeheader()
    for sd in sys.argv[1:]:
        sd = sd.rstrip('/')
        for root, dirs, files in sorted(os.walk(sd)):
            if 'args.txt' in files or 'meta.txt' in files:
                dirs[:] = []
                w.writerow(one(os.path.basename(sd), root))


if __name__ == '__main__':
    main()

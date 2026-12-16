#!/usr/bin/env python3
"""Rebuild experiment/prep/cpu/data/ledger.csv from sacct for all jobs named prep-cpu-*.
Node-hours = nodes * elapsed (allocation, not steps). Prints the total and the fraction of the 2000 node-hour budget."""
import csv, os, subprocess, sys
BUDGET = 2000.0
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'experiment', 'prep', 'cpu', 'data', 'ledger.csv')
r = subprocess.run(['sacct', '-X', '-n', '-P', '-S', '2026-12-15T00:00:00', '-o',
                    'JobID,JobName,NNodes,ElapsedRaw,State,QOS,Submit,Timelimit'],
                   stdout=subprocess.PIPE, universal_newlines=True, check=True)
rows = []
for line in r.stdout.splitlines():
    f = line.split('|')
    if len(f) < 8 or not f[1].startswith('prep-cpu-'):
        continue
    rows.append(f)
rows.sort(key=lambda f: int(f[0].split('_')[0]))
cum = 0.0
with open(out, 'w') as fh:
    w = csv.writer(fh)
    w.writerow(['jobid', 'jobname', 'nodes', 'elapsed_s', 'node_hours', 'cumulative_node_hours', 'state', 'qos', 'submit', 'timelimit'])
    for f in rows:
        nh = int(f[2]) * int(f[3]) / 3600.0
        cum += nh
        w.writerow([f[0], f[1], f[2], f[3], '%.3f' % nh, '%.3f' % cum, f[4], f[5], f[6], f[7]])
print('total node-hours used: %.2f of %.0f (%.1f%%)' % (cum, BUDGET, 100 * cum / BUDGET))

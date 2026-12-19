#!/usr/bin/env python3
"""dE_N7 = E(N7) - E(IMSRG2 partner, split-Omega q3-tri-* or q3-l3p-s tri run, same basis label and e_small; q3-l3p3-s i2 runs from cycle 6, q3-hf14-* i2 runs from cycle 7).
usage: n7table.py runs.csv > n7_correction.csv"""
import csv, re, sys
rows = list(csv.DictReader(open(sys.argv[1])))
def lab(r):
    m = re.match(r'(?:n7|tri|i2)-(\w+)-(B\w+?)-e(\d+)', r['run_id']); return m.groups() if m else None
part = {}
for r in rows:
    if r['set'] in ('q3-tri-b0', 'q3-tri-nat', 'q3-l3p-s', 'q3-l3p3-s', 'q3-l3n3-s', 'q3-l4', 'q3-hf14-i2', 'q3-hf14-n7') and r['imsrg3'] == 'no' and r['rc'] == '0' and r['E_final']:
        part[lab(r)] = r
w = csv.writer(sys.stdout, lineterminator='\n')
w.writerow(['run_id','basis','e_small','emax_3body_imsrg','e3max_imsrg','threads','E_N7','E_IMSRG2','dE_N7','run_dir_N7','run_dir_IMSRG2'])
for r in sorted(rows, key=lambda r: r['run_id']):
    if r['imsrg3'] != 'n7' or r['rc'] != '0' or not r['E_final'] or r['nucleus'] != '16': continue
    k = lab(r); p = part.get(k)
    if p is None: continue
    w.writerow([r['run_id'], k[1], k[2], r['emax_3body_imsrg'], r['e3max_imsrg'], r['threads'], r['E_final'], p['E_final'],
                '%.6f' % (float(r['E_final']) - float(p['E_final'])), r['run_dir'], p['run_dir']])

#!/usr/bin/env python3
"""Read trailing '# l j2 tz2 occ...' eigenvalue lines of OBDM files -> long CSV.
usage: occ_table.py out.csv file1_OBDM.dat [file2 ...]"""
import sys, os, csv
out = sys.argv[1]
rows = []
for f in sys.argv[2:]:
    d = os.path.dirname(os.path.abspath(f))
    run = os.path.basename(d)
    started = False
    for line in open(f):
        if line.startswith('# Occupation numbers'):
            started = True
            continue
        if not started or not line.startswith('#'):
            continue
        t = line[1:].split()
        try:
            l, j2, tz2 = int(t[0]), int(t[1]), int(t[2])
            occ = [float(x) for x in t[3:]]
        except ValueError:
            continue  # header line
        for k, o in enumerate(occ):
            rows.append([run, d, l, j2, tz2, k, repr(o)])
with open(out, 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['run', 'rundir', 'l', 'j2', 'tz2', 'k', 'occ'])
    w.writerows(rows)

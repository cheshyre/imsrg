#!/usr/bin/env python3
"""trace_916139d.py OUT.csv: density trace error of every case in products/D1/transform_pairs.csv; build 916139d stops above 1e-8."""
import csv, glob, re, sys
P = "/pscratch/sd/h/heinzm/nat-study/products/D1/transform_pairs.csv"
rows = list(csv.DictReader(open(P))); w = csv.writer(open(sys.argv[1], "w"))
dk = [k for k in rows[0] if any(str(r[k]).endswith("OBDM.dat") for r in rows)][0]
w.writerow(["density", "trace", "A", "trace_minus_A", "accepted_by_916139d"])
for r in rows:
    tr = 0.0
    for l in open(r[dk]):
        t = l.split()
        try: v = [float(x) for x in t]
        except ValueError: continue
        if len(v) >= 8 and v[0] == v[1]: tr += v[-1] * (v[3] + 1)
    A = round(tr); w.writerow([r[dk], "%.10f" % tr, A, "%.2e" % (tr - A), abs(tr - A) <= 1e-8]); print(r[dk].split("nat-study/")[1], A, "%.2e" % (tr - A), abs(tr - A) <= 1e-8)

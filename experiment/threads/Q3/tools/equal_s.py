#!/usr/bin/env python3
"""Energy of a running or finished flow at given s. usage: equal_s.py S RUNDIR [RUNDIR ...] -> last row with s <= S + 0.1 (step, s, E, run dir)"""
import re, sys
S = float(sys.argv[1])
for d in sys.argv[2:]:
    last = None
    for l in open(d.rstrip('/') + '/out.txt', errors='replace'):
        t = l.split()
        if len(t) > 12 and re.match(r'^\d+$', t[0]) and '/' in l and re.match(r'^-?\d+\.\d+$', t[1]) and float(t[1]) <= S + 0.1:
            last = t[:3]
    print(*(last or ['no flow row']), d)

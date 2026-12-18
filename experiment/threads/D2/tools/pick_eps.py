#!/usr/bin/env python3
"""Kept orbit triples p<=q<=r (every e<=3, sum e<=8) vs eps, from occ_nat_imsrg lines.
Usage: pick_eps.py out.txt   (columns: n l 2j tz occ occ_nat; occ>0.5 = hole)"""
import sys, itertools
orbs = []
for line in open(sys.argv[1]):
    t = line.split()
    if t and t[0] == 'occ_nat_imsrg':
        n, l, j2, tz = map(int, t[1:5]); occ = float(t[5]); nat = abs(float(t[6]))
        if 2*n + l <= 3:
            orbs.append((2*n + l, nat, occ > 0.5))
trip = [c for c in itertools.combinations_with_replacement(range(len(orbs)), 3)
        if sum(orbs[i][0] for i in c) <= 8]
def occnat(c):
    v = 1.0
    for i in c: v *= orbs[i][1]*(1-orbs[i][1])
    return v
def thesis(c):
    v = 1.0
    for i in c:
        n, hole = orbs[i][1], orbs[i][2]
        v *= (1-n) if hole else n
    return v
vo = [occnat(c) for c in trip]; vt = [thesis(c) for c in trip]
print("orbits", len(orbs), "triples", len(trip))
print("eps kept_occnat frac_occnat kept_thesis frac_thesis same_list_as_occnat")
for k in range(0, 17):
    eps = 10**(-2 - k/2)
    so = {i for i, v in enumerate(vo) if v >= eps}; st = {i for i, v in enumerate(vt) if v >= eps}
    print(f"{eps:.3g} {len(so)} {len(so)/len(trip):.3f} {len(st)} {len(st)/len(trip):.3f} {so == st}")

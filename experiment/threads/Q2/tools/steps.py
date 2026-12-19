#!/usr/bin/env python3
"""Each basis against itself, from data/all_valid.csv: differences between e_small values at fixed e_big. Writes data/steps.md (derived; radii in fm, energies in keV)."""
import csv, os
D = os.path.dirname(os.path.abspath(__file__)) + "/../data/"
g = {}
for r in csv.DictReader(open(D + "all_valid.csv")):
    if r["E_imsrg2"] and r["e_small"]:
        k = (r["interaction"], r["nucleus"], int(r["hw"]), int(r["e_big"]))
        v = (float(r["E_imsrg2"]), float(r["Rch"])); key = (r["basis"], int(r["e_small"]))
        old = g.setdefault(k, {}).get(key)
        if old and abs(old[0] - v[0]) > 2e-6: print("CONFLICT", k, key, old, v)
        g[k][key] = v
B = ("B1", "B2", "B4", "B5")
out = ["# Each basis against itself: step in e_small at fixed e_big", "",
       "E(e_small) - E(next e_small) in keV, and the same for Rch in fm. Derived from data/all_valid.csv by tools/steps.py.", "",
       "| int | nuc | hw | e_big | step | dE " + " | dE ".join(B) + " | dR " + " | dR ".join(B) + " | dE B4/B1 | dE B5/B2 |", "|" + "---|" * 15]
for k in sorted(g):
    es = sorted({e for _, e in g[k]})
    for a, b in zip(es, es[1:]):
        d = {x: tuple(p - q for p, q in zip(g[k][x, a], g[k][x, b])) for x in B if (x, a) in g[k] and (x, b) in g[k]}
        if not d: continue
        f = lambda x, i, s, m: s % (m * d[x][i]) if x in d else ""
        q = lambda x, y: "%.2f" % (d[x][0] / d[y][0]) if x in d and y in d else ""
        out.append("| " + " | ".join([*map(str, k), f"{a}->{b}"] + [f(x, 0, "%.1f", 1e3) for x in B] + [f(x, 1, "%+.4f", 1) for x in B] + [q("B4", "B1"), q("B5", "B2")]) + " |")
open(D + "steps.md", "w").write("\n".join(out) + "\n"); print("\n".join(out))

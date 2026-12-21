#!/usr/bin/env python3
"""Steps in e_small inside one basis for the truncated-basis density (T4, T5, T5f) and the MP2 density (B1, B2, B3), e_dens 10.
Reads data/trunc_comp.csv, writes data/trunc_err.md."""
import csv, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
v = {(r["interaction"], r["nucleus"], r["variant"], int(r["e_dens"]), int(r["e_small"])): (float(r["E"]), float(r["Rch"])) for r in csv.DictReader(open(D + "/trunc_comp.csv"))}
P = (("pure", "T4", "B1", "B4"), ("hybrid", "T5", "B2", "B5h"), ("frozen", "T5f", "B3", "B5f"))
L = ["# Truncation steps with the density from the truncated MP2 basis (tools/trunc_err.py)", "",
     "Energies in keV, radii in 1e-4 fm, derived from data/trunc_comp.csv. T = density from B2 14 -> 10, M = MP2 density. e_dens 10 for T, 14 for M.", "",
     "| case | form | quantity | T 6->8 | M 6->8 | T/M | T 8->10 | M 8->10 | T/M | T 6->10 | M 6->10 | T/M | T-M at 6 | at 8 | at 10 |", "|" + "---|" * 15]
for n in ("o16", "ca40"):
    for f, t, m, _ in P:
        for q, s, name in ((0, 1e3, "E"), (1, 1e4, "Rch")):
            g = lambda b, e, k: v[("nnlosat", n, b, e, k)][q] * s
            c = []
            for a, b in ((6, 8), (8, 10), (6, 10)):
                x, y = g(t, 10, b) - g(t, 10, a), g(m, 14, b) - g(m, 14, a)
                c += ["%.1f" % x, "%.1f" % y, "%.2f" % (x / y)]
            c += ["%+.1f" % (g(t, 10, k) - g(m, 14, k)) for k in (6, 8, 10)]
            L.append(f"| NNLOsat {n} | {f} | {name} | " + " | ".join(c) + " |")
L += ["", "## Frozen minus hybrid at e_small 8, EM1.8/2.0 (keV / 1e-4 fm)", "", "| nucleus | T5f - T5 | B5f - B5h (HF-basis density, e_dens 10) | B3 - B2 | T5f - B3 | B5f - B3 |", "|---|---|---|---|---|---|"]
for n in ("ca40", "ca48"):
    d = lambda a, ea, b, eb: "%+.1f / %+.1f" % tuple((v[("em1820", n, a, ea, 8)][q] - v[("em1820", n, b, eb, 8)][q]) * s for q, s in ((0, 1e3), (1, 1e4)))
    L.append(f"| {n} | " + " | ".join((d("T5f", 10, "T5", 10), d("B5f", 10, "B5h", 10), d("B3", 14, "B2", 14), d("T5f", 10, "B3", 14), d("B5f", 10, "B3", 14))) + " |")
open(D + "/trunc_err.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))

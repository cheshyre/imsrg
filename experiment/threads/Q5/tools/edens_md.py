#!/usr/bin/env python3
"""Q5-4-B: build data/edens_series.md from data/edens_series.csv (per case: dE keV and dR fm vs largest density space, B4 and B1)."""
import csv, collections, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
rows = [r for r in csv.DictReader(open(D + "/edens_series.csv"))]
ok = {}
bld = collections.defaultdict(set)
miss = []
for r in rows:
    if r["rc"] != "0":
        miss.append(r["run_dir"] + " (rc=%r)" % r["rc"]); continue
    key = (r["interaction"], r["nucleus"], int(r["e_small"]), r["basis"])
    ok.setdefault(key, {})[int(r["e_dens"])] = r
    bld[key].add(r["build"])
out = ["# Energy and charge radius against density space, B4 (file density at e_dens) and B1 (MP2 density at e_big)", "",
       "Unchecked. E and Rch measured (Core Energy, Rp2 of each run directory; Rch by the Q2 formula); dE, dR derived: value minus the value at the largest density space of the same series (same interaction, nucleus, e_small, basis). dE in keV, dR in 1e-4 fm. B4 e_dens = density-file space; B1 e_dens = e_big. E is not variational here.", "",
       "| int | nuc | e_small | space | B4 E MeV | B4 dE keV | B4 dR 1e-4fm | B1 E MeV | B1 dE keV | B1 dR 1e-4fm | builds B4 / B1 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
cases = sorted({k[:3] for k in ok})
for c in cases:
    s4, s1 = ok.get(c + ("B4",), {}), ok.get(c + ("B1",), {})
    top4, top1 = (max(s4) if s4 else None), (max(s1) if s1 else None)
    for sp in sorted(set(s4) | set(s1)):
        def cell(s, top):
            if sp not in s: return ["", "", ""]
            r, t = s[sp], s[top]
            return ["%.6f" % float(r["E"]), "%.1f" % ((float(r["E"]) - float(t["E"])) * 1000), "%.1f" % ((float(r["Rch"]) - float(t["Rch"])) * 1e4)]
        b = "%s / %s" % (",".join(sorted(bld[c + ("B4",)])) or "-", ",".join(sorted(bld[c + ("B1",)])) or "-")
        out.append("| %s | %s | %d | %d | %s | %s |" % (c[0], c[1], c[2], sp, " | ".join(cell(s4, top4)), " | ".join(cell(s1, top1)) + " | " + b))
    out.append("| | | | (largest space: B4 %s, B1 %s) | | | | | | | |" % (top4, top1))
out += ["", "Runs left out of the tables (rc not 0 or no rc): " + ("; ".join(miss) if miss else "none"), ""]
open(D + "/edens_series.md", "w").write("\n".join(out))
print(len(out), "lines")

"""Frequency dependence for the hard interactions (16O, e_big 14): B1, B2, B3, from data/level1.csv. Missing runs print as -."""
import csv, math, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "level1.csv")
R = {}
for r in csv.DictReader(open(D)):
    if r["rc"] == "0": R.setdefault(r["run_id"], r)
rch = lambda r: math.sqrt(float(r["Rp2"]) + 0.7071 - 0.1155 + 0.033)  # 16O, N = Z
E = lambda r: float(r["E_IMSRG"])
get = lambda i, hw, b, es: R.get("%s%s_o16_%s_eb14_es%d" % (i, "" if hw == 16 else "hw%d" % hw, b, es))
HW = {"nnlosat": (12, 14, 16), "dn2lo394": (12, 16, 20)}
print("## Energies and radii\n\n| Interaction | hw | es | E B1 / B2 / B3 [MeV] | B2-B1 [keV] | B3-B1 | B3-B2 | R_ch B1 / B2 / B3 [fm] | E_ref(B1)-EHF [keV] | max removed norm B2 | conv |\n|---|---|---|---|---|---|---|---|---|---|---|")
for i in HW:
    for es in (6, 8):
        for hw in HW[i]:
            r = [get(i, hw, b, es) for b in ("B1", "B2", "B3")]
            d = lambda a, b: "%+.1f" % (1e3 * (E(r[a]) - E(r[b]))) if r[a] and r[b] else "-"
            print("| %s | %d | %d | %s | %s | %s | %s | %s | %s | %s | %s |" % (i, hw, es, " / ".join("%.6f" % E(x) if x else "-" for x in r),
                d(1, 0), d(2, 0), d(2, 1), " / ".join("%.4f" % rch(x) if x else "-" for x in r),
                "%+.1f" % (1e3 * (float(r[0]["E_ref"]) - float(r[0]["EHF"]))) if r[0] else "-",
                (r[1]["max_removed_norm"] or "not printed") if r[1] else "-", "/".join(x["converged"] if x else "-" for x in r)))
print("\n## Spread over the frequencies (max - min) and step es 6 -> 8\n\n| Interaction | basis | spread E es 6 [keV] | es 8 | spread R_ch es 6 [fm] | es 8 | E(es 8) - E(es 6) per hw [keV] |\n|---|---|---|---|---|---|---|")
for i in HW:
    for b in ("B1", "B2", "B3"):
        g = {es: [get(i, hw, b, es) for hw in HW[i]] for es in (6, 8)}
        sp = lambda f, es, s, F: F % (s * (max(map(f, g[es])) - min(map(f, g[es])))) if all(g[es]) else "-"
        print("| %s | %s | %s | %s | %s | %s | %s |" % (i, b, sp(E, 6, 1e3, "%.1f"), sp(E, 8, 1e3, "%.1f"), sp(rch, 6, 1, "%.4f"), sp(rch, 8, 1, "%.4f"),
            " / ".join("%+.0f" % (1e3 * (E(y) - E(x))) if x and y else "-" for x, y in zip(g[6], g[8]))))

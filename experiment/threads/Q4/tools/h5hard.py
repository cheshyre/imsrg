"""H5 for the hard interactions: B2 eb14, occupation against energy and mp2 ordering, from data/level1.csv."""
import csv, math, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "level1.csv")
R = {r["run_id"]: r for r in csv.DictReader(open(D)) if r["rc"] == "0"}
rch = lambda r: math.sqrt(float(r["Rp2"]) + 0.7071 - 0.1155 + 0.033)  # 16O, N = Z
print("| Interaction | es | ordering | E [MeV] | E - E(occ) [keV] | E_MP2 (code column) | R_ch [fm] | dR_ch [fm] | steps | wall [s] | neg. kept |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for i in ("dn2lo394", "nnlosat"):
    for es in (6, 8):
        o = R["%s_o16_B2_eb14_es%d" % (i, es)]
        for t in ("", "_ordmp2", "_ordenergy"):
            r = R.get("%s_o16_B2_eb14_es%d%s" % (i, es, t))
            if not r: print(i, es, t, "missing"); continue
            print("| %s | %d | %s | %s | %+.1f | %s | %.4f | %+.4f | %s | %s | %s |" % (i, es, t[4:] or "occupation", r["E_IMSRG"],
                  1e3 * (float(r["E_IMSRG"]) - float(o["E_IMSRG"])), r["E_MP2"], rch(r), rch(r) - rch(o), r["n_steps"], r["wall_s"], r["n_neg_kept"]))

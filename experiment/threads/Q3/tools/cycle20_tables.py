#!/usr/bin/env python3
"""Cycle 20 card A: steps of dE_N7 at (6,12), e_big 14 and 10 (bases B1,B4,B2,B5), plus checks of the four (6,12) runs at e_big 14."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
D = T + "/data/"
dE = {}; rd = {}
for r in csv.DictReader(open(D + "n7_correction_cycle20.csv")):
    k = (r["basis"], int(r["e_small"]), int(r["emax_3body_imsrg"]), int(r["e3max_imsrg"]))
    dE[k] = (float(r["dE_N7"]), float(r["E_N7"])); rd[k] = (r["run_dir_N7"], r["run_dir_IMSRG2"])
SP = {"A": ((4, 9), (4, 12)), "B": ((4, 9), (6, 9)), "C": ((6, 9), (6, 12)), "D": ((4, 12), (6, 12))}
def rows_for(ebig, fam):
    out = []
    g = lambda b, es, sp: dE[(b, es) + sp]
    for lo, hi in (("B1", "B4"), ("B2", "B5")):
        pass
    def val(b, name):
        if name == "E":
            return None
    res = {}
    for b in fam:
        res[b] = {}
        for sp in ((4, 9), (4, 12), (6, 9), (6, 12)):
            res[b]["E%d_%d" % sp] = g(b, 6, sp)[1]; res[b]["dE%d_%d" % sp] = g(b, 6, sp)[0]
        res[b]["s_4.9-4.12"] = g(b, 6, (4, 12))[0] - g(b, 6, (4, 9))[0]
        res[b]["s_4.9-6.9"] = g(b, 6, (6, 9))[0] - g(b, 6, (4, 9))[0]
        res[b]["s_6.9-6.12"] = g(b, 6, (6, 12))[0] - g(b, 6, (6, 9))[0]
        res[b]["s_4.12-6.12"] = g(b, 6, (6, 12))[0] - g(b, 6, (4, 12))[0]
        res[b]["s_e4(4,12)-e6(6,12)"] = g(b, 6, (6, 12))[0] - g(b, 4, (4, 12))[0]
        res[b]["ratio_6.9-6.12/4.9-4.12"] = res[b]["s_6.9-6.12"] / res[b]["s_4.9-4.12"]
        res[b]["runs"] = " ; ".join(rd[(b, 6) + sp][0] for sp in ((4, 9), (4, 12), (6, 9), (6, 12))) + " ; " + rd[(b, 4, 4, 12)][0] + " | partners " + " ; ".join(rd[(b, 6) + sp][1] for sp in ((4, 9), (4, 12), (6, 9), (6, 12))) + " ; " + rd[(b, 4, 4, 12)][1]
    return res
KEYS = ["s_4.9-4.12", "s_4.9-6.9", "s_6.9-6.12", "s_4.12-6.12", "s_e4(4,12)-e6(6,12)", "ratio_6.9-6.12/4.9-4.12"]
W = ["e_big", "pair", "quantity", "E_N7/dE_N7 or step: ref", "density basis", "abs(dens)-abs(ref) MeV", "percent of abs(ref)", "run_dirs"]
out = []
for ebig, fam in ((14, ["B1", "B4x14", "B2", "B5x14"]), (10, ["B1x10", "B4x10", "B2x10", "B5x10"])):
    res = rows_for(ebig, fam)
    for ref, den in ((fam[0], fam[1]), (fam[2], fam[3])):
        for sp in ("(4,9)", "(4,12)", "(6,9)", "(6,12)"):
            s = sp.strip("()").replace(",", "_")
            for q in ("E", "dE"):
                a = res[ref]["%s%s" % (q, s)]; b = res[den]["%s%s" % (q, s)]
                out.append(dict(zip(W, [ebig, ref + "/" + den, "%s_N7 %s (e_small 6)" % (q, sp), "%.6f" % a, "%.6f" % b,
                                        "%+.6f" % (abs(b) - abs(a)), "%+.3f" % (100 * (abs(b) - abs(a)) / abs(a)), res[ref]["runs"] + " || " + res[den]["runs"]])))
        for k in KEYS:
            a = res[ref][k]; b = res[den][k]
            out.append(dict(zip(W, [ebig, ref + "/" + den, k, "%.6f" % a, "%.6f" % b,
                                    "%+.6f" % (abs(b) - abs(a)), "%+.3f" % (100 * (abs(b) - abs(a)) / abs(a)), res[ref]["runs"] + " || " + res[den]["runs"]])))
with open(D + "steps_6_12_x14_cycle20.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=W); w.writeheader(); w.writerows(out)
# checks
def last(d):
    core = None; row = None; nsplit = 0; dens = []
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: core = float(m.group(1))
        if "Omega written to file" in l: nsplit += 1
        if l.startswith("ReadDensityMatrix"): dens.append(l.strip()[:200])
    for l in open(d + "/" + os.path.basename(d) + ".flow_Rank0"):
        p = l.split()
        if len(p) > 12: row = p
    return core, row, nsplit, dens
for b, d in (("B1", R + "/q3-l4-xl6/n7-O16-B1-e6-t6-E12"), ("B4x14", R + "/q3-l4-xl6/n7-O16-B4x14-e6-t6-E12"),
             ("B5x14", R + "/q3-l4-xl6/n7-O16-B5x14-e6-t6-E12"), ("B2", R + "/q3-n7t3-xl/n7-O16-B2-e6-t6-E12")):
    core, row, ns, dens = last(d)
    e = [float(row[i]) for i in (8, 9, 10)]
    print("CHECK", b, d, "rc", open(d + "/rc").read().strip(), "core", core, "csv", dE[(b, 6, 6, 12)][1], "equal", abs(core - dE[(b, 6, 6, 12)][1]) < 5e-7,
          "step", row[0], "s", row[1], "eta123", e, "norm", "%.3e" % math.sqrt(sum(x * x for x in e)),
          "splits", ns, "exe", open(d + "/exe.txt").read().strip() if os.path.exists(d + "/exe.txt") else "no exe.txt")
    for l in dens: print("   ", l)

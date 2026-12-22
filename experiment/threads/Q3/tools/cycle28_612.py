#!/usr/bin/env python3
"""Cycle 28 card D: 16O NNLOsat e_small 6, bases B1,B4,B3,B5. N7 (6,12) from q3-nnlo-612; partners from q3-nnlo-a.
Only runs with rc 0. Writes data/nnlo612_cycle28.csv, prints tables and checks."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B3", "B5"]
def done(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=[], mass=0, bch=0)
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"].append(float(m.group(1)))
        if "Mass != Tr(rho)" in l: o["mass"] += 1
        if "BCH_Transform not converged" in l: o["bch"] += 1
    last = None
    for l in open("%s/%s.flow_Rank0" % (d, n)):
        p = l.split()
        if len(p) > 14 and re.match(r"^\d+$", p[0]): last = p
    o["eta"] = math.sqrt(sum(float(last[i]) ** 2 for i in (8, 9, 10))); o["s"] = last[1]
    o["step"] = int(last[0]); o["wall"] = float(last[14]); o["wps"] = o["wall"] / o["step"]
    return o
vals = {}; chk = []; unfinished = []
def add(space, b, dn, di):
    if not (done(dn) and done(di)): unfinished.append((space, b, dn)); return
    a = scan(di); n = scan(dn)
    vals[(space, b)] = dict(E_IMSRG2=a["core"][-1], E_N7=n["core"][-1], dE_N7=n["core"][-1] - a["core"][-1], dn=dn, di=di, n=n, a=a)
    for tag, d, o in (("N7", dn, n), ("I2", di, a)):
        chk.append((space, b, tag, os.path.basename(d), "eta=%.3e" % o["eta"], o["eta"] < 1e-3, "mass=%d" % o["mass"], "bch=%d" % o["bch"], "s=" + o["s"], "steps=%d" % o["step"], "wall/step=%.1f" % o["wps"]))
for b in B:
    di = "%s/q3-nnlo-a/i2-O16sat-%sx10-e6" % (R, b)
    add("(4,12)", b, "%s/q3-nnlo-a/n7-O16sat-%sx10-e6-t4-E12" % (R, b), di)
    add("(6,9)", b, "%s/q3-nnlo-a/n7-O16sat-%sx10-e6-t6-E9" % (R, b), di)
    add("(6,12)", b, "%s/q3-nnlo-612/n7-O16sat-%sx10-e6-t6-E12" % (R, b), di)
f6 = lambda x: "%.6f" % x
rows = []
for (sp, b), v in sorted(vals.items()):
    rows.append(dict(kind="value", space=sp, basis=b, E_IMSRG2=f6(v["E_IMSRG2"]), E_N7=f6(v["E_N7"]), dE_N7=f6(v["dE_N7"]), s=v["n"]["s"], eta="%.3e" % v["n"]["eta"], bch=v["n"]["bch"], mass=v["n"]["mass"], run_dir_N7=v["dn"], run_dir_IMSRG2=v["di"]))
for b in B:
    for a, c in (("(6,9)", "(6,12)"), ("(4,12)", "(6,12)")):
        x, y = vals.get((a, b)), vals.get((c, b))
        if x and y:
            rows.append(dict(kind="step %s->%s" % (a, c), basis=b, E_N7=f6(y["E_N7"] - x["E_N7"]), dE_N7=f6(y["dE_N7"] - x["dE_N7"]), run_dir_N7=x["dn"] + " ; " + y["dn"]))
for sp in ("(4,12)", "(6,9)", "(6,12)"):
    for a, c in (("B4", "B1"), ("B5", "B3")):
        x, y = vals.get((sp, a)), vals.get((sp, c))
        if x and y:
            rows.append(dict(kind="diff %s-%s" % (a, c), space=sp, basis="%s-%s" % (a, c), E_IMSRG2=f6(x["E_IMSRG2"] - y["E_IMSRG2"]), E_N7=f6(x["E_N7"] - y["E_N7"]), dE_N7=f6(x["dE_N7"] - y["dE_N7"]), run_dir_N7=x["dn"] + " ; " + y["dn"]))
W = ["kind", "space", "basis", "E_IMSRG2", "E_N7", "dE_N7", "s", "eta", "bch", "mass", "run_dir_N7", "run_dir_IMSRG2"]
with open(T + "/data/nnlo612_cycle28.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(rows)
for r in rows: print({k: r.get(k, "") for k in W[:10]})
s = {b: (vals[("(6,12)", b)]["dE_N7"] - vals[("(6,9)", b)]["dE_N7"]) for b in B if ("(6,12)", b) in vals and ("(6,9)", b) in vals}
if "B4" in s and "B1" in s: print("ratio step(6,9)->(6,12) B4/B1 = %.4f" % (s["B4"] / s["B1"]))
if "B5" in s and "B3" in s: print("ratio B5/B3 = %.4f" % (s["B5"] / s["B3"]))
print("UNFINISHED:", unfinished); print("CHECKS")
for c in chk: print(*c)

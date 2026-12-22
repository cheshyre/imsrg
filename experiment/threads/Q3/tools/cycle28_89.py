#!/usr/bin/env python3
"""Cycle 28 card C: 16O NNLOsat N7 (8,9) e8 from q3-nnlo-89 against (6,9) e6/e8 from q3-nnlo-a/b. Only rc 0."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B2", "B3", "B5"]
def done(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=[], mass=0, bch=0, steps=0)
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"].append(float(m.group(1)))
        if "Mass != Tr(rho)" in l: o["mass"] += 1
        if "BCH_Transform not converged" in l: o["bch"] += 1
    last = None
    for l in open("%s/%s.flow_Rank0" % (d, n)):
        p = l.split()
        if len(p) > 12 and re.match(r"^\d+$", p[0]): last = p; o["steps"] += 1
    o["eta"] = math.sqrt(sum(float(last[i]) ** 2 for i in (8, 9, 10))); o["s"] = last[1]; o["E_last"] = last[2]
    try: o["wall"] = float(open(d + "/wall_s").read())
    except Exception: o["wall"] = None
    return o
vals = {}; chk = []; unf = []; rows = []
def f6(x): return "%.6f" % x
def add(space, b, e, dn, di):
    if not (done(dn) and done(di)): unf.append((space, b, e, dn)); return
    a = scan(di); n = scan(dn)
    vals[(space, b, e)] = dict(I2=a["core"][-1], N7=n["core"][-1], dE=n["core"][-1] - a["core"][-1], dn=dn, di=di, n=n)
    for tag, d, o, E in (("N7", dn, n, n["core"][-1]), ("I2", di, a, a["core"][-1])):
        chk.append((space, b, e, tag, os.path.basename(d), "eta=%.3e" % o["eta"], o["eta"] < 1e-3, "mass=%d" % o["mass"], "bch=%d" % o["bch"], "s=" + o["s"], "steps=%d" % o["steps"]))
        rows.append(dict(run_dir=d, basis=b, e_small=e, space=space, kind=tag, E=f6(E), dE_N7=f6(n["core"][-1] - a["core"][-1]) if tag == "N7" else "", s=o["s"], eta="%.3e" % o["eta"], bch=o["bch"], mass=o["mass"]))
for b in B:
    for e in (6, 8):
        di = "%s/q3-nnlo-a/i2-O16sat-%sx10-e%d" % (R, b, e)
        add("(6,9)", b, e, "%s/q3-nnlo-%s/n7-O16sat-%sx10-e%d-t6-E9" % (R, "a" if e == 6 else "b", b, e), di)
    add("(8,9)", b, 8, "%s/q3-nnlo-89/n7-O16sat-%sx10-e8-t8-E9" % (R, b), "%s/q3-nnlo-a/i2-O16sat-%sx10-e8" % (R, b))
W = ["run_dir", "basis", "e_small", "space", "kind", "E", "dE_N7", "s", "eta", "bch", "mass"]
with open(T + "/data/nnlo89_cycle28.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(rows)
g = lambda s, b, e: vals.get((s, b, e))
print("UNFINISHED:", unf)
print("\nbasis  dE(6,9;e6) dE(6,9;e8) dE(8,9;e8) | D=89e8-69e6 | e-step=69e8-69e6 | 3b-step=89e8-69e8 | E_N7(8,9;e8)")
for b in B:
    a, c, d = g("(6,9)", b, 6), g("(6,9)", b, 8), g("(8,9)", b, 8)
    if a and c and d:
        print(b, *["%.4f" % x for x in (a["dE"], c["dE"], d["dE"], d["dE"] - a["dE"], c["dE"] - a["dE"], d["dE"] - c["dE"], d["N7"])])
    else: print(b, "missing", bool(a), bool(c), bool(d))
D = {b: g("(8,9)", b, 8)["dE"] - g("(6,9)", b, 6)["dE"] for b in B if g("(8,9)", b, 8) and g("(6,9)", b, 6)}
print("\n|D(B4)|-|D(B1)| =", abs(D["B4"]) - abs(D["B1"]), " |D(B5)|-|D(B3)| =", abs(D["B5"]) - abs(D["B3"]))
print("B3 verdict: |D|=%.4f -> %s" % (abs(D["B3"]), "FLAT" if abs(D["B3"]) < 0.3 else "NOT flat"))
print("E_N7 B4-B1 =", g("(8,9)", "B4", 8)["N7"] - g("(8,9)", "B1", 8)["N7"], " B5-B3 =", g("(8,9)", "B5", 8)["N7"] - g("(8,9)", "B3", 8)["N7"])
print("\nCHECKS")
for c in chk: print(*c)
print("\nWALL per step (8,9):")
for b in B:
    d = g("(8,9)", b, 8)
    if d:
        w = float(open(d["dn"] + "/wall_s").read()) if os.path.exists(d["dn"] + "/wall_s") else None
        print(b, d["n"]["steps"], w)

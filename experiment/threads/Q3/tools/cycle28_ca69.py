#!/usr/bin/env python3
"""Cycle 28 card B: 40Ca NNLOsat N7 at (6,9) from q3-ca-69, IMSRG(2) partners and (4,9) N7 from q3-ca-nnlo2.
Default splitting only. Only runs with rc 0 are used for values; others listed unfinished with last flow row.
Writes data/ca69_cycle28.csv, prints tables and checks."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B2", "B5", "B3"]; ES = [6, 8]
def done(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=[], ehf=set(), mass=0, bch=0, eta=float("nan"), s="", last="")
    try:
        for l in open(d + "/out.txt", errors="replace"):
            m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
            if m: o["core"].append(float(m.group(1)))
            m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
            if m: o["ehf"].add(m.group(1))
            if "Mass != Tr(rho)" in l: o["mass"] += 1
            if "BCH_Transform not converged" in l: o["bch"] += 1
    except OSError: pass
    last = None
    try:
        for l in open("%s/%s.flow_Rank0" % (d, n)):
            p = l.split()
            if len(p) > 12 and re.match(r"^\d+$", p[0]): last = p
    except OSError: pass
    if last:
        o["eta"] = math.sqrt(sum(float(last[i]) ** 2 for i in (8, 9, 10))); o["s"] = last[1]; o["last"] = "s=%s E=%s" % (last[1], last[2])
    return o
vals = {}; rows = []; unfinished = []; chk = []
W = ["kind", "space", "basis", "e_small", "run_dir", "finished", "E", "dE_N7", "s", "eta", "bch", "mass", "EHF", "note"]
def f6(x): return "%.6f" % x
def add(space, b, e, dn, di):
    fn, fi = done(dn), done(di)
    a = scan(di); n = scan(dn)
    for tag, d, o, fin in (("N7", dn, n, fn), ("I2", di, a, fi)):
        E = f6(o["core"][-1]) if (fin and o["core"]) else ""
        rows.append(dict(kind="run " + tag, space=space, basis=b, e_small=e, run_dir=d, finished="yes" if fin else "no", E=E,
            s=o["s"], eta="%.3e" % o["eta"], bch=o["bch"], mass=o["mass"], EHF=";".join(sorted(o["ehf"])), note="" if fin else "last flow row " + o["last"]))
        if fin: chk.append((space, b, e, tag, os.path.basename(d), "eta=%.3e" % o["eta"], o["eta"] < 1e-3, "bch=%d" % o["bch"], "mass=%d" % o["mass"], sorted(o["ehf"])))
    if not (fn and fi): unfinished.append((space, b, e, "N7 last: " + n["last"] if not fn else "I2 unfinished")); return
    vals[(space, b, e)] = dict(E2=a["core"][-1], E7=n["core"][-1], d=n["core"][-1] - a["core"][-1], dn=dn, di=di)
for b in B:
    for e in ES:
        di = "%s/q3-ca-nnlo2/i2-Ca40sat-%sx10-e%d" % (R, b, e)
        add("(4,9)", b, e, "%s/q3-ca-nnlo2/n7-Ca40sat-%sx10-e%d-t4-E9" % (R, b, e), di)
        add("(6,9)", b, e, "%s/q3-ca-69/n7-Ca40sat-%sx10-e%d-t6-E9" % (R, b, e), di)
for (sp, b, e), v in sorted(vals.items()):
    rows.append(dict(kind="value", space=sp, basis=b, e_small=e, run_dir=v["dn"] + " ; " + v["di"], finished="yes", E=f6(v["E7"]), dE_N7=f6(v["d"]), note="E_IMSRG2=" + f6(v["E2"])))
for b in B:
    for e in ES:
        x, y = vals.get(("(4,9)", b, e)), vals.get(("(6,9)", b, e))
        if x and y: rows.append(dict(kind="trunc step (4,9)->(6,9)", basis=b, e_small=e, E=f6(y["E7"] - x["E7"]), dE_N7=f6(y["d"] - x["d"]), run_dir=x["dn"] + " ; " + y["dn"]))
    for sp in ("(4,9)", "(6,9)"):
        x, y = vals.get((sp, b, 6)), vals.get((sp, b, 8))
        if x and y: rows.append(dict(kind="e6->e8 step", space=sp, basis=b, E=f6(y["E7"] - x["E7"]), dE_N7=f6(y["d"] - x["d"]), note="step E_IMSRG2=" + f6(y["E2"] - x["E2"]), run_dir=x["dn"] + " ; " + y["dn"]))
for sp in ("(4,9)", "(6,9)"):
    for e in ES:
        for a, c in (("B4", "B1"), ("B5", "B2")):
            x, y = vals.get((sp, a, e)), vals.get((sp, c, e))
            if x and y: rows.append(dict(kind="diff %s-%s" % (a, c), space=sp, basis="%s-%s" % (a, c), e_small=e, E=f6(x["E7"] - y["E7"]), dE_N7=f6(x["d"] - y["d"]), note="E_IMSRG2 diff=" + f6(x["E2"] - y["E2"]), run_dir=x["dn"] + " ; " + y["dn"]))
with open(T + "/data/ca69_cycle28.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(rows)
for r in rows:
    if r["kind"] != "run N7" and r["kind"] != "run I2": print({k: r.get(k, "") for k in W if k != "run_dir"})
print("\nUNFINISHED:", unfinished)
print("\nCHECKS")
for c in chk: print(*c)

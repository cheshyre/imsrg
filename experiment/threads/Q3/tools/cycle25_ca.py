#!/usr/bin/env python3
"""Cycle 25 card D: 40Ca NNLOsat. N7 default (4,12) from q3-ca-nnlo3, IMSRG(2) partners and (4,9) from q3-ca-nnlo2.
No-splitting (wns-*) runs of q3-ca-nnlo3 are used only if rc is 0 (N7 wns runs are listed as unfinished otherwise).
Only runs with rc 0. Writes data/ca_cycle25.csv, prints tables and checks."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B2", "B5", "B3"]; ES = [6, 8]
def done(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=[], ehf=set(), mass=0, bch=0)
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"].append(float(m.group(1)))
        m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
        if m: o["ehf"].add(m.group(1))
        if "Mass != Tr(rho)" in l: o["mass"] += 1
        if "BCH_Transform not converged" in l: o["bch"] += 1
    last = None
    for l in open("%s/%s.flow_Rank0" % (d, n)):
        p = l.split()
        if len(p) > 12 and re.match(r"^\d+$", p[0]): last = p
    o["eta"] = math.sqrt(sum(float(last[i]) ** 2 for i in (8, 9, 10))); o["s"] = last[1]
    return o
vals = {}; chk = []; unfinished = []
def add(space, b, e, dn, di):
    if not (done(dn) and done(di)): unfinished.append((space, b, e)); return
    a = scan(di); n = scan(dn)
    vals[(space, b, e)] = dict(E_IMSRG2=a["core"][-1], E_N7=n["core"][-1], dE_N7=n["core"][-1] - a["core"][-1], dn=dn, di=di)
    for tag, d, o in (("N7", dn, n), ("I2", di, a)):
        chk.append((space, b, e, tag, os.path.basename(d), "eta=%.3e" % o["eta"], o["eta"] < 1e-3, "mass=%d" % o["mass"], "bch=%d" % o["bch"], "EHF", sorted(o["ehf"]), "s=" + o["s"]))
for b in B:
    for e in ES:
        di = "%s/q3-ca-nnlo2/i2-Ca40sat-%sx10-e%d" % (R, b, e)
        add("(4,9)", b, e, "%s/q3-ca-nnlo2/n7-Ca40sat-%sx10-e%d-t4-E9" % (R, b, e), di)
        add("(4,12)", b, e, "%s/q3-ca-nnlo3/n7-Ca40sat-%sx10-e%d-t4-E12" % (R, b, e), di)
# no-splitting runs
for b in B:
    for e in ES:
        dn = "%s/q3-ca-nnlo3/wns-n7-Ca40sat-%sx10-e%d-t4-E12" % (R, b, e)
        if os.path.isdir(dn): add("(4,12) none", b, e, dn, "%s/q3-ca-nnlo3/wns-Ca40sat-%sx10-e%d" % (R, b, e))
        else: unfinished.append(("(4,12) none: no wns N7 E12 run directory", b, e))
rows = []
def f6(x): return "%.6f" % x
for (sp, b, e), v in sorted(vals.items()):
    rows.append(dict(kind="value", space=sp, basis=b, e_small=e, E_IMSRG2=f6(v["E_IMSRG2"]), E_N7=f6(v["E_N7"]), dE_N7=f6(v["dE_N7"]), run_dir_N7=v["dn"], run_dir_IMSRG2=v["di"]))
for b in B:
    for e in ES:
        x, y = vals.get(("(4,9)", b, e)), vals.get(("(4,12)", b, e))
        if x and y:
            rows.append(dict(kind="step (4,9)->(4,12) of dE_N7", space="", basis=b, e_small=e, E_N7=f6(y["E_N7"] - x["E_N7"]), dE_N7=f6(y["dE_N7"] - x["dE_N7"]), run_dir_N7=x["dn"] + " ; " + y["dn"], run_dir_IMSRG2=x["di"]))
for sp in ("(4,9)", "(4,12)"):
    for e in ES:
        for a, c in (("B4", "B1"), ("B5", "B2"), ("B3", "B2")):
            x, y = vals.get((sp, a, e)), vals.get((sp, c, e))
            if x and y:
                rows.append(dict(kind="diff %s-%s" % (a, c), space=sp, basis="%s-%s" % (a, c), e_small=e, E_IMSRG2=f6(x["E_IMSRG2"] - y["E_IMSRG2"]), E_N7=f6(x["E_N7"] - y["E_N7"]), dE_N7=f6(x["dE_N7"] - y["dE_N7"]), run_dir_N7=x["dn"] + " ; " + y["dn"], run_dir_IMSRG2=x["di"] + " ; " + y["di"]))
W = ["kind", "space", "basis", "e_small", "E_IMSRG2", "E_N7", "dE_N7", "run_dir_N7", "run_dir_IMSRG2"]
with open(T + "/data/ca_cycle25.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(rows)
for r in rows: print({k: r.get(k, "") for k in W[:7]})
print("\nUNFINISHED / missing:", unfinished)
print("\nCHECKS")
for c in chk: print(*c)

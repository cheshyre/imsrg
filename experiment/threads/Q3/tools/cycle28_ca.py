#!/usr/bin/env python3
"""Cycle 28 card A (from cycle25_ca.py). Cycle 25 card D: 40Ca NNLOsat. N7 default (4,12) from q3-ca-nnlo3, IMSRG(2) partners and (4,9) from q3-ca-nnlo2.
No-splitting (wns-*) runs of q3-ca-nnlo3 are used only if rc is 0 (N7 wns runs are listed as unfinished otherwise).
Only runs with rc 0. Writes data/ca_cycle28.csv, prints tables and checks."""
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

runs = {}  # dir -> info
def get(d):
    if d in runs: return runs[d]
    if not done(d): return None
    o = scan(d); runs[d] = o; return o
vals = {}; unfinished = []
def add(sch, b, e, dn, di, space):
    a = get(di); n = get(dn)
    if a is None or n is None:
        unfinished.append((sch, b, e, [d for d, x in ((dn, n), (di, a)) if x is None])); return
    vals[(sch, b, e)] = dict(E2=a["core"][-1], E7=n["core"][-1], dE=n["core"][-1] - a["core"][-1], dn=dn, di=di, space=space)
meta = {}
for b in B:
    for e in ES:
        nn3 = "q3-ca-69" if b == "B3" else "q3-ca-nnlo3"
        wi = "%s/%s/wns-Ca40sat-%sx10-e%d" % (R, nn3, b, e)
        wn = wi + "-t4-E9"
        di = "%s/q3-ca-nnlo2/i2-Ca40sat-%sx10-e%d" % (R, b, e)
        specs = [("def9", "%s/q3-ca-nnlo2/n7-Ca40sat-%sx10-e%d-t4-E9" % (R, b, e), di, "(4,9)", "default"),
                 ("none9", wn, wi, "(4,9)", "none"),
                 ("def12", "%s/q3-ca-nnlo3/n7-Ca40sat-%sx10-e%d-t4-E12" % (R, b, e), di, "(4,12)", "default")]
        for sch, dn, dii, sp, split in specs:
            add(sch, b, e, dn, dii, sp)
            meta[dn] = (sp, b, e, split, "N7"); meta[dii] = (sp, b, e, split, "IMSRG2")
rows = []; chk = []
def f6(x): return "%.6f" % x
for d, (sp, b, e, split, kind) in sorted(meta.items(), key=lambda kv: kv[0]):
    o = runs.get(d)
    if o is None: continue
    n7 = [v for (sch, bb, ee), v in vals.items() if v["dn"] == d]
    dE = f6(n7[0]["dE"]) if n7 else ""
    rows.append(dict(run_dir=d, space=sp, basis=b, e_small=e, scheme=split + " " + kind, E=f6(o["core"][-1]), dE_N7=dE, s=o["s"], eta="%.3e" % o["eta"], bch=o["bch"], mass=o["mass"], EHF=";".join(sorted(o["ehf"]))))
    chk.append((kind, split, sp, b, e, "eta=%.3e" % o["eta"], "OK" if o["eta"] < 1e-3 else "FAIL", "bch=%d" % o["bch"], "mass=%d" % o["mass"], "EHF", sorted(o["ehf"]), "ehfok" if o["ehf"] == {"-94.5768920"} else "EHF-DIFF"))
W = ["run_dir", "space", "basis", "e_small", "scheme", "E", "dE_N7", "s", "eta", "bch", "mass", "EHF"]
with open(T + "/data/ca_cycle28.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(rows)
print("rows", len(rows))
def v(sch, b, e, k): return vals[(sch, b, e)][k]
def tab(sch, title):
    print("\n" + title); print("basis | dE6 | dE8 | step dE | step E2 | step E7 | E7(6) | E7(8)")
    for b in B:
        try:
            print(b, *["%.4f" % x for x in (v(sch,b,6,"dE"), v(sch,b,8,"dE"), v(sch,b,8,"dE")-v(sch,b,6,"dE"), v(sch,b,8,"E2")-v(sch,b,6,"E2"), v(sch,b,8,"E7")-v(sch,b,6,"E7"), v(sch,b,6,"E7"), v(sch,b,8,"E7"))], sep=" | ")
        except KeyError: print(b, "missing")
    for a, c in (("B4","B1"),("B5","B2")):
        try:
            sa = v(sch,a,8,"dE")-v(sch,a,6,"dE"); sc = v(sch,c,8,"dE")-v(sch,c,6,"dE")
            print("|step %s|-|step %s| = %.4f ; E7 %s-%s: e6 %.4f e8 %.4f ; E2 %s-%s: e6 %.4f e8 %.4f" % (a, c, abs(sa)-abs(sc), a, c, v(sch,a,6,"E7")-v(sch,c,6,"E7"), v(sch,a,8,"E7")-v(sch,c,8,"E7"), a, c, v(sch,a,6,"E2")-v(sch,c,6,"E2"), v(sch,a,8,"E2")-v(sch,c,8,"E2")))
        except KeyError: print(a, c, "missing")
tab("def9", "(4,9) default"); tab("none9", "(4,9) none"); tab("def12", "(4,12) default")
print("\nUNFINISHED:", unfinished)
print("\nCHECKS")
for c in chk: print(*c)

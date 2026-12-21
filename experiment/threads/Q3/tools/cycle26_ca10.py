#!/usr/bin/env python3
"""Cycle 26 card A: 40Ca NNLOsat e_small 6,8,10, five bases, (4,9). Only runs with rc 0. Writes data/ca_e10_cycle26.csv."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B2", "B5", "B3"]; ES = [6, 8, 10]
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
    o["eta"] = math.sqrt(sum(float(last[i]) ** 2 for i in (8, 9, 10)))
    return o
def dirs(b, e):
    s = "q3-nnlo-e10" if e == 10 else "q3-ca-nnlo2"
    return ("%s/%s/i2-Ca40sat-%sx10-e%d" % (R, s, b, e), "%s/%s/n7-Ca40sat-%sx10-e%d-t4-E9" % (R, s, b, e))
def args(d):
    t = open(d + "/args.txt").read().split()
    return {x.split("=", 1)[0]: x.split("=", 1)[1] for x in t if "=" in x}
V = {}; chk = []; running = []
for b in B:
    for e in ES:
        di, dn = dirs(b, e)
        if not (done(di) and done(dn)): running.append((b, e)); continue
        a, n = scan(di), scan(dn)
        ok = True
        for tag, d, o in (("I2", di, a), ("N7", dn, n)):
            good = o["eta"] < 1e-3 and o["mass"] == 0 and o["ehf"] == {"-94.5768920"}
            ok &= good
            chk.append((b, e, tag, os.path.basename(d), "eta=%.3e" % o["eta"], "mass=%d" % o["mass"], "bch=%d" % o["bch"], sorted(o["ehf"]), "PASS" if good else "FAIL"))
        if ok: V[(b, e)] = dict(I2=a["core"][-1], N7=n["core"][-1], di=di, dn=dn)
        else: running.append((b, e, "failed check"))
# args check e8 vs e10
argchk = []
for b in B:
    for k in (0, 1):
        d8, d10 = dirs(b, 8)[k], dirs(b, 10)[k]
        try:
            a8, a10 = args(d8), args(d10)
        except OSError: argchk.append((b, k, "missing")); continue
        diff = sorted(x for x in set(a8) | set(a10) if a8.get(x) != a10.get(x))
        argchk.append((b, "I2" if k == 0 else "N7", diff, "PASS" if set(diff) <= {"emax_imsrg", "scratch", "intfile", "flowfile"} else "FAIL"))
rows = []
def f(x): return "%.6f" % x
def put(kind, q, b, e, val, dirl):
    rows.append(dict(kind=kind, quantity=q, basis=b, e_small=e, value=f(val) if isinstance(val, float) else val, run_dirs=" ; ".join(dirl)))
def dE(b, e):
    v = V.get((b, e)); return None if v is None else v["N7"] - v["I2"]
def dr(b, e): v = V[(b, e)]; return [v["di"], v["dn"]]
for b in B:
    for e in ES:
        if (b, e) in V:
            v = V[(b, e)]
            put("value", "E_IMSRG2", b, e, v["I2"], [v["di"]]); put("value", "E_N7", b, e, v["N7"], [v["dn"]]); put("value", "dE_N7", b, e, dE(b, e), dr(b, e))
        else:
            for q in ("E_IMSRG2", "E_N7", "dE_N7"): put("value", q, b, e, "running", [])
def have(*ks): return all(k in V for k in ks)
for b in B:
    for (e1, e2) in ((6, 8), (8, 10), (6, 10)):
        if have((b, e1), (b, e2)): put("step", "dE_N7(%d)-dE_N7(%d)" % (e2, e1), b, "%d->%d" % (e1, e2), dE(b, e2) - dE(b, e1), dr(b, e1) + dr(b, e2))
        else: put("step", "dE_N7 step", b, "%d->%d" % (e1, e2), "running", [])
    for e in (6, 8):
        if have((b, e), (b, 10)):
            for q in ("I2", "N7"):
                put("T", "T_%s=E(e%d)-E(e10)" % (q, e), b, e, V[(b, e)][q] - V[(b, 10)][q], dr(b, e) + dr(b, 10))
        else:
            put("T", "T", b, e, "running", [])
def absstep(b, e1, e2):
    return abs(dE(b, e2) - dE(b, e1)) if have((b, e1), (b, e2)) else None
for a, c in (("B4", "B1"), ("B5", "B2")):
    for (e1, e2) in ((6, 8), (8, 10)):
        x, y = absstep(a, e1, e2), absstep(c, e1, e2)
        put("absstep", "|%s|-|%s| of dE_N7 step" % (a, c), "%s-%s" % (a, c), "%d->%d" % (e1, e2), "running" if x is None or y is None else x - y, [])
for a, c in (("B4", "B1"), ("B5", "B2"), ("B3", "B5")):
    for e in ES:
        for q in ("N7", "dE"):
            if have((a, e), (c, e)):
                g = (lambda b: V[(b, e)]["N7"]) if q == "N7" else (lambda b: dE(b, e))
                put("diff", "%s %s-%s" % ("E_N7" if q == "N7" else "dE_N7", a, c), "%s-%s" % (a, c), e, g(a) - g(c), dr(a, e) + dr(c, e))
            else: put("diff", "%s-%s" % (a, c), "%s-%s" % (a, c), e, "running", [])
for a, c in (("B4", "B1"), ("B5", "B2")):
    for e in (6, 8):
        for q in ("I2", "N7"):
            if have((a, e), (a, 10), (c, e), (c, 10)):
                ta = V[(a, e)][q] - V[(a, 10)][q]; tc = V[(c, e)][q] - V[(c, 10)][q]
                put("ratio", "T_%s(%s)/T_%s(%s)" % (q, a, q, c), "%s/%s" % (a, c), e, ta / tc, dr(a, e) + dr(a, 10) + dr(c, e) + dr(c, 10))
            else: put("ratio", "T ratio", "%s/%s" % (a, c), e, "running", [])
W = ["kind", "quantity", "basis", "e_small", "value", "run_dirs"]
with open(T + "/data/ca_e10_cycle26.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, W); w.writeheader(); w.writerows(rows)
for r in rows: print(r["kind"], r["quantity"], r["basis"], r["e_small"], r["value"])
print("\nNOT USED:", running); print("\nCHECKS")
for c in chk: print(*c)
print("\nARGS e8 vs e10")
for c in argchk: print(*c)

#!/usr/bin/env python3
"""Cycle 27 card B: NNLOsat e_small 10, 40Ca (4,9) e6..10 and 16O (4,12) e4..10, five bases. Only runs with rc 0.
Writes data/ca_e10_cycle27.csv and data/o16_e10_cycle27.csv. Adapted from cycle26_ca10.py."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B2", "B5", "B3"]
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
def args(d):
    t = open(d + "/args.txt").read().split()
    return {x.split("=", 1)[0]: x.split("=", 1)[1] for x in t if "=" in x}
def dirs_ca(b, e):
    s = "q3-nnlo-e10" if e == 10 else "q3-ca-nnlo2"
    return ("%s/%s/i2-Ca40sat-%sx10-e%d" % (R, s, b, e), "%s/%s/n7-Ca40sat-%sx10-e%d-t4-E9" % (R, s, b, e))
def dirs_o(b, e):
    s = "q3-nnlo-e10" if e == 10 else "q3-nnlo-a"
    return ("%s/%s/i2-O16sat-%sx10-e%d" % (R, s, b, e), "%s/%s/n7-O16sat-%sx10-e%d-t4-E12" % (R, s, b, e))
def f(x): return "%.6f" % x

def run(nuc, ES, dirs, ehf_ref, outname):
    V = {}; chk = []; notused = []; ehfs = {}
    for b in B:
        for e in ES:
            di, dn = dirs(b, e)
            if not (done(di) and done(dn)): notused.append((b, e, "not complete")); continue
            a, n = scan(di), scan(dn); ok = True
            for tag, d, o in (("I2", di, a), ("N7", dn, n)):
                good = o["eta"] < 1e-3 and o["mass"] == 0 and (ehf_ref is None or o["ehf"] == {ehf_ref})
                if e == 10: ehfs[(b, tag)] = sorted(o["ehf"])
                ok &= good
                chk.append((nuc, b, e, tag, os.path.basename(d), "eta=%.3e" % o["eta"], "mass=%d" % o["mass"], "bch=%d" % o["bch"], sorted(o["ehf"]), "PASS" if good else "FAIL"))
            if ok: V[(b, e)] = dict(I2=a["core"][-1], N7=n["core"][-1], di=di, dn=dn)
            else: notused.append((b, e, "failed check"))
    argchk = []
    for b in B:
        for k in (0, 1):
            d8, d10 = dirs(b, 8)[k], dirs(b, 10)[k]
            try: a8, a10 = args(d8), args(d10)
            except OSError: argchk.append((nuc, b, k, "missing")); continue
            diff = sorted(x for x in set(a8) | set(a10) if a8.get(x) != a10.get(x))
            argchk.append((nuc, b, "I2" if k == 0 else "N7", diff, "PASS" if set(diff) <= {"emax_imsrg", "scratch", "intfile", "flowfile"} else "FAIL"))
    rows = []
    def put(kind, q, b, e, val, dl):
        rows.append(dict(kind=kind, quantity=q, basis=b, e_small=e, value=f(val) if isinstance(val, float) else val, run_dirs=" ; ".join(dl)))
    def dE(b, e): v = V[(b, e)]; return v["N7"] - v["I2"]
    def dr(b, e): v = V[(b, e)]; return [v["di"], v["dn"]]
    def have(*ks): return all(k in V for k in ks)
    for b in B:
        for e in ES:
            if (b, e) in V:
                v = V[(b, e)]
                put("value", "E_IMSRG2", b, e, v["I2"], [v["di"]]); put("value", "E_N7", b, e, v["N7"], [v["dn"]]); put("value", "dE_N7", b, e, dE(b, e), dr(b, e))
            else:
                for q in ("E_IMSRG2", "E_N7", "dE_N7"): put("value", q, b, e, "not_used", [])
    steps = list(zip(ES[:-1], ES[1:])) + ([(ES[0], ES[-1])] if nuc == "Ca40" else [])
    for b in B:
        for (e1, e2) in steps:
            if have((b, e1), (b, e2)): put("step", "dE_N7(%d)-dE_N7(%d)" % (e2, e1), b, "%d->%d" % (e1, e2), dE(b, e2) - dE(b, e1), dr(b, e1) + dr(b, e2))
            else: put("step", "dE_N7 step", b, "%d->%d" % (e1, e2), "not_used", [])
        for e in ES[:-1]:
            for q in ("I2", "N7"):
                if have((b, e), (b, 10)): put("T", "T_%s=E(e%d)-E(e10)" % (q, e), b, e, V[(b, e)][q] - V[(b, 10)][q], dr(b, e) + dr(b, 10))
                else: put("T", "T_%s" % q, b, e, "not_used", [])
        for e in (6, 8):
            if have((b, e), (b, 10)): put("route", "miss=[E_I2(10)+dE(e)]-E_N7(10)", b, e, (V[(b, 10)]["I2"] + dE(b, e)) - V[(b, 10)]["N7"], dr(b, e) + dr(b, 10))
            else: put("route", "miss", b, e, "not_used", [])
    for (e1, e2) in list(zip(ES[:-1], ES[1:])):
        for a, c in (("B4", "B1"), ("B5", "B2")):
            if have((a, e1), (a, e2), (c, e1), (c, e2)):
                put("absstep", "|%s|-|%s| of dE_N7 step" % (a, c), "%s-%s" % (a, c), "%d->%d" % (e1, e2), abs(dE(a, e2) - dE(a, e1)) - abs(dE(c, e2) - dE(c, e1)), [])
            else: put("absstep", "absstep", "%s-%s" % (a, c), "%d->%d" % (e1, e2), "not_used", [])
    for a, c in (("B4", "B1"), ("B5", "B2"), ("B3", "B5")):
        for e in ES:
            for q in ("E_N7", "dE_N7"):
                if have((a, e), (c, e)):
                    g = (lambda b: V[(b, e)]["N7"]) if q == "E_N7" else (lambda b: dE(b, e))
                    put("diff", "%s %s-%s" % (q, a, c), "%s-%s" % (a, c), e, g(a) - g(c), dr(a, e) + dr(c, e))
                else: put("diff", "%s-%s" % (a, c), "%s-%s" % (a, c), e, "not_used", [])
    W = ["kind", "quantity", "basis", "e_small", "value", "run_dirs"]
    with open(T + "/data/" + outname, "w", newline="") as fh:
        w = csv.DictWriter(fh, W); w.writeheader(); w.writerows(rows)
    print("=====", nuc)
    for r in rows: print(r["kind"], r["quantity"], r["basis"], r["e_small"], r["value"])
    print("NOT USED:", notused); print("CHECKS")
    for c in chk: print(*c)
    print("ARGS e8 vs e10")
    for c in argchk: print(*c)
    return V, ehfs
run("Ca40", [6, 8, 10], dirs_ca, "-94.5768920", "ca_e10_cycle27.csv")
V, ehfs = run("O16", [4, 6, 8, 10], dirs_o, None, "o16_e10_cycle27.csv")
vals = sorted({x for v in ehfs.values() for x in v}); print("O16 EHF distinct at e10:", vals, "spread", float(vals[-1]) - float(vals[0]))

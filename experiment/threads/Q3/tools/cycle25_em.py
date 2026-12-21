#!/usr/bin/env python3
"""Cycle 23 card C: EM1.8/2.0 without Omega splitting (e_big 10, (4,12)); (6,12) e_small 6/8 at e_big 14. Prints all tables, writes two CSVs."""
import os, re, csv, math, subprocess
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
D = T + "/data/"
def core(d):
    e = None
    p = os.path.join(d, "out.txt")
    if not os.path.exists(p): return None
    for l in open(p, errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: e = float(m.group(1))
    return e
def rc0(d):
    p = os.path.join(d, "rc")
    return os.path.exists(p) and open(p).read().strip() == "0"
def flow(d):
    rows = []
    for f in os.listdir(d):
        if f.endswith(".flow_Rank0"):
            for l in open(os.path.join(d, f)):
                t = l.split()
                if len(t) > 12 and re.match(r"^\d+$", t[0]):
                    rows.append(dict(i=int(t[0]), s=float(t[1]), E=float(t[2]), e1=float(t[8]), e2=float(t[9]), e3=float(t[10])))
    return rows
def enorm(r): return math.sqrt(r["e1"]**2 + r["e2"]**2 + r["e3"]**2)
def f6(x): return "" if x is None else "%.6f" % x
BAS = ["B1", "B4", "B2", "B5"]; ES = [4, 6, 8]

# ---------- step 1
tot = {}
for r in csv.DictReader(open(D + "total_em_cycle21.csv")):
    if r["kind"] == "ebig10 value" and r["space"] == "(4,12)":
        tot[(r["basis"], int(r["e_small"]))] = r
val = {}   # (scheme,basis,e) -> dict
rows1 = []
for b in BAS:
    for e in ES:
        dd = tot[(b, e)]
        val[("default", b, e)] = dict(I2=float(dd["E_IMSRG2"]), N7=float(dd["E_N7"]), dN=float(dd["dE_N7"]), dN7=dd["run_dir_N7"], dI2=dd["run_dir_IMSRG2"])
        di = "%s/q3-em-ns/wns-i2-O16-%sx10-e%d" % (R, b, e); dn = "%s/q3-em-ns/wns-n7-O16-%sx10-e%d-t4-E12" % (R, b, e)
        ok = rc0(di) and rc0(dn) and core(di) is not None and core(dn) is not None
        if ok:
            i2, n7 = core(di), core(dn)
            val[("none", b, e)] = dict(I2=i2, N7=n7, dN=n7 - i2, dN7=dn, dI2=di)
for k, v in sorted(val.items()):
    rows1.append(dict(kind="value", scheme=k[0], basis=k[1], e_small=k[2], E_IMSRG2=f6(v["I2"]), E_N7=f6(v["N7"]), dE_N7=f6(v["dN"]), run_dir_N7=v["dN7"], run_dir_IMSRG2=v["dI2"]))
missing = [(b, e) for b in BAS for e in ES if ("none", b, e) not in val]
print("unfinished (none):", missing)
# step 2
def step(sch, b, key, e0, e1):
    a, c = val.get((sch, b, e0)), val.get((sch, b, e1))
    return None if a is None or c is None else c[key] - a[key]
print("\nscheme shift dE_N7(none)-dE_N7(default)")
for b in BAS:
    for e in ES:
        if ("none", b, e) in val:
            sh = val[("none", b, e)]["dN"] - val[("default", b, e)]["dN"]
            print(b, e, "%.6f" % sh, "dE none %.6f default %.6f" % (val[("none", b, e)]["dN"], val[("default", b, e)]["dN"]))
            rows1.append(dict(kind="scheme shift dE_N7 (none-default)", basis=b, e_small=e, dE_N7=f6(sh)))
st = {}
print("\nsteps")
for sch in ("none", "default"):
    for b in BAS:
        for (k, (e0, e1)) in (("e4->e6", (4, 6)), ("e6->e8", (6, 8))):
            sd = step(sch, b, "dN", e0, e1); se = step(sch, b, "N7", e0, e1)
            st[(sch, b, k)] = (sd, se)
            print(sch, b, k, "step dE_N7", f6(sd), "step E_N7", f6(se))
            rows1.append(dict(kind="step", scheme=sch, basis=b, e_small=k, E_N7=f6(se), dE_N7=f6(sd)))
print("\n|Bbig|-|Bsmall| of dE_N7 steps; rule")
for big, small in (("B4", "B1"), ("B5", "B2")):
    for k in ("e4->e6", "e6->e8"):
        s = {}
        for sch in ("none", "default"):
            a, c = st[(sch, big, k)][0], st[(sch, small, k)][0]
            s[sch] = None if a is None or c is None else abs(a) - abs(c)
        if all(v is not None for v in s.values()):
            ch = s["none"] - s["default"]
            sign = (s["none"] > 0) != (s["default"] > 0)
            res = "NOT SEPARABLE" if (abs(ch) > 0.01 and sign) else "separable (rule not met)"
            print(big, small, k, "none %.6f default %.6f change %.6f signchange %s -> %s" % (s["none"], s["default"], ch, sign, res))
        else:
            res = "not applicable (a number is missing)"
            print(big, small, k, s, res)
        rows1.append(dict(kind="|%s|-|%s| of dE_N7 step" % (big, small), e_small=k, E_IMSRG2=f6(s["none"]), E_N7=f6(s["default"]), dE_N7=res, scheme="none | default | rule"))
print("\nE_N7 differences")
for big, small in (("B4", "B1"), ("B5", "B2")):
    for e in ES:
        o = []
        for sch in ("none", "default"):
            a, c = val.get((sch, big, e)), val.get((sch, small, e))
            o.append(None if a is None or c is None else a["N7"] - c["N7"])
        print(big, small, e, "none", f6(o[0]), "default", f6(o[1]), "change", f6(None if None in o else o[0] - o[1]))
        rows1.append(dict(kind="E_N7(%s)-E_N7(%s)" % (big, small), e_small=e, E_IMSRG2=f6(o[0]), E_N7=f6(o[1]), dE_N7=f6(None if None in o else o[0] - o[1]), scheme="none | default | change"))
    for e in ES:
        o = []
        for sch in ("none", "default"):
            a, c = val.get((sch, big, e)), val.get((sch, small, e))
            o.append(None if a is None or c is None else a["dN"] - c["dN"])
        print(" dE_N7 diff", big, small, e, "none", f6(o[0]), "default", f6(o[1]))
with open(D + "em_ns_cycle25.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["kind", "scheme", "basis", "e_small", "E_IMSRG2", "E_N7", "dE_N7", "run_dir_N7", "run_dir_IMSRG2"]); w.writeheader(); w.writerows(rows1)

# ---------- step 3
xl = {
 ("B2", 6): (R + "/q3-n7t3-xl/n7-O16-B2-e6-t6-E12", R + "/q3-tri-nat/tri-O16-B2-e6"),
 ("B2", 8): (R + "/q3-n7t4-xl/n7-O16-B2-e8-t6-E12", R + "/q3-tri-nat/tri-O16-B2-e8"),
 ("B5x14", 6): (R + "/q3-l4-xl6/n7-O16-B5x14-e6-t6-E12", R + "/q3-l4/i2-O16-B5x14-e6"),
 ("B5x14", 8): (R + "/q3-l4-xl8/n7-O16-B5x14-e8-t6-E12", R + "/q3-l4/i2-O16-B5x14-e8"),
 ("B4x14", 6): (R + "/q3-l4-xl6/n7-O16-B4x14-e6-t6-E12", R + "/q3-l4/i2-O16-B4x14-e6"),
 ("B4x14", 8): (R + "/q3-l4-xl8/n7-O16-B4x14-e8-t6-E12", R + "/q3-l4/i2-O16-B4x14-e8"),
 ("B1", 6): (R + "/q3-l4-xl6/n7-O16-B1-e6-t6-E12", R + "/q3-tri-nat/tri-O16-B1-e6"),
 ("B1", 8): (R + "/q3-l4-xl8/n7-O16-B1-e8-t6-E12", R + "/q3-tri-nat/tri-O16-B1-e8"),
}
v3 = {}
print("\n(6,12) e_big 14")
for k, (dn, di) in xl.items():
    i2 = core(di)
    if rc0(dn):
        n7 = core(dn); st_ = "finished rc 0"; fr = None
    else:
        fr = flow(dn)[-1]; n7 = fr["E"]; st_ = "provisional, not finished (last flow row s=%.5f, ||eta1||=%.9f ||eta2||=%.9f ||eta3||=%.9f, sqrt-sum=%.6f)" % (fr["s"], fr["e1"], fr["e2"], fr["e3"], enorm(fr))
    v3[k] = dict(I2=i2, N7=n7, dN=n7 - i2, st=st_, dn=dn, di=di)
    print(k, i2, n7, "%.6f" % (n7 - i2), st_)
fb4 = flow(xl[("B4x14", 8)][0]); fb1 = flow(xl[("B1", 8)][0])[-1]
near = min(fb4, key=lambda r: abs(r["s"] - fb1["s"]))
fin4 = core(xl[("B4x14", 8)][0])
print("B4x14 e8 flow row nearest to s=%.5f: s=%.5f E=%.6f ; final Core %.6f ; left %.6f" % (fb1["s"], near["s"], near["E"], fin4, fin4 - near["E"]))
rows3 = []
def row(**k):
    base = dict(kind="", space="", basis="", e_small="", E_IMSRG2="", E_N7="", dE_N7="", status="", run_dir_N7="", run_dir_IMSRG2=""); base.update(k); rows3.append(base)
for (b, e), v in sorted(v3.items()):
    row(kind="value", space="(6,12)", basis=b, e_small=e, E_IMSRG2=f6(v["I2"]), E_N7=f6(v["N7"]), dE_N7=f6(v["dN"]), status=v["st"], run_dir_N7=v["dn"], run_dir_IMSRG2=v["di"])
row(kind="B4x14 flow row nearest to B1 e8 last s", space="(6,12)", basis="B4x14", e_small=8, E_N7=f6(near["E"]), status="s=%.5f; final Core %.6f; left %.6f" % (near["s"], fin4, fin4 - near["E"]), run_dir_N7=xl[("B4x14", 8)][0])
def stp(get, key, b, space):
    a, c = get(b, 6), get(b, 8)
    return None if a is None or c is None else c[key] - a[key]
def blk(space, get, prov):
    out = {}
    for b in ("B2", "B5x14", "B4x14", "B1"):
        sd = stp(get, "dN", b, space); se = stp(get, "N7", b, space); out[b] = (sd, se)
        row(kind="step e6->e8", space=space, basis=b, e_small="6->8", E_N7=f6(se), dE_N7=f6(sd), status=("provisional (B1 e8 not finished)" if (b == "B1" and prov) else ""))
        print(space, b, "step e6->e8 dE_N7", f6(sd), "E_N7", f6(se))
    for big, small in (("B5x14", "B2"), ("B4x14", "B1")):
        d = abs(out[big][0]) - abs(out[small][0]) if None not in (out[big][0], out[small][0]) else None
        prov_ = prov and small == "B1"
        row(kind="|%s|-|%s| of dE_N7 step e6->e8" % (big, small), space=space, basis=big + "-" + small, e_small="6->8", dE_N7=f6(d), status="provisional" if prov_ else "")
        print(space, "|%s|-|%s|" % (big, small), f6(d))
        for e in (6, 8):
            a, c = get(big, e), get(small, e)
            x = None if a is None or c is None else a["N7"] - c["N7"]
            y = None if a is None or c is None else a["dN"] - c["dN"]
            row(kind="E_N7(%s)-E_N7(%s)" % (big, small), space=space, basis=big + "-" + small, e_small=e, E_N7=f6(x), dE_N7=f6(y), status="provisional" if (prov and small == "B1" and e == 8) else "")
            print(space, "E_N7 diff", big, small, e, f6(x), " dE_N7 diff", f6(y))
print("\n(6,12) tables")
blk("(6,12)", lambda b, e: v3.get((b, e)), False)
# other spaces
c20 = {}
for r in csv.DictReader(open(D + "n7_correction_cycle20.csv")):
    c20.setdefault(r["run_id"], []).append(r)
dups = [k for k, v in c20.items() if len(v) > 1]
print("duplicate run_ids in cycle20 csv:", dups)
for (t, E) in ((4, 9), (4, 12), (6, 9)):
    sp = "(%d,%d)" % (t, E)
    def get(b, e, t=t, E=E):
        rr = c20.get("n7-O16-%s-e%d-t%d-E%d" % (b, e, t, E))
        if not rr: return None
        r = rr[-1]; return dict(I2=float(r["E_IMSRG2"]), N7=float(r["E_N7"]), dN=float(r["dE_N7"]))
    for b in ("B2", "B5x14", "B4x14", "B1"):
        for e in (6, 8):
            g = get(b, e)
            if g:
                rr = c20["n7-O16-%s-e%d-t%d-E%d" % (b, e, t, E)][-1]
                row(kind="value", space=sp, basis=b, e_small=e, E_IMSRG2=f6(g["I2"]), E_N7=f6(g["N7"]), dE_N7=f6(g["dN"]), status="from n7_correction_cycle20.csv", run_dir_N7=rr["run_dir_N7"], run_dir_IMSRG2=rr["run_dir_IMSRG2"])
            else: print("missing", sp, b, e)
    print("\n" + sp)
    blk(sp, get, False)
with open(D + "step_612_e8_cycle25.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows3[0])); w.writeheader(); w.writerows(rows3)

# ---------- step 4
print("\nchecks")
for k in (("B4x14", 8), ("B5x14", 8), ("B4x14", 6), ("B5x14", 6)):
    r = flow(xl[k][0])[-1]
    print("eta norm", k, "s=%.5f" % r["s"], "sqrt(e1^2+e2^2+e3^2)=%.6e" % enorm(r), "<1e-3:", enorm(r) < 1e-3)
def gcore(d):
    o = subprocess.run(["grep", "Core Energy", d + "/out.txt"], stdout=subprocess.PIPE, universal_newlines=True).stdout.split("\n")
    o = [x for x in o if x.strip()]
    return float(o[-1].split("=")[1])
for fn, key in (("em_ns_cycle25.csv", "none"), ("step_612_e8_cycle25.csv", "")):
    rr = [r for r in csv.DictReader(open(D + fn)) if r["kind"] == "value" and r.get("run_dir_N7") and (r.get("scheme") == "none" or fn.startswith("step"))]
    if fn.startswith("step"): rr = [r for r in rr if r["space"] == "(6,12)" and "provisional" not in r["status"]]
    for r in rr[:3]:
        print(fn, "N7", r["run_dir_N7"].split("/")[-1], r["E_N7"], gcore(r["run_dir_N7"]), "IMSRG2", r["E_IMSRG2"], gcore(r["run_dir_IMSRG2"]))
keys = "eta_criterion ds_0 2bme 3bme e3max emax_3body_imsrg e3max_imsrg".split()
def args(d):
    return dict(x.split("=", 1) for x in open(d + "/args.txt").read().split() if "=" in x)
A = {k: args(xl[k][0]) for k in (("B2", 8), ("B4x14", 8), ("B5x14", 8), ("B1", 8))}
for key in keys:
    vs = {k[0]: A[k].get(key) for k in A}
    print("args", key, "EQUAL" if len(set(vs.values())) == 1 else "DIFFERENT", vs if len(set(vs.values())) > 1 else list(vs.values())[0])
for key in ("emax", "emax_imsrg", "basis", "imsrg3_n7", "method"):
    print("args(extra)", key, {k[0]: A[k].get(key) for k in A})
for k in (("B2", 8), ("B4x14", 8), ("B5x14", 8), ("B1", 8)):
    p = xl[k][0] + "/exe.txt"
    print("exe", k[0], open(p).read().strip() if os.path.exists(p) else "NO exe.txt")
# ---------- step 5
print("\nBCH count")
for b in BAS:
    for e in ES:
        d = "%s/q3-em-ns/wns-n7-O16-%sx10-e%d-t4-E12" % (R, b, e)
        if ("none", b, e) in val:
            n = sum(1 for l in open(d + "/out.txt", errors="replace") if "BCH_Transform not converged" in l)
            print(b, e, n)

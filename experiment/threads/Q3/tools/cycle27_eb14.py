#!/usr/bin/env python3
"""Cycle 27 card C: e_big 14 recipe test (q3-eb14). Writes data/eb14_cycle27.csv, prints tables."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
E = R + "/q3-eb14"
def rc0(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=None, ehf=set(), mass=0, bch=0, eta=None)
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"] = float(m.group(1))
        m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
        if m: o["ehf"].add(m.group(1))
        if "Mass != Tr(rho)" in l: o["mass"] += 1
        if "BCH_Transform not converged" in l: o["bch"] += 1
    last = None
    try:
        for l in open("%s/%s.flow_Rank0" % (d, n)):
            p = l.split()
            if len(p) > 12 and re.match(r"^\d+$", p[0]): last = p
        o["eta"] = math.sqrt(sum(float(last[i]) ** 2 for i in (8, 9, 10)))
    except Exception: pass
    return o
def args(d):
    t = open(d + "/args.txt").read().split()
    return {x.split("=", 1)[0]: x.split("=", 1)[1] for x in t if "=" in x}
rows = []
def f(x): return "%.6f" % x if isinstance(x, float) else str(x)
def put(kind, q, b, sp, e, val, dl): rows.append(dict(kind=kind, quantity=q, basis=b, space=sp, e_small=e, value=f(val), run_dirs=" ; ".join(dl)))
# ---- step 4 checks, all 18 runs
runs = sorted(x for x in os.listdir(E) if re.match(r"(i2|n7)-", x))
S = {}; chk = []; bad = set()
for r in runs:
    d = E + "/" + r; o = scan(d); S[r] = o
    ok = rc0(d) and o["eta"] is not None and o["eta"] < 1e-3 and o["mass"] == 0 and o["core"] is not None
    if not ok: bad.add(r)
    chk.append((r, "rc0=%s" % rc0(d), "eta=%.3e" % (o["eta"] if o["eta"] is not None else float("nan")), "mass=%d" % o["mass"], "bch=%d" % o["bch"], "EHF=%s" % sorted(o["ehf"]), "PASS" if ok else "FAIL"))
    put("check", "eta_final", r, "", "", o["eta"] if o["eta"] is not None else "NA", [d])
    put("check", "mass_lines", r, "", "", str(o["mass"]), [d]); put("check", "bch_notconv", r, "", "", str(o["bch"]), [d])
    put("check", "EHF", r, "", "", ";".join(sorted(o["ehf"])), [d])
def val(r):
    return None if (r in bad or r not in S) else S[r]["core"]
# ---- step 2: 40Ca
ES = [6, 8, 10]
def ci(b, e): return "i2-Ca40sat-%sx14-e%d" % (b, e)
def cn(b, e): return "n7-Ca40sat-%sx14-e%d-t4-E9" % (b, e)
C = {}
for b in ("B3", "BF"):
    for e in ES:
        i2, n7 = val(ci(b, e)), val(cn(b, e))
        if i2 is None or n7 is None: continue
        C[(b, e)] = dict(I2=i2, N7=n7, dN=n7 - i2)
        put("value", "E_IMSRG2", b + "x14", "(4,9)", e, i2, [E + "/" + ci(b, e)])
        put("value", "E_N7", b + "x14", "(4,9)", e, n7, [E + "/" + cn(b, e)])
        put("value", "dE_N7", b + "x14", "(4,9)", e, n7 - i2, [E + "/" + ci(b, e), E + "/" + cn(b, e)])
def cd(b, e): return [E + "/" + ci(b, e), E + "/" + cn(b, e)]
for b in ("B3", "BF"):
    for (a, c) in ((6, 8), (8, 10), (6, 10)):
        if (b, a) in C and (b, c) in C: put("step", "dE_N7(%d)-dE_N7(%d)" % (c, a), b + "x14", "(4,9)", "%d->%d" % (a, c), C[(b, c)]["dN"] - C[(b, a)]["dN"], cd(b, a) + cd(b, c))
    for e in (6, 8):
        if (b, e) in C and (b, 10) in C:
            for q in ("I2", "N7"): put("T", "T_%s=E(e%d)-E(e10)" % (q, e), b + "x14", "(4,9)", e, C[(b, e)][q] - C[(b, 10)][q], cd(b, e) + cd(b, 10))
            put("route", "dE_N7(e%d)-dE_N7(e10)" % e, b + "x14", "(4,9)", e, C[(b, e)]["dN"] - C[(b, 10)]["dN"], cd(b, e) + cd(b, 10))
for e in ES:
    if ("BF", e) in C and ("B3", e) in C:
        for q, nm in (("I2", "E_IMSRG2"), ("N7", "E_N7"), ("dN", "dE_N7")):
            put("diff", "%s BF-B3" % nm, "BFx14-B3x14", "(4,9)", e, C[("BF", e)][q] - C[("B3", e)][q], cd("BF", e) + cd("B3", e))
# vs e_big 10
X = {}
for r in csv.DictReader(open(T + "/data/ca_e10_cycle26.csv")):
    if r["kind"] == "value" and r["basis"] in ("B3", "B5") and r["value"] != "running":
        X[(r["basis"], int(r["e_small"]), r["quantity"])] = (float(r["value"]), r["run_dirs"])
for (bn, b10) in (("B3", "B3"), ("BF", "B5")):
    for e in ES:
        if (bn, e) not in C: continue
        for q, nm, key in (("N7", "E_N7", "E_N7"), ("dN", "dE_N7", "dE_N7")):
            k = (b10, e, key)
            if k in X:
                put("diff_ebig(14-10)", "%s %sx14 - %sx10" % (nm, bn, b10), "%sx14-%sx10" % (bn, b10), "(4,9)", e, C[(bn, e)][q] - X[k][0], cd(bn, e) + [X[k][1]])
# ---- step 3: 16O
O = {}
def oi(e): return E + "/i2-O16-B3x14-e%d" % e
def on(e, sp): return E + "/n7-O16-B3x14-e%d-%s" % (e, "t4-E12" if sp == "(4,12)" else "t6-E9")
SP = ("(4,12)", "(6,9)")
def put_set(name, i2d, n7d):  # n7d: sp,e -> dir
    for e in (6, 8):
        for sp in SP:
            a, b = scan(i2d[e]), scan(n7d[(sp, e)])
            if a["core"] is None or b["core"] is None: continue
            O[(name, sp, e)] = dict(I2=a["core"], N7=b["core"], dN=b["core"] - a["core"], di=i2d[e], dn=n7d[(sp, e)])
def bad_(name):
    return False
put_set("B3x14", {e: oi(e) for e in (6, 8)}, {(sp, e): on(e, sp) for sp in SP for e in (6, 8)})
for B in ("B5x14", "B4x14"):
    put_set(B, {e: "%s/q3-l4/i2-O16-%s-e%d" % (R, B, e) for e in (6, 8)},
            {(sp, e): "%s/q3-l4/n7-O16-%s-e%d-%s" % (R, B, e, "t4-E12" if sp == "(4,12)" else "t6-E9") for sp in SP for e in (6, 8)})
# B1, B2 e_big 14 default: dirs from total_em_cycle21.csv (ebig14 rows)
for r in csv.DictReader(open(T + "/data/total_em_cycle21.csv")):
    if r["kind"] == "ebig14 value" and r["basis"] in ("B1", "B2") and int(r["e_small"]) in (6, 8):
        O.setdefault(("_dirs", r["basis"]), {})[(r["space"], int(r["e_small"]))] = (r["run_dir_IMSRG2"], r["run_dir_N7"])
for B in ("B1", "B2"):
    for (sp, e), (di, dn) in O[("_dirs", B)].items():
        a, b = scan(di), scan(dn)
        O[(B + "x14", sp, e)] = dict(I2=a["core"], N7=b["core"], dN=b["core"] - a["core"], di=di, dn=dn)
for (name, sp, e), v in sorted(((k, v) for k, v in O.items() if k[0] != "_dirs"), key=lambda kv: kv[0]):
    put("value", "E_IMSRG2", name, sp, e, v["I2"], [v["di"]]); put("value", "E_N7", name, sp, e, v["N7"], [v["dn"]]); put("value", "dE_N7", name, sp, e, v["dN"], [v["di"], v["dn"]])
def g(name, sp, e, q):
    v = O.get((name, sp, e)); return None if v is None else v[q]
def dd(name, sp, e): v = O[(name, sp, e)]; return [v["di"], v["dn"]]
def stp(name, sp): return g(name, sp, 8, "dN") - g(name, sp, 6, "dN")
for name in ("B3x14", "B5x14", "B4x14", "B1x14", "B2x14"):
    for sp in SP:
        if (name, sp, 6) in O and (name, sp, 8) in O:
            put("step", "dE_N7(8)-dE_N7(6)", name, sp, "6->8", stp(name, sp), dd(name, sp, 6) + dd(name, sp, 8))
for name in ("B3x14", "B5x14", "B4x14", "B1x14", "B2x14"):
    for e in (6, 8):
        if (name, "(4,12)", e) in O and (name, "(6,9)", e) in O:
            put("trunc", "dE_N7 (6,9)-(4,12)", name, "", e, g(name, "(6,9)", e, "dN") - g(name, "(4,12)", e, "dN"), dd(name, "(6,9)", e) + dd(name, "(4,12)", e))
for p in ("B5x14", "B4x14", "B2x14", "B1x14"):
    for sp in SP:
        for e in (6, 8):
            if (p, sp, e) in O and ("B3x14", sp, e) in O:
                for q, nm in (("N7", "E_N7"), ("dN", "dE_N7")):
                    put("diff", "%s B3x14-%s" % (nm, p), "B3x14-" + p, sp, e, g("B3x14", sp, e, q) - g(p, sp, e, q), dd("B3x14", sp, e) + dd(p, sp, e))
        if (p, sp, 6) in O and (p, sp, 8) in O:
            put("absstep", "|step(B3x14)|-|step(%s)| of dE_N7 e6->e8" % p, "B3x14-" + p, sp, "6->8", abs(stp("B3x14", sp)) - abs(stp(p, sp)), [])
# args diff
a1 = args(E + "/n7-O16-B3x14-e6-t4-E12"); a2 = args("%s/q3-l4/n7-O16-B5x14-e6-t4-E12" % R)
diffk = sorted(k for k in set(a1) | set(a2) if a1.get(k) != a2.get(k))
for k in diffk: put("argsdiff", k, "B3x14 vs B5x14 n7 e6 t4-E12", "(4,12)", 6, "%s | %s" % (a1.get(k), a2.get(k)), [])
W = ["kind", "quantity", "basis", "space", "e_small", "value", "run_dirs"]
with open(T + "/data/eb14_cycle27.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, W); w.writeheader(); w.writerows(rows)
for r in rows:
    if r["kind"] != "check": print(r["kind"], "|", r["quantity"], "|", r["basis"], r["space"], r["e_small"], r["value"])
print("\nCHECKS")
for c in chk: print(*c)
print("\nFAILED:", sorted(bad))
print("\nARGS DIFF keys:", diffk)
for k in diffk: print(k, a1.get(k), "|", a2.get(k))

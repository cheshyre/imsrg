#!/usr/bin/env python3
"""Cycle 33 card A: 40Ca NNLOsat (6,9) N7 at e_small 6, 8 (q3-ca-69) and 10 (q3-ca69-e10); IMSRG(2) partners from q3-ca-nnlo2 (e6, e8), q3-nnlo-e10 (e10).
Default splitting. Writes data/ca69e10_cycle33.csv, prints tables."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B2", "B3", "B5"]; ES = [6, 8, 10]
def done(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=[], ehf=set(), mass=0, bch=0, push=0, eta=float("nan"), s="", last="")
    try:
        for l in open(d + "/out.txt", errors="replace"):
            m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
            if m: o["core"].append(float(m.group(1)))
            m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
            if m: o["ehf"].add(m.group(1))
            if "Mass != Tr(rho)" in l: o["mass"] += 1
            if "BCH_Transform not converged" in l: o["bch"] += 1
            if "pushing back another Omega" in l: o["push"] += 1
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
def paths(b, e):
    if e == 10:
        return ("%s/q3-ca69-e10/n7-Ca40sat-%sx10-e10-t6-E9" % (R, b), "%s/q3-nnlo-e10/i2-Ca40sat-%sx10-e10" % (R, b))
    return ("%s/q3-ca-69/n7-Ca40sat-%sx10-e%d-t6-E9" % (R, b, e), "%s/q3-ca-nnlo2/i2-Ca40sat-%sx10-e%d" % (R, b, e))
W = ["kind", "basis", "e_small", "run_dir", "rc0", "E", "dE_N7", "s", "eta", "bch", "mass", "EHF", "push_back", "note"]
f6 = lambda x: "%.6f" % x
rows = []; V = {}; bad = []
for b in B:
    for e in ES:
        dn, di = paths(b, e); fin = {}; sc = {}
        for tag, d in (("N7", dn), ("I2", di)):
            o = scan(d); sc[tag] = o; fin[tag] = done(d) and bool(o["core"])
            rows.append(dict(kind="run " + tag, basis=b, e_small=e, run_dir=d, rc0="yes" if fin[tag] else "no",
                E=f6(o["core"][-1]) if fin[tag] else "", s=o["s"], eta="%.3e" % o["eta"], bch=o["bch"], mass=o["mass"],
                EHF=";".join(sorted(o["ehf"])), push_back=o["push"], note="" if fin[tag] else "last flow row " + o["last"]))
            if e == 10 and (o["mass"] or o["ehf"] != {"-94.5768920"}): bad.append((d, o["mass"], o["ehf"]))
        if fin["N7"] and fin["I2"]:
            V[(b, e)] = dict(E7=sc["N7"]["core"][-1], E2=sc["I2"]["core"][-1], dn=dn, di=di)
            V[(b, e)]["d"] = V[(b, e)]["E7"] - V[(b, e)]["E2"]
            rows.append(dict(kind="value", basis=b, e_small=e, run_dir=dn + " ; " + di, E=f6(V[(b, e)]["E7"]), dE_N7=f6(V[(b, e)]["d"]), note="E_IMSRG2=" + f6(V[(b, e)]["E2"])))
# unchanged check vs csv
old = {}
for r in csv.DictReader(open(T + "/data/ca69_cycle29.csv")):
    if r["kind"] == "value" and r["space"] == "(6,9)" and r["basis"] in B: old[(r["basis"], int(r["e_small"]))] = float(r["dE_N7"])
maxch = max(abs(V[k]["d"] - v) for k, v in old.items() if k in V); print("max change vs csv (6,9) e6/e8 dE_N7: %.2e (n=%d)" % (maxch, len(old)))
S = {}
print("basis dE6 dE8 dE10 step68 step810 M6 M8 E7(e10) E2(e10)")
for b in B:
    if all((b, e) in V for e in ES):
        d = [V[(b, e)]["d"] for e in ES]; S[b] = dict(s68=d[1] - d[0], s810=d[2] - d[1], M6=d[0] - d[2], M8=d[1] - d[2])
        rows.append(dict(kind="summary", basis=b, e_small="6/8/10", dE_N7="%s/%s/%s" % tuple(f6(x) for x in d),
            note="step68=%s step810=%s M6=%s M8=%s" % (f6(S[b]["s68"]), f6(S[b]["s810"]), f6(S[b]["M6"]), f6(S[b]["M8"])), run_dir="see value rows"))
        print(b, *[f6(x) for x in d], f6(S[b]["s68"]), f6(S[b]["s810"]), f6(S[b]["M6"]), f6(S[b]["M8"]), f6(V[(b, 10)]["E7"]), f6(V[(b, 10)]["E2"]))
for a, c in (("B5", "B2"), ("B3", "B1")):
    if (a, 10) in V and (c, 10) in V:
        g = V[(a, 10)]["E7"] - V[(c, 10)]["E7"]; D = abs(S[a]["s810"]) - abs(S[c]["s810"])
        lab = "no difference" if abs(D) < 0.01 else ("faster" if D <= -0.01 else "not faster")
        rows.append(dict(kind="diff %s-%s" % (a, c), basis="%s-%s" % (a, c), e_small=10, E=f6(g), dE_N7=f6(D), note="D=|step810(%s)|-|step810(%s)|=%s -> %s" % (a, c, f6(D), lab), run_dir=V[(a, 10)]["dn"] + " ; " + V[(c, 10)]["dn"]))
        print("gain E7 e10 %s-%s = %s ; D = %s -> %s" % (a, c, f6(g), f6(D), lab))
print("BAD (mass/EHF) at e10:", bad)
with open(T + "/data/ca69e10_cycle33.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(rows)
for r in rows:
    if r["kind"].startswith("run") and r["e_small"] == 10: print(r["kind"], r["basis"], r["E"], r["s"], r["eta"], "bch", r["bch"], "mass", r["mass"], r["EHF"], "push", r["push_back"], r["rc0"])

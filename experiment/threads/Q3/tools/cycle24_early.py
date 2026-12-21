#!/usr/bin/env python3
"""Cycle 24 card B: early check of IMSRG(2) runs (rc 0) of q3-ca-nnlo3, q3-e4nn, q3-nnlo-e10 and the started N7 runs.
Writes data/early_cycle24.csv. Only runs whose rc file holds 0 give energies."""
import os, re, csv, math, glob
RR = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
SETS = ["q3-ca-nnlo3", "q3-e4nn", "q3-nnlo-e10"]
def rc0(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=None, ehf=set(), mass=0, bch=0)
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"] = float(m.group(1))
        m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
        if m: o["ehf"].add(m.group(1))
        if "Mass != Tr(rho)" in l: o["mass"] += 1
        if "BCH_Transform not converged" in l: o["bch"] += 1
    fl = []
    try:
        for l in open("%s/%s.flow_Rank0" % (d, n)):
            p = l.split()
            if len(p) > 12 and re.match(r"^\d+$", p[0]): fl.append(p)
    except OSError: pass
    o["flow"] = fl
    return o
def eta(p): return math.sqrt(sum(float(p[i]) ** 2 for i in (8, 9, 10)))
rows = []; E = {}
for s in SETS:
    for d in sorted(glob.glob("%s/%s/*" % (RR, s))):
        if not os.path.isdir(d) or not os.path.exists(d + "/out.txt"): continue
        n = os.path.basename(d); isn7 = n.startswith("n7-")
        if rc0(d):
            o = scan(d); last = o["flow"][-1]
            r = dict(kind="n7run" if isn7 else "run", set=s, run=n, rc=0, EHF=";".join(sorted(o["ehf"])), E_core=o["core"], s_last=last[1], step=last[0],
                     eta_norm="%.3e" % eta(last), eta_lt_1e3=eta(last) < 1e-3, mass_warn=o["mass"], bch_warn=o["bch"], run_dir=d)
            rows.append(r)
            if not isn7: E[(s, n)] = o["core"]
        elif isn7:
            o = scan(d)
            if not o["flow"]: rows.append(dict(kind="n7started", set=s, run=n, rc="running", EHF=";".join(sorted(o["ehf"])), mass_warn=o["mass"], bch_warn=o["bch"], note="no flow rows yet", run_dir=d)); continue
            f0, last = o["flow"][0], o["flow"][-1]
            st = int(last[0]); mins = (float(last[14]) - float(f0[14])) / 60 / st if st else ""
            rows.append(dict(kind="n7started", set=s, run=n, rc="running", EHF=";".join(sorted(o["ehf"])), E_core=last[2], s_last=last[1], step=last[0],
                             eta_norm="%.3e" % eta(last), mass_warn=o["mass"], bch_warn=o["bch"], min_per_step=round(mins, 3) if mins != "" else "", run_dir=d))
def ca2(b, e):
    d = "%s/q3-ca-nnlo2/i2-Ca40sat-%sx10-e%d" % (RR, b, e)
    return scan(d)["core"] if rc0(d) else None
def diff(label, a, b, ea, eb, note=""):
    if ea is None or eb is None: return
    rows.append(dict(kind="diff", run=label, E_core=round(ea - eb, 6), note=note, run_dir=a + " ; " + b))
# 40Ca e6/e8, without splitting vs default
for e in (6, 8):
    for a, b in (("B4", "B1"), ("B5", "B2"), ("B3", "B2")):
        g = lambda x: E.get(("q3-ca-nnlo3", "wns-Ca40sat-%sx10-e%d" % (x, e)))
        dg = lambda x: ca2(x, e)
        pa = "q3-ca-nnlo3/wns-Ca40sat-%sx10-e%d" % (a, e); pb = "q3-ca-nnlo3/wns-Ca40sat-%sx10-e%d" % (b, e)
        if g(a) is not None and g(b) is not None: diff("Ca40 e%d nosplit %s-%s" % (e, a, b), RR + "/" + pa, RR + "/" + pb, g(a), g(b), "IMSRG(2) no Omega split")
        else: rows.append(dict(kind="diff", run="Ca40 e%d nosplit %s-%s" % (e, a, b), note="not available (run missing or not done)"))
        if dg(a) is not None and dg(b) is not None: diff("Ca40 e%d default %s-%s" % (e, a, b), "q3-ca-nnlo2/i2-%s" % a, "q3-ca-nnlo2/i2-%s" % b, dg(a), dg(b), "IMSRG(2) default, q3-ca-nnlo2")
        else: rows.append(dict(kind="diff", run="Ca40 e%d default %s-%s" % (e, a, b), note="not available in q3-ca-nnlo2"))
# e10
for nuc in ("Ca40sat", "O16sat"):
    for a, b in (("B4", "B1"), ("B5", "B2"), ("B3", "B2")):
        ka = ("q3-nnlo-e10", "i2-%s-%sx10-e10" % (nuc, a)); kb = ("q3-nnlo-e10", "i2-%s-%sx10-e10" % (nuc, b))
        if ka in E and kb in E: diff("%s e10 %s-%s" % (nuc, a, b), "%s/q3-nnlo-e10/%s" % (RR, ka[1]), "%s/q3-nnlo-e10/%s" % (RR, kb[1]), E[ka], E[kb], "IMSRG(2) default")
        else: rows.append(dict(kind="diff", run="%s e10 %s-%s" % (nuc, a, b), note="not available (run not done)"))
# 16O e10 vs q3-nnlo-a e8 (EHF only agreement is in run rows); NN-only e4 vs NN+3N
ref = {}
for l in csv.DictReader(open(T + "/data/e4test_cycle23.csv")): ref[(l["scheme"], l["basis"])] = float(l["E_IMSRG2"])
for pre, scheme, tag in (("i2-O16satNN-%se4-e4", "default", "default"), ("wns-i2-O16satNN-%se4-e4", "none", "nosplit")):
    g = lambda b: E.get(("q3-e4nn", pre % b))
    for a, b in (("B1", "B2"), ("B3", "B2"), ("B0", "B2")):
        if g(a) is not None and g(b) is not None:
            diff("O16 NN-only e4 %s %s-%s" % (tag, a, b), "%s/q3-e4nn/%s" % (RR, pre % a), "%s/q3-e4nn/%s" % (RR, pre % b), g(a), g(b), "NN-only")
            diff("O16 NN+3N e4 %s %s-%s (e4test_cycle23.csv)" % (tag, a, b), T + "/data/e4test_cycle23.csv", "", ref[(scheme, a)], ref[(scheme, b)], "NN+3N reference")
# provisional N7 B1-B2 at equal s, q3-e4nn
def fl(b):
    d = "%s/q3-e4nn/n7-O16satNN-%se4-e4-t4-E12" % (RR, b); o = scan(d)
    return d, [(float(p[1]), float(p[2])) for p in o["flow"]]
def interp(f, s):
    for (s0, e0), (s1, e1) in zip(f, f[1:]):
        if s0 <= s <= s1: return e0 + (e1 - e0) * (s - s0) / (s1 - s0) if s1 > s0 else e0
d1, f1 = fl("B1"); d2, f2 = fl("B2")
if f1 and f2:
    sc = min(f1[-1][0], f2[-1][0])
    for s in (4, 6, 8, sc):
        if s <= sc:
            rows.append(dict(kind="n7_B1-B2_provisional", run="O16 NN-only e4 N7 B1-B2 at s=%g" % s, s_last=s, E_core=round(interp(f1, s) - interp(f2, s), 6),
                             note="PROVISIONAL, linear interpolation in s%s" % (" (last common s)" if s == sc else ""), run_dir=d1 + " ; " + d2))
cols = ["kind", "set", "run", "rc", "EHF", "E_core", "s_last", "step", "eta_norm", "eta_lt_1e3", "mass_warn", "bch_warn", "min_per_step", "note", "run_dir"]
with open(T + "/data/early_cycle24.csv", "w", newline="") as f:
    w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
for r in rows: print({k: r.get(k) for k in cols if k != "run_dir" and r.get(k) not in (None, "")})

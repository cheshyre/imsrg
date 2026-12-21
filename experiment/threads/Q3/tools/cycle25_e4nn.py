#!/usr/bin/env python3
"""Cycle 25 card A: NN-only emax-4 runs q3-e4nn at equal s. Writes data/e4nn_cycle25.csv."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-e4nn"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
def rc(d):
    try: return open(d + "/rc").read().strip()
    except OSError: return "none"
def scan(d):
    n = os.path.basename(d); o = dict(core=None, ehf=set())
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"] = float(m.group(1))
        m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
        if m: o["ehf"].add(m.group(1))
    fl = []
    for l in open("%s/%s.flow_Rank0" % (d, n)):
        p = l.split()
        if len(p) > 12 and re.match(r"^\d+$", p[0]): fl.append(p)
    o["flow"] = fl
    return o
def eta(p): return math.sqrt(sum(float(p[i]) ** 2 for i in (8, 9, 10)))
def interp(f, s):
    for (s0, e0), (s1, e1) in zip(f, f[1:]):
        if s0 <= s <= s1: return e0 + (e1 - e0) * (s - s0) / (s1 - s0) if s1 > s0 else e0
    return None
def nearest(rows, s): return min(rows, key=lambda p: abs(float(p[1]) - s))
rows = []; D = {}
for pre in ("i2", "wns-i2", "n7"):
    for b in ("B0", "B1", "B2", "B3"):
        n = "%s-O16satNN-%se4-e4%s" % (pre, b, "-t4-E12" if pre == "n7" else ""); d = R + "/" + n
        o = scan(d); last = o["flow"][-1]; r = rc(d)
        D[(pre, b)] = dict(d=d, o=o, rc=r, f=[(float(p[1]), float(p[2])) for p in o["flow"]], fr=o["flow"])
        rows.append(dict(kind="run", scheme=pre, basis=b, run=n, rc=r, EHF=";".join(sorted(o["ehf"])),
                         E_core=o["core"] if r == "0" else "", s_last=last[1], E_flow_last=last[2], eta_norm="%.3e" % eta(last),
                         note="" if r == "0" else "not converged (rc %s, cut by time limit); flow rows only" % r, run_dir=d))
# IMSRG(2) offsets
def core(pre, b): return D[(pre, b)]["o"]["core"]
for tag, pre in (("default", "i2"), ("none", "wns-i2")):
    for a in ("B0", "B1", "B3"):
        rows.append(dict(kind="i2_offset", scheme=tag, run="%s-B2" % a, E_core=round(core(pre, a) - core(pre, "B2"), 6), note="IMSRG(2) NN-only, MeV",
                         run_dir=D[(pre, a)]["d"] + " ; " + D[(pre, "B2")]["d"]))
for b in ("B0", "B1"):
    rows.append(dict(kind="dE_N7", scheme="default", basis=b, E_core=round(D[("n7", b)]["o"]["core"] - core("i2", b), 6),
                     note="E(N7)-E(IMSRG(2)), NN-only default", run_dir=D[("n7", b)]["d"] + " ; " + D[("i2", b)]["d"]))
# N7 offsets at equal s
off = {}
for a in ("B0", "B1", "B3"):
    A, B = D[("n7", a)], D[("n7", "B2")]
    sc = min(A["f"][-1][0], B["f"][-1][0])
    for s in (4, 8, 12, 16, 20, sc):
        if s > sc: continue
        ea, eb = interp(A["f"], s), interp(B["f"], s)
        off[(a, s)] = ea - eb
        last = abs(s - sc) < 1e-9
        rows.append(dict(kind="n7_offset", basis="%s-B2" % a, s_last=round(s, 5), E_core=round(ea - eb, 6),
                         eta_norm="%.3e ; %.3e" % (eta(nearest(A["fr"], s)), eta(nearest(B["fr"], s))),
                         note="N7 offset, MeV, linear interp in s%s; B2 not converged" % (" (LAST COMMON s)" if last else ""), run_dir=A["d"] + " ; " + B["d"]))
    ea0, eb0 = interp(A["f"], sc - 2), interp(B["f"], sc - 2)
    rows.append(dict(kind="n7_offset_change_last2", basis="%s-B2" % a, s_last=round(sc, 5), E_core=round(off[(a, sc)] - (ea0 - eb0), 6),
                     note="offset(sc) - offset(sc-2), MeV", run_dir=A["d"] + " ; " + B["d"]))
    if a in ("B0", "B1"):
        rows.append(dict(kind="n7_E_move_to_end", basis=a, s_last=round(sc, 5), E_core=round(A["f"][-1][1] - interp(A["f"], sc), 6),
                         note="E(end of run) - E(at common s), MeV; run end s=%g" % A["f"][-1][0], run_dir=A["d"]))
# NN+3N reference
ref = list(csv.DictReader(open(T + "/data/e4test_cycle23.csv")))
g = {(r["scheme"], r["basis"]): r for r in ref}
for sch in ("default", "none"):
    for a in ("B0", "B1", "B3"):
        for key, lab in (("E_IMSRG2", "IMSRG2"), ("E_N7", "N7")):
            rows.append(dict(kind="nn3n_offset", scheme=sch, basis="%s-B2" % a, E_core=round(float(g[(sch, a)][key]) - float(g[(sch, "B2")][key]), 6),
                             note="NN+3N %s offset, MeV (e4test_cycle23.csv)" % lab, run_dir=g[(sch, a)]["run_dir_" + ("IMSRG2" if key == "E_IMSRG2" else "N7")]))
sc = min(D[("n7", "B1")]["f"][-1][0], D[("n7", "B2")]["f"][-1][0])
num = abs(off[("B1", sc)]); den = abs(float(g[("default", "B1")]["E_N7"]) - float(g[("default", "B2")]["E_N7"]))
rows.append(dict(kind="ratio", basis="B1-B2", s_last=round(sc, 5), E_core=round(num / den, 4),
                 note="|B1-B2| NN-only N7 at last common s (%.6f) / |B1-B2| NN+3N N7 default (%.6f)" % (num, den), run_dir=T + "/data/e4test_cycle23.csv"))
cols = ["kind", "scheme", "basis", "run", "rc", "EHF", "E_core", "s_last", "E_flow_last", "eta_norm", "note", "run_dir"]
with open(T + "/data/e4nn_cycle25.csv", "w", newline="") as f:
    w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
for r in rows: print({k: r.get(k) for k in cols if k != "run_dir" and r.get(k) not in (None, "")})

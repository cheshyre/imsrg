#!/usr/bin/env python3
"""Cycle 23 card D: 40Ca NNLOsat (4,9), B1,B4,B2,B5,B3 x10, e_small 6 and 8, from runs/Q3/q3-ca-nnlo2.
Only runs whose rc file holds 0 are used. Writes data/total_ca_cycle23.csv, prints all tables."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo2"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
B = ["B1", "B4", "B2", "B5", "B3"]; ES = [6, 8]
def done(d):
    try: return open(d + "/rc").read().strip() == "0"
    except OSError: return False
def scan(d):
    n = os.path.basename(d); o = dict(core=[], ehf=set(), mass=0, bch=0, rows=[], splits=[])
    for l in open(d + "/out.txt", errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: o["core"].append(float(m.group(1)))
        m = re.match(r"\s*EHF\s*=\s*(\S+)", l)
        if m: o["ehf"].add(m.group(1))
        if "Mass != Tr(rho)" in l: o["mass"] += 1
        if "BCH_Transform not converged" in l: o["bch"] += 1
        t = l.split()
        if len(t) > 12 and re.match(r"^\d+$", t[0]) and "/" in l and re.match(r"^-?\d+\.\d+$", t[1]): o["rows"].append(t)
    fl = []
    for l in open("%s/%s.flow_Rank0" % (d, n)):
        p = l.split()
        if len(p) > 12: fl.append(p)
    o["flow"] = fl
    prev = None
    for p in fl:
        if prev is not None and float(p[6]) < 0.5 * float(prev[6]): o["splits"].append(float(prev[1]))  # s of the last step before Omega norm dropped
        prev = p
    return o
def wall(d):
    for l in open(d + "/time.txt"):
        if "Elapsed" in l:
            t = l.split()[-1].split(":"); s = 0.0
            for x in t: s = s * 60 + float(x)
            return s
vals = {}; chk = []; cost = []
for b in B:
    for e in ES:
        dn = "%s/n7-Ca40sat-%sx10-e%d-t4-E9" % (R, b, e); di = "%s/i2-Ca40sat-%sx10-e%d" % (R, b, e)
        if not (done(dn) and done(di)): print("SKIP (not done)", b, e); continue
        a = scan(di); n = scan(dn)
        vals[(b, e)] = dict(kind="value", space="(4,9)", e_small=e, basis=b, E_IMSRG2=a["core"][-1], E_N7=n["core"][-1], dE_N7=round(n["core"][-1] - a["core"][-1], 6), run_dir_N7=dn, run_dir_IMSRG2=di)
        for tag, d, o in (("N7", dn, n), ("I2", di, a)):
            last = o["flow"][-1]; eta = [float(last[i]) for i in (8, 9, 10)]
            chk.append((b, e, tag, "ncore", len(o["core"]), "core_out", o["core"][-1], "E0_out_row", float(o["rows"][-1][2]), "E0_flowfile", float(last[2]),
                        "EHF", sorted(o["ehf"]), "mass", o["mass"], "bch", o["bch"], "step", last[0], "s", last[1], "eta_norm", "%.3e" % math.sqrt(sum(x * x for x in eta)), "splits_s", o["splits"]))
        st = int(n["flow"][-1][0]); w = wall(dn); cost.append((b, e, w, st, w / st))
W = ["kind", "space", "e_small", "basis", "E_IMSRG2", "E_N7", "dE_N7", "run_dir_N7", "run_dir_IMSRG2"]
def row(kind, e, b, f, A, Bk):
    return dict(kind=kind, space="(4,9)", e_small=e, basis=b, E_IMSRG2=round(f(A, "E_IMSRG2"), 6), E_N7=round(f(A, "E_N7"), 6), dE_N7=round(f(A, "dE_N7"), 6),
                run_dir_N7=A[0]["run_dir_N7"] if False else "", run_dir_IMSRG2="")
out = [dict(v) for v in vals.values()]
def sub(a, b, k): return round(vals[a][k] - vals[b][k], 6)
dirs = lambda *ks: " ; ".join(vals[k]["run_dir_N7"] for k in ks)
dirs2 = lambda *ks: " ; ".join(vals[k]["run_dir_IMSRG2"] for k in ks)
steps = {}
for b in B:
    if (b, 6) in vals and (b, 8) in vals:
        steps[b] = {k: sub((b, 8), (b, 6), k) for k in ("E_IMSRG2", "E_N7", "dE_N7")}
        out.append(dict(kind="step e6->e8", space="(4,9)", e_small="6->8", basis=b, run_dir_N7=dirs((b, 6), (b, 8)), run_dir_IMSRG2=dirs2((b, 6), (b, 8)), **steps[b]))
for e in ES:
    for a, c in (("B4", "B1"), ("B5", "B2"), ("B3", "B2"), ("B3", "B5")):
        if (a, e) in vals and (c, e) in vals:
            out.append(dict(kind="diff %s-%s" % (a, c), space="(4,9)", e_small=e, basis="%s-%s" % (a, c), run_dir_N7=dirs((a, e), (c, e)), run_dir_IMSRG2=dirs2((a, e), (c, e)),
                            **{k: sub((a, e), (c, e), k) for k in ("E_IMSRG2", "E_N7", "dE_N7")}))
with open(T + "/data/total_ca_cycle23.csv", "w", newline="") as f:
    w = csv.DictWriter(f, W); w.writeheader(); w.writerows(out)
for r in out: print({k: r[k] for k in W[:7]})
print("\nSTEP-DIFFERENCES (|.| of dE_N7 step)")
for a, c in (("B4", "B1"), ("B5", "B2"), ("B3", "B5")):
    if a in steps and c in steps: print(a, c, "|%s|-|%s| = %.6f" % (a, c, abs(steps[a]["dE_N7"]) - abs(steps[c]["dE_N7"])))
print("\nKEPT FRACTION (B3-B2)/(B5-B2)")
for e in ES:
    if all((x, e) in vals for x in ("B2", "B3", "B5")):
        for k in ("E_IMSRG2", "E_N7"):
            g5 = sub(("B5", e), ("B2", e), k); g3 = sub(("B3", e), ("B2", e), k); print("e%d" % e, k, "gain B5-B2 %.6f B3-B2 %.6f kept %.4f" % (g5, g3, g3 / g5))
print("\nCHECKS")
for c in chk: print(*c)
print("\nCOST (basis, e_small, wall_s, flow steps, s/step)")
for c in cost: print(c[0], c[1], "%.0f" % c[2], c[3], "%.2f" % c[4])

#!/usr/bin/env python3
"""Cycle 19 card A: cut at equal storage, e_small steps at e_big 14, splitting test of the e_small step. Core Energy checks printed."""
import os, re, csv
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
D = T + "/data/"
def core(d):
    e = None
    for l in open(os.path.join(d, "out.txt"), errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: e = float(m.group(1))
    return e
dE = {}
for r in csv.DictReader(open(D + "n7_correction_cycle19.csv")):
    if r["run_id"].startswith("n7-"):
        dE[(r["basis"], int(r["e_small"]), int(r["emax_3body_imsrg"]), int(r["e3max_imsrg"]))] = (float(r["dE_N7"]), float(r["E_N7"]))
# step 2: cut
err = {}
for r in csv.DictReader(open(D + "cut_error_cycle17.csv")):
    if r["space"] == "(4,12)": err[(r["basis"], r["eps"])] = (float(r["error"]), int(r["elements"]))
cut = []
for dd in sorted(os.listdir(R + "/q3-cut3-s")):
    d = R + "/q3-cut3-s/" + dd
    if not os.path.exists(d + "/rc") or open(d + "/rc").read().strip() != "0": continue
    m = re.match(r"(cm\d)-n7-O16-(B\d)x8-e6-t4-E12", dd); b = m.group(2)
    txt = open(d + "/out.txt", errors="replace").read()
    eps = re.findall(r"threebody_cut_eps => (\S+)", txt)[-1]
    st = int(re.findall(r"THREEBODY_STORAGE.*elements=(\d+)", txt)[-1])
    # target from cut_match_cycle17.csv: eps equal numerically
    tg = [int(l.split()[2]) for l in open(D + "cut_match_cycle17.csv").read().splitlines()[1:]
          if l.split()[1] == b + "x8" and l.split()[0] == "4_12" and float(l.split()[3]) == float(eps)][0]
    ud = R + "/q3-l3p2-m/n7-O16-%sx8-e6-t4-E12" % b
    ec, eu = core(d), core(ud)
    partner = {"B4": "B1", "B5": "B2"}[b]
    pe = [v[0] for k, v in err.items() if k[0] == partner and v[1] == tg][0]
    e = round(ec - eu, 6)
    cut.append(dict(basis=b, run=dd, eps_design=eps, elements=st, target=tg, E_cut=ec, E_uncut=eu, error=e,
                    partner=partner, partner_error_at_target=pe, ratio_error=round(e / pe, 3), run_dir=d))
    print("check cut", d, ec, "uncut", eu)
with open(D + "cut_equal_cycle19.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cut[0])); w.writeheader(); w.writerows(cut)
# step 3
FAM = ["B1", "B4x14", "B2", "B5x14"]
STEPS = [("e4->e6", (4, 6), (4, 12), (4, 12)), ("e6->e8", (6, 8), (4, 12), (4, 12)), ("e8->e10", (8, 10), (4, 12), (4, 12)),
         ("e6->e8 (4,9)", (6, 8), (4, 9), (4, 9)), ("e6->e8 (6,9)", (6, 8), (6, 9), (6, 9))]
rows = []; missing = []
def step(b, es, tE0, tE1):
    a = dE.get((b, es[0]) + tE0); c = dE.get((b, es[1]) + tE1)
    if a is None or c is None:
        missing.append((b, es, tE0, tE1)); return None
    return c[0] - a[0]
for name, es, t0, t1 in STEPS:
    s = {b: step(b, es, t0, t1) for b in FAM}
    d1 = abs(s["B4x14"]) - abs(s["B1"]) if s["B4x14"] is not None and s["B1"] is not None else None
    d2 = abs(s["B5x14"]) - abs(s["B2"]) if s["B5x14"] is not None and s["B2"] is not None else None
    rows.append(dict(step=name, space="(%d,%d)" % t0, **{"step_" + b: ("%.6f" % s[b] if s[b] is not None else "") for b in FAM},
                     absB4x14_minus_absB1=("%.6f" % d1 if d1 is not None else ""), absB5x14_minus_absB2=("%.6f" % d2 if d2 is not None else "")))
# line: E(N7) at e6 (6,12)
for b, rd in (("B5x14", R + "/q3-l4-xl6/n7-O16-B5x14-e6-t6-E12"), ("B2", R + "/q3-n7t3-xl/n7-O16-B2-e6-t6-E12")):
    a = dE.get((b, 6, 6, 9)); c = dE.get((b, 6, 6, 12))
    print("check (6,12)", rd, core(rd), c)
    rows.append(dict(step="E(N7) e6 (6,12) %s; step (6,9)->(6,12)" % b, space="(6,12)",
                     **{"step_" + x: "" for x in FAM},
                     absB4x14_minus_absB1="E_N7=%.6f" % c[1],
                     absB5x14_minus_absB2=("step=%.6f" % (c[0] - a[0]) if a else "")))
    if not a: missing.append((b, "(6,9) e6"))
with open(D + "steps_esmall_x14_cycle19.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("missing", missing)
# step 4
res = []
for b in ("B2x8", "B5x8"):
    i = {}
    for es in (4, 6):
        n7d = {4: R + "/q3-l4/wns-n7-O16-%s-e4-t4-E8" % b, 6: R + "/q3-spl-n7/wns-n7-O16-%s-e6-t4-E8" % b}[es]
        i2d = R + "/q3-spl-i2/wns-i2-O16-%s-e%d" % (b, es)
        i[es] = (core(n7d), core(i2d), n7d, i2d)
    dn = {es: dE[(b, es, 4, 8)] for es in (4, 6)}
    dflt = {es: dn[es][0] for es in (4, 6)}
    nos = {es: i[es][0] - i[es][1] for es in (4, 6)}
    res.append(dict(basis=b, scheme="default (0.25)", dE_e4=round(dflt[4], 6), dE_e6=round(dflt[6], 6), step_e4_e6=round(dflt[6] - dflt[4], 6),
                    E_N7_e4=dn[4][1], run_dirs="R/q3-l3p-s/n7-O16-%s-e{4,6}-t4-E8" % b))
    res.append(dict(basis=b, scheme="no splitting", dE_e4=round(nos[4], 6), dE_e6=round(nos[6], 6), step_e4_e6=round(nos[6] - nos[4], 6),
                    E_N7_e4=i[4][0], run_dirs="%s ; %s ; %s ; %s" % (i[4][2], i[6][2], i[4][3], i[6][3])))
    print("check e4", i[4][2], i[4][0])
with open(D + "splitting_esmall_cycle19.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
for sc in ("default (0.25)", "no splitting"):
    s = {r["basis"]: r["step_e4_e6"] for r in res if r["scheme"] == sc}
    print("|B5|-|B2|", sc, round(abs(s["B5x8"]) - abs(s["B2x8"]), 6))

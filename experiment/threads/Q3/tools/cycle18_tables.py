#!/usr/bin/env python3
"""Cycle 18 card A: step (6,15), splitting test, cut at equal storage. Writes three CSVs; Core Energy check printed."""
import os, re, csv, subprocess
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
D = T + "/data/"
def core(d):
    e = None
    for l in open(os.path.join(d, "out.txt"), errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: e = float(m.group(1))
    return e
def eq(S, d):
    o = subprocess.check_output(["python3", T + "/tools/equal_s.py", str(S), d]).decode().split()
    return int(o[0]), float(o[1]), float(o[2])
def flow(d):
    rows = []
    for l in open(d + "/out.txt", errors="replace"):
        t = l.split()
        if len(t) > 12 and re.match(r"^\d+$", t[0]) and "/" in l and re.match(r"^-?\d+\.\d+$", t[1]):
            rows.append((int(t[0]), float(t[1]), float(t[2])))
    return rows
# step 2
d12 = R + "/q3-n7t3-xl/n7-O16-B2-e6-t6-E12"; d15 = R + "/q3-n7t6-xl/n7-O16-B2-e6-t6-E15"
out = []
for S in (12, 15, 17, 18, 18.5):
    a = eq(S, d12); b = eq(S, d15)
    out.append(dict(S=S, s_12=a[1], E_12=a[2], s_15=b[1], E_15=b[2], step=round(b[2] - a[2], 6), s_agree=abs(a[1] - b[1]) <= 0.02))
with open(D + "step_6_15_cycle18.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
f15 = flow(d15); f12 = flow(d12)
print("last 3 flow steps (6,15):")
for p, q in zip(f15[-4:], f15[-3:]):
    print(q[0], q[1], q[2], "dE per step", round(q[2] - p[2], 9))
print("(6,12) final row", f12[-1], "Core", core(d12), "E(18.5)-E(final)", eq(18.5, d12)[2] - core(d12))
# step 3
rows = list(csv.DictReader(open(D + "splitting_cycle12.csv")))
res = []
for r in rows:
    if r["omega_norm_max"] == "none":
        b = r["basis"]; d = R + "/q3-spl2-n7/wns-n7-O16-%s-e6-t4-E12" % b
        e12 = core(d); e2 = float(r["E_IMSRG2_e6"]); e8 = float(r["E_N7_4_8"])
        r = dict(r, E_N7_4_12=e12, dE_4_12=round(e12 - e2, 6), step=round((e12 - e2) - float(r["dE_4_8"]), 6), note="(4 12) finished, rc 0, run %s" % d)
        print("check", d, e12)
    res.append(r)
with open(D + "splitting_cycle18.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(res)
for o in ("0.25", "none"):
    s = {r["basis"]: float(r["step"]) for r in res if r["omega_norm_max"] == o}
    print("B5-B2 step", o, round(s["B5x8"] - s["B2x8"], 6))
# step 4
err = {}
for r in csv.DictReader(open(D + "cut_error_cycle17.csv")):
    if r["space"] == "(4,12)": err[(r["basis"], int(r["elements"]))] = float(r["error"])
tgt = {}
for r in csv.DictReader(open(D + "cut_match_cycle17.csv", ), delimiter=" "):
    if r["space"] == "4_12": tgt[(r["basis"], r["eps"])] = int(r["target"])
cut = []
for dd in sorted(os.listdir(R + "/q3-cut3-s")):
    d = R + "/q3-cut3-s/" + dd
    if not os.path.exists(d + "/rc") or open(d + "/rc").read().strip() != "0": continue
    m = re.match(r"(cm\d)-n7-O16-(B\d)x8-e6-t4-E12", dd); eps_tag, b = m.groups()
    st = [int(x) for l in open(d + "/out.txt", errors="replace") for x in re.findall(r"THREEBODY_STORAGE.*elements=(\d+)", l)]
    ud = R + "/q3-l3p2-m/n7-O16-%sx8-e6-t4-E12" % b
    ec, eu = core(d), core(ud)
    partner = {"B4": "B1", "B5": "B2"}[b]
    # target count: the match row whose elements agree with stored count
    cands = [(k, v) for k, v in tgt.items() if k[0] == b + "x8"]
    k = min(cands, key=lambda kv: abs(kv[1] - st[-1]) / kv[1])
    ep = err[(partner, k[1])]
    e = round(ec - eu, 6)
    cut.append(dict(basis=b, run=dd, eps_design=k[0][1], elements=st[-1], target=k[1], E_cut=ec, E_uncut=eu, error=e,
                    partner=partner, partner_error_at_target=ep, ratio_error=round(e / ep, 3), run_dir=d))
    print("check", d, ec, ud, eu)
with open(D + "cut_equal_cycle18.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cut[0])); w.writeheader(); w.writerows(cut)

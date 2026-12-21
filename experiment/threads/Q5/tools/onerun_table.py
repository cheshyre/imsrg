#!/usr/bin/env python3
"""onerun readers (*_es8_w1, density written with write_omega by the same run) minus default partners (runs/Q5/trunc, trunch)
-> data/onerun.csv, .md (+ cost table of the 4 densities vs their default partners)."""
import csv, glob, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"; sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"); O = W + "/runs/Q5/onerun"
OWN = {"intfile", "flowfile", "NAT_density_file", "NAT_density_transform"}; AA = {"o16": 16, "ca40": 40, "ca48": 48}
def toks(d): return [t for t in open(d + "/args.txt").read().split() if t.split("=")[0] not in OWN]
def diff(a, b):
    ta, tb = toks(a), toks(b); da = {t.split("=")[0]: t for t in ta}; db = {t.split("=")[0]: t for t in tb}
    return "; ".join(f"{k}: {da.get(k)} -> {db.get(k)}" for k in sorted(set(da) | set(db)) if da.get(k) != db.get(k)) or "none"
def gate(d, n):
    t = open(d + "/out.txt", errors="replace").read()
    m = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
    return "ok" if m and tr and int(m[1]) > 0 and int(m[2]) == 0 and abs(float(tr[1]) - AA[n]) < 1e-5 else "FAIL"
def hms(d):
    t = re.search(r"Elapsed.*: (\S+)", open(d + "/time.txt").read())[1].split(":"); s = 0
    for x in t: s = 60 * s + float(x)
    return round(s)
def steps(d):
    f = glob.glob(d + "/*.flow_Rank0")[0]
    return sum(1 for l in open(f) if len(l.split()) >= 15)
out = []
for d in sorted(glob.glob(O + "/*_es8_w1")):
    nm = os.path.basename(d)[:-3]; it, n = nm.split("_")[:2]
    p = f"{W}/runs/Q5/{'trunch' if it == 'nnlosat' else 'trunc'}/{nm}"
    a = q2.row(d)
    r = dict(reader=nm + "_w1", nucleus=n, interaction=it, rc=a["rc"], E="", E_partner="", dE_keV="", dRch_1e4fm="", gate="", args_diff="", run_dir=d, partner_dir=p)
    if not os.path.exists(p + "/rc"): r["cause"] = "partner running"
    else:
        b = q2.row(p); r["args_diff"] = diff(d, p)
        if a["rc"] != "0" or b["rc"] != "0": r["cause"] = f"rc {a['rc']}/{b['rc']}"
        else:
            r.update(E=a["E_imsrg2"], E_partner=b["E_imsrg2"], dE_keV=round(1e3 * (float(a["E_imsrg2"]) - float(b["E_imsrg2"])), 3),
                     dRch_1e4fm=round(1e4 * (float(a["Rch"]) - float(b["Rch"])), 3), gate=gate(d, n) + "/" + gate(p, n), cause="")
    out.append(r)
with open(D + "/onerun.csv", "w", newline="") as f: w = csv.DictWriter(f, out[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(out)
K = ("reader", "E", "E_partner", "dE_keV", "dRch_1e4fm", "gate", "cause", "args_diff")
s = f"# onerun: readers with density+matrix from one run (w1) minus default partners (es8, eb14, tb10)\n\nEnergies measured, differences derived (keV; dRch 1e-4 fm). Rows: {len(out)}. Gate = density gate (w1/partner).\n\n| " + " | ".join(K) + " |\n" + "|---" * len(K) + "|\n"
s += "".join("| " + " | ".join(str(r[k]) for k in K) + " |\n" for r in out)
s += "\n## Cost of the densities (wall_s from time.txt Elapsed; steps = flow lines with >=15 columns)\n\nThe two em1820 default densities ran with 16 threads (runs/Q1/d10), the w1 ones with 32: their wall ratios are not at equal layout (F-Q5-009).\n\n| density | wall_s w1 | steps w1 | wall_s default | steps default | ratio wall | ratio steps | default dir |\n|---|---|---|---|---|---|---|---|\n"
for d in sorted(glob.glob(O + "/d_*_w1")):
    nm = os.path.basename(d)[:-3]; it, n = nm.split("_")[1:3]
    if it == "nnlosat": p = f"{W}/runs/Q5/trunch/{nm}"
    else: p = f"{W}/runs/Q1/d10/{n.capitalize()}_EM1820_B2_ebig14_edens10"
    a, b = hms(d), hms(p); sa, sb = steps(d), steps(p)
    s += f"| {nm}_w1 | {a} | {sa} | {b} | {sb} | {a/b:.3f} | {sa/sb:.3f} | {p} |\n"
open(D + "/onerun.md", "w").write(s); print(s)

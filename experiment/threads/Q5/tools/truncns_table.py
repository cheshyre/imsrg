#!/usr/bin/env python3
"""truncns (no Omega splitting, EM1.8/2.0, e_big 14): B2, B5 (e_dens 10, 12), T5 at e_small 8, 10 -> data/truncns.csv, .md"""
import csv, glob, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"; sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
R = []; val = {}
for d in sorted(glob.glob(W + "/runs/Q5/truncns/em1820_*")):
    m = re.match(r"em1820_(\w+?)_(.+)_eb14_es(\d+)_ns", os.path.basename(d))
    if not os.path.exists(d + "/rc"): print("no rc:", os.path.basename(d)); continue
    r = q2.row(d); t = open(d + "/out.txt", errors="replace").read()
    g = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
    fl = [l.split() for l in open(glob.glob(d + "/*.flow_Rank0")[0]) if len(l.split()) >= 15]
    R.append(dict(nucleus=m[1], basis=m[2], e_small=int(m[3]), rc=r["rc"], E=r["E_imsrg2"], Rch=r["Rch"], read=g and g[1], skipped=g and g[2], trace=tr and tr[1],
        bch_notices=len(re.findall(r"BCH\w* not converged", t)), steps=len(fl), last_flow=" ".join(fl[-1][:9]), splitting_off="omega_norm_max=50000" in open(d + "/args.txt").read(), run_dir=d))
    if r["rc"] == "0": val[m[1], m[2], int(m[3])] = (float(r["E_imsrg2"]), float(r["Rch"]))
with open(D + "/truncns.csv", "w", newline="") as f: w = csv.DictWriter(f, R[0].keys()); w.writeheader(); w.writerows(R)
s = "# truncns: hybrid bases without splitting of Omega, EM1.8/2.0, e_big 14\n\nMeasured energies; differences in keV / 1e-4 fm (derived).\n\n| nucleus | e_small | pair | dE | dRch |\n|---|---|---|---|---|\n"
for n in ("o16", "ca40"):
    for es in (8, 10):
        for a, b in (("T5_tb10", "B2"), ("T5_tb10", "B5_ed10"), ("T5_tb10", "B5_ed12"), ("B5_ed10", "B2"), ("B5_ed12", "B2")):
            if (n, a, es) in val and (n, b, es) in val:
                x, y = val[n, a, es], val[n, b, es]; s += f"| {n} | {es} | {a} - {b} | {1e3*(x[0]-y[0]):.1f} | {1e4*(x[1]-y[1]):.1f} |\n"
s += "\n| nucleus | basis | step 8 -> 10, keV |\n|---|---|---|\n"
for n in ("o16", "ca40"):
    for b in ("B2", "B5_ed10", "B5_ed12", "T5_tb10"):
        if (n, b, 8) in val and (n, b, 10) in val: s += f"| {n} | {b} | {1e3*(val[n,b,10][0]-val[n,b,8][0]):.1f} |\n"
open(D + "/truncns.md", "w").write(s); print(s)
for r in R: print(r["nucleus"], r["basis"], r["e_small"], "rc", r["rc"], r["E"], r["Rch"], r["read"], r["skipped"], r["trace"], "BCH", r["bch_notices"], "|", r["last_flow"])

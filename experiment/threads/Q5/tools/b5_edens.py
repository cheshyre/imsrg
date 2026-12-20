#!/usr/bin/env python3
"""B5 (hybrid) at e_big 14, EM1.8/2.0: energy and radius against e_dens (Q2 p14o, p14ca; e_dens 10 from Q4 b45).
Only rc 0 runs with a Core Energy line, entries read > 0, skipped 0, trace = A. Writes ../data/b5_edens.csv. Rerun when p14o/p14ca grow."""
import csv, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"
sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
OWN = {"intfile", "flowfile", "NAT_density_file", "NAT_density_transform", "NAT_density_emax"}
def sig(d):
    return {k: v for k, v in (t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t) if k not in OWN}
rows = []
for nuc, A, s in (("o16", 16, "p14o"), ("ca40", 40, "p14ca")):
    for es in (6, 8, 10):
        ref = None
        for ed in (8, 10, 12):
            c = [f"{W}/runs/Q2/{s}/em1820_{nuc}_B5_eb14_ed{ed}_es{es}", f"{W}/runs/Q4/b45/em1820_{nuc}_B5h_d{ed}_eb14_es{es}"]
            for d in c:
                if not os.path.exists(d + "/rc") or open(d + "/rc").read().strip() != "0": continue
                t = open(d + "/out.txt", errors="replace").read()
                m = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
                if "Core Energy" not in t or not m or int(m[1]) == 0 or int(m[2]) or abs(float(tr[1]) - A) > 1e-5:
                    print("BAD", d); continue
                a = sig(d); ref = ref or a
                diff = {k: (a.get(k), ref.get(k)) for k in set(a) | set(ref) if a.get(k) != ref.get(k)}
                r = q2.row(d)
                rows.append(dict(nucleus=nuc, e_small=es, e_dens=ed, E=r["E_imsrg2"], Rch=r["Rch"], args_diff=str(diff or ""), run_dir=d))
                break
with open(os.path.dirname(os.path.abspath(__file__)) + "/../data/b5_edens.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
for r in rows: print(r["nucleus"], r["e_small"], r["e_dens"], r["E"], r["Rch"], r["args_diff"])

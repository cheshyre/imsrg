#!/usr/bin/env python3
"""cheapb readers (EM1.8/2.0, e_big 14) minus the default-density partners (runs/Q4/b45 at e_dens 10, runs/Q2/p14* at 8)
-> data/cheapb.csv, .md. Rerun while the set grows; runs without rc are skipped and counted."""
import csv, glob, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"; sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
OWN = {"intfile", "flowfile", "NAT_density_file"}; AA = {"o16": 16, "ca40": 40}; P = {"o16": "p14o", "ca40": "p14ca"}
def toks(d): return {k: v for k, v in (t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t) if k not in OWN}
def gate(d, n):
    t = open(d + "/out.txt", errors="replace").read()
    m = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
    return "ok" if m and tr and int(m[1]) > 0 and int(m[2]) == 0 and abs(float(tr[1]) - AA[n]) < 1e-5 else "FAIL"
out, wait = [], 0
for d in sorted(glob.glob(W + "/runs/Q5/cheapb/em1820_*")):
    n, B, ed, es, v = re.match(r"em1820_(\w+?)_(B\d)_eb14_ed(\d+)_es(\d+)_(\w+)", os.path.basename(d)).groups()
    if not os.path.exists(d + "/rc"): wait += 1; continue
    p = f"{W}/runs/Q4/b45/em1820_{n}_{'B5h' if B == 'B5' else B}_d10_eb14_es{es}" if ed == "10" else f"{W}/runs/Q2/{P[n]}/em1820_{n}_{B}_eb14_ed8_es{es}"
    if not os.path.exists(p + "/rc") and B == "B4" and ed == "8":  # not run at e_big 14; B4 with e_small <= e_dens does not depend on e_big (F-Q2-008)
        p = next(q for q in ([f"{W}/runs/Q2/{x}/em1820_{n}_B4_eb8_es6" for x in ("p8f", "p8b")] if es == "6" else [f"{W}/runs/Q2/s8im/em1820_{n}_B4_eb8_ed8_es8"]) if os.path.exists(q + "/rc"))
    a, b = q2.row(d), q2.row(p)
    if a["rc"] != "0" or b["rc"] != "0": print("rc", d, a["rc"], p, b["rc"]); continue
    ta, tb = toks(d), toks(p)
    out.append(dict(variant=v, nucleus=n, basis=B, e_dens=int(ed), e_small=int(es), E=a["E_imsrg2"], E_partner=b["E_imsrg2"],
        dE_keV=round(1e3 * (float(a["E_imsrg2"]) - float(b["E_imsrg2"])), 3), dRch_1e4fm=round(1e4 * (float(a["Rch"]) - float(b["Rch"])), 3),
        gate=gate(d, n) + "/" + gate(p, n), args_diff=str({k: (ta.get(k), tb.get(k)) for k in sorted(set(ta) | set(tb)) if ta.get(k) != tb.get(k)} or ""), run_dir=d, partner_dir=p))
out.sort(key=lambda r: (r["variant"], r["nucleus"], r["basis"], r["e_dens"], r["e_small"]))
with open(D + "/cheapb.csv", "w", newline="") as f: w = csv.DictWriter(f, out[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(out)
K = ("variant", "nucleus", "basis", "e_dens", "e_small", "dE_keV", "dRch_1e4fm", "gate", "args_diff")
s = f"# cheapb: energies from cheap densities minus default density (EM1.8/2.0, e_big 14)\n\nMeasured energies, derived differences (keV; dRch in 1e-4 fm). Read: {len(out)} runs; without rc: {wait}.\n\n| " + " | ".join(K) + " |\n" + "|---" * len(K) + "|\n"
s += "".join("| " + " | ".join(str(r[k]) for k in K) + " |\n" for r in out)
open(D + "/cheapb.md", "w").write(s); print(s)

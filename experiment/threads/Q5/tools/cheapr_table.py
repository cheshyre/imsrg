#!/usr/bin/env python3
"""cheapr readers (e_big 8) minus the default-density partners of data/cheap8_pairs.csv -> data/cheapr.csv, .md"""
import csv, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"; sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"); OWN = {"intfile", "flowfile", "NAT_density_file"}
AA = {"o16": 16, "ca40": 40}
def toks(d): return {k: v for k, v in (t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t) if k not in OWN}
def gate(d, n):
    t = open(d + "/out.txt", errors="replace").read()
    m = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
    ok = m and tr and int(m[1]) > 0 and int(m[2]) == 0 and abs(float(tr[1]) - AA[n]) < 1e-5
    return "ok" if ok else "FAIL"
out = []
for p in csv.DictReader(open(D + "/cheap8_pairs.csv")):
    d = W + "/runs/Q5/cheapr/" + p["run"]; it, n, B, _, es, v = p["run"].split("_")
    a, b = q2.row(d), q2.row(p["partner_dir"])
    if b["rc"] != "0":  # p8b runs of 16O NNLOsat died at the trace check of build e8c2cef (rc 0, no energy); p8f repeats them with 1e46cfc
        q = p["partner_dir"].replace("/p8b/", "/p8f/")
        if os.path.exists(q + "/rc"): p["partner_dir"] = q; b = q2.row(q)
    if a["rc"] != "0" or b["rc"] != "0": print("rc", p["run"], a["rc"], b["rc"]); continue
    ta, tb = toks(d), toks(p["partner_dir"])
    diff = {k: (ta.get(k), tb.get(k)) for k in set(ta) | set(tb) if ta.get(k) != tb.get(k)}
    out.append(dict(interaction=it, nucleus=n, basis=B, e_small=es[2:], variant=v, E=a["E_imsrg2"], E_partner=b["E_imsrg2"],
        dE_keV=round(1e3 * (float(a["E_imsrg2"]) - float(b["E_imsrg2"])), 3), dRch_1e4fm=round(1e4 * (float(a["Rch"]) - float(b["Rch"])), 3),
        gate=gate(d, n), args_diff=str(diff or ""), run_dir=d, partner_dir=p["partner_dir"]))
out.sort(key=lambda r: (r["interaction"], r["variant"], r["nucleus"], r["basis"], r["e_small"]))
with open(D + "/cheapr.csv", "w", newline="") as f: w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
with open(D + "/cheapr.md", "w") as f:
    f.write("# cheapr: energies from cheap densities minus default density (e_big 8, e_dens 8)\n\nMeasured energies, derived differences (keV; dRch in 1e-4 fm).\n\n| interaction | variant | nucleus | basis | e_small | dE | dRch | gate | args differ |\n|---|---|---|---|---|---|---|---|---|\n")
    for r in out: f.write("| " + " | ".join(str(r[k]) for k in ("interaction", "variant", "nucleus", "basis", "e_small", "dE_keV", "dRch_1e4fm", "gate", "args_diff")) + " |\n")
print(len(out), "rows"); print(open(D + "/cheapr.md").read())

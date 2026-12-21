#!/usr/bin/env python3
"""Set b6: pass 2 (B6h) minus pass 1 (B5h_w1), NNLOsat, e_big 14, against the step 6 -> 8 of pass 1. Writes data/b6.csv and data/b6.md.
Missing runs are left out. Gate: rc 0, Core Energy, 322 entries read, skipped 0, trace = A; args may differ only in density and file names."""
import csv, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"; sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"); R = W + "/runs/Q5/"
OWN = {"intfile", "flowfile", "NAT_density_file", "NAT_density_transform"}
def load(d, A):
    if not os.path.exists(d + "/rc") or open(d + "/rc").read().strip() != "0": return None
    t = open(d + "/out.txt", errors="replace").read()
    m = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
    assert m and int(m[1]) == 322 and int(m[2]) == 0 and abs(float(tr[1]) - A) < 1e-5, d
    r = q2.row(d); return float(r["E_imsrg2"]), float(r["Rch"])
def toks(d): return {t for t in open(d + "/args.txt").read().split() if t.split("=")[0] not in OWN}
rows, L = [], ["# Set b6: second pass of the density, NNLOsat, e_big 14 (tools/b6_table.py)", "",
     "Energies measured, differences derived. Pass 1 = B5h with the onerun density, pass 2 = B6h with the density computed in the pass-1 basis; both densities at e_dens 10 with omega_norm_max 1.0.", "",
     "| nucleus | e_small | E pass 1, MeV | E pass 2, MeV | pass 2 - pass 1, keV | dRch, 1e-4 fm | step 6 -> 8 of pass 1, keV | share of the step |", "|" + "---|" * 8]
for n, A in (("o16", 16), ("ca40", 40)):
    p1 = {6: R + f"b6/nnlosat_{n}_B5h_eb14_tb10_es6_w1", 8: R + f"onerun/nnlosat_{n}_B5h_eb14_tb10_es8_w1"}
    v1 = {e: load(d, A) for e, d in p1.items()}; st = (v1[8][0] - v1[6][0]) * 1e3
    for e in (6, 8):
        d = R + f"b6/nnlosat_{n}_B6h_eb14_tb10_es{e}_w1"; v2 = load(d, A)
        if not v2: L.append(f"| {n} | {e} | {v1[e][0]:.6f} | not finished | - | - | {st:.1f} | - |"); continue
        assert toks(d) == toks(p1[e]), (d, toks(d) ^ toks(p1[e]))
        dE, dR = (v2[0] - v1[e][0]) * 1e3, (v2[1] - v1[e][1]) * 1e4
        rows.append(dict(nucleus=n, e_small=e, E1=v1[e][0], E2=v2[0], dE_keV=round(dE, 3), dRch_1e4fm=round(dR, 2), step_keV=round(st, 1), share=round(abs(dE / st), 5), run_dir=d, partner_dir=p1[e]))
        L.append(f"| {n} | {e} | {v1[e][0]:.6f} | {v2[0]:.6f} | {dE:+.1f} | {dR:+.1f} | {st:.1f} | {abs(dE/st)*100:.2f}% |")
with open(D + "/b6.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
open(D + "/b6.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))

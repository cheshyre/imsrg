#!/usr/bin/env python3
"""Magnus-scheme control for NNLOsat: 16O, e_big 10 -> 10, 8, 6, no splitting of Omega (omega_norm_max=50000).
Arguments copied from the default runs; only omega_norm_max and the names change. Writes runs/Q2/ns10s/<run>/args.txt and runsets/ns10s.list."""
import os
R = "/pscratch/sd/h/heinzm/nat-study/runs/"; H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/ns10s.list"
P = {"B1": ("p10h", ""), "B2": ("p10h", ""), "B4": ("p10f", ""), "B5": ("p10f", ""), "B3": ("fr10", "")}
src = []
for es in (10, 8, 6):
    for b in ("B1", "B4", "B2", "B5", "B3"):
        s = f"Q2/s10/nnlosat_o16_{b}_eb10{'_ed10' if b in ('B4', 'B5') else ''}_es10" if es == 10 else f"Q2/{P[b][0]}/nnlosat_o16_{b}_eb10_es{es}"
        src.append((f"nnlosat_o16_{b}_eb10_es{es}_ns", s))
src.insert(5, ("nnlosat_o16_B0_eb10_ns", "Q1/hard10gpu/O16_NNLOsat_B0_ebig10_edens10"))
ids = []
for n, s in src:
    a = open(R + s + "/args.txt").read().split(); d = R + "Q2/ns10s/" + n
    assert not any(x.startswith("omega_norm_max") for x in a) and os.path.isfile(R + s + "/rc"), s
    a = [x for x in a if not x.startswith(("intfile=", "flowfile=", "compute_obdm="))] + ["omega_norm_max=50000", f"intfile={n}", f"flowfile={n}.flow"]
    os.makedirs(d); open(d + "/args.txt", "w").write(" ".join(a) + "\n"); ids.append("ns10s/" + n)
open(H, "w").write("\n".join(ids) + "\n"); print(len(ids))

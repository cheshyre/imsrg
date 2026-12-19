#!/usr/bin/env python3
"""Magnus-scheme control (directive Q2.1, director cycle 3): 16O EM1.8/2.0, no splitting of Omega (omega_norm_max=50000), one build.
Same arguments as the default runs except omega_norm_max and the names. Writes runsets/ns10.runs."""
import os
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q2/"
H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/ns10.runs"
src = [("B1", "p10o/em1820_o16_B1_eb10_es8"), ("B2", "p10o/em1820_o16_B2_eb10_es8"),
       ("B4", "p10f/em1820_o16_B4_eb10_es8"), ("B5", "p10f/em1820_o16_B5_eb10_es8")]
L = []
get = lambda p: [x for x in open(R + p + "/args.txt").read().split() if not x.startswith(("intfile=", "flowfile="))]
for es in (8, 10):
    for B, p in src:
        a = [f"emax_imsrg={es}" if x.startswith("emax_imsrg=") else x for x in get(p)]
        L.append(" ".join([f"em1820_o16_{B}_eb10_es{es}_ns"] + a + ["omega_norm_max=50000"]))
base = [x for x in get(src[0][1]) if not x.startswith(("basis=", "emax=", "emax_imsrg="))]
for e in (10, 8):
    L.append(" ".join([f"em1820_o16_B0_eb{e}_ns"] + base + ["basis=HF", f"emax={e}", "omega_norm_max=50000"]))
L = L[:4] + L[8:] + L[4:8]
open(H, "w").write("\n".join(L) + "\n"); print(len(L))

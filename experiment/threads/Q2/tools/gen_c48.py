#!/usr/bin/env python3
"""Set c48 (cycle 15): 48Ca EM1.8/2.0, 15 runs, 8 at a time with 16 threads, build 43f9269.
s12im: B4, B5 at 12 -> 12 (e_dens 12; B1, B2 partners exist in runs/Q4/hard12, ref12).
ns10: no splitting of Omega (omega_norm_max=50000), e_big 10: B0, and B1, B4, B2, B5 at e_small 10, 8, 6.
Arguments are copied from existing runs. Writes args.txt, runsets/c48.list and runs/Q2/full/c48.sh."""
import os
R = "/pscratch/sd/h/heinzm/nat-study/runs/"; H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/c48.list"
runs = []
def add(st, name, src, es=None, ns=False):
    a = open(R + src + "/args.txt").read().split()
    assert not any(x.startswith("omega_norm_max") for x in a) and "A=48" in a, src
    a = [x for x in a if not x.startswith(("intfile=", "flowfile=", "compute_obdm="))]
    if es: a = [f"emax_imsrg={es}" if x.startswith("emax_imsrg=") else x for x in a]
    a += (["omega_norm_max=50000"] if ns else []) + [f"intfile={name}", f"flowfile={name}.flow"]
    runs.append((st, name, a))
C = "em1820_ca48"
for b in ("B4", "B5"): add("s12im", f"{C}_{b}_eb12_ed12_es12", f"Q2/p12s/{C}_{b}_eb12_es10", 12)
add("ns10", C + "_B0_eb10_ns", "Q1/d10/Ca48_EM1820_B0_ebig10_edens10", ns=True)
for es in (10, 8, 6):
    for b in ("B1", "B4", "B2", "B5"):
        add("ns10", f"{C}_{b}_eb10_es{es}_ns", f"Q2/s10/{C}_{b}_eb10{'_ed10' if b in ('B4', 'B5') else ''}_es10", es, True)
assert len(runs) == 15
for st, n, a in runs:
    os.makedirs(f"{R}Q2/{st}/{n}")          # fails if the run exists
    open(f"{R}Q2/{st}/{n}/args.txt", "w").write(" ".join(a) + "\n")
L = "\n".join(f"{st}/{n}" for st, n, _ in runs) + "\n"; open(H, "w").write(L)
s = open(R + "Q2/full/cx10.sh").read(); i = s.index("<<'L'\n") + 6
open(R + "Q2/full/c48.sh", "w").write(s[:i].replace("# 40 runs", "# 15 runs").replace("gen_cx10.py", "gen_c48.py") + L + "L\n"); print(len(runs))

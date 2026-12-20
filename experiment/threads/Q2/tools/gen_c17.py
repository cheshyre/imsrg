#!/usr/bin/env python3
"""Sets cx12 and cn10 (cycle 17): 40Ca without splitting of Omega (omega_norm_max=50000), build 43f9269, 8 at a time with 16 threads.
cx12 (ns12): EM1.8/2.0, e_big 12, e_dens 12: B0, and B1, B4, B2, B5 at e_small 12, 10, 8 (13 runs). Tests the gain at 12 -> 10 (F-Q2-011).
cn10 (ns10s): NNLOsat, e_big 10: B0, and B2, B5, B3, BF at 10, 8, 6; DN2LOGO394, e_big 10: B1, B4, B2, B5 at 10, 8 (21 runs).
Arguments are copied from existing runs. Writes args.txt, runsets/<job>.list and runs/Q2/full/<job>.sh."""
import os
R = "/pscratch/sd/h/heinzm/nat-study/runs/"; H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/"
jobs = {"cx12": [], "cn10": []}
def add(job, st, name, src, es=None):
    a = open(R + src + "/args.txt").read().split()
    assert "A=40" in a and "method=magnus" in a and not any(x.startswith("omega_norm_max") for x in a), src
    a = [x for x in a if not x.startswith(("intfile=", "flowfile=", "compute_obdm="))]
    if es:
        assert any(x.startswith("emax_imsrg=") for x in a), src
        a = [f"emax_imsrg={es}" if x.startswith("emax_imsrg=") else x for x in a]
    jobs[job].append((st, name, a + ["omega_norm_max=50000", f"intfile={name}", f"flowfile={name}.flow"]))
E = "em1820_ca40"; N = "nnlosat_ca40"; D = "dn2logo394_ca40"
add("cx12", "ns12", E + "_B0_eb12_ns", "Q4/ref12/em1820_ca40_B0_e12")
for es in (12, 10, 8):
    for b in ("B1", "B4", "B2", "B5"):
        add("cx12", "ns12", f"{E}_{b}_eb12_es{es}_ns", f"Q2/p12s/{E}_{b}_eb12_es10", es)
add("cn10", "ns10s", N + "_B0_eb10_ns", "Q1/hard10gpuCa/Ca40_NNLOsat_B0_ebig10_edens10")
for es in (10, 8, 6):
    for b in ("B2", "B5", "B3", "BF"):
        add("cn10", "ns10s", f"{N}_{b}_eb10_es{es}_ns", f"Q2/s10/{N}_{b}_eb10{'_ed10' if b in ('B5', 'BF') else ''}_es10", es)
    if es > 6:
        for b in ("B1", "B4", "B2", "B5"):
            add("cn10", "ns10s", f"{D}_{b}_eb10_es{es}_ns", f"Q2/s10/{D}_{b}_eb10{'_ed10' if b in ('B4', 'B5') else ''}_es10", es)
assert len(jobs["cx12"]) == 13 and len(jobs["cn10"]) == 21
t = open(R + "Q2/full/cx10.sh").read(); i = t.index("<<'L'\n") + 6
for j, runs in jobs.items():
    assert not os.path.exists(f"{R}Q2/full/{j}.sh")
    for st, n, a in runs:
        os.makedirs(f"{R}Q2/{st}/{n}")          # fails if the run exists
        open(f"{R}Q2/{st}/{n}/args.txt", "w").write(" ".join(a) + "\n")
    L = "\n".join(f"{st}/{n}" for st, n, _ in runs) + "\n"; open(H + j + ".list", "w").write(L)
    open(f"{R}Q2/full/{j}.sh", "w").write(t[:i].replace("# 40 runs", f"# {len(runs)} runs").replace("gen_cx10.py", "gen_c17.py") + L + "L\n"); print(j, len(runs))

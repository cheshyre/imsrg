#!/usr/bin/env python3
"""Set onerun: the cheapest form of the density route, all in one run: B2 14 -> 10, omega_norm_max=1.0, density and basis matrix
(write_omega) from the same run. 4 densities (EM1.8/2.0 40Ca, 48Ca; NNLOsat 16O, 40Ca), 8 readers at e_small 8.
Partners with default settings: runs/Q5/trunc, runs/Q5/trunch (same names). Submits nothing; never touches a directory with rc."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"
T = W + "/runs/Q5/onerun"; P = W + "/products/Q1/densities"
NL = {"O16": "o16", "Ca40": "ca40", "Ca48": "ca48"}; IT = {"EM1820": "em1820", "NNLOsat": "nnlosat"}
def sub(args, new):
    out, seen = [], set()
    for w in args.split():
        k = w.split("=")[0]; out.append(f"{k}={new[k]}" if k in new else w); seen.add(k)
    return " ".join(out + [f"{k}={v}" for k, v in new.items() if k not in seen])
def wr(i, a):
    d = T + "/" + i
    if os.path.exists(d + "/rc"): return
    os.makedirs(d, exist_ok=True); open(d + "/args.txt", "w").write(a + "\n")
def names(i): return {"intfile": i, "flowfile": i + ".flow"}
dens, read = [], []
for n, it in (("Ca48", "EM1820"), ("Ca40", "EM1820"), ("Ca40", "NNLOsat"), ("O16", "NNLOsat")):
    i = f"d_{IT[it]}_{NL[n]}_B2_eb14_ed10_w1"
    ref = f"{P}/{n}_{it}_B2_ebig14_edens{10 if it == 'EM1820' else 8}/input.txt"
    src = next(l for l in open(ref).read().split("\n") if l.startswith("2bme="))
    wr(i, sub(src, {"emax_imsrg": 10, "compute_obdm": "true", "omega_norm_max": "1.0", "write_omega": "true", **names(i)})); dens.append(i)
    for b in (("B4", "B5h", "B5f") if it == "NNLOsat" else ("B5",)):
        j = f"{IT[it]}_{NL[n]}_{b}_eb14_tb10_es8"
        a = open(f"{W}/runs/Q5/{'trunch' if it == 'NNLOsat' else 'trunc'}/{j}/args.txt").read()
        k = j + "_w1"
        wr(k, sub(a, {"NAT_density_file": f"{T}/{i}/{i}_Rank0_OBDM.dat", "NAT_density_transform": f"{T}/{i}/{i}_Rank0C.mat", **names(k)})); read.append(k)
s = open(W + "/runs/Q5/trunch/all.sh").read()
s = s.replace("set trunch: 2 densities, 2 writers, 18 readers", f"set onerun: {len(dens)} densities, {len(read)} readers").replace("gen_trunch.py", "gen_onerun.py").replace("/runs/Q5/trunch", "/runs/Q5/onerun")
h = s[:s.index("printf '%s\\n'")]
open(T + "/all.sh", "w").write(h + "printf '%s\\n' " + " ".join(dens + read) + " | xargs -P 4 -I{} bash -c 'one {}'\n")
print(len(dens), "densities", len(read), "readers")

#!/usr/bin/env python3
"""Set b6: one iteration of the density, NNLOsat 16O and 40Ca, e_big 14. Pass 1 = hybrid basis B5h from the onerun density.
Pass 2 = new IMSRG(2) density (e_small 10, omega_norm_max=1.0, write_omega) in that basis; readers B6h at e_small 6 and 8 use it.
Partners at e_small 6 for the pass-1 basis. Submits nothing; never touches a directory with rc."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"
O = W + "/runs/Q5/onerun"; T = W + "/runs/Q5/b6"
NL = ("o16", "ca40")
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
dens, part, read = [], [], []
src = {n: open(f"{O}/nnlosat_{n}_B5h_eb14_tb10_es8_w1/args.txt").read() for n in NL}
for n in (("ca40", "o16")):
    i = f"d2_nnlosat_{n}_B5h_eb14_ed10_w1"
    wr(i, sub(src[n], {"emax_imsrg": 10, "compute_obdm": "true", "omega_norm_max": "1.0", "write_omega": "true", **names(i)})); dens.append(i)
for n in ("ca40", "o16"):
    k = f"nnlosat_{n}_B5h_eb14_tb10_es6_w1"
    wr(k, sub(src[n], {"emax_imsrg": 6, **names(k)})); part.append(k)
for n in ("ca40", "o16"):
    i = f"d2_nnlosat_{n}_B5h_eb14_ed10_w1"
    for es in (6, 8):
        k = f"nnlosat_{n}_B6h_eb14_tb10_es{es}_w1"
        wr(k, sub(src[n], {"emax_imsrg": es, "NAT_density_file": f"{T}/{i}/{i}_Rank0_OBDM.dat", "NAT_density_transform": f"{T}/{i}/{i}_Rank0C.mat", **names(k)})); read.append(k)
s = open(O + "/all.sh").read()
s = s.replace("set onerun: 4 densities, 8 readers", "set b6: 2 densities, 2 partners, 4 readers").replace("gen_onerun.py", "gen_b6.py").replace("/runs/Q5/onerun", "/runs/Q5/b6")
h = s[:s.index("printf '%s\\n'")]
open(T + "/all.sh", "w").write(h + "printf '%s\\n' " + " ".join(dens + part + read) + " | xargs -P 4 -I{} bash -c 'one {}'\n")
print(len(dens), "densities", len(part), "partners", len(read), "readers")

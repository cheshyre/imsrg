#!/usr/bin/env python3
"""Sets d12o, d12ca (cycle 16): NNLOsat, 16O and 40Ca, B4, B5, BF at e_big 12 -> 12, 10, 8, 6 with the IMSRG(2) density at e_dens 12 (Q1 set hard12cpu*), build 43f9269, 8 at a time.
Arguments are copied from the e_dens 10 runs at e_big 12; only the density file, the HO->HF transform, NAT_density_emax, emax_imsrg and names change. B1, B2, B3 partners: Q2/p12n, Q4/same12h."""
import os
R = "/pscratch/sd/h/heinzm/nat-study/runs/"; H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/"
DENS = {"o16": ("Q1/hard12cpu/", "O16_NNLOsat"), "ca40": ("Q1/hard12cpuCa/", "Ca40_NNLOsat")}
s = open(R + "Q2/full/c48.sh").read(); i = s.index("<<'L'\n") + 6
for n, (q, p) in DENS.items():
    dn, mp = p + "_B0_ebig12_edens12", p + "_MP2_e12"
    new = {"NAT_density_file": f"{R}{q}{dn}/{dn}_Rank0_OBDM.dat", "NAT_density_transform": f"{R}Q1/mp2e12/{mp}/{mp}_Rank0_C_HO2HF.mat", "NAT_density_emax": "12"}
    assert os.path.isfile(new["NAT_density_transform"]) and open(f"{R}Q1/mp2e12/{mp}/rc").read().strip() == "0"
    L = []
    for es in (12, 10, 8, 6):
        for b in ("B4", "B5", "BF"):
            src = f"{R}Q2/{'p12n' if b == 'BF' else 's12im'}/nnlosat_{n}_{b}_eb12_ed10_es12/args.txt"
            name = f"nnlosat_{n}_{b}_eb12_ed12_es{es}"; st = "s12im" if es == 12 else "p12n"
            a = [x.split("=", 1) for x in open(src).read().split()]
            assert set(new) | {"emax_imsrg", "intfile", "flowfile"} <= {k for k, _ in a}, src
            v = dict(new, emax_imsrg=str(es), intfile=name, flowfile=name + ".flow")
            os.makedirs(f"{R}Q2/{st}/{name}")      # fails if the run exists
            open(f"{R}Q2/{st}/{name}/args.txt", "w").write(" ".join(f"{k}={v.get(k, x)}" for k, x in a) + "\n")
            L.append(f"{st}/{name}")
    t = "\n".join(L) + "\n"; j = "d12o" if n == "o16" else "d12ca"; open(H + j + ".list", "w").write(t)
    open(f"{R}Q2/full/{j}.sh", "w").write(s[:i].replace("# 15 runs", "# 12 runs").replace("gen_c48.py", "gen_d12n.py") + t + "L\n"); print(j, len(L))

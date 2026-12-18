#!/usr/bin/env python3
"""Run lists for jobs that start behind a density job that has not finished (gen_shared.py checks the file at run time):
p12im_ca40.runs: B4, B5 at e_big 12 -> 6, 8, 10 (Q1 d12); p12_ca48.runs: B1, B4, B5 (Q2 d12ca48). B2 of 48Ca: runs/Q4/h4."""
import os
H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets"
W = "/pscratch/sd/h/heinzm/nat-study/runs"
DROP = ("basis=", "emax=", "emax_imsrg=", "compute_obdm=", "intfile=", "flowfile=", "NAT_", "use_HF")
for nuc, root, bases, fn in (("Ca40", "Q1/d12", ("B4", "B5"), "p12im_ca40.runs"),
                             ("Ca48", "Q2/d12ca48", ("B1", "B4", "B5"), "p12_ca48.runs")):
    rid = f"{nuc}_EM1820_B0_ebig12_edens12"; d = f"{W}/{root}/{rid}"
    base = [t for t in open(d + "/args.txt").read().split() if not t.startswith(DROP)]
    assert f"reference={nuc}" in base and "hw=16" in base
    L = []
    for es in (10, 8, 6):
        for B in bases:
            k = base + ["basis=NAT", "emax=12", f"emax_imsrg={es}"]
            if B == "B5": k.append("use_HF_reference_in_NAT=true")
            if B != "B1": k += [f"NAT_density_file={d}/{rid}_Rank0_OBDM.dat", "NAT_density_basis=HF"]
            L.append(f"em1820_{nuc.lower()}_{B}_eb12_es{es} " + " ".join(k))
    open(f"{H}/{fn}", "w").write("\n".join(L) + "\n"); print(fn, len(L))

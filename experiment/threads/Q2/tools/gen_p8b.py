#!/usr/bin/env python3
"""Generate runsets/p8b.runs: B1,B2,B4,B5 NAT runs at e_big 8 for every case,
copying interaction/hw/file keys from the density run's args.txt."""
import os, sys
Q1 = "/pscratch/sd/h/heinzm/nat-study/runs/Q1"
DROP = {"basis", "emax", "compute_obdm", "intfile", "flowfile"}
cases = []  # (set, nuc, inter, hw, es)
for n in ("O16", "Ca40", "Ca48"):
    for es in (4, 6):
        cases.append(("d8gpu", n, "EM1820", 16, es))
for i in ("EM2020", "EM2220", "DN2LOGO394", "NNLOsat"):
    cases.append(("hard8gpu_O16", "O16", i, 16, 6))
for i in ("EM2020", "EM2220", "DN2LOGO394", "NNLOsat"):
    cases.append(("hard8gpu_Ca40", "Ca40", i, 16, 6))
for i, hws in (("EM1820", (12, 20)), ("EM2020", (12, 20)), ("EM2220", (12, 20)),
               ("DN2LOGO394", (12, 20)), ("NNLOsat", (12, 14))):
    for hw in hws:
        cases.append(("hw8gpu", "O16", i, hw, 6))
lines = []
for s, nuc, inter, hw, es in cases:
    dn = f"{nuc}_{inter}_B0_ebig8_edens8" if hw == 16 else f"{nuc}_{inter}_hw{hw}_B0_ebig8_edens8"
    d = f"{Q1}/{s}/{dn}"
    assert open(f"{d}/rc").read().strip() == "0", d
    dens = f"{d}/{dn}_Rank0_OBDM.dat"
    assert os.path.exists(dens), dens
    base = [t for t in open(f"{d}/args.txt").read().split() if t.split("=")[0] not in DROP]
    for B in ("B1", "B2", "B4", "B5"):
        t = base + ["basis=NAT", "emax=8", f"emax_imsrg={es}"]
        if B in ("B2", "B5"): t.append("use_HF_reference_in_NAT=true")
        if B in ("B4", "B5"): t += [f"NAT_density_file={dens}", "NAT_density_basis=HF"]
        pre = f"{inter.lower()}_{nuc.lower()}" + ("" if hw == 16 else f"_hw{hw}")
        lines.append(f"{pre}_{B}_eb8_es{es} " + " ".join(t))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runsets", "p8b.runs")
open(out, "w").write("\n".join(lines) + "\n")
print(len(lines))

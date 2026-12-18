#!/usr/bin/env python3
"""Generate p10h.runs (16O, hard interactions) and p10hca.runs (40Ca) for Q2."""
import os, sys
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q1/hard10gpu"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runsets")
cases = [("em2020","O16","EM2020"),("em2220","O16","EM2220"),("dn2logo394","O16","DN2LOGO394"),
         ("nnlosat","O16","NNLOsat"),("dn2logo394","Ca40","DN2LOGO394")]
DROP = ("basis=", "emax=", "compute_obdm=", "intfile=", "flowfile=")
def lines(tag, nuc, inter):
    d = f"{R}/{nuc}_{inter}_B0_ebig10_edens10"
    assert open(f"{d}/rc").read().strip() == "0", d
    dens = f"{d}/{nuc}_{inter}_B0_ebig10_edens10_Rank0_OBDM.dat"
    assert os.path.exists(dens), dens
    base = [t for t in open(f"{d}/args.txt").read().split() if not t.startswith(DROP)]
    for es in (6, 8):
        for B in ("B1","B2","B4","B5"):
            k = base + ["basis=NAT", "emax=10", f"emax_imsrg={es}"]
            if B in ("B2","B5"): k.append("use_HF_reference_in_NAT=true")
            if B in ("B4","B5"): k += [f"NAT_density_file={dens}", "NAT_density_basis=HF"]
            yield f"{tag}_{nuc.lower()}_{B}_eb10_es{es} " + " ".join(k)
o16, ca = [], []
for c in cases:
    (ca if c[1] == "Ca40" else o16).extend(lines(*c))
for fn, L in (("p10h.runs", o16), ("p10hca.runs", ca)):
    open(f"{OUT}/{fn}", "w").write("\n".join(L) + "\n")
    names = [l.split()[0] for l in L]; assert len(set(names)) == len(names)
    print(fn, len(L))

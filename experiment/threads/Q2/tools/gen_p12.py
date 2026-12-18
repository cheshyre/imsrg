#!/usr/bin/env python3
"""p12mp.runs: B1, B2 at e_big 12 -> e_small 6, 8, 10 (16O, 40Ca EM1.8/2.0), needs no density file.
With --dens: p12im.runs, B4, B5 from Q1's d12 densities; a nucleus whose density run has no rc 0 yet is left out."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets"
D = "/pscratch/sd/h/heinzm/nat-study/runs/Q1/d12"
dens = "--dens" in sys.argv
DROP = ("basis=", "emax=", "emax_imsrg=", "compute_obdm=", "intfile=", "flowfile=", "NAT_", "use_HF")
L = []
for src, nuc in (("p10o.runs", "O16"), ("p10ca.runs", "Ca40")):
    line = [l for l in open(f"{H}/{src}") if l.startswith(f"em1820_{nuc.lower()}_B1_eb10_es8 ")][0]
    base = [t for t in line.split()[1:] if not t.startswith(DROP)]
    assert f"reference={nuc}" in base
    r = f"{nuc}_EM1820_B0_ebig12_edens12"
    if dens and not (os.path.exists(f"{D}/{r}/rc") and open(f"{D}/{r}/rc").read().strip() == "0"):
        print("left out, density not finished:", r); continue
    for es in (6, 8, 10):
        for B in (("B4", "B5") if dens else ("B1", "B2")):
            k = base + ["basis=NAT", "emax=12", f"emax_imsrg={es}"]
            if B in ("B2", "B5"): k.append("use_HF_reference_in_NAT=true")
            if dens:
                f = f"{D}/{r}/{r}_Rank0_OBDM.dat"; assert os.path.exists(f), f
                k += [f"NAT_density_file={f}", "NAT_density_basis=HF"]
            L.append(f"em1820_{nuc.lower()}_{B}_eb12_es{es} " + " ".join(k))
if not L: sys.exit("nothing to write")
fn = "p12im.runs" if dens else "p12mp.runs"
open(f"{H}/{fn}", "w").write("\n".join(L) + "\n"); print(fn, len(L))

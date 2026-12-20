"""Cycle 14: run set b45c, MP2 control at e_dens 10 for calcium, EM1.8/2.0, e_big 14, es 8 (B2d, B3d).
Made from the B5h/B5f lines of b45.txt: only the density file changes (Q1's MP2 density that belongs to the same transform)."""
import os, re
D = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/"
L = dict(l.strip().split(" ", 1) for l in open(D + "b45.txt") if l[0] != "#")
with open(D + "b45c.txt", "w") as f:
    f.write("# Q4 run set b45c (cycle 14): MP2 control at e_dens 10, calcium EM1.8/2.0, e_big 14, es 8; OMP_STACKSIZE=1G, build 43f9269\n")
    for n in ("ca40", "ca48"):
        for old, new in (("B5h", "B2d"), ("B5f", "B3d")):
            a = L[f"em1820_{n}_{old}_d10_eb14_es8"]
            p = re.search(r"NAT_density_transform=(\S+)_C_HO2HF.mat", a).group(1) + "_MP2_OBDM.dat"
            assert os.path.getsize(p)
            f.write(f"em1820_{n}_{new}_d10_eb14_es8 " + re.sub(r"NAT_density_file=\S+", "NAT_density_file=" + p, a) + "\n")

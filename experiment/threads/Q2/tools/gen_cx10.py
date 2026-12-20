#!/usr/bin/env python3
"""Set cx10 (cycle 14), e_big 10, build 43f9269, 40 runs, 8 at a time.
ns: no splitting of Omega (omega_norm_max=50000): 40Ca EM1.8/2.0 (B0; B1, B2, B4, B5 at 10, 8, 6), 16O EM1.8/2.0 at 6, 16O NNLOsat BF, 40Ca NNLOsat B1, B4.
default: 40Ca NNLOsat B1, B2, B4, B5 at 10, 8, 6 and B3, BF at 10 (partners of fr10).
Arguments are copied from existing runs; only emax, emax_imsrg, NAT options, omega_norm_max and names change. Writes args.txt, runsets/cx10.list and runs/Q2/full/cx10.sh."""
import os, re
R = "/pscratch/sd/h/heinzm/nat-study/runs/"; H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/cx10.list"
args = lambda s: open(R + s + "/args.txt").read().split()
runs = []
def add(st, name, a, es=None, ns=False, extra=()):
    assert not any(x.startswith("omega_norm_max") for x in a), name
    a = [x for x in a if not x.startswith(("intfile=", "flowfile=", "compute_obdm="))]
    if es: a = [f"emax_imsrg={es}" if x.startswith("emax_imsrg=") else x for x in a]
    a += list(extra) + (["omega_norm_max=50000"] if ns else []) + [f"intfile={name}", f"flowfile={name}.flow"]
    runs.append((es or 10, st, name, a))
E = "em1820_ca40"; N = "nnlosat_ca40"
add("ns10", E + "_B0_eb10_ns", args("Q1/d10/Ca40_EM1820_B0_ebig10_edens10"), ns=True)
for es in (10, 8, 6):
    for b in ("B1", "B4", "B2", "B5"):
        t = "_ed10" if b in ("B4", "B5") else ""
        add("ns10", f"{E}_{b}_eb10_es{es}_ns", args(f"Q2/s10/{E}_{b}_eb10{t}_es10"), es, True)
        # NNLOsat 40Ca: start from the frozen runs of fr10, remove NAT_frozen; hybrid adds the HF reference; B4, B5 read the HF-basis density
        base = [x for x in args(f"Q2/fr10/{N}_{'BF_eb10_ed10' if t else 'B3_eb10'}_es8") if x != "NAT_frozen=true"]
        h = ["use_HF_reference_in_NAT=true"] if b in ("B2", "B5") else []
        add("s10" if es == 10 else "p10n", f"{N}_{b}_eb10{t}_es{es}", base, es, False, h)
        if b in ("B1", "B4"): add("ns10s", f"{N}_{b}_eb10_es{es}_ns", base, es, True, h)
    add("ns10s", f"nnlosat_o16_BF_eb10_es{es}_ns", args("Q2/fr10/nnlosat_o16_BF_eb10_ed10_es8"), es, True)
for b in ("B1", "B4", "B2", "B5"):
    add("ns10", f"em1820_o16_{b}_eb10_es6_ns", args(f"Q2/s10/em1820_o16_{b}_eb10{'_ed10' if b in ('B4','B5') else ''}_es10"), 6, True)
add("s10", N + "_B3_eb10_es10", args(f"Q2/fr10/{N}_B3_eb10_es8"), 10)
add("s10", N + "_BF_eb10_ed10_es10", args(f"Q2/fr10/{N}_BF_eb10_ed10_es8"), 10)
runs.sort(key=lambda r: (-r[0], not r[2].endswith("_ns"), "ca40" not in r[2]))
assert len(runs) == len({r[2] + r[1] for r in runs}) == 40, len(runs)
for _, st, n, a in runs:
    os.makedirs(f"{R}Q2/{st}/{n}")          # fails if the run exists
    open(f"{R}Q2/{st}/{n}/args.txt", "w").write(" ".join(a) + "\n")
L = "\n".join(f"{st}/{n}" for _, st, n, _ in runs) + "\n"; open(H, "w").write(L)
s = open(R + "Q2/full/ns10s.sh").read(); i = s.index("<<'L'\n") + 6
open(R + "Q2/full/cx10.sh", "w").write(s[:i].replace("# 16 runs", "# 40 runs").replace("gen_full.py", "gen_cx10.py") + L + "L\n"); print(len(runs))

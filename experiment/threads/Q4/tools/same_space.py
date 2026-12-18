#!/usr/bin/env python3
"""Same-space comparison (sets same8, same12; 48Ca B2 12 -> 12 from ref12): B0, B1, B2, B3 at emax = emax_imsrg, no truncation.
Usage: same_space.py > data/same_space.md
E = "Core Energy", Rp2 = "Rp2_IMSRG", E_Nat, EHF from out.txt. Runs without rc 0 or values print "-".
B0: Q4 b0small/intb0 (baseline build), else Q1 b0e8sb (other build, compute_obdm; its energy only,
radius only if it has the Rp2 operator)."""
import math, os, re
R = "/pscratch/sd/h/heinzm/nat-study/runs/"
Q1 = {"em2020": "EM2020", "em2220": "EM2220", "nnlosat": "NNLOsat", "dn2lo394": "DN2LOGO394", "em1820": "EM1820"}
NUC = {"o16": "O16", "ca40": "Ca40", "ca48": "Ca48"}

def read(d):
    if not os.path.isfile(d + "/rc") or open(d + "/rc").read().strip() != "0":
        return None
    t = open(d + "/out.txt", errors="replace").read()
    def g(p):
        m = re.findall(p + r"\s*[=:]\s*(-?\d+\.\d+)", t)
        return float(m[-1]) if m else None
    return dict(E=g("Core Energy"), EHF=g("EHF"), Nat=g("E_Nat"), Rp2=g("Rp2_IMSRG"))

def b0(i, n, e):
    for s in ("b0small", "intb0", "ref12", "same12", "ca40hr"):
        r = read(f"{R}Q4/{s}/{i}_{n}_B0_e{e}")
        if r: return r, f"Q4/{s}"
    r = read(f"{R}Q1/b0e8sb/{NUC[n]}_{Q1[i]}_B0_ebig8_edens8_sb") if e == 8 else None
    return r, "Q1/b0e8sb" if r else "-"

def kev(a, b): return "-" if a is None or b is None else f"{1e3*(a-b):+.1f}"
def rp(r): return f"{math.sqrt(r['Rp2']):.4f}" if r and r["Rp2"] else "-"

print("| case | e | E(B0) | B1-B0 [keV] | B2-B0 | B3-B0 | B2-B1 | B3-B2 | E_ref(B1)-EHF | R_p B0/B1/B2/B3 [fm] | B0 from |")
print("|" + "---|" * 11)
for i, n, e in [("em1820", "o16", 6), ("em1820", "o16", 8), ("em1820", "ca40", 8), ("em1820", "ca48", 8),
                ("em2020", "o16", 8), ("em2220", "o16", 8), ("dn2lo394", "o16", 8), ("dn2lo394", "ca40", 8),
                ("nnlosat", "o16", 6), ("nnlosat", "o16", 8), ("nnlosat", "ca40", 8),
                ("em1820", "o16", 12), ("em1820", "ca40", 12), ("em1820", "ca48", 12),
                ("dn2lo394", "o16", 12), ("nnlosat", "o16", 12), ("nnlosat", "ca40", 12)]:
    z, src = b0(i, n, e)
    b = [next((r for s in ("same8", "same12", "same12h", "ref12") for r in [read(f"{R}Q4/{s}/{i}_{n}_{x}_eb{e}_es{e}")] if r), None)
         for x in ("B1", "B2", "B3")]
    E = [r["E"] if r else None for r in [z] + b]
    sh = kev(b[0]["Nat"], b[0]["EHF"]) if b[0] else "-"
    print(f"| {i} {n} | {e} | {'-' if E[0] is None else f'{E[0]:.6f}'} | {kev(E[1],E[0])} | {kev(E[2],E[0])} | {kev(E[3],E[0])} | "
          f"{kev(E[2],E[1])} | {kev(E[3],E[2])} | {sh} | {' / '.join(rp(r) for r in [z]+b)} | {src} |")

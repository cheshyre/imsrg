#!/usr/bin/env python3
"""Offsets O and truncation errors T with and without splitting of Omega, from Q2's raw outputs (read only).
Usage: unsplit.py > data/unsplit.md . E = last "Core Energy" of out.txt, rc must be 0. keV.
O(B) = E(B, eb -> eb) - E(B0, eb); T(B, e) = E(B, eb -> e) - E(B, eb -> eb), inside one scheme."""
import re, glob, os
R = "/pscratch/sd/h/heinzm/nat-study/runs/"
def args(d): return dict(t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t)
def E(d):
    if open(d + "/rc").read().strip() != "0": return None
    m = re.findall(r"Core Energy\s*[=:]\s*(\S+)", open(d + "/out.txt").read())
    return float(m[-1]) if m else None
def eta(d):
    f = glob.glob(d + "/*.flow_Rank0")
    return " ".join(open(f[0]).read().strip().splitlines()[-1].split()[8:10]) if f else ""
def first(ps):
    for p in ps:
        if os.path.isdir(R + p):
            e = E(R + p)
            if e is not None: return R + p, e
    return None, None
B0 = {("em1820_o16", 10): ["Q1/d10/O16_EM1820_B0_ebig10_edens10"], ("nnlosat_o16", 10): ["Q1/hard10gpu/O16_NNLOsat_B0_ebig10_edens10"],
      ("em1820_ca40", 10): ["Q1/d10/Ca40_EM1820_B0_ebig10_edens10"], ("em1820_ca48", 10): ["Q1/d10/Ca48_EM1820_B0_ebig10_edens10"],
      ("nnlosat_ca40", 10): ["Q4/ca40hr/nnlosat_ca40_B0_e10"], ("dn2logo394_ca40", 10): ["Q4/ca40hr/dn2lo394_ca40_B0_e10"]}
used = []
print("| case | e_big | scheme | O B1 | O B2 | O B3 | B1-B2 | T(6) B1 / B2 / B3 | T(8) B1 / B2 / B3 | T(10) B1 / B2 |\n|---|---|---|---|---|---|---|---|---|---|")
f = lambda x: "" if x is None else f"{1000*x:.1f}"
sub = lambda a, b: None if a is None or b is None else a - b
for c, eb in [("em1820_o16", 10), ("em1820_ca40", 10), ("em1820_ca48", 10), ("em1820_ca40", 12), ("nnlosat_o16", 10), ("nnlosat_ca40", 10), ("dn2logo394_ca40", 10)]:
    for sch in ("split", "unsplit"):
        def get(b, e):
            if sch == "unsplit":
                n = f"{c}_{b}_eb{eb}" + ("" if b == "B0" else f"_es{e}") + "_ns"
                ps = [f"Q2/{s}/{n}" for s in ("ns10", "ns10s", "ns12")]
            elif b == "B0": ps = B0.get((c, eb), [])+[f"Q4/ref12/{c}_B0_e12", f"Q4/ref12/{c}_B0_eb12_es12"]*(eb == 12)
            else: ps = [f"{s}/{c}_{b}_eb{eb}_es{e}" for s in ("Q2/s10", "Q2/fr10", "Q2/p10o", "Q2/p10h", "Q2/p10ca", "Q2/p10n", "Q2/p10f", "Q2/p10hca", "Q2/p12s", "Q4/same12", "Q4/same12h")]
            d, e_ = first(ps)
            if d: used.append((sch, c, eb, b, e, e_, args(d).get("omega_norm_max", "default 0.25"), args(d).get("hw"), args(d).get("e3max"), eta(d), d))
            return e_
        x = {(b, e): get(b, e) for b in ("B1", "B2", "B3") for e in (6, 8, 10, 12) if e <= eb}
        o = get("B0", eb)
        t = lambda b, e: f(sub(x.get((b, e)), x[b, eb])) if e < eb else ""
        print(f"| {c} | {eb} | {sch} | " + " | ".join(f(sub(x[b, eb], o)) for b in ("B1", "B2", "B3")) + f" | {f(sub(x['B1', eb], x['B2', eb]))} | "
              + " | ".join(" / ".join(t(b, e) or "-" for b in bs) for e, bs in ((6, ("B1", "B2", "B3")), (8, ("B1", "B2", "B3")), (10, ("B1", "B2")))) + " |")
print("\n## Runs read\n\n| scheme | case | e_big | basis | e_small | E [MeV] | omega_norm_max | hw | e3max | last eta1 eta2 | directory |\n|---|---|---|---|---|---|---|---|---|---|---|")
for u in used: print("| " + " | ".join(map(str, u)) + " |")

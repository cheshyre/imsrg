#!/usr/bin/env python3
"""Rerun lists for B4/B5 runs whose density misses A by more than 1e-8 (build e8c2cef exits with rc 0 there).
Usage: gen_fix.py. Reads runsets/{p8b,p10o,p10ca,p10h,p10hca}.runs and the density files.
Writes runsets/p8f.runs (e_big 8) and runsets/p10f.runs (e_big 10). Each list starts with control runs that
build e8c2cef can also do (p8b: em1820 16O B4, B5 8 -> 6; p10ca: em1820 40Ca B4 10 -> 6), same run names."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/"
CONTROL = {"em1820_o16_B4_eb8_es6", "em1820_o16_B5_eb8_es6", "em1820_ca40_B4_eb10_es6"}

def dev(path, cache={}):
    if path not in cache:
        t = 0.0
        for l in open(path):
            s = l.split()
            if l.startswith("#") or len(s) != 8: continue
            if s[0] == s[1]: t += (int(s[3]) + 1) * float(s[7])
        cache[path] = t - round(t)
    return cache[path]

out = {"p8f": [], "p10f": []}
for src in ("p8b", "p10o", "p10ca", "p10h", "p10hca"):
    lines = [l for l in open(H + src + ".runs") if l.strip() and not l.startswith("#")]
    bad = 0
    for l in lines:
        m = re.search(r"NAT_density_file=(\S+)", l)
        if not m: continue
        f = abs(dev(m.group(1))) > 1e-8
        bad += f
        name = l.split()[0]
        dst = out["p8f" if "_eb8_" in name else "p10f"]
        if name in CONTROL: dst.insert(0, l)
        elif f: dst.append(l)
    print(src, "runs", len(lines), "stopped by the 1e-8 guard:", bad)
for k, v in out.items():
    open(H + k + ".runs", "w").writelines(v); print(k, len(v), [l.split()[0] for l in v])

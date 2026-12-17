#!/usr/bin/env python3
"""Extract per-run numbers of a D2 run set into CSV. Usage: extract.py <set_dir> > out.csv"""
import os, re, sys, csv
base = sys.argv[1]
w = csv.writer(sys.stdout)
w.writerow(["run", "rc", "core_energy", "rp2_imsrg", "kept3", "total3", "tb_storage_elements", "flow_steps", "e0_last9", "wall_s", "maxrss_kb", "dir"])
for rid in sorted(os.listdir(base)):
    d = os.path.join(base, rid)
    if not os.path.isfile(os.path.join(d, "args.txt")):
        continue
    rd = lambda f: open(os.path.join(d, f), errors="replace").read() if os.path.isfile(os.path.join(d, f)) else ""
    out, tm = rd("out.txt"), rd("time.txt")
    rc = rd("rc").strip()
    ce = re.findall(r"Core Energy = (-?[\d.]+)", out)
    rp = re.findall(r"Rp2_IMSRG: (-?[\d.]+)", out)
    k3 = re.findall(r"number of 3-body states kept:\s+(\d+) out of (\d+)", out)
    st = re.findall(r"THREEBODY_STORAGE .*?elements=(\d+)", out)
    steps = re.findall(r"^\s*(\d+)\s+[\d.]+\s+-?\d", out, re.M)
    e0 = re.findall(r"^\s*\d+\s+[\d.]+\s+(-?\d+\.\d{9})\s", out, re.M)
    wall = re.findall(r"Elapsed \(wall clock\) time.*: (\S+)", tm)
    rss = re.findall(r"Maximum resident set size \(kbytes\): (\d+)", tm)
    def secs(s):
        p = [float(x) for x in s.split(":")]
        return round(sum(v * 60 ** i for i, v in enumerate(reversed(p))), 1)
    w.writerow([rid, rc, ce[-1] if ce else "", rp[-1] if rp else "", k3[-1][0] if k3 else "", k3[-1][1] if k3 else "",
                st[-1] if st else "", steps[-1] if steps else "", e0[-1] if e0 else "", secs(wall[0]) if wall else "", rss[0] if rss else "", d])

#!/usr/bin/env python3
"""compare_flow.py OUT.csv A:B ... : compare two runs (dirs below runs/) step by step in s and E0, and the radii and EHF lines."""
import csv, re, sys
R = "/pscratch/sd/h/heinzm/nat-study/runs/"
def rd(d):
    f, ehf, core, ops = [], None, None, []
    for l in open(R + d + "/out.txt", errors="replace"):
        m = re.match(r"\s+(\d+)\s+([\d.]+)\s+(-?\d+\.\d+)\s+-?\d+\.\d+", l)
        if m and core is None: f.append((m.group(1), m.group(2), m.group(3)))
        if l.startswith("EHF ="): ehf = l.split("=")[1].strip()
        if l.startswith("Core Energy"): core = l.split("=")[1].strip()
        elif core and re.search(r"R2|Rp2|Rn2", l) and not re.search(r"intfile|flowfile|writ", l, re.I): ops.append(l.strip())
    try: rc = open(R + d + "/rc").read().strip()
    except OSError: rc = "running"
    a = dict(x.split("=", 1) for x in open(R + d + "/args.txt").read().split() if "=" in x)
    return f, ehf, core, ops, rc, a
w = csv.writer(open(sys.argv[1], "w"))
w.writerow("run_a run_b rc_a rc_b steps_a steps_b common s_equal max_abs_dE0 E0_a E0_b core_a core_b ehf_a ehf_b ops_lines ops_equal arg_diff".split())
for p in sys.argv[2:]:
    a, b = p.split(":"); x, y = rd(a), rd(b); z = list(zip(x[0], y[0]))
    dif = [f"{k}:{x[5].get(k)}|{y[5].get(k)}" for k in sorted(set(x[5]) | set(y[5])) if x[5].get(k) != y[5].get(k) and k not in ("intfile", "flowfile")]
    row = [a, b, x[4], y[4], len(x[0]), len(y[0]), len(z), all(i[:2] == j[:2] for i, j in z), max(abs(float(i[2]) - float(j[2])) for i, j in z) if z else "",
           x[0][-1][2], y[0][-1][2], x[2], y[2], x[1], y[1], len(x[3]), x[3] == y[3], " ; ".join(dif)]
    w.writerow(row); print(*row, sep=" , "); print("   ops", x[3][:4], y[3][:4])

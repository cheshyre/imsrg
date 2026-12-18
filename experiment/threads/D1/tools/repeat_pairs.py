#!/usr/bin/env python3
"""repeat_pairs.py: find finished runs of all threads with an IMSRG space of emax >= 9 that were computed more than once
with equal physics arguments, and compare their flow tables step by step. Writes data/repeat_pairs.csv."""
import csv, glob, itertools, os, re, sys
R = "/pscratch/sd/h/heinzm/nat-study/runs/"
IGN = ("intfile", "flowfile", "scratch", "compute_obdm", "Operators", "write_omega", "NAT_write_density")
def flow(p):
    r, core, gpu, ehf = [], None, False, None
    for l in open(p, errors="replace"):
        m = re.match(r"\s+(\d+)\s+([\d.]+)\s+(-?\d+\.\d+)\s+-?\d+\.\d+", l)
        if m and core is None: r.append((m.group(2), float(m.group(3))))
        if l.startswith("Core Energy"): core = float(l.split("=")[1])
        if l.startswith("EHF ="): ehf = l.split("=")[1].strip()
        if "offload enabled" in l: gpu = True
        if "setup failed or case not supported" in l: gpu = False
    return r, core, gpu, ehf
def jobfile(d):
    b = os.path.dirname(d); t = ""
    for s in glob.glob(b + "/*.sh"):
        x = open(s, errors="replace").read()
        if os.path.basename(d) in x or "runs" in x: t += x
    return t
G = {}
for a in glob.glob(R + "*/*/*/args.txt"):
    d = os.path.dirname(a)
    if not os.path.exists(d + "/out.txt") or not os.path.exists(d + "/rc"): continue
    kv = dict(x.split("=", 1) for x in open(a).read().split() if "=" in x)
    e = int(kv.get("emax_imsrg", kv.get("emax", 0)))
    if e < 9: continue
    G.setdefault(tuple(sorted((k, v) for k, v in kv.items() if k not in IGN)), []).append((d, e))
w = csv.writer(open(sys.argv[1], "w"))
w.writerow("run_a run_b emax_space rc_a rc_b offload_a offload_b steps_a steps_b E0_a E0_b max_abs_dE0_common s_equal ehf_equal".split())
for k, v in sorted(G.items()):
    if len(v) < 2: continue
    F = {d: flow(d + "/out.txt") for d, _ in v}
    for (a, e), (b, _) in itertools.combinations(sorted(v), 2):
        x, y = F[a], F[b]
        z = list(zip(x[0], y[0]))
        row = [a[len(R):], b[len(R):], e, open(a + "/rc").read().strip(), open(b + "/rc").read().strip(), x[2], y[2], len(x[0]), len(y[0]),
               x[0][-1][1] if x[0] else "", y[0][-1][1] if y[0] else "", max([abs(p[1] - q[1]) for p, q in z]) if z else "",
               all(p[0] == q[0] for p, q in z), x[3] == y[3]]
        w.writerow(row); print(*row)

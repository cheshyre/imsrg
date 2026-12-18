#!/usr/bin/env python3
"""check_mset.py [run names]: pass/fail of the merged-build test set runs/D1/mset (criteria: PLAN.md, H8).
Known E0 where one exists; density read complete; recomputed occupations: trace, and size of the changes."""
import os, re, sys
M = "/pscratch/sd/h/heinzm/nat-study/runs/D1/mset/"
KNOWN = {"H_B1_e8_s6": -126.392345185, "D1_e8_s4": -121.742968581, "Y_B1_e10_s6": -126.417390051}
RUNS = ["H_B1_e8_s6", "D1_e8_s4", "D1r_e8_s4", "D1hr_e8_s4", "Y_B1_e10_s6", "P_B1_e10_s6", "T_B1_e10_s6", "S_nnlosat_B1_e8_s4"]
for r in sys.argv[1:] or RUNS:
    d = M + r
    if not os.path.exists(d + "/rc"):
        print(r, "NOT FINISHED"); continue
    rc = open(d + "/rc").read().strip()
    L = open(d + "/out.txt", errors="replace").read().splitlines()
    core = next((l for l in L if l.startswith("Core Energy")), None)
    flow = []
    for l in L:
        if l.startswith("Core Energy"): break
        m = re.match(r"\s+(\d+)\s+[\d.]+\s+(-?\d+\.\d+)\s+-?\d+\.\d+", l)
        if m: flow.append(float(m.group(2)))
    e0 = flow[-1] if flow else None
    ok = rc == "0" and core is not None and e0 is not None
    if r in KNOWN and e0 is not None: ok = ok and abs(e0 - KNOWN[r]) < 1e-6
    print(r, "PASS" if ok else "FAIL", "rc", rc, "steps", len(flow), "E0", e0, "known", KNOWN.get(r), "|", core)
    for l in L:
        if re.search(r"ReadDensityMatrix|OccNat3Cut_imsrg|too different|rror", l): print("    ", l.strip()[:200])
    print("     re-sort lines (_old ->):", sum("_old ->" in l for l in L))
    q = [l.split()[1:] for l in L if l.startswith("occ_nat_recompute")]
    if q:
        tr = {t: sum((int(x[2]) + 1) * float(x[5]) for x in q if x[3] == t) for t in ("-1", "1")}
        ch = [x for x in q if abs(float(x[4]) - float(x[5])) > 1e-9]
        print("     recompute: orbits %d, trace p %.9f n %.9f, changed %d" % (len(q), tr["-1"], tr["1"], len(ch)))
        for x in sorted(ch, key=lambda x: -abs(float(x[4]) - float(x[5])))[:8]: print("       ", *x)
        # the values carried into the truncated space must be |recomputed|
        new = {tuple(x[:4]): abs(float(x[5])) for x in q}
        c = [l.split()[1:] for l in L if re.match(r"occ_nat_imsrg\s", l)]
        if c: print("     occ_nat_imsrg vs |recomputed|: orbits %d, max difference %.1e" % (len(c), max(abs(float(x[5]) - new[tuple(x[:4])]) for x in c)))

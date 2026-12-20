#!/usr/bin/env python3
"""Cycle 17 card C: error of the n(1-n) three-body cut vs stored elements, (4,12) e_big 8 and (6,12) e_big 10."""
import os, re, csv, math
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"

def rc(d):
    try: return open(os.path.join(d, "rc")).read().strip()
    except IOError: return None
def core(d):
    e = None
    for l in open(os.path.join(d, "out.txt"), errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: e = float(m.group(1))
    return e
def storage(d):
    s = []
    for l in open(os.path.join(d, "out.txt"), errors="replace"):
        m = re.search(r"THREEBODY_STORAGE.*elements=(\d+)", l)
        if m: s.append(int(m.group(1)))
    return s

# uncut element counts from the counting tool output (cycle 11/12 csv), fallback source
nocut = {}
for f in ("cut_counts_cycle11.csv", "cut_counts_cycle12.csv"):
    for r in csv.DictReader(open(os.path.join(T, "data", f))):
        nocut[(r["run"], r["emax3b"], r["e3max"])] = int(r["elements_nocut"])

spaces = [("(4,12)", 8, "q3-cut1", "q3-l3p2-m", "x8", "t4", ["1e-6", "1e-7", "1e-8"], "4", "12"),
          ("(6,12)", 10, "q3-cut2", "q3-l3p5-m", "x10", "t6", ["1e-7", "1e-8"], "6", "12")]
rows = []
for sp, eb, cutset, unset, x, t, epss, em3, e3 in spaces:
    for eps in epss:
        for b in ("B1", "B2", "B4", "B5"):
            suf = "n7-O16-%s%s-e6-%s-E12" % (b, x, t)
            cd = os.path.join(R, cutset, "c%s-%s" % (eps, suf))
            ud = os.path.join(R, unset, suf)
            assert rc(cd) == "0" and rc(ud) == "0", (cd, ud)
            st = storage(cd); su = storage(ud)
            ecut, eun = core(cd), core(ud)
            if su: un = str(su[-1]); unsrc = "out.txt"
            else:
                un = "not found"; unsrc = ""
            nc = nocut.get((suf, em3, e3))
            rows.append(dict(space=sp, e_big=eb, basis=b, eps=eps, elements=st[-1],
                             elements_uncut=un, elements_uncut_from_counting_tool=nc if nc else "not found",
                             E_cut=ecut, E_uncut=eun, error=round(ecut - eun, 6), run_cut=cd, run_uncut=ud))
fields = list(rows[0].keys())
with open(os.path.join(T, "data", "cut_error_cycle17.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
print("rows", len(rows))

def interp(x, pts, log):
    pts = sorted(pts)
    xs = [p[0] for p in pts]
    if x < xs[0] or x > xs[-1]: return None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            if log:
                if y0 <= 0 or y1 <= 0: return None
                t = (math.log(x) - math.log(x0)) / (math.log(x1) - math.log(x0))
                return math.exp(math.log(y0) + t * (math.log(y1) - math.log(y0)))
            t = (x - x0) / (x1 - x0)
            return y0 + t * (y1 - y0)
    return None

out = []
for sp, eb, *_ in spaces:
    rs = [r for r in rows if r["space"] == sp]
    unc = nocut[("n7-O16-B1x8-e6-t4-E12", "4", "12")] if sp == "(4,12)" else None
    for dens, mp2 in (("B4", "B1"), ("B5", "B2")):
        P = {b: [(r["elements"], r["error"]) for r in rs if r["basis"] == b] for b in (dens, mp2)}
        for direction, tgt, ref in (("density point vs interpolated MP2 curve", dens, mp2),
                                    ("MP2 point vs interpolated density curve", mp2, dens)):
            refpts = list(P[ref])
            for r in [r for r in rs if r["basis"] == tgt]:
                n, e = r["elements"], r["error"]
                res = {}
                for method in ("loglog", "linear"):
                    pts = list(refpts)
                    unc_row = False
                    if method == "linear" and unc:
                        pts.append((unc, 0.0)); unc_row = True
                    v = interp(n, pts, method == "loglog")
                    # ratio always error(density basis)/error(MP2 basis)
                    if v is None: res[method] = (None, None, False)
                    else:
                        ratio = (e / v) if tgt == dens else (v / e)
                        # mark whether the uncut end was the bracketing segment
                        used_unc = unc_row and n > max(p[0] for p in refpts)
                        res[method] = (ratio, v, used_unc)
                rl, rn = res["loglog"][0], res["linear"][0]
                dis = (rl is not None and rn is not None and ((rl < 1) != (rn < 1)))
                for method in ("loglog", "linear"):
                    ratio, v, used = res[method]
                    out.append(dict(space=sp, pair="%s/%s" % (dens, mp2), direction=direction,
                                    target_basis=tgt, eps=r["eps"], elements=n, target_error=e,
                                    interpolated_error="" if v is None else round(v, 6), method=method,
                                    ratio_density_over_mp2="outside range" if ratio is None else round(ratio, 3),
                                    uses_uncut_end="yes" if used else "no",
                                    methods_disagree_on_better_basis="yes" if dis else "no"))
with open(os.path.join(T, "data", "cut_ratio_cycle17.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
for r in rows: print(r["space"], r["basis"], r["eps"], r["elements"], r["elements_uncut_from_counting_tool"], r["error"])
print()
for r in out: print(*r.values(), sep=" | ")

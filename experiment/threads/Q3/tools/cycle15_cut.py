#!/usr/bin/env python3
"""Cycle 15 card C: error of the n(1-n) three-body cut against stored elements."""
import os, re, glob, csv, math

R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"

def read_rc(d):
    try:
        return open(os.path.join(d, "rc")).read().strip()
    except IOError:
        return None

def core_energy(d):
    e = None
    try:
        for l in open(os.path.join(d, "out.txt"), errors="replace"):
            m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
            if m:
                e = float(m.group(1))
    except IOError:
        pass
    return e

def storage(d):
    out = []
    for l in open(os.path.join(d, "out.txt"), errors="replace"):
        m = re.search(r"THREEBODY_STORAGE.*elements=(\d+)", l)
        if m:
            out.append(int(m.group(1)))
    return out

def last_flow(d):
    f = glob.glob(os.path.join(d, "*flow_Rank0"))
    if not f:
        return None, None
    last = None
    for l in open(f[0]):
        p = l.split()
        if len(p) >= 3:
            try:
                last = (float(p[1]), float(p[2]))
            except ValueError:
                pass
    return last if last else (None, None)

def args_of(d):
    a = open(os.path.join(d, "args.txt")).read()
    g = lambda k: (re.search(r"(?:^|\s)%s=(\S+)" % k, a) or [None, None])[1]
    return dict(e_big=int(g("emax")), em3=int(g("emax_3body_imsrg")), e3=int(g("e3max_imsrg")), eps=g("threebody_cut_eps"))

def uncut_dir(name, ar):
    suffix = re.sub(r"^c(?:0|1e-\d+)-", "", name)  # n7-O16-<basis>-e6-tX-EY
    basis = re.match(r"n7-O16-(B\d+(?:x\d+)?)-", suffix).group(1)
    if name.startswith("c0-"):
        return os.path.join(R, "q3-l3p-s", suffix), basis
    if (ar["em3"], ar["e3"]) == (4, 12):
        return os.path.join(R, "q3-l3p2-m", suffix), basis
    if (ar["em3"], ar["e3"]) == (6, 12) and ar["e_big"] == 14:
        return os.path.join(R, "q3-n7t3-xl", suffix), basis
    if (ar["em3"], ar["e3"]) == (6, 12) and ar["e_big"] == 10:
        return os.path.join(R, "q3-l3p5-m", suffix), basis
    return None, basis

dirs = []
for s in ("q3-cut1", "q3-cut2"):
    dirs += sorted(glob.glob(os.path.join(R, s, "c*-n7-*")))
dirs.append(os.path.join(R, "q3-l4-xl6", "c1e-8-n7-O16-B2-e6-t6-E12"))

counts = {}
for r in csv.DictReader(open(os.path.join(T, "data", "cut_counts_cycle11.csv"))):
    counts[(r["run"], r["emax3b"], r["e3max"], r["eps"])] = int(r["elements"])

rows = []
for d in dirs:
    name = os.path.basename(d)
    if not os.path.isdir(d) or read_rc(d) != "0":
        continue
    ec = core_energy(d)
    if ec is None:
        continue
    ar = args_of(d)
    st = storage(d)
    note = []
    if len(set(st)) > 1:
        note.append("several storage lines %s" % st)
    elems = st[-1] if st else None
    ud, basis = uncut_dir(name, ar)
    eu = None
    if ud is None:
        note.append("no uncut partner")
    elif read_rc(ud) == "0" and core_energy(ud) is not None:
        eu = core_energy(ud)
    else:
        s, eu = last_flow(ud)
        if eu is not None:
            note.append("uncut partner unconverged, s=%s" % s)
        else:
            note.append("uncut partner missing")
    err = (ec - eu) if eu is not None else None
    if (ar["em3"], ar["e3"]) == (4, 12) and name.startswith("c1e"):
        key = (re.sub(r"^c1e-\d+-", "", name)[:-0 or None], str(ar["em3"]), str(ar["e3"]), "1e-%s" % ar["eps"].split("e-")[1])
        ref = counts.get(key)
        note.append("count match cut_counts_cycle11: %s" % ("yes" if ref == elems else "NO (%s)" % ref))
    eps = "0" if name.startswith("c0-") else ar["eps"]
    rows.append(dict(run=name, basis=basis, e_big=ar["e_big"], emax_3body_imsrg=ar["em3"], e3max_imsrg=ar["e3"], eps=eps,
                     elements=elems, E_cut=ec, E_uncut=eu, error=err, note="; ".join(note)))

fields = ["run", "basis", "e_big", "emax_3body_imsrg", "e3max_imsrg", "eps", "elements", "E_cut", "E_uncut", "error", "note"]
with open(os.path.join(T, "data", "cut_error_cycle15.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print("rows:", len(rows))
for r in rows:
    print(r["run"], r["elements"], r["E_cut"], r["E_uncut"], r["error"], r["note"])

print("\nControls (|diff| <= 1e-5):")
for r in rows:
    if r["eps"] == "0":
        print(r["run"], "diff=%.2e" % r["error"], "PASS" if abs(r["error"]) <= 1e-5 else "FAIL")

# step 4
def interp(x, xs, ys, log):
    if x < xs[0] or x > xs[-1]:
        return None
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / float(xs[i + 1] - xs[i]) if not log else \
                (math.log(x) - math.log(xs[i])) / (math.log(xs[i + 1]) - math.log(xs[i]))
            if log:
                a, b = math.log(abs(ys[i])), math.log(abs(ys[i + 1]))
                return math.exp(a + t * (b - a))
            return ys[i] + t * (ys[i + 1] - ys[i])
    return None

print("\nStep 4: (4,12), ratio |err density| / |err MP2| at equal elements")
for dens, mp2 in (("B4x8", "B1x8"), ("B5x8", "B2x8")):
    sel = lambda b: sorted([(r["elements"], r["error"]) for r in rows
                            if r["basis"] == b and r["e3max_imsrg"] == 12 and r["emax_3body_imsrg"] == 4 and r["eps"] != "0"])
    m, dd = sel(mp2), sel(dens)
    xs, ys = [p[0] for p in m], [p[1] for p in m]
    print(dens, "vs", mp2, "MP2 points", m)
    for n, e in dd:
        out = []
        for log in (True, False):
            v = interp(n, xs, ys, log)
            out.append("%s=%s" % ("log" if log else "lin", "n/a" if v is None else
                                  "%.3f (mp2 interp %.5f, sign%s)" % (abs(e) / abs(v), v, "same" if v * e > 0 else "diff")))
        print("  n=%d err=%.5f  %s" % (n, e, "  ".join(out)))

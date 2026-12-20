#!/usr/bin/env python3
"""Q5-5-A: NNLOsat, hw16, e_big 14: E (Core Energy), Rch, wall and node-hours of B1,B2,B3 (e_dens 14), B1d,B2d,B3d
(MP2 density e_dens 10), B4,B5h,B5f (IMSRG(2) density e_dens 10). Parser and Rch formula reused unchanged from
W/threads/Q2/.../tools/extract.py (Rch = sqrt(Rp2 + 0.7071 - 0.1155*N/Z + 0.033)).
Node-hours = share of node x wall; share = 1/4 (layout cpu-4x32 in every job script of these sets).
Writes data/gain_nnlosat.csv and data/gain_nnlosat.md."""
import csv, glob, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"
sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "gain_nnlosat")
SHARE = 0.25
bad = ("_hw", "_ord", "_gs")
dirs = sorted(glob.glob(W + "/runs/Q4/b45/nnlosat_*_eb14_es[68]"))
for sub in ("intnat", "b3h2", "hard10", "hard12", "ca40h"):
    dirs += sorted(glob.glob(W + "/runs/Q4/%s/nnlosat_*_B[123]_eb14_es*" % sub))
dirs = [d for d in dirs if not any(b in os.path.basename(d) for b in bad)]
rows = []
for d in dirs:
    nm = os.path.basename(d)
    m = re.match(r"nnlosat_(o16|ca40)_(B1d|B2d|B3d|B4|B5h|B5f|B1|B2|B3)(?:_d10)?_eb14_es(\d+)$", nm)
    if not m:
        rows.append(dict(run_dir=d, rc="unparsed-name")); continue
    r = q2.row(d)
    jl = d.split("/runs/Q4/")[1].split("/")[0]
    rows.append(dict(nucleus="O16" if m.group(1) == "o16" else "Ca40", basis=m.group(2), e_small=int(m.group(3)),
                     rc=r["rc"], E=r["E_imsrg2"], Rp2=r["Rp2"], Rch=r["Rch"], wall_s=r["wall_s"],
                     node_hours=("%.4f" % (SHARE * float(r["wall_s"]) / 3600)) if r["rc"] == "0" and r["wall_s"] else "",
                     set=jl, run_dir=d))
cols = ["nucleus", "basis", "e_small", "rc", "E", "Rp2", "Rch", "wall_s", "node_hours", "set", "run_dir"]
with open(OUT + ".csv", "w") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)

# args.txt comparison: per nucleus, tokens that differ between any two runs
def toks(d):
    return dict(t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t)
ALLOWED = {"basis", "emax_imsrg", "NAT_density_file", "NAT_density_basis", "NAT_density_transform",
           "NAT_density_emax", "intfile", "flowfile"}
argcmp = []
for nuc in ("o16", "ca40"):
    ds = [r["run_dir"] for r in rows if r.get("rc") == "0" and "nnlosat_%s_" % nuc in r["run_dir"]]
    if not ds: continue
    T = [toks(d) for d in ds]
    keys = set().union(*T)
    for k in sorted(keys):
        vals = {t.get(k) for t in T}
        if len(vals) > 1:
            argcmp.append((nuc, k, "allowed" if k in ALLOWED else "UNEXPECTED", len(vals)))

ok = [r for r in rows if r.get("rc") == "0"]
def get(nuc, b, es):
    return [r for r in ok if r["nucleus"] == nuc and r["basis"] == b and r["e_small"] == es]
def val(nuc, b, es):
    g = get(nuc, b, es)
    return g[0] if g else None
def diff(nuc, b1, e1, b2, e2):
    a, b = val(nuc, b1, e1), val(nuc, b2, e2)
    if not a or not b: return None
    return (float(a["E"]) - float(b["E"])) * 1000.0, (float(a["Rch"]) - float(b["Rch"])) * 1e4
def fmt(x):
    return "missing" if x is None else "%+.0f / %+.1f" % x
L = []
L.append("Derived from data/gain_nnlosat.csv by tools/gain_nnlosat.py (NNLOsat, hw 16, e_big 14). Each cell: dE in keV / dRch in 1e-4 fm (first minus second; negative dE = lower energy). Where two runs of one case exist, the first listed in the csv order (intnat, b3h2, hard10, hard12, ca40h) is used in the tables; both are listed below.\n")
def table(title, items, nucs=("O16", "Ca40")):
    L.append("\n### " + title + "\n")
    L.append("| Nucleus | " + " | ".join(i[0] for i in items) + " |")
    L.append("|---|" + "---|" * len(items))
    for n in nucs:
        L.append("| %s | " % n + " | ".join(fmt(diff(n, i[1], i[2], i[3], i[4])) for i in items) + " |")
table("(a) density at equal e_dens 10", [("%s-%s es%d" % (a, b, es), a, es, b, es) for a, b in (("B4", "B1d"), ("B5h", "B2d"), ("B5f", "B3d")) for es in (6, 8)])
table("(b) density space, e_dens 10 minus 14", [("%s-%s es%d" % (a, b, es), a, es, b, es) for a, b in (("B1d", "B1"), ("B2d", "B2"), ("B3d", "B3")) for es in (6, 8)])
table("(c) density as used in practice", [("%s-%s es%d" % (a, b, es), a, es, b, es) for a, b in (("B4", "B1"), ("B5h", "B2"), ("B5f", "B3")) for es in (6, 8)])
steps = []
for b in ("B1", "B2", "B3"):
    for a, c in ((8, 6), (10, 8), (12, 10)):
        steps.append(("%s es%d-es%d" % (b, a, c), b, a, b, c))
for b in ("B1d", "B2d", "B3d"):
    steps.append(("%s es8-es6" % b, b, 8, b, 6))
table("(d) steps in e_small (larger minus smaller)", steps)
L.append("\n### (e) cost, CPU node-hours per run (layout cpu-4x32, share 0.25; measured wall)\n")
L.append("| Nucleus | Basis | " + " | ".join("es%d" % e for e in (6, 8, 10, 12)) + " |")
L.append("|---|---|---|---|---|---|")
for n in ("O16", "Ca40"):
    for b in ("B1", "B2", "B3", "B1d", "B2d", "B3d", "B4", "B5h", "B5f"):
        c = []
        for e in (6, 8, 10, 12):
            g = get(n, b, e)
            c.append(" / ".join(r["node_hours"] for r in g) if g else "-")
        if any(x != "-" for x in c):
            L.append("| %s | %s | " % (n, b) + " | ".join(c) + " |")
dc = list(csv.DictReader(open(os.path.join(HERE, "..", "data", "density_costs.csv"))))
L.append("\nCost of the e_dens 10 IMSRG(2) density (B0 HF, NNLOsat, e_big 10; from data/density_costs.csv; GPU, not CPU; no CPU run of this density exists in the file):\n")
L.append("| Nucleus | set | layout | wall s | GPU node-hours |"); L.append("|---|---|---|---|---|")
for r in dc:
    if r["interaction"] == "NNLOsat" and r["e_dens"] == "10":
        L.append("| %s | %s | %s | %s | %.3f |" % (r["nucleus"], r["set"], r["layout"], r["wall_s"], float(r["node_hours"])))
L.append("\nThe cost of the MP2 density at e_dens 10 (runs/Q1/mp2e10h) is not in density_costs.csv: not tabulated here.\n")
L.append("\n### Runs of one case that exist twice (E keV, Rch 1e-4 fm, node-hours)\n")
seen = {}
for r in ok: seen.setdefault((r["nucleus"], r["basis"], r["e_small"]), []).append(r)
for k, v in sorted(seen.items()):
    if len(v) > 1:
        L.append("- %s %s es%d: " % k + "; ".join("%s E=%s Rch=%s nh=%s" % (x["set"], x["E"], x["Rch"], x["node_hours"]) for x in v))
L.append("\n### Missing or failed\n")
exp = [(n, b, e) for n in ("O16", "Ca40") for b in ("B1", "B2", "B3") for e in (6, 8, 10, 12)] + \
      [(n, b, e) for n in ("O16", "Ca40") for b in ("B1d", "B2d", "B3d", "B4", "B5h", "B5f") for e in (6, 8)]
miss = [x for x in exp if x not in seen]
L.append("- missing: " + (", ".join("%s %s es%d" % x for x in miss) if miss else "none"))
for r in rows:
    if r.get("rc") != "0": L.append("- rc %s: %s" % (r.get("rc"), r["run_dir"]))
L.append("\n### args.txt comparison (tokens differing between runs of one nucleus)\n")
for a in argcmp: L.append("- %s: %s (%s, %d values)" % a)
open(OUT + ".md", "w").write("\n".join(L) + "\n")
print(len(rows), "rows;", len(miss), "missing")

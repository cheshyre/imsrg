#!/usr/bin/env python3
"""Q5-4-B: energy and charge radius against density space, B4 (density file, e_dens) and B1 (pure MP2 density, e_dens = e_big).
Reads Core Energy / Rp2 from the run directories (Q2 extract.py parser; Rch = sqrt(Rp2+0.7071-0.1155 N/Z+0.033)).
B4 run directories are taken from the 'run' column of W/products/Q2/edens.md (names only; values are re-read).
Writes ../data/edens_series.csv and ../data/edens_series.md. Usage: edens_series.py"""
import csv, glob, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"
sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
NORM = {"dn2lo394": "dn2logo394"}
SKIP_ARGS = {"intfile", "flowfile", "emax", "emax_imsrg", "NAT_density_file", "NAT_density_basis", "basis", "A", "reference",
             "valence_space", "Operators"}

def args_of(d):
    return dict(t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t)

def build_of(d):
    """Build id from the first job script in the parent dir (or script in the run dir tree) that names the run."""
    p, n = os.path.dirname(d), os.path.basename(d)
    for s in sorted(glob.glob(p + "/*.sh")):
        txt = open(s).read()
        if re.search(r"(?<![\w])" + re.escape(n) + r"(?![\w])", txt):
            m = re.search(r"builds/([0-9a-f]{7})/", txt) or re.search(r"(nat-prep/cpu/builds/libsci-zen3)", txt)
            if m: return m.group(1)
    return ""

runs = []  # (basis, dir)
for line in open(W + "/products/Q2/edens.md"):
    c = [x.strip() for x in line.split("|")]
    if len(c) > 11 and c[3] == "B4":
        runs.append(("B4", W + "/runs/" + c[11]))
B1DIRS = [W + "/runs/Q2/" + x for x in "s8im p8b p8f p10ca p10f p10h p10hca p10o p12s".split()] + \
         [W + "/runs/Q4/" + x for x in "h1nat h4 same8 hard10 hard12 h1e12 ca40h intnat".split()]
seen = set()
for b in B1DIRS:
    for d in sorted(glob.glob(b + "/*_B1_eb*_es*")):
        nm = os.path.basename(d)
        if re.search(r"_hw\d+_|_stk|_ordmp2|_gs$", nm + "_") and not re.fullmatch(r".*_es\d+", nm): continue
        if "_hw" in nm: continue
        m = re.fullmatch(r"(\w+?)_(o16|ca40|ca48)_B1_eb(\d+)_es(\d+)", nm)
        if not m or int(m.group(3)) not in (8, 10, 12, 14) or int(m.group(4)) not in (6, 8): continue
        if not os.path.isfile(d + "/args.txt") or d in seen: continue
        seen.add(d); runs.append(("B1", d))
rows = []
for bas, d in runs:
    nm = os.path.basename(d)
    if not os.path.isfile(d + "/args.txt"):
        rows.append(dict(basis=bas, run_dir=d, rc="missing")); continue
    r = q2.row(d)
    m = re.fullmatch(r"(\w+?)_(o16|ca40|ca48)_(B\d)_(?:d(\d+)_)?eb(\d+)(?:_ed(\d+))?_es(\d+)", nm)
    inter = NORM.get(m.group(1), m.group(1)); e_big = int(m.group(5))
    e_dens = int(m.group(4) or m.group(6) or e_big) if bas == "B4" else e_big
    if bas == "B4" and not (m.group(4) or m.group(6)): e_dens = e_big
    a = args_of(d)
    rows.append(dict(basis=bas, interaction=inter, nucleus=r["nucleus"], e_small=int(m.group(7)), e_big=e_big, e_dens=e_dens,
                     rc=r["rc"], E=r["E_imsrg2"], Rch=r["Rch"], hw=a.get("hw", ""), build=build_of(d),
                     argsig=" ".join("%s=%s" % kv for kv in sorted(a.items()) if kv[0] not in SKIP_ARGS and not kv[0].startswith("NAT_")),
                     run_dir=d))
cols = ["basis", "interaction", "nucleus", "e_small", "e_big", "e_dens", "rc", "E", "Rch", "hw", "build", "argsig", "run_dir"]
with open(D + "/edens_series.csv", "w") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n", extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows")

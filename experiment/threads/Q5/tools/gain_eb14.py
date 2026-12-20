#!/usr/bin/env python3
"""Q5-3-A: tabulate e_big 14, EM1.8/2.0, hw16: E (Core Energy) and Rch for B1,B2,B3 (h1nat,h4,b3h2,ca48b3,nat12),
B4,B5h,B5f (b45), and B0 references (ref14, ref14c). Parsing and Rch formula are reused unchanged from
W/threads/Q2/lead/experiment/threads/Q2/tools/extract.py (Rch = sqrt(Rp2 + 0.7071 - 0.1155*N/Z + 0.033)).
Usage: gain_eb14.py   (writes data/gain_eb14.csv next to tools/)"""
import csv, glob, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"
sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "gain_eb14.csv")
dirs = sorted(glob.glob(W + "/runs/Q4/b45/em1820_*"))
for sub in ("h1nat", "h4", "b3h2", "ca48b3", "nat12"):
    dirs += sorted(d for d in glob.glob(W + "/runs/Q4/%s/em1820_*_B[123]_eb14_es*" % sub) if not d.endswith("_gs"))
refs = [W + "/runs/Q4/ref14/em1820_o16_B0_e14"] + [W + "/runs/Q4/ref14c/em1820_%s_B0_e14" % n for n in ("ca40", "ca48")]
ref = {}
for d in refs:
    if os.path.isfile(d + "/args.txt"):
        r = q2.row(d)
        if r["rc"] == "0":
            ref[r["nucleus"]] = r
cols = ["nucleus", "basis", "e_small", "rc", "E", "Rp2", "Rch", "dE_vs_B0_MeV", "dRch_vs_B0_fm", "wall_s",
        "entries_read", "skipped", "trace", "run_dir"]
rows = []
for d in refs + dirs:
    if not os.path.isfile(d + "/args.txt"):
        rows.append({"run_dir": d, "rc": "missing"}); continue
    r = q2.row(d)
    nm = os.path.basename(d)
    if "/b45/" in d:
        r["basis"] = re.search(r"_(B4|B5h|B5f)_", nm).group(1)
    row = {"nucleus": r["nucleus"], "basis": r["basis"], "e_small": r["e_small"], "rc": r["rc"], "E": r["E_imsrg2"],
           "Rp2": r["Rp2"], "Rch": r["Rch"], "wall_s": r["wall_s"], "run_dir": d,
           "entries_read": "", "skipped": "", "trace": "", "dE_vs_B0_MeV": "", "dRch_vs_B0_fm": ""}
    if "/b45/" in d:
        m = re.search(r"ReadDensityMatrix: read (\d+) entries .*skipped (\d+) not in", open(d + "/out.txt").read())
        t = re.search(r"ReadDensityMatrix: trace .*= (\S+)", open(d + "/out.txt").read())
        if m: row["entries_read"], row["skipped"] = m.groups()
        if t: row["trace"] = t.group(1)
    if r["rc"] == "0" and r["nucleus"] in ref and r["basis"] != "B0":
        row["dE_vs_B0_MeV"] = "%.6f" % (float(r["E_imsrg2"]) - float(ref[r["nucleus"]]["E_imsrg2"]))
        row["dRch_vs_B0_fm"] = "%.5f" % (float(r["Rch"]) - float(ref[r["nucleus"]]["Rch"]))
    rows.append(row)
with open(OUT, "w") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows ->", os.path.abspath(OUT))

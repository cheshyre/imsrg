#!/usr/bin/env python3
"""Q2 extractor. Usage: extract.py RUNDIR [RUNDIR ...] > out.csv
Parser copied from Q4's extract.py (tools/q4_extract_base.py, unchanged); this wrapper
takes run directories (with args.txt) and adds Q2 columns.
Rch = sqrt(Rp2 + 0.7071 - 0.1155*N/Z + 0.033) fm (Q4 convention, Q4 DECISIONS cycle 3).
E_HF = out "EHF"; E_imsrg2 = out "Core Energy" (Q4 parser).
e_big = emax; e_small = emax_imsrg for NAT runs (empty for B0). Rows with rc != 0: energies empty."""
import csv, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q4_extract_base as q4

COLS = ["run_dir", "interaction", "nucleus", "basis", "hw", "e_big", "e_small", "rc", "E_HF",
        "E_imsrg2", "Rp2", "Rn2", "Rch", "wall_s", "maxrss_gb"]
NZ = {"O16": (8, 8), "Ca40": (20, 20), "Ca48": (28, 20)}

def row(d):
    r = q4.parse_run(d, "")
    toks = os.path.basename(d).split("_")
    # Q1 names put the nucleus first (O16_EM1820_...); Q2 names the interaction first (em1820_o16_...)
    inter = toks[1] if re.fullmatch(r"(O|Ca|Ni|He)\d+", toks[0]) and len(toks) > 1 else toks[0]
    try:
        hw = re.search(r"(?:^|\s)hw=(\S+)", open(os.path.join(d, "args.txt")).read()).group(1)
    except (OSError, AttributeError):
        hw = ""
    # The Q4 parser knows no density files: B1/B2 with NAT_density_file are B4/B5 (IMSRG(2) density read in).
    if re.search(r"NAT_density_file=(?!none)\S", open(os.path.join(d, "args.txt")).read()):
        r["basis"] = {"B1": "B4", "B2": "B5"}.get(r["basis"], r["basis"])
    # rc 0 without a final energy is a failed run (early exit(0) in the code): report rc "0-noE".
    if r["rc"] == "0" and not r["E_IMSRG"]:
        r["rc"] = "0-noE"
    ok = r["rc"] == "0"
    out = {"run_dir": d, "interaction": inter, "hw": hw, "nucleus": r["nucleus"], "basis": r["basis"],
           "e_big": r["emax"], "e_small": r["emax_imsrg"], "rc": r["rc"],
           "wall_s": r["wall_s"], "maxrss_gb": r["max_rss_gb"],
           "E_HF": "", "E_imsrg2": "", "Rp2": "", "Rn2": "", "Rch": ""}
    if ok:
        out["E_HF"], out["E_imsrg2"], out["Rp2"], out["Rn2"] = r["EHF"], r["E_IMSRG"], r["Rp2"], r["Rn2"]
        if r["Rp2"] and r["nucleus"] in NZ:
            n, z = NZ[r["nucleus"]]
            out["Rch"] = "%.5f" % math.sqrt(float(r["Rp2"]) + 0.7071 - 0.1155 * n / z + 0.033)
    return out

def main(argv):
    w = csv.DictWriter(sys.stdout, COLS, lineterminator="\n")
    w.writeheader()
    for d in argv:
        d = d.rstrip("/")
        if os.path.isfile(os.path.join(d, "args.txt")):
            w.writerow(row(d))

if __name__ == "__main__":
    main(sys.argv[1:])

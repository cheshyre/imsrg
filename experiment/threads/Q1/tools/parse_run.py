#!/usr/bin/env python3
"""Parse one imsrg++ density run directory -> JSON (and optional CSV row).
Usage: parse_run.py RUNDIR [--stdout NAME] [--csv FILE]
Reads args.txt (or meta.txt 'args=' line), rc (or meta.txt 'exit='), stdout, *_OBDM.dat.
Tolerance for T1/T3: 1e-6.  tz2=-1 is protons, tz2=+1 neutrons (imsrg++ convention).
Occupations: per block (l,j2,tz2) eigenvalues (one per radial n), read from the
trailing '# l j2 tz2 occ...' lines of the OBDM file; Zsum/Nsum = sum (j2+1)*occ.
"""
import sys, os, re, json, glob, argparse, csv

TOL = 1e-6
EL = ("n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn "
      "Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr "
      "Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb").split()

def zn_from(args):
    d = dict(t.split("=", 1) for t in args.split() if "=" in t)
    A = int(d["A"]); ref = d.get("reference", "")
    m = re.match(r"([A-Za-z]+)(\d+)", ref)
    Z = EL.index(m.group(1)) if m and m.group(1) in EL else None
    return Z, (A - Z if Z is not None else None)

def read_args(rd, meta):
    p = os.path.join(rd, "args.txt")
    if os.path.exists(p): return open(p).read().strip()
    return meta.get("args", "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rundir"); ap.add_argument("--stdout"); ap.add_argument("--csv")
    a = ap.parse_args()
    rd = a.rundir.rstrip("/")
    meta = {}
    mp = os.path.join(rd, "meta.txt")
    if os.path.exists(mp):
        for l in open(mp):
            if "=" in l:
                k, v = l.rstrip("\n").split("=", 1); meta[k] = v
    rc = None
    if os.path.exists(os.path.join(rd, "rc")): rc = int(open(os.path.join(rd, "rc")).read().split()[0])
    elif "exit" in meta: rc = int(meta["exit"])
    so = a.stdout
    if not so:
        so = next((n for n in ("out.txt", "out.log") if os.path.exists(os.path.join(rd, n))), None)
    txt = open(os.path.join(rd, so)).read()
    args = read_args(rd, meta)
    Z, N = zn_from(args)
    f = lambda pat: (lambda m: float(m.group(1)) if m else None)(re.search(pat, txt))
    res = {"run": rd, "rc": rc, "stdout": so, "Z": Z, "N": N}
    res["EHF"] = f(r"EHF\s*=\s*(\S+)")
    ms = re.findall(r"Core Energy\s*=\s*(\S+)", txt)
    res["E_core"] = float(ms[-1]) if ms else None   # last = after IMSRG(2) flow
    res["n_core_energy_lines"] = len(ms)
    m = re.search(r"OBDM_trace_Z:\s*(\S+)\s+OBDM_trace_N:\s*(\S+)", txt)
    tz_, tn_ = (float(m.group(1)), float(m.group(2))) if m else (None, None)
    res["trace_Z"], res["trace_N"] = tz_, tn_
    res["dev_Z"] = tz_ - Z if (tz_ is not None and Z is not None) else None
    res["dev_N"] = tn_ - N if (tn_ is not None and N is not None) else None
    res["T1_pass"] = (res["dev_Z"] is not None and res["dev_N"] is not None
                      and abs(res["dev_Z"]) < TOL and abs(res["dev_N"]) < TOL)
    t3 = {}
    for mm in re.finditer(r"(\w+)_OBDM_trace:\s*(\S+)\s+\1_IMSRG:\s*(\S+)", txt):
        op, tr, im = mm.group(1), float(mm.group(2)), float(mm.group(3))
        t3[op] = {"IMSRG": im, "OBDM_trace": tr, "diff": im - tr, "pass": abs(im - tr) < TOL}
    res["T3"] = t3
    res["T3_pass"] = bool(t3) and all(v["pass"] for v in t3.values())
    # OBDM file
    fn = sorted(glob.glob(os.path.join(rd, "*_OBDM.dat")))
    res["obdm_file"] = fn[0] if fn else None
    occ = {}
    if fn:
        orb2blk, bad, nel, blk_of_line = {}, [], 0, set()
        for l in open(fn[0]):
            t = l.split()
            if not t: continue
            if t[0] == "#":
                if len(t) >= 5 and re.fullmatch(r"-?\d+", t[1]) and re.fullmatch(r"-?\d+", t[2]) and re.fullmatch(r"-?\d+", t[3]):
                    occ[(int(t[1]), int(t[2]), int(t[3]))] = [float(x) for x in t[4:]]
                continue
            i, j, ll, j2, tz2 = map(int, t[:5]); nel += 1
            b = (ll, j2, tz2); blk_of_line.add(b)
            for o in (i, j):
                if orb2blk.setdefault(o, b) != b: bad.append((o, b, orb2blk[o]))
        res["T2"] = {"pass": not bad and set(occ) == blk_of_line, "n_elements": nel,
                     "n_blocks": len(blk_of_line), "n_orbits": len(orb2blk),
                     "method": "each element line carries one (l,j2,tz2); each orbit index must map to exactly one block across all lines (i and j both), and element blocks must equal the blocks with occupation lines. Upper triangle only (i<=j) is stored."}
    else:
        res["T2"] = {"pass": False, "method": "no OBDM file"}
    blocks = [{"l": k[0], "j2": k[1], "tz2": k[2], "occ": v, "n_neg": sum(x < 0 for x in v),
               "min": min(v), "sum": sum(v)} for k, v in sorted(occ.items())]
    allv = [x for b in blocks for x in b["occ"]]
    res["blocks"] = blocks
    res["n_neg"] = sum(x < 0 for x in allv)
    res["min_occ"] = min(allv) if allv else None
    res["Zsum_occ"] = sum((b["j2"] + 1) * b["sum"] for b in blocks if b["tz2"] == -1)
    res["Nsum_occ"] = sum((b["j2"] + 1) * b["sum"] for b in blocks if b["tz2"] == 1)
    print(json.dumps(res, indent=1))
    if a.csv:
        new = not os.path.exists(a.csv)
        with open(a.csv, "a", newline="") as fh:
            w = csv.writer(fh)
            if new: w.writerow(["run", "rc", "EHF", "E_core", "dev_Z", "dev_N", "T1", "T2", "T3", "n_neg", "min_occ"])
            w.writerow([rd, rc, res["EHF"], res["E_core"], res["dev_Z"], res["dev_N"],
                        res["T1_pass"], res["T2"]["pass"], res["T3_pass"], res["n_neg"], res["min_occ"]])

main()

#!/usr/bin/env python3
"""Extract one CSV row per imsrg++ run from Q4 run-set directories.

Usage: extract.py SETDIR [SETDIR ...]  > out.csv
Each run subdirectory of a SETDIR is one run. Files read (prep dirs use the
names in brackets): args.txt [meta.txt, line "args="], rc [meta.txt "exit="],
out.txt [out.log], time.txt [time.log]. Missing files/values stay empty.

Columns and the source of each:
 set, run_id, run_dir     directory names
 nucleus                  args "reference=" (e.g. O16)
 basis                    args "basis=": HF -> B0; NAT -> B1; NAT with
                          NAT_frozen=true -> B3; NAT with
                          use_HF_reference_in_NAT=true -> B2
 emax, emax_imsrg         args "emax=", "emax_imsrg=" (emax_imsrg empty for HF)
 NAT_order                args "NAT_order=" (empty if absent)
 rc                       file rc (or meta.txt "exit=")
 EHF                      out line "EHF = <x>"
 E_ref                    out line "E_Nat = <x>" (NAT basis), else "Hbare 0b = <x>"
                          (zero-body energy of the normal-ordered H in the basis used)
 E_MP2                    last out line "EMP2 = <x>"
 E_IMSRG                  out line "Core Energy = <x>" (final IMSRG(3)-N7 energy)
 Rp2, Rn2, R2_p1, R2_n1   out lines "<Op>_IMSRG: <x>" (final value)
 converged, n_steps       flow table (rows "i s E0 ||H|| ..."): n_steps = last
                          index i; converged = 1 if "Core Energy" was printed and
                          |E0(last)-E0(previous)| < 1e-6 MeV, 0 if not, empty if no flow
 wall_s, max_rss_gb       time.txt "Elapsed (wall clock) time", "Maximum resident
                          set size (kbytes)"/1e6
 n_neg_occ                number of NAT orbitals with occNAT < 0 in the "NAT Single
                          particle energies" table (empty if no such table)
 max_removed_norm         max over out lines "HybridRemovedNorm: n l j2 tz2 removed=<x>"
                          of x (empty if no such line)
 max_removed_orbit        "n l j2 tz2" of that line
"""
import csv
import os
import re
import sys

COLS = ["set", "run_id", "run_dir", "nucleus", "basis", "emax", "emax_imsrg",
        "NAT_order", "rc", "EHF", "E_ref", "E_MP2", "E_IMSRG", "Rp2", "Rn2",
        "R2_p1", "R2_n1", "converged", "n_steps", "wall_s", "max_rss_gb",
        "n_neg_occ", "max_removed_norm", "max_removed_orbit"]
NUM = r"(-?\d+\.?\d*(?:[eE][-+]?\d+)?)"
# optional timestamp prefix (prep logs: "1797501314.18 EHF = ..."); production out.txt has none
TS = r"(?:\d{9,}\.\d+ )?"


def first(files, d):
    for f in files:
        p = os.path.join(d, f)
        if os.path.isfile(p):
            return p
    return None


def read(p):
    if not p or not os.path.isfile(p):
        return ""
    with open(p, errors="replace") as fh:
        return fh.read()


def kv(argstr):
    return dict(t.split("=", 1) for t in argstr.split() if "=" in t)


def parse_run(d, setname):
    r = {c: "" for c in COLS}
    r["set"] = setname
    r["run_id"] = os.path.basename(d)
    r["run_dir"] = d
    meta = read(os.path.join(d, "meta.txt")) if os.path.isfile(os.path.join(d, "meta.txt")) else ""
    argstr = read(os.path.join(d, "args.txt")).strip()
    if not argstr:
        m = re.search(r"^args=(.*)$", meta, re.M)
        argstr = m.group(1) if m else ""
    a = kv(argstr)
    r["nucleus"] = a.get("reference", "")
    b = a.get("basis", "")
    if b == "HF":
        r["basis"] = "B0"
    elif b == "NAT" and a.get("NAT_frozen", "").lower() == "true":
        r["basis"] = "B3"
    elif b == "NAT":
        r["basis"] = "B2" if a.get("use_HF_reference_in_NAT", "").lower() == "true" else "B1"
    r["emax"] = a.get("emax", "")
    r["emax_imsrg"] = a.get("emax_imsrg", "")
    r["NAT_order"] = a.get("NAT_order", "")
    rcp = os.path.join(d, "rc")
    if os.path.isfile(rcp):
        r["rc"] = read(rcp).strip()
    else:
        m = re.search(r"^exit=(\S+)", meta, re.M)
        if m:
            r["rc"] = m.group(1)
    out = read(first(["out.txt", "out.log"], d))
    def last(pat):
        ms = re.findall(pat, out, re.M)
        return ms[-1] if ms else ""
    r["EHF"] = last(r"^" + TS + r"EHF = " + NUM)
    r["E_ref"] = last(r"^" + TS + r"E_Nat = " + NUM) or last(r"^" + TS + r"Hbare 0b = " + NUM)
    r["E_MP2"] = last(r"^" + TS + r"EMP2 = " + NUM)
    r["E_IMSRG"] = last(r"^" + TS + r"Core Energy = " + NUM)
    for op in ("Rp2", "Rn2", "R2_p1", "R2_n1"):
        r[op] = last(r"^" + TS + r"" + op + r"_IMSRG: " + NUM)
    rows = re.findall(r"^(?:\d{9,}\.\d+)?\s+(\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+\d+\.\d+\s+", out, re.M)
    if rows:
        r["n_steps"] = rows[-1][0]
        if len(rows) > 1 and r["E_IMSRG"]:
            r["converged"] = "1" if abs(float(rows[-1][2]) - float(rows[-2][2])) < 1e-6 else "0"
        else:
            r["converged"] = "0"
    i = out.find("NAT Single particle energies")
    if i >= 0:
        n = 0
        seen = 0
        for line in out[i:].splitlines()[2:]:
            m = re.match(r"^(?:\d{9,}\.\d+)?\s+\d+:\s+\d+\s+\d+\s+\d+\s+-?\d+\s+" + NUM + r"\s+" + NUM + r"\s+" + NUM + r"\s+\|", line)
            if m:
                seen += 1
                n += float(m.group(3)) < 0
            elif seen:
                break
        r["n_neg_occ"] = str(n)
    hr = re.findall(r"^" + TS + r"HybridRemovedNorm:\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+removed=" + NUM, out, re.M)
    if hr:
        best = max(hr, key=lambda x: float(x[4]))
        r["max_removed_norm"] = best[4]
        r["max_removed_orbit"] = " ".join(best[:4])
    t = read(first(["time.txt", "time.log"], d))
    m = re.search(r"Elapsed \(wall clock\) time.*: ([\d:.]+)", t)
    if m:
        s = 0.0
        for x in m.group(1).split(":"):
            s = s * 60 + float(x)
        r["wall_s"] = "%.1f" % s
    m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", t)
    if m:
        r["max_rss_gb"] = "%.2f" % (int(m.group(1)) / 1e6)
    return r


def main(argv):
    w = csv.DictWriter(sys.stdout, COLS, lineterminator="\n")
    w.writeheader()
    for sd in argv:
        sd = sd.rstrip("/")
        for name in sorted(os.listdir(sd)):
            d = os.path.join(sd, name)
            if os.path.isdir(d) and first(["out.txt", "out.log"], d):
                w.writerow(parse_run(d, os.path.basename(sd)))


if __name__ == "__main__":
    main(sys.argv[1:])

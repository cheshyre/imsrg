#!/usr/bin/env python3
"""Offset and truncation error of each basis, from the raw run directories. Usage: trunc.py  (rerun after every finished job)
O(B) = E(B, e_big -> e_big) - E(B0, e_big)      offset: basis dependence of IMSRG(2) in one and the same space
T(B) = E(B, e_big -> e_small) - E(B, e_big -> e_big)      truncation error within the basis
Writes data/collected.csv (one row per run) and data/trunc.md (derived; default Omega splitting and, marked ns, without splitting).
Sets: Q2 runs below, Q4 same8, same12, same12h and the e_big 14 natural-orbital sets, B0 from Q1, Q2 and Q4.
A run counts only with rc 0 and a Core Energy line. Runs with a read density must show skipped 0 and trace = A (column dens_ok)."""
import csv, glob, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import extract
R = "/pscratch/sd/h/heinzm/nat-study/runs/"
SETS = ["Q2/" + s for s in "p8b p8f p10o p10ca p10h p10hca p10f p12s s8im s10 ns10 ns10s ns12 s12im p12n p10n r12 fr8 fr10 p14o p14ca p14c48 p14ho p14hca".split()] + \
       ["Q4/" + s for s in "same8 same12 same12h h1nat h4 intnat hard10 ca40h hard12 nat12 b45 ref12 ref14 intb0 ref14ca ref14c ref14h intref14 ca40hr ca40hr14".split()] + \
       ["Q1/" + s for s in "d8gpu hard8gpu_O16 hard8gpu_Ca40 hw8gpu d10 hard10gpu d12".split()]
NAME = {"dn2lo394": "dn2logo394"}
def arg(a, k):
    m = re.search(r"(?:^|\s)%s=(\S+)" % k, a); return m.group(1) if m else ""
def main():
    rows, seen = [], {}
    for s in SETS:
        for d in sorted(glob.glob(R + s + "/*/")):
            d = d.rstrip("/"); n = os.path.basename(d)
            if not os.path.isfile(d + "/rc") or not os.path.isfile(d + "/args.txt"): continue
            a = open(d + "/args.txt").read(); r = extract.row(d)
            if arg(a, "method") != "magnus" or "ordmp2" in n or arg(a, "NAT_order") not in ("", "occupation"): continue
            if arg(a, "3bme") == "none" or "IMSRG3=true" in a: continue
            if "gpuchk" in n.lower() or re.search(r"_B[123]d_", n): continue  # B1d..B3d: MP2 density of e 10
            i = r["interaction"].lower(); r["interaction"] = NAME.get(i, i)
            f = arg(a, "NAT_density_file")
            if f and f != "none":
                if arg(a, "NAT_frozen") == "true": r["basis"] = "BF"
                if "B3file" in n: r["basis"] = "B3file"
                m = re.search(r"_edens(\d+)", f); r["e_dens"] = arg(a, "NAT_density_emax") or (m.group(1) if m else r["e_big"])
                o = open(d + "/out.txt", errors="replace").read()
                t = re.search(r"trace sum_i rho_ii \(2j_i\+1\) = ([\d.]+)", o)
                r["dens_ok"] = int("skipped 0 " in o and bool(t) and abs(float(t.group(1)) - float(arg(a, "A"))) < 1e-5)
            else: r["e_dens"], r["dens_ok"] = "", ""
            r["ns"] = int(float(arg(a, "omega_norm_max") or 0) > 1000)
            if r["basis"] == "B0": r["e_small"] = r["e_big"]
            rows.append(r)
    cols = ["interaction", "nucleus", "hw", "basis", "e_big", "e_dens", "e_small", "ns", "dens_ok"] + [c for c in extract.COLS if c not in ("interaction", "nucleus", "hw", "basis", "e_big", "e_small")]
    with open(H + "/../data/collected.csv", "w") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    E = {}
    for r in rows:
        if r["rc"] != "0" or not r["E_imsrg2"] or r["dens_ok"] == 0: continue
        k = (r["interaction"], r["nucleus"], "%g" % float(r["hw"]), r["ns"], int(r["e_big"]), r["basis"], int(r["e_dens"] or 0), int(r["e_small"]))
        v = (float(r["E_imsrg2"]), float(r["Rch"]))
        if k in E and (abs(E[k][0] - v[0]) > 2e-6): print("CONFLICT", k, E[k], v, r["run_dir"])
        E.setdefault(k, v)
    out = ["# Offset O(B) and truncation error T(B) of each basis", "", __doc__.split("\n", 1)[1].split("Writes")[0].strip(), "",
           "| int | nuc | hw | scheme | basis | e_big | e_dens | e_small | E - E(B0, e_big) keV | O(B) keV | T(B) keV | dR to B0 fm | R trunc fm |", "|" + "---|" * 13]
    for k in sorted(E):
        i, n, hw, ns, eb, b, ed, es = k
        if b == "B0": continue
        b0, sm = E.get((i, n, hw, ns, eb, "B0", 0, eb)), E.get((i, n, hw, ns, eb, b, ed, eb))
        f = lambda x, q, m, s: "" if x is None else s % (m * (E[k][q] - x[q]))
        O = "" if b0 is None or sm is None else "%.1f" % (1e3 * (sm[0] - b0[0]))
        T = "" if es == eb else f(sm, 0, 1e3, "%.1f"); TR = "" if es == eb else f(sm, 1, 1, "%+.4f")
        out.append("| " + " | ".join(map(str, [i, n, hw, "ns" if ns else "def", b, eb, ed or "", es, f(b0, 0, 1e3, "%.1f"), O, T, f(b0, 1, 1, "%+.4f"), TR])) + " |")
    open(H + "/../data/trunc.md", "w").write("\n".join(out) + "\n")
    print(len(rows), "runs,", sum(r["rc"] == "0" for r in rows), "valid")
main()

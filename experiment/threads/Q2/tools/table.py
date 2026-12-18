#!/usr/bin/env python3
"""Q2 comparison table. Usage: table.py RUNS_CSV REF_CSV [OUT_CSV]
RUNS_CSV: output of tools/extract.py (B0/B1/B2/B4/B5 runs). REF_CSV: data/q4_reuse.csv (+ B0 rows).
E = E_imsrg2 (MeV), R = Rch (fm). Group = (interaction, nucleus, hw, e_big, e_small). B0 reference key = (INTERACTION upper-case, nucleus, hw, e_big); blank hw in REF_CSV = 16.
Reference (a): B0 row with rc=0 and the largest e_big for that (interaction, nucleus) in RUNS+REF.
Reference (b): B0 row at e_big == group e_big (RUNS first, then REF).
Ratios |d(Bx)|/|d(By)| for x in B4,B5 and y in B1,B2, for dE and dR, vs each reference.
Verdict: gain <=0.7; none 0.9..1.1; worse >1.1; between otherwise.
Writes CSV (default table_out.csv in cwd) and Markdown to stdout."""
import csv, sys
from collections import defaultdict

BASES = ["B1", "B2", "B4", "B5"]
PAIRS = [("B4", "B1"), ("B5", "B1"), ("B4", "B2"), ("B5", "B2")]

def load(p):
    return list(csv.DictReader(open(p)))

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def hwk(r):
    """hw key: float-normalised; blank hw (q4_reuse.csv has no hw column; Q4 references are hw 16, assumed) -> 16."""
    v = num(r.get("hw"))
    return "16" if v is None else ("%g" % v)

def ikey(r):
    return r["interaction"].upper()

def verdict(r):
    if r is None: return ""
    if r <= 0.7: return "gain"
    if 0.9 <= r <= 1.1: return "none"
    if r > 1.1: return "worse"
    return "between"

def fmt(x, n=4):
    return "" if x is None else ("%.*f" % (n, x))

def main(a):
    runs, refs = load(a[0]), load(a[1])
    out_csv = a[2] if len(a) > 2 else "table_out.csv"
    allrows = [r for r in runs + refs if r["rc"] == "0" and num(r["E_imsrg2"]) is not None]
    b0 = defaultdict(dict)  # (INT,nuc,hw) -> e_big -> row ; RUNS take precedence
    for r in refs + runs:
        if r["basis"] == "B0" and r in allrows:
            b0[(ikey(r), r["nucleus"], hwk(r))][int(r["e_big"])] = r
    groups = defaultdict(dict)
    for r in runs:
        if r["basis"] in BASES and r["e_small"] != "":
            groups[(r["interaction"], r["nucleus"], hwk(r), int(r["e_big"]), int(r["e_small"]))][r["basis"]] = r
    cols = ["interaction", "nucleus", "hw", "e_big", "e_small"] + \
           [f"{b}_{q}" for b in BASES for q in ("E", "Rch")]
    for ref in ("a", "b"):
        cols += [f"ref{ref}_e", f"ref{ref}_E", f"ref{ref}_Rch"]
        cols += [f"ref{ref}_dE_{b}" for b in BASES] + [f"ref{ref}_dR_{b}" for b in BASES]
        for x, y in PAIRS:
            for q in ("dE", "dR"):
                cols += [f"ref{ref}_{q}_{x}/{y}", f"ref{ref}_{q}_{x}/{y}_verdict"]
    rows = []
    for key in sorted(groups):
        inter, nuc, hw, eb, es = key
        g = groups[key]
        row = dict(zip(cols[:5], map(str, key)))
        val = {}
        for b in BASES:
            E = num(g[b]["E_imsrg2"]) if b in g and g[b]["rc"] == "0" else None
            R = num(g[b]["Rch"]) if b in g and g[b]["rc"] == "0" else None
            val[b] = (E, R)
            row[f"{b}_E"], row[f"{b}_Rch"] = fmt(E, 6), fmt(R, 5)
        cands = b0.get((inter.upper(), nuc, hw), {})
        refa = cands[max(cands)] if cands else None
        refb = cands.get(eb)
        for tag, rr in (("a", refa), ("b", refb)):
            if rr is None:
                continue
            rE, rR = num(rr["E_imsrg2"]), num(rr["Rch"])
            row[f"ref{tag}_e"], row[f"ref{tag}_E"], row[f"ref{tag}_Rch"] = rr["e_big"], fmt(rE, 6), fmt(rR, 5)
            d = {}
            for b in BASES:
                E, R = val[b]
                dE = None if E is None else E - rE
                dR = None if R is None else R - rR
                d[b] = (dE, dR)
                row[f"ref{tag}_dE_{b}"], row[f"ref{tag}_dR_{b}"] = fmt(dE, 4), fmt(dR, 5)
            for x, y in PAIRS:
                for qi, q in enumerate(("dE", "dR")):
                    nx, ny = d[x][qi], d[y][qi]
                    r = None if nx is None or ny is None or ny == 0 else abs(nx) / abs(ny)
                    row[f"ref{tag}_{q}_{x}/{y}"] = fmt(r, 3)
                    row[f"ref{tag}_{q}_{x}/{y}_verdict"] = verdict(r)
        rows.append(row)
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    # Markdown
    for tag, name in (("a", "large-space B0 (max e_big)"), ("b", "B0 at e_big of group")):
        print(f"\n### Reference ({tag}): {name}\n")
        hdr = ["int", "nuc", "hw", "eb", "es", "refe"] + [f"dE {b}" for b in BASES] + [f"dR {b}" for b in BASES] + \
              [f"dE {x}/{y}" for x, y in PAIRS] + [f"dR {x}/{y}" for x, y in PAIRS]
        print("| " + " | ".join(hdr) + " |")
        print("|" + "---|" * len(hdr))
        for r in rows:
            if not r.get(f"ref{tag}_e"):
                continue
            c = [r["interaction"], r["nucleus"], r["hw"], r["e_big"], r["e_small"], r[f"ref{tag}_e"]]
            c += [r[f"ref{tag}_dE_{b}"] for b in BASES] + [r[f"ref{tag}_dR_{b}"] for b in BASES]
            for q in ("dE", "dR"):
                for x, y in PAIRS:
                    v = r[f"ref{tag}_{q}_{x}/{y}"]
                    c.append((v + " " + r[f"ref{tag}_{q}_{x}/{y}_verdict"]).strip())
            print("| " + " | ".join(c) + " |")
    print(f"\nCSV: {out_csv}")

if __name__ == "__main__":
    main(sys.argv[1:])

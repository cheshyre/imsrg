#!/usr/bin/env python3
"""Turn level1.csv into the H1, H3, H4, H5 markdown tables (stdlib only).
Usage: tables.py level1.csv > tables.md
E = E_IMSRG (MeV). Radii in fm. Rows with empty rc (in progress) are skipped;
rows with rc != 0 are listed as failed."""
import csv, math, re, sys

NZ = {"O16": (8, 8), "Ca40": (20, 20), "Ca48": (20, 28)}  # (Z, N)
ID = re.compile(r"^(?P<pre>[a-z0-9]+?)(?:hw(?P<hw>\d+))?_(?P<nuc>[a-z0-9]+)_(?P<b>B[0123])_"
                r"(?:e(?P<e>\d+)|eb(?P<eb>\d+)_es(?P<es>\d+)(?:_ord(?P<ord>\w+?))?(?P<gs>_gs|_stk)?)$")

def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def load(path):
    runs, failed, skipped, bad = [], [], [], []
    for r in csv.DictReader(open(path)):
        rid = r["run_id"]
        if r["rc"].strip() == "":
            skipped.append(rid); continue
        if r["rc"].strip() != "0":
            failed.append((rid, r["rc"])); continue
        m = ID.match(rid)
        E, rp2, rn2 = f(r["E_IMSRG"]), f(r["Rp2"]), f(r["Rn2"])
        if not m or r["nucleus"] not in NZ or None in (E, rp2, rn2) or rp2 <= 0 or rn2 <= 0:
            bad.append(rid); continue
        N, Z = NZ[r["nucleus"]][1], NZ[r["nucleus"]][0]
        N, Z = NZ[r["nucleus"]][1], NZ[r["nucleus"]][0]
        d = dict(id=rid, int=m["pre"], hw=int(m["hw"] or 16), nuc=r["nucleus"], b=m["b"],
                 e=int(m["e"]) if m["e"] else None, eb=int(m["eb"]) if m["eb"] else None,
                 es=int(m["es"]) if m["es"] else None, ord=m["ord"] or "occupation", gs=bool(m["gs"]),
                 E=E, EHF=f(r["EHF"]), Eref=f(r["E_ref"]),
                 conv=r["converged"].strip(),
                 rn=f(r.get("max_removed_norm")), ro=r.get("max_removed_orbit", ""))
        d["Rp"] = math.sqrt(rp2); d["Rn"] = math.sqrt(rn2)
        d["Rch"] = math.sqrt(rp2 + 0.7071 + (N / Z) * (-0.1155) + 0.033)
        d["skin"] = d["Rn"] - d["Rp"]
        runs.append(d)
    return runs, failed, skipped, bad

def fm(x, n=3):
    return "-" if x is None else f"{x:.{n}f}"
def sub(a, b, scale=1.0):
    return None if a is None or b is None else (a - b) * scale

def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out) + "\n"

def ids(*ds):
    return ", ".join(d["id"] for d in ds if d) or "-"

def main():
    runs, failed, skipped, bad = load(sys.argv[1])
    def get(**k):
        for d in runs:
            if not d["gs"] and all(d[a] == v for a, v in k.items()):
                return d
        return None
    print("# Q4 level-1 tables\n")
    print("E = E_IMSRG (MeV, measured); R_ch = sqrt(Rp2 + 0.7071 + (N/Z)(-0.1155) + 0.033) (derived); "
          "R_skin = R_n - R_p (derived). Only rows with rc = 0. Missing = '-'.\n")

    # H1
    print("## H1: emax convergence (E in MeV, R_ch in fm; error vs largest finished B0 emax)\n")
    rows = []
    keys = sorted({(d["int"], d["hw"], d["nuc"]) for d in runs})
    for (i, hw, nuc) in keys:
        b0 = [d for d in runs if (d["int"], d["hw"], d["nuc"], d["b"]) == (i, hw, nuc, "B0") and d["e"]]
        ref = max(b0, key=lambda d: d["e"]) if b0 else None
        cases = [("B0", dict(b="B0", e=e), f"B0 e{e}") for e in (6, 8, 10, 12, 14)]
        cases += [(b, dict(b=b, eb=14, es=es), f"{b} eb14 es{es}") for b in (("B1", "B2", "B3") if any(d["b"] == "B3" for d in runs) else ("B1", "B2")) for es in (6, 8, 10, 12)]
        for _, k, lab in cases:
            d = get(int=i, hw=hw, nuc=nuc, ord="occupation", **k)
            if d is None:
                rows.append([i, str(hw), nuc, lab, "-", "-", "-", "-", "-"]); continue
            rows.append([i, str(hw), nuc, lab, fm(d["E"], 3), fm(d["Rch"]),
                         fm(sub(d["E"], ref["E"], 1000), 1) if ref else "-",
                         f"e{ref['e']}" if ref else "-", d["id"]])
    print(table(["interaction", "hw", "nucleus", "case", "E", "R_ch", "E - E(ref) [keV]", "ref = B0", "run id"], rows))

    # H3
    print("## H3: basis differences at es10 and E_ref - EHF (keV)\n")
    rows = []
    for (i, hw, nuc) in keys:
        b0 = get(int=i, hw=hw, nuc=nuc, b="B0", e=10)
        b1 = get(int=i, hw=hw, nuc=nuc, b="B1", eb=14, es=10, ord="occupation")
        b2 = get(int=i, hw=hw, nuc=nuc, b="B2", eb=14, es=10, ord="occupation")
        if not (b1 or b2):
            continue
        rows.append([i, str(hw), nuc, fm(sub(b1 and b1["E"], b0 and b0["E"], 1000), 1),
                     fm(sub(b2 and b2["E"], b0 and b0["E"], 1000), 1),
                     fm(sub(b2 and b2["E"], b1 and b1["E"], 1000), 1), ids(b0, b1, b2)])
    print(table(["interaction", "hw", "nucleus", "E(B1)-E(B0 e10)", "E(B2)-E(B0 e10)", "E(B2)-E(B1)", "run ids"], rows))
    rows = []
    for d in sorted((d for d in runs if d["b"] in ("B1", "B2")),
                    key=lambda d: (d["int"], d["hw"], d["nuc"], d["b"], d["eb"], d["es"], d["ord"])):
        rows.append([d["int"], str(d["hw"]), d["nuc"], d["b"], str(d["eb"]), str(d["es"]), d["ord"],
                     fm(sub(d["Eref"], d["EHF"], 1000), 1), d["id"]])
    print(table(["interaction", "hw", "nucleus", "basis", "e_big", "e_small", "ordering", "E_ref - EHF [keV]", "run id"], rows))

    # H4
    print("## H4: 48Ca B2 grid (E MeV, R_ch fm, R_skin fm) with e_big 14 -> 16 and e_small 10 -> 12 changes\n")
    rows = []
    for eb in (12, 14, 16):
        for es in (6, 8, 10, 12):
            d = get(int="em1820", hw=16, nuc="Ca48", b="B2", eb=eb, es=es, ord="occupation")
            rows.append([str(eb), str(es)] + ([fm(d["E"], 3), fm(d["Rch"], 4), fm(d["skin"], 4), d["id"]] if d else ["-"] * 3 + ["-"]))
    print(table(["e_big", "e_small", "E", "R_ch", "R_skin", "run id"], rows))
    rows = []
    def delta(lab, a, b, tol=(0.5, 0.002, 0.0015)):
        if not (a and b):
            rows.append([lab, "-", "-", "-", "-", "-", "-", ids(a, b)]); return
        dE, dR, dS = sub(b["E"], a["E"]), sub(b["Rch"], a["Rch"]), sub(b["skin"], a["skin"])
        ok = lambda v, t: "yes" if abs(v) <= t else "no"
        rows.append([lab, fm(dE * 1000, 1), fm(dR, 4), fm(dS, 4),
                     ok(dE, tol[0]), ok(dR, tol[1]), ok(dS, tol[2]), ids(a, b)])
    for es in (6, 8, 10, 12):
        delta(f"e_big 14->16 at es{es}", get(int="em1820", hw=16, nuc="Ca48", b="B2", eb=14, es=es, ord="occupation"),
              get(int="em1820", hw=16, nuc="Ca48", b="B2", eb=16, es=es, ord="occupation"))
    for eb in (12, 14, 16):
        delta(f"e_small 10->12 at eb{eb}", get(int="em1820", hw=16, nuc="Ca48", b="B2", eb=eb, es=10, ord="occupation"),
              get(int="em1820", hw=16, nuc="Ca48", b="B2", eb=eb, es=12, ord="occupation"))
    print(table(["change", "dE [keV]", "dR_ch [fm]", "dR_skin [fm]", "|dE|<=500 keV", "|dR_ch|<=0.002", "|dR_skin|<=0.0015", "run ids"], rows))

    # H5
    print("## H5: NAT orderings (eb14), differences to occupation\n")
    rows = []
    for i, nuc in (("em1820", "O16"), ("em1820", "Ca40"), ("em1820", "Ca48"), ("dn2lo394", "O16"), ("nnlosat", "O16")):
        for b in ("B1", "B2"):
            for es in (6, 8, 10, 12):
                alt = [get(int=i, hw=16, nuc=nuc, b=b, eb=14, es=es, ord=od) for od in ("energy", "mp2", "occsgn")]
                o = get(int=i, hw=16, nuc=nuc, b=b, eb=14, es=es, ord="occupation")
                if not (o and any(alt)):
                    continue
                cells = [i, nuc, b, str(es), fm(o["E"], 3), fm(o["Rch"], 4)]
                for d in alt:
                    cells += [fm(sub(d and d["E"], o["E"], 1000), 1), fm(sub(d and d["Rch"], o["Rch"]), 4)]
                rows.append(cells + [ids(o, *alt)])
    print(table(["interaction", "nucleus", "basis", "es", "E occ", "R_ch occ", "dE energy [keV]", "dR_ch energy [fm]",
                 "dE mp2 [keV]", "dR_ch mp2 [fm]", "dE signed occ [keV]", "dR_ch signed occ [fm]", "run ids"], rows))

    print("## H2: removed norm (max over HybridRemovedNorm lines)\n")
    rows = [[d["id"], "%.4e" % d["rn"], d["ro"]] for d in runs if d["rn"] is not None]
    print(table(["run id", "max_removed_norm", "max_removed_orbit (n l j2 tz2)"], rows))

    print("## Stack check: repeats with OMP_STACKSIZE=1G (_stk) minus the finished run without it\n")
    rows = []
    for d in runs:
        o = next((x for x in runs if x["id"] + "_stk" == d["id"]), None)
        if o:
            rows.append([d["id"], "%.3f" % (1e6 * (d["E"] - o["E"])), "%.2e" % (d["Rp"] - o["Rp"]), "%.2e" % (d["Rn"] - o["Rn"])])
    print(table(["run id", "dE [eV]", "dR_p [fm]", "dR_n [fm]"], rows))

    print("## Excluded rows\n")
    print("Failed (rc != 0): " + (", ".join(f"{a} (rc {b})" for a, b in failed) or "none") + "\n")
    print("In progress (rc empty, skipped): " + (", ".join(skipped) or "none") + "\n")
    print("Unparsable (rc 0): " + (", ".join(bad) or "none") + "\n")
    nc = [d["id"] for d in runs if d["conv"] != "1"]
    print("rc 0 but converged != 1: " + (", ".join(nc) or "none") + "\n")

main()

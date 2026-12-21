#!/usr/bin/env python3
"""Sets trunc and comp (e_big 14) with their partners: E, Rch per run, gates checked.
Accepts only rc 0 + Core Energy + (density readers) entries read > 0, skipped 0, trace = A within 1e-5.
args.txt is compared with the MP2 partner B1/B2/B3 of the same e_small; only density/file-name tokens may differ.
Writes ../data/trunc_comp.csv and ../data/trunc_comp.md. Rerun when comp grows."""
import csv, os, re, sys
W = "/pscratch/sd/h/heinzm/nat-study"
sys.path.insert(0, W + "/threads/Q2/lead/experiment/threads/Q2/tools")
import extract as q2
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
R4, R2, R5 = W + "/runs/Q4/", W + "/runs/Q2/", W + "/runs/Q5/"
AA = {"o16": 16, "ca40": 40, "ca48": 48}
OWN = {"intfile", "flowfile", "NAT_density_file", "NAT_density_transform", "NAT_density_emax", "NAT_density_basis"}
P14 = {"o16": "p14o", "ca40": "p14ca", "ca48": "p14c48"}

def cands(v, n, es, ed, it):
    s = f"{it}_{n}"
    if v in ("B1", "B2", "B3"):
        return [f"{R4}{x}/{s}_{v}_eb14_es{es}" for x in ("h1nat", "h4", "intnat", "b3h2", "hard10", "ca40h")] + [f"{R5}comp/{s}_{v}_eb14_es{es}"]
    if v in ("B4", "B5h", "B5f"):
        c = [f"{R4}b45/{s}_{v}_d{ed}_eb14_es{es}"]
        if v != "B5f":
            b = v[:2]
            c += [f"{R2}{x}/{s}_{b}_eb14_ed{ed}_es{es}" for x in (P14[n], "p14ho", "p14hca")]
            if v == "B4" and es <= ed:  # e_small <= e_dens: independent of e_big (F-Q2-008)
                c += [f"{R2}{x}/{s}_B4_eb{ed}_es{es}" for x in ("p8f", "p8b", "p10f", "p10ca", "p10h", "p10o")] + ([f"{R2}s8im/{s}_B4_eb8_ed8_es8"] if (es, ed) == (8, 8) else [])
        return c
    if v in ("T4", "T5", "T5f"):  # trunc (EM1.8/2.0) and trunch (NNLOsat)
        b = {"T4": "B4", "T5": "B5h", "T5f": "B5f"}[v]
        return [f"{R5}trunc/{s}_{v.replace('T', 'B')}_eb14_tb{ed}_es{es}", f"{R5}trunch/{s}_{b}_eb14_tb{ed}_es{es}", f"{R5}tb10/{s}_{b}_eb14_tb{ed}_es{es}"]
    return [f"{R5}comp/{s}_{v}_eb14_ed{ed}_es{es}"]

def toks(d): return {k: v for k, v in (t.split("=", 1) for t in open(d + "/args.txt").read().split() if "=" in t) if k not in OWN}

rows, val, bad = [], {}, []
def load(v, n, es, ed, it):
    for d in cands(v, n, es, ed, it):
        if not os.path.exists(d + "/rc"): continue
        r = q2.row(d)
        if r["rc"] != "0": bad.append((d, r["rc"])); continue
        t = open(d + "/out.txt", errors="replace").read()
        gate = "no density file"
        if "NAT_density_file" in open(d + "/args.txt").read():
            m = re.search(r"read (\d+) entries.*skipped (\d+)", t); tr = re.search(r"trace sum.*= (\S+)", t)
            if not m or int(m[1]) == 0 or int(m[2]) or abs(float(tr[1]) - AA[n]) > 1e-5: bad.append((d, "density gate")); continue
            gate = f"{m[1]} read, trace {tr[1]}"
        k = (it, n, v, ed, es)
        val[k] = (float(r["E_imsrg2"]), float(r["Rch"]))
        rows.append(dict(interaction=it, nucleus=n, variant=v, e_dens=ed, e_small=es, E=r["E_imsrg2"], Rch=r["Rch"], gate=gate, args_diff="", run_dir=d))
        return
MP2 = {"B4": "B1", "T4": "B1", "C4": "B1", "B5h": "B2", "T5": "B2", "C5": "B2", "B5f": "B3", "C5f": "B3", "T5f": "B3"}
ES = (6, 8, 10)
for it, ns in (("em1820", ("o16", "ca40", "ca48")), ("nnlosat", ("o16", "ca40"))):
    for n in ns:
        for es in ES:
            for v in ("B1", "B2", "B3"): load(v, n, es, 14, it)
            for ed in (8, 10, 12):
                for v in MP2: load(v, n, es, ed, it)
ref = {(r["interaction"], r["nucleus"], r["variant"], r["e_small"]): r["run_dir"] for r in rows if r["variant"] in ("B1", "B2", "B3")}
for r in rows:
    p = ref.get((r["interaction"], r["nucleus"], MP2.get(r["variant"], r["variant"]), r["e_small"]))
    if p:
        a, b = toks(r["run_dir"]), toks(p)
        r["args_diff"] = str({k: (a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)} or "")
with open(D + "/trunc_comp.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
L = ["# Sets trunc and comp against their partners (e_big 14, hw 16)", "",
     "Energies measured, differences derived. Each cell: dE in keV / dRch in 1e-4 fm. Source: data/trunc_comp.csv, tools/trunc_comp.py."]
def c(a, b):
    if a not in val or b not in val: return "-"
    return "%+.1f / %+.1f" % ((val[a][0] - val[b][0]) * 1e3, (val[a][1] - val[b][1]) * 1e4)
def tab(title, cols, its):
    L.extend(["", "## " + title, "", "| case | e_small | " + " | ".join(x[0] for x in cols) + " |", "|---|---|" + "---|" * len(cols)])
    for it, n in its:
        for es in ES:
            cs = [c((it, n, a, ea, es), (it, n, b, eb, es)) for _, a, ea, b, eb in cols]
            if any(x != "-" for x in cs): L.append(f"| {it} {n} | {es} | " + " | ".join(cs) + " |")
em = [("em1820", n) for n in ("o16", "ca40", "ca48")] + [("nnlosat", n) for n in ("o16", "ca40")]; ox = [("em1820", "o16"), ("nnlosat", "o16")]
tab("trunc: density from the truncated B2 basis (T4, T5) minus density from HF (B4, B5h)",
    [(f"{t}-{b} ed{e}", t, e, b, e) for e in (8, 10) for t, b in (("T4", "B4"), ("T5", "B5h"), ("T5f", "B5f"))], em)
tab("trunc: minus the MP2 basis at e_dens 14",
    [(f"{t}-{b} ed{e}", t, e, b, 14) for e in (8, 10) for t, b in (("T4", "B1"), ("B4", "B1"), ("T5", "B2"), ("B5h", "B2"), ("T5f", "B3"), ("B5f", "B3"))], em)
tab("e_dens dependence, ed10 minus ed8 (composite, then plain)",
    [(f"{v} 10-8", v, 10, v, 8) for v in ("C4", "C5", "C5f", "B4", "B5h")], ox)
tab("composite minus plain at equal e_dens", [(f"{a}-{b} ed{e}", a, e, b, e) for e in (8, 10) for a, b in (("C4", "B4"), ("C5", "B5h"), ("C5f", "B5f"))], ox)
tab("composite minus MP2 basis (e_dens 14)", [(f"{a}-{b} ed{e}", a, e, b, 14) for e in (8, 10) for a, b in (("C4", "B1"), ("C5", "B2"), ("C5f", "B3"))], ox)
tab("plain minus MP2 basis (e_dens 14)", [(f"{a}-{b} ed{e}", a, e, b, 14) for e in (8, 10, 12) for a, b in (("B4", "B1"), ("B5h", "B2"), ("B5f", "B3"))], ox)
L.extend(["", "## Steps in e_small, keV", "", "| case | variant | e_dens | 6 -> 8 | 8 -> 10 |", "|---|---|---|---|---|"])
for k in sorted({k[:4] for k in val}):
    s = ["%+.1f" % ((val[k + (b,)][0] - val[k + (a,)][0]) * 1e3) if k + (a,) in val and k + (b,) in val else "-" for a, b in ((6, 8), (8, 10))]
    if s != ["-", "-"]: L.append(f"| {k[0]} {k[1]} | {k[2]} | {k[3]} | {s[0]} | {s[1]} |")
L.extend(["", "Rejected runs: " + (str(bad) if bad else "none"), "Argument differences beyond density and file names: " +
          (str([(r["run_dir"], r["args_diff"]) for r in rows if r["args_diff"]]) or "none")])
open(D + "/trunc_comp.md", "w").write("\n".join(L) + "\n")
print(len(rows), "rows;", len(bad), "rejected")

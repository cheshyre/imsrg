#!/usr/bin/env python3
"""Run lists of the gap queue (cycle 9), build 43f9269. Usage: gen_gap.py ; writes runsets/{p14o,p14ca,p14c48,p14ho,p14hca,s8im,s12im,s10,fr8,fr10,r12}.runs
Names: <int>_<nuc>_<basis>_eb<e_big>_ed<e_dens>_es<e_small>. BF = frozen orbitals from the IMSRG(2) density, B3 = from the MP2 density.
Settings are compared with Q4's runs at the same e_big where these exist (check_q4)."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)) + "/../runsets/"
W = "/pscratch/sd/h/heinzm/nat-study/"
PAIR = {}
for r in csv.DictReader(open(W + "products/D1/transform_pairs.csv")):
    PAIR[os.path.basename(r["density"]).replace("_Rank0_OBDM.dat", "")] = (r["density"], r["matrix"], r["verdict"])
KEY = {"em1820": "EM1820", "em2020": "EM2020", "em2220": "EM2220", "dn2logo394": "DN2LOGO394", "nnlosat": "NNLOsat"}
DROP = ("basis=", "emax=", "emax_imsrg=", "compute_obdm=", "intfile=", "flowfile=", "NAT_", "use_HF")
BASE = {}
for l in open(H + "p8b.runs"):
    t = l.split()
    p = t[0].split("_")
    if "hw" in t[0]: continue
    BASE.setdefault((p[0], p[1]), [x for x in t[1:] if not x.startswith(DROP)])
EXTRA = {"B0": [], "B1": [], "B2": ["use_HF_reference_in_NAT=true"], "B3": ["NAT_frozen=true"],
         "B4": [], "B5": ["use_HF_reference_in_NAT=true"], "BF": ["NAT_frozen=true"]}

def line(i, nuc, B, eb, es, ed=None, matrix=True):
    k = list(BASE[(i, nuc)])
    if B == "B0":
        return f"{i}_{nuc}_B0_eb{eb} " + " ".join(k + ["basis=HF", f"emax={eb}"])
    k += ["basis=NAT", f"emax={eb}", f"emax_imsrg={es}"] + EXTRA[B]
    name = f"{i}_{nuc}_{B}_eb{eb}"
    if B in ("B4", "B5", "BF"):
        N = {"o16": "O16", "ca40": "Ca40", "ca48": "Ca48"}[nuc]
        key = f"{N}_{KEY[i]}_B0_ebig{ed}_edens{ed}"
        if ed == 12 and N == "Ca40":
            # finished after D1 wrote transform_pairs.csv; matrix of the MP2 run at the same emax
            d = f"{W}runs/Q1/d12/{key}/{key}_Rank0_OBDM.dat"
            m = f"{W}runs/Q1/mp2e12/Ca40_EM1820_MP2_e12/Ca40_EM1820_MP2_e12_Rank0_C_HO2HF.mat"
        else:
            d, m, v = PAIR[key]; assert v == "ok", key
        d = os.path.realpath(d)
        if "/products/" in d:  # use the source file in the run directory (it has an rc); same bytes
            src = [l.split()[3] for l in open(os.path.dirname(d) + "/README.md") if l.startswith("Source run directory:")][0]
            q = src + "/" + os.path.basename(d)
            assert open(q, "rb").read() == open(d, "rb").read(), q
            d = q
        assert open(os.path.dirname(d) + "/rc").read().strip() == "0" and os.path.getsize(d) > 0, d
        k += [f"NAT_density_file={d}"]
        if ed == eb:
            k += ["NAT_density_basis=HF"]
        else:
            assert os.path.getsize(m) > 0, m
            k += ["NAT_density_basis=transform", f"NAT_density_transform={m}", f"NAT_density_emax={ed}"]
        name += f"_ed{ed}"
    return f"{name}_es{es} " + " ".join(k)

def main():
    S = {}
    BB = ("B4", "B5")
    S["p14o"] = [line("em1820", "o16", B, 14, es, ed) for ed in (10, 8, 12) for es in (8, 10, 6) for B in BB]
    S["p14ca"] = [line("em1820", "ca40", B, 14, es, ed) for ed in (10, 8, 12) for es in (8, 10, 6) for B in BB]
    S["p14c48"] = [line("em1820", "ca48", B, 14, es, ed) for ed in (10, 8) for es in (8, 10, 6) for B in BB]
    S["p14ho"] = [line(i, "o16", B, 14, es, 10) for i in ("nnlosat", "dn2logo394") for es in (8, 6, 10) for B in BB] + \
                 [line("nnlosat", "o16", B, 14, es, 8) for es in (8, 6) for B in BB] + \
                 [line(i, "o16", B, 14, es, 10) for i in ("em2220", "em2020") for es in (8, 6, 10) for B in ("B1", "B2", "B4", "B5")]
    S["p14hca"] = [line(i, "ca40", B, 14, es, 10) for i in ("nnlosat", "dn2logo394") for es in (8, 6, 10) for B in BB]
    cases = [(i, "o16") for i in KEY] + [(i, "ca40") for i in ("em1820", "dn2logo394", "nnlosat")] + [("em1820", "ca48")]
    S["s8im"] = [line(i, n, B, 8, 8, 8) for i, n in cases for B in ("B4", "B5", "BF")]
    S["s12im"] = [line("em1820", n, B, 12, 12, 12) for n in ("o16", "ca40") for B in BB] + \
                 [line("nnlosat", n, B, 12, 12, 10) for n in ("o16", "ca40") for B in BB]
    fc = [(i, n) for i in ("em1820", "nnlosat") for n in ("o16", "ca40")]
    S["fr8"] = [line(i, n, B, 8, 6, 8) for i, n in fc for B in ("B3", "BF")]
    S["fr10"] = [line(i, n, B, 10, es, 10) for i, n in fc for es in (6, 8) for B in ("B3", "BF")]
    # control: frozen orbitals from the MP2 density read from file must reproduce B3 8 -> 6
    m = f"{W}runs/Q1/mp2e8/O16_EM1820_MP2_e8/O16_EM1820_MP2_e8_Rank0_MP2_OBDM.dat"
    assert os.path.getsize(m) > 0 and open(os.path.dirname(m) + "/rc").read().strip() == "0"
    S["fr8"].insert(0, line("em1820", "o16", "B3", 8, 6).replace("_B3_eb8_", "_B3file_eb8_") + f" NAT_density_file={m} NAT_density_basis=HF")
    S["r12"] = [line(i, "o16", "B0", 12, None) for i in ("em2020", "em2220")]
    # equal spaces 10 -> 10: the offset that has to be taken off the e_big 10 tables
    c10 = [(i, "o16") for i in KEY] + [("em1820", "ca40"), ("em1820", "ca48"), ("dn2logo394", "ca40")]
    S["s10"] = [line(i, n, B, 10, 10, 10) for i, n in c10 for B in ("B1", "B2", "B4", "B5")]
    for k, v in S.items():
        names = [l.split()[0] for l in v]; assert len(set(names)) == len(names)
        open(H + k + ".runs", "w").write("\n".join(v) + "\n"); print(k, len(v))
    # settings check against Q4
    Q = W + "runs/Q4/"
    strip = lambda t: {x for x in t if not x.startswith(("NAT_density", "intfile", "flowfile"))}
    n = 0
    for k in ("p14o", "p14ca", "p14c48", "p14ho", "p14hca", "s8im", "s12im"):
        for l in S[k]:
            t = l.split(); p = t[0].split("_"); B = {"B4": "B1", "B5": "B2", "BF": "B3"}.get(p[2], p[2])
            q = f"{p[0].replace('dn2logo394', 'dn2lo394')}_{p[1]}_{B}_{p[3]}_{p[-1]}"
            hit = [s for s in ("h1nat", "h4", "intnat", "hard10", "ca40h", "same8", "same12", "same12h") if os.path.isfile(f"{Q}{s}/{q}/args.txt")]
            if not hit: print("no Q4 partner:", t[0]); continue
            a = strip(open(f"{Q}{hit[-1]}/{q}/args.txt").read().split()); b = strip(t[1:])
            if a != b: print("DIFFERS", t[0], hit[-1], a ^ b)
            n += 1
    print("compared with Q4:", n)
main()

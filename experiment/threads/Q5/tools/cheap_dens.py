#!/usr/bin/env python3
"""Compare cheap-density variant runs with their default-density partners.

Usage: cheap_dens.py [--pairs VARIANT_DIR:PARTNER_DIR ...] [--esmall 6] [--out-prefix P]
Without --pairs: all rc==0 runs of W/runs/Q5/cheapd named <nuc>_EM1820_B0_e8_<var>, partner
W/runs/Q1/d8gpu/<nuc>_EM1820_B0_ebig8_edens8. Runs without rc are listed as 'running' and left out.
For e_dens 10 add pairs, e.g. W/runs/Q5/cheapd/O16_EM1820_B0_e10_w1:W/runs/Q1/d10/O16_EM1820_B0_ebig10_edens10.
--selftest compares each partner with itself (all differences must be 0).
Uses compare_obdm.read_obdm/top_vecs from Q1 tools (subspace measure written here, since
subspace_loss.py compares two densities by principal angles, not occupation in the partner's density).
"""
import sys, os, re, glob, csv, argparse
import numpy as np
W = "/pscratch/sd/h/heinzm/nat-study"
sys.path.insert(0, W + "/threads/Q1/lead/experiment/threads/Q1/tools")
from compare_obdm import read_obdm, top_vecs
L = W + "/threads/Q5/lead/experiment/threads/Q5"


def hms(s):
    t = 0.0
    for x in s.strip().split(":"):
        t = t * 60 + float(x)
    return t


def rd(d, pat):
    f = glob.glob(os.path.join(d, pat))
    return f[0] if f else None


def info(d):
    r = {"run_dir": d}
    fl = [ln.split() for ln in open(rd(d, "*.flow_Rank0")) if len(ln.split()) >= 15]
    last = fl[-1]
    r["E_flow"] = float(last[2])
    r["flow_steps"] = len(fl)
    n, prev = 1, None
    for p in fl:
        nm = (float(p[5]) ** 2 + float(p[6]) ** 2) ** 0.5
        if prev is not None and prev > 0 and nm < prev * (1 - 1e-3):
            n += 1
        prev = nm
    r["n_magnus"] = n
    txt = open(os.path.join(d, "out.txt"), errors="replace").read()
    g = lambda pat: re.search(pat, txt)
    m = g(r"OBDM_trace_Z:\s*(\S+)\s+OBDM_trace_N:\s*(\S+)")
    r["trace_Z"], r["trace_N"] = (float(m.group(1)), float(m.group(2))) if m else (None, None)
    m = g(r"Core Energy = (\S+)"); r["E_core_out"] = float(m.group(1)) if m else None
    for op in ("R2_p1", "R2_n1"):
        m = g(op + r"_OBDM_trace:\s*(\S+)\s+" + op + r"_IMSRG:\s*(\S+)\s+difference:\s*(\S+)")
        r[op + "_OBDM_trace"], r[op + "_IMSRG"], r[op + "_diff"] = (float(m.group(i)) for i in (1, 2, 3)) if m else (None,) * 3
    m = g(r"N_ScalarCommutators:\s+(\d+)"); r["N_ScalarComm"] = int(m.group(1)) if m else None
    wall = None
    for ln in open(os.path.join(d, "time.txt")):
        if "Elapsed (wall clock)" in ln:
            wall = hms(ln.rsplit(": ", 1)[1])
    r["wall_s"] = wall
    r["obdm"] = rd(d, "*_Rank0_OBDM.dat")
    return r


def compare(V, P, esmall):
    A, B = read_obdm(V), read_obdm(P)
    out = {"max_elem": 0.0, "max_elem_abs": 0.0, "max_elem_blk": None, "max_eig": 0.0, "max_eig_blk": None,
           "n_noncomp": 0, "sub_var": 0.0, "sub_par": 0.0}
    for key in sorted(set(A) & set(B)):
        if A[key][0] != B[key][0]:
            out["n_noncomp"] += 1
            continue
        M, G = A[key][1], B[key][1]
        l, j2, tz2 = key
        d = np.abs(M - G).max(); da = np.abs(np.abs(M) - np.abs(G)).max()
        if d > out["max_elem"]:
            out["max_elem"], out["max_elem_blk"] = float(d), key
        out["max_elem_abs"] = max(out["max_elem_abs"], float(da))
        e = np.abs(np.sort(np.linalg.eigvalsh(M)) - np.sort(np.linalg.eigvalsh(G))).max()
        if e > out["max_eig"]:
            out["max_eig"], out["max_eig_blk"] = float(e), key
        dim = len(M); K = (esmall - l) // 2 + 1
        if 0 < K < dim:
            _, UV = top_vecs(M, K); _, UP = top_vecs(G, K)
            out["sub_var"] += (j2 + 1) * float(np.trace(UV.T @ G @ UV))
            out["sub_par"] += (j2 + 1) * float(np.trace(UP.T @ G @ UP))
        elif K >= dim:  # whole block kept in both
            t = (j2 + 1) * float(np.trace(G)); out["sub_var"] += t; out["sub_par"] += t
    out["sub_diff"] = out["sub_var"] - out["sub_par"]
    return out


def default_pairs():
    pairs, running = [], []
    for d in sorted(glob.glob(W + "/runs/Q5/cheapd/*_EM1820_B0_e8_*")):
        nuc = os.path.basename(d).split("_")[0]
        if not os.path.exists(d + "/rc") or open(d + "/rc").read().strip() != "0":
            running.append(d); continue
        pairs.append((d, f"{W}/runs/Q1/d8gpu/{nuc}_EM1820_B0_ebig8_edens8"))
    return pairs, running


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="*"); ap.add_argument("--esmall", type=int, default=6)
    ap.add_argument("--out-prefix", default=L + "/data/cheap_dens"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.pairs:
        pairs, running = [tuple(p.split(":")) for p in a.pairs], []
    else:
        pairs, running = default_pairs()
    if a.selftest:
        pairs = [(p, p) for p in sorted({p for _, p in pairs})]
    rows = []
    done = set()
    for v, p in pairs:
        if (v, p) in done: continue
        done.add((v, p))
        iv, ip = info(v), info(p)
        c = compare(iv["obdm"], ip["obdm"], a.esmall)
        nm = os.path.basename(v); nuc = nm.split("_")[0]
        row = {"nucleus": nuc, "run": nm, "partner": os.path.basename(p), "E_flow": iv["E_flow"],
               "dE_flow": iv["E_flow"] - ip["E_flow"], "trace_Z": iv["trace_Z"], "trace_N": iv["trace_N"]}
        for op in ("R2_p1", "R2_n1"):
            row[op + "_OBDM_trace"] = iv[op + "_OBDM_trace"]; row[op + "_diff_to_IMSRG"] = iv[op + "_diff"]
            row["d_" + op + "_trace_vs_partner"] = iv[op + "_OBDM_trace"] - ip[op + "_OBDM_trace"]
        row.update(N_ScalarComm=iv["N_ScalarComm"], N_ScalarComm_partner=ip["N_ScalarComm"],
                   comm_ratio=iv["N_ScalarComm"] / ip["N_ScalarComm"], n_magnus=iv["n_magnus"],
                   n_magnus_partner=ip["n_magnus"], flow_steps=iv["flow_steps"], wall_s=iv["wall_s"], wall_s_partner=ip["wall_s"],
                   max_dgamma=c["max_elem"], max_dgamma_block=str(c["max_elem_blk"]), max_dgamma_absvals=c["max_elem_abs"],
                   max_deig=c["max_eig"], max_deig_block=str(c["max_eig_blk"]), n_noncomparable_blocks=c["n_noncomp"],
                   **{f"occ_in_variant_space_e{a.esmall}": c["sub_var"], f"occ_in_partner_space_e{a.esmall}": c["sub_par"],
                      f"subspace_diff_e{a.esmall}": c["sub_diff"]}, run_dir=v)
        rows.append(row)
    pre = a.out_prefix + ("_selftest" if a.selftest else "")
    os.makedirs(os.path.dirname(pre), exist_ok=True)
    with open(pre + ".csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(pre + ".md", "w") as f:
        f.write("# Cheap e_dens runs against partner (default density)\n\nVariant minus partner. Source: run directories in the csv. "
                f"Subspace: e_small {a.esmall}, occupation (2j+1 weighted) in partner density inside the variant's top-K orbital space "
                "minus the same for the partner's own (K = (e_small-l)//2+1 per l,j,tz; derived).\n")
        if running:
            f.write("\nStill running (no rc), left out: " + ", ".join(os.path.basename(r) for r in running) + "\n")
        for nuc in sorted({r["nucleus"] for r in rows}):
            f.write(f"\n## {nuc}\n\n| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n")
            for r in rows:
                if r["nucleus"] != nuc: continue
                N = 8 if nuc == "O16" else (20 if nuc == "Ca40" else 28)
                f.write(f"| {r['run']} | {r['dE_flow']:.3e} | {r['trace_Z']-N:.1e} | {r['trace_N']-N:.1e} | {r['d_R2_p1_trace_vs_partner']:.3e} | {r['d_R2_n1_trace_vs_partner']:.3e} | "
                        f"{r['max_dgamma']:.2e} ({r['max_dgamma_absvals']:.2e}) | {r['max_deig']:.2e} {r['max_deig_block']} | {r[f'subspace_diff_e{a.esmall}']:.3e} | "
                        f"{r['N_ScalarComm']} ({r['comm_ratio']:.3f}) | {r['n_magnus']} (partner {r['n_magnus_partner']}) | {r['wall_s']:.0f} (partner {r['wall_s_partner']:.0f}) |\n")
    print("wrote", pre + ".csv", pre + ".md", len(rows), "rows; running:", [os.path.basename(r) for r in running])


if __name__ == "__main__":
    main()
